# BMS46 Wiki

Documentation for the BMW **BMS46** engine ECU (M43TU, e.g. E46 316i/318i): memory map, map catalogue, checksums, pinout, DS2 protocol and TunerPro XDFs.

**Site: https://bms46-wiki.bimmerz.app**

Built on [Bartek0x00/BMS46-Wiki](https://github.com/Bartek0x00/BMS46-Wiki) (map/variable definitions, pinout, MIT) and [XeTK/BMW-BMS46-Flasher](https://github.com/XeTK/BMW-BMS46-Flasher) (DS2 ROM reader). Read support lives in [nfsx](https://github.com/emdzej/nfsx).

## Layout

| Path | |
|---|---|
| `docs/` | VitePress site. `maps/`, `variables.md` and `pinout.md` are generated |
| `data/` | Source data: `maps.json`, `variables.json`, `connector_map.json` (Bartek0x00, MIT), `map_layout.json`, `identified.json` |
| `tools/` | `gen_xdf.py` (XDF generator), `bms46_checksum.py` (CRC verify/fix/unswap), `export_layout.py` |
| `scripts/generate_site.py` | Regenerates the data-driven pages |

No firmware binaries are stored in this repository (`*.bin` is git-ignored).

## Develop

```bash
pnpm install
pnpm generate        # after editing data/
pnpm docs:dev
```

## License

Original content MIT. `data/maps.json`, `data/variables.json`, `data/connector_map.json` and the connector drawing are © Bartek0x00, MIT. See `data/LICENSE-BMS46-Wiki.txt`.
