# TunerPro XDF

Definitions for the **`01119700F000`** program family (all known calibrations except the `EF00` program).

| File | For | Contents |
|---|---|---|
| [BMS46_01119700F000_full.xdf](/xdf/BMS46_01119700F000_full.xdf) | 256 KB full dump (file offset = ROM address) | 241 tables, 2 constants |
| [BMS46_01119700F000_partial.xdf](/xdf/BMS46_01119700F000_partial.xdf) | 32 KB partial / "cal" dump (file offset 0 = ROM `0x8010`) | 238 tables, 1 constant |

The partial XDF leaves out the three sensor linearisation tables, which live in the program area.

## What's inside

- Every map struct as an `XDFTABLE`. **Axes are read from the binary** (`mmedaddress` on the X/Y axes), because BMS46 stores breakpoints inside each map struct. Big-endian, unsigned, 8- or 16-bit.
- Physical scaling (`MATH`) and units taken from the map's input/output RAM variables. Unidentified variables are exposed raw (`X`).
- Categories matching the [map catalogue](/maps/). Unidentified maps are titled `Unknown_<address>`.
- Calibration ident, Kennung and stored CRC words, for information.

## Workflow

1. Read the ECU ([nfsx](/tools/nfsx)) or take an existing dump. If the ident reads `101179000F00…` the file is byte-swapped; un-swap it first:
   ```bash
   python3 bms46_checksum.py swapped.bin --unswap natural.bin
   ```
2. Open the bin in TunerPro with the matching XDF.
3. Edit.
4. **Recompute the calibration CRC.** TunerPro can't do it for this ECU:
   ```bash
   python3 bms46_checksum.py edited.bin --fix
   ```
   Download: [bms46_checksum.py](/tools/bms46_checksum.py). See [Checksums](/layout/checksums).

::: danger
Don't change the ident (`0x8010`) or Kennung (`0x8040`). The boot code checks them against the program, and a mismatch makes the calibration "incompatible" even with a correct CRC.
:::

## tunex

The XDFs also load in [tunex](https://github.com/emdzej/tunex), a browser XDF editor. Axis-from-binary rendering, which these tables need, landed in tunex `main` (*feat: read XDF axis breakpoints from the binary*).

## Regenerating

The XDFs are generated from `data/maps.json` + `data/variables.json` by [`tools/gen_xdf.py`](https://github.com/emdzej/bms46-wiki/blob/main/tools/gen_xdf.py). The generator parses every struct in a reference dump and refuses to emit anything if one disagrees with the definitions.
