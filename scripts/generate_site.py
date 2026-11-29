#!/usr/bin/env python3
"""
Generate the data-driven pages of the BMS46 wiki.

    python3 -I scripts/generate_site.py

Inputs (data/):
    maps.json            map structs (from Bartek0x00/BMS46-Wiki)
    variables.json       RAM variables with scaling (from Bartek0x00/BMS46-Wiki)
    connector_map.json   ECU pinout (from Bartek0x00/BMS46-Wiki)
    identified.json      this wiki's additions: names / descriptions for maps
                         and variables recovered from the decompiled program,
                         with confidence + evidence (optional)
    map_layout.json      parsed struct geometry (axis/data addresses), produced
                         by tools/gen_xdf.py --layout from a reference dump

Outputs (docs/):
    maps/index.md, maps/<category>.md, variables.md, pinout.md
"""
import json
import re
from collections import defaultdict
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DOCS = ROOT / "docs"

MAPS = json.loads((DATA / "maps.json").read_text())
VARS = json.loads((DATA / "variables.json").read_text())
PINS = json.loads((DATA / "connector_map.json").read_text())
LAYOUT = json.loads((DATA / "map_layout.json").read_text())
IDENT_PATH = DATA / "identified.json"
IDENT = json.loads(IDENT_PATH.read_text()) if IDENT_PATH.exists() else {"maps": {}, "variables": {}, "scalars": {}}

PLACEHOLDER = re.compile(r"^[0-9a-f]{8}$")
PARTIAL_BASE = 0x8010

CATEGORIES = [
    ("ignition", "Ignition & knock", ("Ignition", "Dwell", "Knock")),
    ("fuel", "Injection & fuel", ("Injection", "Injector", "Fallback_Injection", "Desired_Injection", "Fuel", "Crank", "Manifold", "Deceleration")),
    ("air", "Air, load & throttle", ("MAF", "Throttle", "TPS", "Torque", "PeakAirflow", "Baro", "Min_Closed_Loop")),
    ("idle", "Idle control (ICV)", ("ICV",)),
    ("lambda", "Lambda control", ("Lambda",)),
    ("intake", "DISA / intake", ("DISA",)),
    ("cooling", "Cooling fan", ("EFAN",)),
    ("emissions", "Emissions (SAI, EVAP)", ("SAI", "EVAP")),
    ("drivability", "RPM & drivability", ("RPM",)),
    ("sensors", "Sensor linearisation", ("Coolant_Temp", "Radiator_Temp", "Engine_IAT")),
]
OTHER = ("other", "Other named maps")
UNIDENTIFIED = ("unidentified", "Unidentified maps")


def var(ptr):
    key = "%06x" % (int(ptr, 16) & 0xFFFFFF) if isinstance(ptr, str) else "%06x" % (ptr & 0xFFFFFF)
    v = dict(VARS.get(key, {"name": "DAT_00%s" % key, "factor": 1.0, "off": 0.0, "unit": "", "type": "?"}))
    extra = IDENT.get("variables", {}).get(key)
    if extra and extra.get("name"):
        v["name"] = extra["name"]
        v["identified"] = extra
        for f in ("factor", "off", "unit"):
            if f in extra:
                v[f] = extra[f]
    v["addr"] = key
    return v


def var_placeholder(v):
    return bool(re.match(r"^(BYTE|WORD|DAT)_", v["name"])) and "identified" not in v


def map_name(addr, e):
    extra = IDENT.get("maps", {}).get(addr)
    if extra and extra.get("name"):
        return extra["name"], extra
    if PLACEHOLDER.match(e["name"]):
        return "Unknown_%05X" % int(addr, 16), None
    return e["name"], None


def category(name, is_unknown):
    if is_unknown:
        return UNIDENTIFIED
    for slug, title, prefixes in CATEGORIES:
        if any(name == p or name.startswith(p) for p in prefixes):
            return (slug, title)
    return OTHER


def scaling(v):
    f, o = float(v.get("factor", 1)), float(v.get("off", 0))
    if f == 1 and o == 0:
        return "raw"
    s = "x" if f == 1 else "x × %s" % ("%g" % f)
    if o:
        s += " %s %s" % ("+" if o > 0 else "−", "%g" % abs(o))
    return s


def unit(v):
    u = v.get("unit", "") or ""
    return u[1:-1] if u.startswith("[") and u.endswith("]") else u


def vcell(v):
    if var_placeholder(v):
        return "`%s` *(unidentified, raw)*" % v["name"]
    u = unit(v)
    return "**%s**%s · %s" % (v["name"], " [%s]" % u if u else "", scaling(v))


def anchor(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def build_entries():
    entries = []
    for addr, e in MAPS.items():
        lay = LAYOUT[addr]
        name, extra = map_name(addr, e)
        unknown = name.startswith("Unknown_")
        entries.append(dict(addr=addr, a=int(addr, 16), e=e, lay=lay, name=name, extra=extra,
                            unknown=unknown, cat=category(name, unknown)))
    entries.sort(key=lambda x: x["a"])
    return entries


def map_section(x):
    e, lay = x["e"], x["lay"]
    a = x["a"]
    lines = ["### %s" % x["name"], ""]
    desc = (x["extra"] or {}).get("summary") or e["summary"]
    if desc:
        lines += [desc, ""]
    if x["extra"]:
        conf = x["extra"].get("confidence", "")
        lines += ["::: tip Identified from the decompiled program%s" % (" (confidence: %s)" % conf if conf else ""),
                  x["extra"].get("evidence", ""), ":::", ""]
        if x["extra"].get("previous_name"):
            lines += ["*Previously named `%s`%s.*" % (x["extra"]["previous_name"],
                      " (corrected)" if x["extra"].get("correction") else ""), ""]
    rows = [
        ("Type", "%s %s, %d × %d" % (e["datatype"], e["dim"], lay["nx"], lay["nz"])),
        ("Struct (ROM)", "`0x%05X`" % a),
        ("Struct (32 KB partial)", "`0x%04X`" % (a - PARTIAL_BASE) if a < PARTIAL_BASE + 0x8000 else "— (program area, not in partial dumps)"),
    ]
    if e["dim"] == "3D":
        rows += [("Rows (X)", vcell(var(lay["in_x"])) + " — axis @ `0x%05X`" % lay["ax"]),
                 ("Columns (Z)", vcell(var(lay["in_z"])) + " — axis @ `0x%05X`" % lay["az"])]
    else:
        rows += [("Input", vcell(var(lay["in_x"])) + " — axis @ `0x%05X`" % lay["ax"])]
    rows += [("Output", vcell(var(lay["out"]))), ("Data", "`0x%05X`" % lay["data"])]
    if lay.get("used_by"):
        rows += [("Used by", ", ".join("`%s`" % f for f in lay["used_by"]))]
    lines += ["| | |", "|---|---|"] + ["| %s | %s |" % r for r in rows] + [""]
    return "\n".join(lines)


def write_maps(entries):
    out = DOCS / "maps"
    out.mkdir(parents=True, exist_ok=True)
    by_cat = defaultdict(list)
    for x in entries:
        by_cat[x["cat"]].append(x)
    order = [(s, t) for s, t, _ in CATEGORIES] + [OTHER, UNIDENTIFIED]
    idx = ["# Map catalogue", "",
           "All %d map structures in the `01119700F000` calibration family, grouped by function." % len(entries),
           "Every map is a self-describing struct (see [Map structures](/layout/map-structures)); the input and",
           "output RAM variables give the physical scaling. Stock values are intentionally not published —",
           "open your own dump with the [XDF](/tuning/xdf).", "",
           "| Category | Maps |", "|---|---|"]
    for slug, title in order:
        if by_cat.get((slug, title)):
            idx.append("| [%s](/maps/%s) | %d |" % (title, slug, len(by_cat[(slug, title)])))
    idx += ["", "## All maps", "", "| ROM | Partial | Name | Type | Size | Category |", "|---|---|---|---|---|---|"]
    for x in entries:
        slug, title = x["cat"]
        part = "0x%04X" % (x["a"] - PARTIAL_BASE) if x["a"] < PARTIAL_BASE + 0x8000 else "—"
        idx.append("| `0x%05X` | `%s` | [%s](/maps/%s#%s) | %s %s | %d×%d | %s |" % (
            x["a"], part, x["name"], slug, anchor(x["name"]), x["e"]["datatype"], x["e"]["dim"],
            x["lay"]["nx"], x["lay"]["nz"], title))
    (out / "index.md").write_text("\n".join(idx) + "\n")
    for slug, title in order:
        xs = by_cat.get((slug, title))
        if not xs:
            continue
        head = ["# %s" % title, ""]
        if slug == "unidentified":
            head += ["Maps whose purpose isn't known yet. They are listed with their inputs and output so",
                     "you can reason about them; most unidentified outputs are also unidentified RAM variables.", ""]
        (out / ("%s.md" % slug)).write_text("\n".join(head) + "\n".join(map_section(x) for x in xs))
    return order, by_cat


def write_variables():
    users = defaultdict(list)
    for addr, lay in LAYOUT.items():
        name, _ = map_name(addr, MAPS[addr])
        for k in ("in_x", "in_z", "out"):
            if k in lay:
                users["%06x" % (int(lay[k], 16) & 0xFFFFFF)].append((k, name))
    rows = ["# RAM variables", "",
            "Variables referenced by the maps (input axes and outputs). Address space `0xFF8000+` is on-chip RAM.",
            "Scaling: `physical = raw × factor + offset`.", "",
            "| Address | Name | Type | Scaling | Unit | Used as |", "|---|---|---|---|---|---|"]
    for key in sorted(VARS, key=lambda k: int(k, 16)):
        v = var(key)
        u = users.get(key, [])
        roles = "; ".join(sorted(set("%s of %s" % ("output" if k == "out" else "input", n) for k, n in u)))[:300]
        name = ("`%s`" % v["name"]) if var_placeholder(v) else v["name"]
        rows.append("| `0x%s` | %s | %s | %s | %s | %s |" % (key.upper(), name, v.get("type", ""), scaling(v), unit(v), roles or "—"))
    (DOCS / "variables.md").write_text("\n".join(rows) + "\n")


TYPE_LABEL = {"power": "Power", "mass": "Ground", "analog": "Analog in", "digital_pwm": "PWM",
              "digital_bit": "Digital", "digital_data": "Data bus"}
# Colours chosen to read on both light and dark themes.
TYPE_COLOR = {"power": "#c0392b", "mass": "#555b61", "analog": "#2d8a4e", "digital_pwm": "#b5820a",
              "digital_bit": "#8e44ad", "digital_data": "#1c6ef2", "": "#888888"}


def _pin_grid_svg(mod, pins):
    """One module as a grid of pin cells coloured by signal type."""
    per_row = 13
    cw, ch, gap, pad, top = 46, 34, 4, 2, 22
    keys = sorted(pins, key=int)
    rows = (len(keys) + per_row - 1) // per_row
    w = pad * 2 + per_row * (cw + gap)
    h = top + pad * 2 + rows * (ch + gap)
    out = ['<svg viewBox="0 0 %d %d" xmlns="http://www.w3.org/2000/svg" role="img" '
           'aria-label="BMS46 connector module %s" style="max-width:%dpx;width:100%%;height:auto">'
           % (w, h, mod, w)]
    out.append('<text x="%d" y="15" font-size="13" font-weight="600" fill="currentColor" '
               'font-family="sans-serif">Module %s (%d pins)</text>' % (pad, mod, len(keys)))
    for i, k in enumerate(keys):
        d = pins[k]
        col, row = i % per_row, i // per_row
        x = pad + col * (cw + gap)
        y = top + pad + row * (ch + gap)
        fill = TYPE_COLOR.get(d.get("type"), "#888888")
        out.append('<rect x="%d" y="%d" width="%d" height="%d" rx="4" fill="%s"><title>Pin %s: %s - %s</title></rect>'
                   % (x, y, cw, ch, fill, k, escape(d["name"]), escape(d.get("fullname", ""))))
        out.append('<text x="%d" y="%d" font-size="11" font-weight="700" fill="#fff" text-anchor="middle" font-family="monospace">%s</text>'
                   % (x + cw / 2, y + 13, k))
        nm = d["name"]
        nm = nm if len(nm) <= 7 else nm[:6] + "\u2026"
        out.append('<text x="%d" y="%d" font-size="8" fill="#fff" text-anchor="middle" font-family="monospace">%s</text>'
                   % (x + cw / 2, y + 26, escape(nm)))
    out.append("</svg>")
    return "".join(out)


def _legend():
    items = "".join(
        '<span style="display:inline-flex;align-items:center;gap:.35em;margin-right:1em">'
        '<span style="width:.85em;height:.85em;border-radius:3px;background:%s;display:inline-block"></span>%s</span>'
        % (TYPE_COLOR[t], lbl) for t, lbl in TYPE_LABEL.items())
    return '<p style="line-height:2">%s</p>' % items


def write_pinout():
    lines = ["# ECU pinout", "",
             "BMS46 harness connector, five modules. Pin data from",
             "[Bartek0x00/BMS46-Wiki](https://github.com/Bartek0x00/BMS46-Wiki). **Software** names the MC68336",
             "peripheral driving the pin where known (QSM = queued serial module, TPU = time processor unit, SCI,",
             "QADC, \u2026). Hover a cell in the diagrams for the full signal name.", "",
             _legend(), ""]
    for m in sorted(PINS, key=int):
        lines += ['<figure style="margin:0 0 1.5rem">', _pin_grid_svg(m, PINS[m]), "</figure>", ""]
        lines += ["| Pin | Signal | Description | Type | Direction | Software |", "|---|---|---|---|---|---|"]
        for p in sorted(PINS[m], key=int):
            d = PINS[m][p]
            sw = d.get("software", "")
            lines.append("| %s | `%s` | %s | %s | %s | %s |" % (
                p, d["name"], d.get("fullname", ""), TYPE_LABEL.get(d.get("type"), d.get("type", "")),
                (d.get("direction", "") or "").replace("_", "/"), "" if sw in ("", "N/A") else "`%s`" % sw))
        lines.append("")
    (DOCS / "pinout.md").write_text("\n".join(lines))


def main():
    entries = build_entries()
    order, by_cat = write_maps(entries)
    write_variables()
    write_pinout()
    # sidebar fragment for the maps section
    side = [{"text": t, "link": "/maps/%s" % s} for s, t in order if by_cat.get((s, t))]
    (DOCS / ".vitepress" / "maps-sidebar.json").write_text(json.dumps(side, indent=1))
    named = sum(1 for x in entries if not x["unknown"])
    print("maps: %d (%d named, %d unidentified); variables: %d; pin modules: %d"
          % (len(entries), named, len(entries) - named, len(VARS), len(PINS)))


if __name__ == "__main__":
    main()
