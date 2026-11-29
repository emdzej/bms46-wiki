# Credits

This wiki stands on other people's reverse-engineering work.

## [Bartek0x00/BMS46-Wiki](https://github.com/Bartek0x00/BMS46-Wiki)

The original BMS46 research project, MIT licensed. Used here:

- **Map definitions** (`maps.json`: 239 map structs, names, summaries) and **RAM variables** (`variables.json`: 253 variables with scaling). These are the basis of the [map catalogue](/maps/), [variables](/variables) and the XDFs.
- **Pinout** (`connector_map.json`, connector drawing) on the [pinout page](/pinout).
- Map struct formats and lookup-routine analysis (`notes.c`, map viewer), the CRC-16/ARC table (`checksum.py`), the decompiled SGBD used for the [DS2 page](/communication/ds2), and the reference dumps used for validation.

## [XeTK/BMW-BMS46-Flasher](https://github.com/XeTK/BMW-BMS46-Flasher)

The DS2 ROM reader that showed how to dump the BMS46 over K-line (read-memory `0x06`, 100-byte chunks, 9600 8E1) and that some images circulate byte-swapped. Its protocol was re-implemented in [nfsx](/tools/nfsx).

## This wiki adds

- The checksum scheme recovered from the boot code, and the verify/fix tool
- The full memory map and structural fields, variant compatibility, byte-order and partial-dump alignment
- Map identification from the decompiled program (in progress)
- Generated TunerPro XDFs, and BMS46 read support in nfsx

Maintained by [emdzej](https://github.com/emdzej). Corrections welcome: [open an issue](https://github.com/emdzej/bms46-wiki/issues).
