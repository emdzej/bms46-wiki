#!/usr/bin/env python3
"""
Merge per-subsystem identification results into data/identified.json.

    python3 -I tools/merge_identified.py group_1.json [group_2.json ...]

Each input has {"maps": {addr: entry}, "variables": {...}, "scalars": {...},
"corrections": {...}, "notes": "..."} where entry = {name, summary,
confidence, evidence}. Validation:
  - map keys must be 6-hex struct addresses present in data/maps.json and
    currently unidentified (8-hex placeholder name)
  - variable keys must exist in data/variables.json
  - names must be unique across all maps (existing + new); on collision the
    later entry gets a numeric suffix and a warning is printed
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAPS = json.loads((ROOT / "data" / "maps.json").read_text())
VARS = json.loads((ROOT / "data" / "variables.json").read_text())
PLACEHOLDER = re.compile(r"^[0-9a-f]{8}$")
CONF = {"high", "medium", "low"}
NAME = re.compile(r"^[A-Za-z][A-Za-z0-9_]*$")


def norm_key(k, width):
    k = k.lower().removeprefix("0x")
    return k.zfill(width)


def main():
    out = {"maps": {}, "variables": {}, "scalars": {}, "corrections": {}, "notes": {}}
    taken = {e["name"] for e in MAPS.values() if not PLACEHOLDER.match(e["name"])}
    problems = 0
    for path in sys.argv[1:]:
        src = json.loads(Path(path).read_text())
        tag = Path(path).stem
        for k, e in src.get("maps", {}).items():
            k = norm_key(k, 6)
            if k not in MAPS:
                print("ERROR %s: map %s not in maps.json" % (tag, k)); problems += 1; continue
            if not PLACEHOLDER.match(MAPS[k]["name"]):
                print("WARN  %s: map %s is already named %s; use 'corrections' instead, skipped"
                      % (tag, k, MAPS[k]["name"])); continue
            name = e.get("name", "")
            if not NAME.match(name):
                print("ERROR %s: map %s bad name %r" % (tag, k, name)); problems += 1; continue
            if e.get("confidence") not in CONF:
                print("ERROR %s: map %s bad confidence %r" % (tag, k, e.get("confidence"))); problems += 1; continue
            base, n = name, 2
            while name in taken:
                name = "%s_%d" % (base, n); n += 1
            if name != base:
                print("WARN  %s: map %s name %s collides, renamed %s" % (tag, k, base, name))
            taken.add(name)
            out["maps"][k] = {"name": name, "summary": e.get("summary", ""),
                              "confidence": e["confidence"], "evidence": e.get("evidence", ""),
                              "source": tag}
        for k, e in src.get("variables", {}).items():
            k = norm_key(k, 6)
            if k not in VARS:
                print("WARN  %s: variable %s not in variables.json, skipped" % (tag, k)); continue
            if k in out["variables"]:
                print("WARN  %s: variable %s already named %s by %s; keeping first"
                      % (tag, k, out["variables"][k]["name"], out["variables"][k]["source"])); continue
            if not NAME.match(e.get("name", "")):
                print("ERROR %s: variable %s bad name %r" % (tag, k, e.get("name"))); problems += 1; continue
            out["variables"][k] = dict(e, source=tag)
        for k, e in src.get("scalars", {}).items():
            out["scalars"][norm_key(k, 4)] = dict(e, source=tag)
        for k, e in src.get("corrections", {}).items():
            out["corrections"][norm_key(k, 6)] = dict(e, source=tag)
        if src.get("notes"):
            out["notes"][tag] = src["notes"]
    unknown = [k for k, e in MAPS.items() if PLACEHOLDER.match(e["name"])]
    missing = [k for k in unknown if k not in out["maps"]]
    by_conf = {c: sum(1 for e in out["maps"].values() if e["confidence"] == c) for c in ("high", "medium", "low")}
    (ROOT / "data" / "identified.json").write_text(json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False) + "\n")
    print("maps identified: %d/%d %s | variables: %d | scalars: %d | corrections: %d | still missing: %s"
          % (len(out["maps"]), len(unknown), by_conf, len(out["variables"]), len(out["scalars"]),
             len(out["corrections"]), missing))
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
