# BMS46 project status / handover

_Last updated: 2026-11-29._

Hub for the BMW **BMS46** (M43TU DME, Motorola MC68336, big-endian)
reverse-engineering effort. Live site: **https://bms46-wiki.bimmerz.app**.
Three repos are involved — this one (the wiki), **nfsx** (read support),
**tunex** (XDF editor).

## TL;DR state

| Area | State |
|---|---|
| Binary layout (memory map, checksums, variants) | **Done, verified** against every available dump + boot code |
| Map catalogue | **239 / 239 maps named**. Second-pass review done (8 renames, 12 corrections applied, `0x98BC` identified) |
| Pinout, DS2 protocol, fault codes | **Done** (pinout + command table from SGBD via `ediabasx decompile`) |
| TunerPro XDFs (full + partial) | **Done** for F000 **and EF00**, round-trip verified |
| EF00 family | **Mapped** (`data/ef00_maps.json`), own XDFs, one cal (Q20G) only |
| nfsx BMS46 read (CLI + web) | **Shipped** (nfsx 0.5.0), read-only, not yet run on real hardware |
| tunex axis-from-binary | **Shipped** (needed for BMS46 axes) |
| EWS delete | **7-site patch** documented + in XDF, **NOT hardware-verified** — see below |
| BMS46 write/flash | **Protocol reconstructed statically** (`docs/communication/flashing.md`); no tool, not bench-verified |

## Repos & latest commits (all `main`, pushed)

- **bms46-wiki** — the wiki (see `git log`).
- **nfsx** @ `1a468c5` — BMS46 read-only directmode (`--variant BMS46`). `docs/bms46/README.md` is only a pointer here: **all BMS46 knowledge lives in this wiki**, don't duplicate it in nfsx. Only untracked `apps/web/dist-embedded/` (build output).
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

Page: `docs/tuning/ews-delete.md`. Arming gate `(ff8a40 & 1) && (ff8682 & 0x80)`;
bit 7 is set only by the telegram decoder (`0x2968C`) on ISN match.

- The original 3-site patch fixed ignition only. Since 2026-11-29 the XDF patch has
  **7 sites**: `0x1A74E`, `0x1A7D0`, `0x1B774`, `0x1B7FA`, `0x1B840` → `4E71`;
  `0x1B80C 6624→6024`, `0x1B850 6622→6022`. The last four are the `(A4)`-relative
  bit-7 tests in the injection dispatcher `FUN_0001B7D6`. Byte-identical in all
  F000 dumps; EF00 not covered.
- Medium-confidence point: the meaning of `ff980d & 0x80` (cut branch) and the phase
  probe `FUN_00018674`. The bench plan is on the page.
- Alternative for EWS present but unsynced: `0x2968A 661C→4E71` (useless without a telegram).
- Program region → full-flash write + `bms46_checksum.py --fix`. DTCs `0x28`/`0x2C` remain.

## Research round 2 (2026-11-29) — folded into the wiki

Raw agent findings + scripts are kept in `research/2026-11-29/`
(`flash.md`, `ews.md`, `ef00.md`, `review.md`/`review.json`, `scripts/`). The
scripts have absolute `/tmp` paths baked in and are provenance only, not tooling.
`scripts/apply_review.py` is the one-shot that folded `review.json` into
`identified.json` (don't re-run).

- `identified.json`: renamed maps carry `previous_name`; applied corrections carry
  `correction: true`; variables may now override `factor`/`off`/`unit`. Both
  generators honour these overrides.
- `gen_xdf.py` detects F000/EF00 from the reference ident. EF00 = re-key via
  `data/ef00_maps.json`. Regenerate with Bartek's `full/01119700EF00Q20G.bin`.

## Open items / next steps

1. **EWS 7-site patch bench test**. This is the main thing blocking "verified".
2. **Flash write support in nfsx.** The protocol is in `docs/communication/flashing.md`.
   Bench-verify the seed/key fold (`FUN_00002D04`) and the `0x07` sub-mode order first,
   ideally by capturing a real programming session.
3. **nfsx on real hardware**: first real BMS46 read. Then:
   - **Auto-detect**: the ECU answers DS2 `0x0D` and its ID prefix is `011197`.
   - **Faster reads**: `0x91` baud change (9600…125000) is confirmed in the **boot**
     dispatcher. Still unknown whether the running application accepts it.
4. **Remaining name doubts**: `ICV_Correction_No_AC` (used only with A/C on → likely
   misnamed); the alpha-N model output `ff8385/8386` is unread in Q28G.
5. **More RAM variables**: many intermediate addresses aren't in `variables.json`.
6. **EF00**: validate with a second EF00 calibration; EWS patch offsets for EF00.
7. NV sectors `0x4000–0x7FFF` format (adaptations / fault memory).

## Deploy

GitHub Pages via `.github/workflows/deploy.yml` on push to `main`
(Actions build type). Custom domain `bms46-wiki.bimmerz.app` (OVH CNAME →
`emdzej.github.io`), HTTPS enforced. CI regenerates data pages and fails if
they differ from committed — always run `pnpm generate` (or the two Python
tools) and commit before pushing.
