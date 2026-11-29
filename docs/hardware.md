# Hardware

The BMS46 is the engine control unit (DME) of the BMW **M43TU** four-cylinder (for example E46 316i / 318i).

| | |
|---|---|
| CPU | Motorola **MC68336**: CPU32 core (68k instruction set), big-endian, with QSM (serial), TPU (timers) and SIM (system integration) modules |
| Flash | 256 KB (2 Mbit) external flash, sectors 16K / 8K / 8K / 32K / 64K / 64K / 64K *[inferred: bottom-boot 29F200B-class part]* |
| RAM | on-chip, mapped at `0xFF8000+` |
| CAN | Bosch CC770 stand-alone CAN controller |
| Knock | HIP9010 knock signal processor (4 knock windows → `Knock1`…`Knock4` maps) |
| Diagnostics | K-line, DS2 protocol at 9600 baud 8E1, ECU address `0x12` |
| Supplier | inconsistently attributed (Bosch in WinOLS packs, Siemens elsewhere); unverified |

::: info Not an MS4x
MS41/MS42/MS43 use an Infineon C167. The BMS46 is a completely different platform: different CPU, memory map, checksums and boot loader. MS4x tooling and knowledge do not carry over.
:::

## Software identification

| Field | Where | Example |
|---|---|---|
| Program ident | ROM `0x3FCB0` (×3) | `01119700F000` |
| Calibration ident (Datenstand) | ROM `0x8010` (×3) | `01119700F000Q28G` |
| Kennung | ROM `0x8040`, program copy at `0x14040` | `BMS EU3 M43 B19 EE HW C2 0000 SW F0000000REV0` |
| Link time | ROM `0x14000` | `05.10.1998 17:10` |

Known calibrations of the `01119700F000` program: `O2AG`, `P24I`, `P2AG`, `P2FG`, `Q22I` (EU2), `Q28G`, `Q2AG` (EU4), `Q2CG`, `X28G`. The `01119700EF00` program (`Q20G`) has a different layout. See [Variants](/layout/variants).
