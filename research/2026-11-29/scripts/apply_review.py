#!/usr/bin/env python3
"""One-shot: fold review.json (2026-11-29 second-pass review) into data/identified.json."""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
P = ROOT / "data" / "identified.json"
d = json.loads(P.read_text())
r = json.loads((ROOT / "research" / "2026-11-29" / "review.json").read_text())
MAPS = json.loads((ROOT / "data" / "maps.json").read_text())

def key(a):  # '0x8D3A' -> '008d3a'
    return "%06x" % int(a, 16)

# 1. map renames from the review
for a, v in r["maps"].items():
    k = key(a); m = d["maps"][k]
    if v["verdict"] == "rename":
        m["previous_name"] = m["name"]; m["name"] = v["proposed_name"]
        m["evidence"] = v["evidence"]; m["confidence"] = v["confidence"]
        m["summary"] = re.sub(r"idle air-increase|air index|idle-air", "ignition offset", m.get("summary", ""))
    m["reviewed"] = "2026-11-29"
    if v["verdict"] == "confirm" and v.get("evidence") and v["evidence"] != m.get("evidence"):
        m["review_note"] = v["evidence"]

# 2. 0x98BC
v = r["0x98BC"]
d["maps"]["0098bc"] = dict(name=v["proposed_name"], confidence=v["confidence"], evidence=v["evidence"],
    source="review-2026-11-29", reviewed="2026-11-29",
    summary="Init vector (9 bytes, -99/256 each) for the catalyst-monitor per-cell learned offsets ff9824/ff982e; "
            "copied at power-up (c_97C2 = 0) and on fault-memory clear. Never used as a lookup table.")

# 3. corrections -> applied as map overlays (prior Bartek names)
for k, c in d["corrections"].items():
    rv = r["corrections"].get(k, {})
    c["review"] = dict(verdict=rv.get("verdict"), confidence=rv.get("confidence"), evidence=rv.get("evidence"))
    if k in MAPS:
        name = rv.get("proposed_name") or c["proposed"].split(" (")[0]
        d["maps"][k] = dict(name=name, previous_name=MAPS[k]["name"], confidence=rv.get("confidence", "medium"),
                            evidence=c["evidence"] + (" Review: " + rv["evidence"] if rv.get("evidence") else ""),
                            source=c.get("source", ""), reviewed="2026-11-29", correction=True)
        c["applied"] = True

# 4. variable renames / scaling
V = d["variables"]
def setvar(k, **kw):
    V.setdefault(k, {}).update(kw)
setvar("ff8374", name="MAF_AirFlow_Byte", confidence="high", source="review-2026-11-29",
       evidence="(_8372 + 8) >> 4 - MAF air-mass flow byte, not TPS voltage.", previous_name="Engine_TPS_Voltage_Byte")
setvar("ff8476", name="Ignition_Advance_Mean", confidence="high", source="group_3", previous_name="Engine_Ignition_Advance_CYL1",
       evidence="Review 2026-11-29 confirmed: mean advance, not cylinder 1.")
setvar("ff8478", name="Warmup_Ignition_Offset", confidence="medium", source="review-2026-11-29",
       factor=0.75, off=-22.5, unit="[°]",
       evidence="FUN_00017314: ign = 8489 + 8478 + 8419 - 60 - 84f0 - 840c (30 = neutral, 0.75 deg/bit). Written by warm-up maps 8D6E/8D98.",
       summary="Warm-up / cat-heating ignition offset (30 raw = 0 deg). Also indexes ICV maps 89DA/88A0 to add compensating air.")
setvar("ff8489", name="Idle_Periodic_Ignition_Offset", confidence="medium", source="review-2026-11-29",
       factor=0.75, off=-22.5, unit="[°]",
       evidence="FUN_00017732 sets it from map 8EA6 during the periodic idle pulse, 30 otherwise; summed into ignition in FUN_00017314.",
       summary="Ignition offset during the periodic idle intervention (30 raw = 0 deg). Also indexes ICV map 8B76.")
P.write_text(json.dumps(d, indent=1, sort_keys=True, ensure_ascii=False) + "\n")
print("ok", len(d["maps"]))
