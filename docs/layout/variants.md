# Variants


Map layout validated by parsing every struct (valid RAM pointers +
dimensions matching `maps.json`):

| Calibration | Full dump | Partial dump |
|---|---|---|
| `01119700F000O2AG` | 239/239 | 236/236 |
| `01119700F000P2AG` | 239/239 | — |
| `01119700F000P2FG` | 239/239 | — |
| `01119700F000P24I` | — | 236/236 |
| `01119700F000Q22I` (EU2) | 239/239 | 236/236 |
| `01119700F000Q28G` | 239/239 | 236/236 |
| `01119700F000Q2AG` (EU4) | 239/239 | 236/236 |
| `01119700F000Q2CG` | 239/239 | — |
| `01119700F000X28G` | — | 236/236 |
| **`01119700EF00Q20G`** | **14/239** | **11/236** |

The XDFs in [XDF downloads](/tuning/xdf) apply to every `01119700F000*` calibration and
**not** to `01119700EF00*`.

Known-bad reference files in the community set: `01119700F000Q2CG.bin`
(stock) and `TUNED_01119700F000Q22I.bin` **fail** the calibration CRC, and
`TUNED_PARTIAL_01119700F000Q22I.bin` has its trailer (`0xFFF6–0xFFFF`)
blanked. Don't use them as flashing templates.
