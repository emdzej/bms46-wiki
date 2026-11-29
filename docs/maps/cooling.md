# Cooling fan
### EFAN_Correction_AC

| | |
|---|---|
| Type | Byte 2D, 10 × 1 |
| Struct (ROM) | `0x08198` |
| Struct (32 KB partial) | `0x0188` |
| Input | **Vehicle_AC_Fan_Level** [%] · x × 6.67 — axis @ `0x081A2` |
| Output | **Engine_EFAN_Duty_AC** [%] · x × 0.390625 |
| Data | `0x081AC` |
| Used by | `FUN_23BD2` |

### EFAN_Correction_Temp

| | |
|---|---|
| Type | Byte 2D, 10 × 1 |
| Struct (ROM) | `0x081B6` |
| Struct (32 KB partial) | `0x01A6` |
| Input | **Engine_Radiator_Temp** [°C] · x × 0.75 − 48 — axis @ `0x081C0` |
| Output | **Engine_EFAN_Duty_Temp** [%] · x × 0.390625 |
| Data | `0x081CA` |
| Used by | `FUN_23BD2` |

### EFAN_Correction_Speed

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x081D4` |
| Struct (32 KB partial) | `0x01C4` |
| Input | **Vehicle_Speed** [km/h] · raw — axis @ `0x081DE` |
| Output | **Engine_EFAN_Duty_Speed** [%] · x × 0.390625 |
| Data | `0x081E2` |
| Used by | `FUN_23BD2` |
