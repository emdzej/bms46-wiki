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
| **`01119700EF00Q20G`** | 239/239 at EF00 addresses (14/239 at F000 addresses) | 236/236 at EF00 addresses |

The `01119700F000` XDFs in [XDF downloads](/tuning/xdf) apply to every `01119700F000*`
calibration. `01119700EF00*` has its **own** XDFs.

## The EF00 family

`01119700EF00` is an older program build (link date 28.05.1998, vs 05.10.1998 for
F000), about 1.4 KB smaller. Its calibration uses **the same 239 map structs in the
same order** as F000. Only the addresses and some RAM variables differ. **[verified]**
Only one EF00 calibration (`Q20G`) is available, so the layout of other EF00
calibrations is assumed rather than tested.

**Map addresses shift.** Three scalar gaps between maps are shorter in EF00, so the
maps move up by a fixed amount per range:

| F000 range | Shift | Maps | Gap that shrank |
|---|---|---|---|
| `0x8164–0x84C8` | −4 | 19 | `84BE–84C8`: 10 → 6 bytes |
| next 3 | −8 | 3 | `8546–855A`: 20 → 12 bytes |
| up to `0x9318` | −0x10 | 98 | |
| `0x9336` onwards | −0x12 | 116 | `9318–9336`: 30 → 28 bytes |
| program tables `0x150F2`, `0x15130`, `0x15166` | 0 | 3 | |

The ignition, knock and torque maps are all in the −0x12 range.

**RAM variables partly moved.** The main inputs (RPM `ff8334`, load `ff837c`,
temperatures, speed) are at the same addresses. 95 of the 250 variables the maps use
moved, mostly outputs, by −2, −0x0A, −0x19, −0x20 or −0x22. Never read an EF00 dump
with F000 variable addresses.

**How it was mapped.** The EF00 and F000 programs were aligned word by word, with
ROM immediates masked; 93% of the words match. Every F000 map call site falls inside
a matched block. The instruction at the same position in EF00 gives the EF00 map
address, and every target parses as the same type and dimensions with ascending
axes. A scan of all gaps found no extra structs. The F000→EF00 variable translation is
one-to-one, and a separate code-based pairing agreed on all 68 variables it covered.
The full table is [`data/ef00_maps.json`](https://github.com/emdzej/bms46-wiki/blob/main/data/ef00_maps.json).

**Checksums.** The [checksum model](/layout/checksums) is unchanged except that the
program CRC ends at `0x37005` and is stored at **`0x37006`**, found via the end
pointer at `0x37002`. `bms46_checksum.py` handles this automatically. The Q20G dump
has a blank boot sector.

**Values.** 202 of the 239 maps have byte-identical axes and data to `F000Q28G`. The
ignition and torque maps are identical; Injection_Normal/WOT and Knock1–4 differ.

**Not covered for EF00:** the [EWS-delete patch](/tuning/ews-delete). The program
differs, so the F000 offsets do not apply.

Known-bad reference files in the community set: `01119700F000Q2CG.bin`
(stock) and `TUNED_01119700F000Q22I.bin` **fail** the calibration CRC, and
`TUNED_PARTIAL_01119700F000Q22I.bin` has its trailer (`0xFFF6–0xFFFF`)
blanked. Don't use them as flashing templates.
