# BMS46 project status / handover

_Last updated: 2026-11-29._

Hub for the BMW **BMS46** (M43TU DME, Motorola MC68336, big-endian)
reverse-engineering effort. Live site: **https://bms46-wiki.emdzej.pl**.
Three repos are involved — this one (the wiki), **nfsx** (read support),
**tunex** (XDF editor).

## TL;DR state

| Area | State |
|---|---|
| Binary layout (memory map, checksums, variants) | **Done, verified** against every available dump + boot code |
| Map catalogue | **238 / 239 maps named** (112 original + 126 new). Only `0x98BC` unidentified (dead/unreferenced code) |
| Pinout, DS2 protocol, fault codes | **Done** (pinout + command table from SGBD via `ediabasx decompile`) |
| TunerPro XDFs (full + partial) | **Done**, round-trip verified, parse in tunex |
| nfsx BMS46 read (CLI + web) | **Shipped** (nfsx 0.5.0), read-only, not yet run on real hardware |
| tunex axis-from-binary | **Shipped** (needed for BMS46 axes) |
| EWS delete | **Documented + XDF patch**, but **NOT hardware-verified** — see below |
| BMS46 write/flash | **Not done** — no verified erase/program sequence |

## Repos & latest commits (all `main`, pushed)

- **bms46-wiki** @ `d9bcf79` — the wiki. Clean tree.
- **nfsx** @ `5b071dd` — BMS46 read-only directmode (`--variant BMS46`), docs snapshot in `docs/bms46/` pointing here. Only untracked `apps/web/dist-embedded/` (build output).
- **tunex** @ `277b08d` — "read XDF axis breakpoints from the binary". Only untracked `apps/web/dist-embedded/`.

## What's reproducible from this repo

- `data/maps.json`, `variables.json`, `connector_map.json` — from
  [Bartek0x00/BMS46-Wiki](https://github.com/Bartek0x00/BMS46-Wiki) (MIT).
- `data/map_layout.json` — parsed struct geometry (`tools/export_layout.py`).
- `data/identified.json` — **our** map/variable/scalar identifications with
  per-entry `confidence`, `evidence` and `source` group. This is the distilled
  output of the decompile effort; the raw per-group agent JSON lived in
  `/tmp/bms46-work/out/group_{1..4}.json` (ephemeral).
- `python3 -I scripts/generate_site.py` regenerates `docs/maps/*`,
  `docs/variables.md`, `docs/pinout.md` from the above. CI fails if they're stale.
- `python3 -I tools/gen_xdf.py <natural-order full F000 dump>` regenerates both
  XDFs (reads `identified.json` as an overlay for names; byte-checks the EWS patch).

**No firmware binaries are in the repo** (`*.bin` gitignored). The reference dump
used throughout was a natural-order `01119700F000Q28G` full dump (a user's
byte-swapped `BMW 318i E46 Bj 2000.bin`, un-swapped). Any F000 full dump works.

## Ghidra / decompile workflow (scratch, ephemeral in `/tmp`)

- Ghidra 11.3.1 headless: `/opt/homebrew/Caskroom/ghidra/.../support/analyzeHeadless`.
- Project import: raw binary, processor `68000:BE:32:MC68020`, seed disassembly
  from reset vectors at `0x0` and `0x10000`, `analyzeAll`. See
  `/tmp/bms46-scripts/*.py` (setup_labels, decomp_at, dossiers, ews_hunt…).
- RAM block `0xFF8000+`, regs `0xFFF000+` created manually; labels loaded from
  `maps.json`/`variables.json` as `map_*` / `v_*`.
- These `/tmp` projects (`q28g`, `q28g_1..4`) and decompiles are **not preserved**.
  To resume deep RE, re-import and re-run the scripts (fast, ~a few min).
- SGBD decompile is via `ediabasx decompile --source bms46dsN.prg` (production
  SGBD = `bms46ds1`, rev 1.9).

## EWS delete — NEEDS HARDWARE VALIDATION

Page: `docs/tuning/ews-delete.md`. Mechanism is well understood and high
confidence; the **byte patch is not tested on a running ECU**.

- Arming gate (injection + ignition): `(ff8a40 & 1) && (ff8682 & 0x80)`;
  `ff8682 & 0x80` = EWS released, set by `FUN_00028E08` when decoded ISN
  `ff868a` == rolling-code reference `ff86a4`.
- Patch (in full XDF as `[PATCH] EWS delete (EXPERIMENTAL)`): NOP the `beq`
  after `btst #7,(ff8682)` at **`0x1A74E`, `0x1A7D0`, `0x1B774`** (`670E/671C`→`4E71`).
- **Open question to settle on a bench:** `FUN_0001B7D6` has an inverted gate
  at `0x1B7FA` / `0x1B840` and also calls `FUN_0001B6C8`. The 3 patches may be
  enough, or those two may need patching too. Failure mode to watch: cranks-but-
  won't-fire, or starts-then-cuts, or one bank dead.
- Patch is in the **program** region → needs full-flash write + program-CRC
  recompute (`bms46_checksum.py --fix`). Residual DTCs `0x28`/`0x2C` stay (cosmetic).

## Open items / next steps

1. **Review the lower-confidence names.** 52 medium + 4 low-confidence map names
   and the **12 corrections** in `identified.json` (`corrections` key) are
   inferences. Notably verified in disassembly: `Injection_Cold_Enrichment`
   (`0x93F8`) is injection **timing** not fuel; `Ignition_Closed_Throttle`
   (`0x9F6E`) is the **knock window length**. The rest want a second look before
   treating as fact. Decide: keep as-is with tags, or hold low-confidence back.
   - To apply a correction to a *prior* (Bartek) name, `gen_xdf.py`/`generate_site.py`
     currently only overlay names for placeholder maps; corrections are recorded
     but **not auto-applied**. Would need a small change to honor `corrections`.
2. **`0x98BC`** — the one unidentified map. No code xref found; likely dead. Confirm.
3. **EWS patch bench test** (see above) — the main thing blocking "verified".
4. **nfsx on real hardware** — first real BMS46 read. Then consider:
   - BMS46 **auto-detect**: it *does* answer DS2 `0x0D`; ID prefix is `011197`.
     Could drop the `--variant BMS46` requirement.
   - **Faster reads**: boot sector has a baud table (`0x3F20`, up to 125000);
     nfsx currently pins BMS46 to 9600. Untested.
5. **Write/flash support** — unknown erase/program sequence. Boot code has
   programming routines (`FUN_00001910` writes `0x8002`); SEED_KEY is the
   same `0x90 "BMW" <nonce>` family nfsx already implements. Start there.
6. **EF00 family** — different calibration layout; needs its own map table.
7. **`identified.json` variables** — agents named ~75 RAM variables, but many
   intermediate RAM addresses aren't in `variables.json` so were skipped by the
   merge (see merge warnings). If wanted, extend `variables.json` to carry them.

## Deploy

GitHub Pages via `.github/workflows/deploy.yml` on push to `main`
(Actions build type). Custom domain `bms46-wiki.emdzej.pl` (OVH CNAME →
`emdzej.github.io`), HTTPS enforced. CI regenerates data pages and fails if
they differ from committed — always run `pnpm generate` (or the two Python
tools) and commit before pushing.
