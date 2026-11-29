#!/usr/bin/env python3
"""
Export parsed map-struct geometry to data/map_layout.json.

    python3 -I tools/export_layout.py <natural-order full F000 dump> [mapfuncs.json]

Only addresses/dimensions/RAM pointers are exported (no calibration values).
The optional mapfuncs.json (Ghidra export: function -> maps it looks up)
adds a `used_by` list of program functions per map.
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_xdf as g

ref = Path(sys.argv[1]).read_bytes()
used = {}
if len(sys.argv) > 2:
    for fe, f in json.loads(Path(sys.argv[2]).read_text())["funcs"].items():
        for _, m, _ in f["maps"]:
            used.setdefault(m, set()).add("FUN_%05X" % int(fe, 16))
out = {}
for a, e in g.MAPS.items():
    m = g.parse_struct(ref, int(a, 16), e)
    d = {k: m[k] for k in ("nx", "nz", "ax", "data", "end")}
    d["in_x"] = "%06x" % (m["in_x"] & 0xFFFFFF); d["out"] = "%06x" % (m["out"] & 0xFFFFFF)
    if m["kind"] == "3D":
        d["in_z"] = "%06x" % (m["in_z"] & 0xFFFFFF); d["az"] = m["az"]
    d["used_by"] = sorted(used.get(a, []))
    out[a] = d
(g.ROOT / "data" / "map_layout.json").write_text(json.dumps(out, indent=1, sort_keys=True))
print("wrote %d map layouts" % len(out))
