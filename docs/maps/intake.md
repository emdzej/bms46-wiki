# DISA / intake
### DISA_Enable

Engine_RPM based threshold needed to activate DISA in normal run (disabled/closed -> enabled/open)

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x08164` |
| Struct (32 KB partial) | `0x0154` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0816E` |
| Output | **Engine_DISA_ON_Load** [kg/h] · x × 0.715 |
| Data | `0x08176` |
| Used by | `FUN_1F188` |

### DISA_Disable

Engine_RPM based threshold needed to deactivate DISA in normal run (enabled/open -> disabled/closed)

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x0817E` |
| Struct (32 KB partial) | `0x016E` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08188` |
| Output | **Engine_DISA_OFF_Load** [kg/h] · x × 0.715 |
| Data | `0x08190` |
| Used by | `FUN_1F188` |
