# Ignition & knock
### Ignition_Idle_Trim_Rising

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x08B22` |
| Struct (32 KB partial) | `0x0B12` |
| Input | **RPM_Idle_Error_Scaled** [RPM] · raw — axis @ `0x08B2C` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08B30` |
| Used by | `FUN_16452` |

### Ignition_Idle_Trim_Falling

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x08B34` |
| Struct (32 KB partial) | `0x0B24` |
| Input | **RPM_Idle_Error_Scaled** [RPM] · raw — axis @ `0x08B3E` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08B42` |
| Used by | `FUN_16452` |

### Ignition_Efficiency

| | |
|---|---|
| Type | Byte 2D, 11 × 1 |
| Struct (ROM) | `0x09A62` |
| Struct (32 KB partial) | `0x1A52` |
| Input | `BYTE_00ff85a1` *(unidentified, raw)* — axis @ `0x09A6C` |
| Output | `BYTE_00ff8582` *(unidentified, raw)* |
| Data | `0x09A77` |
| Used by | `FUN_2087C`, `FUN_2093C`, `FUN_209DE`, `FUN_20A90` |

### Knock1

| | |
|---|---|
| Type | Byte 3D, 12 × 4 |
| Struct (ROM) | `0x09E1C` |
| Struct (32 KB partial) | `0x1E0C` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09E2A` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x09E36` |
| Output | **Engine_Knock1** · raw |
| Data | `0x09E3A` |
| Used by | `FUN_200D8` |

### Knock2

| | |
|---|---|
| Type | Byte 3D, 12 × 4 |
| Struct (ROM) | `0x09E6A` |
| Struct (32 KB partial) | `0x1E5A` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09E78` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x09E84` |
| Output | **Engine_Knock2** · raw |
| Data | `0x09E88` |
| Used by | `FUN_200D8` |

### Knock3

| | |
|---|---|
| Type | Byte 3D, 12 × 4 |
| Struct (ROM) | `0x09EB8` |
| Struct (32 KB partial) | `0x1EA8` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09EC6` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x09ED2` |
| Output | **Engine_Knock3** · raw |
| Data | `0x09ED6` |
| Used by | `FUN_200D8` |

### Knock4

| | |
|---|---|
| Type | Byte 3D, 12 × 4 |
| Struct (ROM) | `0x09F06` |
| Struct (32 KB partial) | `0x1EF6` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09F14` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x09F20` |
| Output | **Engine_Knock4** · raw |
| Data | `0x09F24` |
| Used by | `FUN_200D8` |

### Ignition_Closed_Throttle

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x09F6E` |
| Struct (32 KB partial) | `0x1F5E` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09F78` |
| Output | **Engine_Ignition_Closed** [°] · x × 0.75 − 22.5 |
| Data | `0x09F80` |
| Used by | `FUN_200D8` |

### Ignition_Idle_No_ICV

Ignition correction at idle engine speeds when ICV is unavailable (Ignition based RPM control)

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x0A4A2` |
| Struct (32 KB partial) | `0x2492` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A4AC` |
| Output | **Ignition_Idle_No_ICV** [°] · x × 0.75 − 22.5 |
| Data | `0x0A4B4` |
| Used by | `FUN_15F8A` |

### Ignition_IAT

Ignition correction for IAT when no ... is present (otherwise Ignition_IAT = 30)

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x0A4BC` |
| Struct (32 KB partial) | `0x24AC` |
| Input | **Engine_IAT** [°C] · x × 0.75 − 48 — axis @ `0x0A4C6` |
| Output | **Ignition_IAT** · x − 120 |
| Data | `0x0A4CC` |
| Used by | `FUN_15F8A` |

### Ignition_Coolant_Temp

Ignition correction based on Coolant Temp

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x0A4D2` |
| Struct (32 KB partial) | `0x24C2` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x0A4DC` |
| Output | **Ignition_Coolant_Temp** · x − 120 |
| Data | `0x0A4E2` |
| Used by | `FUN_15F8A` |

### Ignition_Crank_Temp

Ignition correction based on Coolant_Temp when cranking the engine. This map may have rounding issues

| | |
|---|---|
| Type | Byte 2D, 3 × 1 |
| Struct (ROM) | `0x0A4E8` |
| Struct (32 KB partial) | `0x24D8` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x0A4F2` |
| Output | **Ignition_Crank_Temp** [°] · x × 0.75 − 22.5 |
| Data | `0x0A4F5` |
| Used by | `FUN_15F8A` |

### Ignition_Crank_RPM

Ignition correction based on Engine_RPM when cranking the engine. This map may have rounding issues

| | |
|---|---|
| Type | Byte 2D, 3 × 1 |
| Struct (ROM) | `0x0A4F8` |
| Struct (32 KB partial) | `0x24E8` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A502` |
| Output | **Ignition_Crank_RPM** [°] · x × 0.75 − 22.5 |
| Data | `0x0A505` |
| Used by | `FUN_15F8A` |

### Ignition_Edge

Ignition correction at edge Engine_RPM, maybe for electric latency. This map may have rounding issues

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x0A508` |
| Struct (32 KB partial) | `0x24F8` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A512` |
| Output | **Ignition_Edge** [°] · x × 0.75 − 22.5 |
| Data | `0x0A516` |
| Used by | `FUN_15F8A` |

### Ignition_WOT

| | |
|---|---|
| Type | Byte 3D, 16 × 6 |
| Struct (ROM) | `0x0A51A` |
| Struct (32 KB partial) | `0x250A` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A528` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x0A538` |
| Output | **Ignition_WOT** [°] · x × 0.75 − 22.5 |
| Data | `0x0A53E` |
| Used by | `FUN_15F8A` |

### Ignition_Normal

| | |
|---|---|
| Type | Byte 3D, 16 × 14 |
| Struct (ROM) | `0x0A59E` |
| Struct (32 KB partial) | `0x258E` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A5AC` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x0A5BC` |
| Output | **Ignition_Normal** [°] · x × 0.75 − 22.5 |
| Data | `0x0A5CA` |
| Used by | `FUN_15F8A` |

### Ignition_WOT_IAT

Ignition correction at WOT throttle that gets multiplied by Ignition_IAT. This map may have rounding issues

| | |
|---|---|
| Type | Byte 3D, 12 × 4 |
| Struct (ROM) | `0x0A6AA` |
| Struct (32 KB partial) | `0x269A` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A6B8` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x0A6C4` |
| Output | **Ignition_WOT_IAT** · raw |
| Data | `0x0A6C8` |
| Used by | `FUN_15F8A` |

### Ignition_Normal_IAT

Ignition correction at Normal throttle that gets multiplied by Ignition_IAT. This map may have rounding issues

| | |
|---|---|
| Type | Byte 3D, 12 × 9 |
| Struct (ROM) | `0x0A6F8` |
| Struct (32 KB partial) | `0x26E8` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A706` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x0A712` |
| Output | **Ignition_Normal_IAT** · raw |
| Data | `0x0A71B` |
| Used by | `FUN_15F8A` |

### Ignition_WOT_Coolant

Ignition correction at WOT throttle that gets multiplied by Ignition_Coolant_Temp. This map may have rounding issues

| | |
|---|---|
| Type | Byte 3D, 10 × 3 |
| Struct (ROM) | `0x0A788` |
| Struct (32 KB partial) | `0x2778` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A796` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x0A7A0` |
| Output | **Ignition_WOT_Coolant** · raw |
| Data | `0x0A7A3` |
| Used by | `FUN_15F8A` |

### Ignition_Normal_Coolant

Ignition correction at Normal throttle that gets multiplied by Ignition_Coolant_Temp. This map may have rounding issues

| | |
|---|---|
| Type | Byte 3D, 10 × 7 |
| Struct (ROM) | `0x0A7C2` |
| Struct (32 KB partial) | `0x27B2` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A7D0` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x0A7DA` |
| Output | **Ignition_Normal_Coolant** · raw |
| Data | `0x0A7E1` |
| Used by | `FUN_15F8A` |

### Ignition_Knock_Prevention

Ignition map used when Knock DTC was already triggered

| | |
|---|---|
| Type | Byte 3D, 16 × 14 |
| Struct (ROM) | `0x0A828` |
| Struct (32 KB partial) | `0x2818` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A836` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x0A846` |
| Output | **Ignition_On_Knock** [°] · x × 0.75 − 22.5 |
| Data | `0x0A854` |
| Used by | `FUN_15F8A` |

### Dwell_Angle

| | |
|---|---|
| Type | Byte 3D, 7 × 12 |
| Struct (ROM) | `0x0A934` |
| Struct (32 KB partial) | `0x2924` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A942` |
| Columns (Z) | **Engine_Voltage** [V] · x × 0.094 — axis @ `0x0A949` |
| Output | **Dwell_Angle** [°] · x × 0.75 − 22.5 |
| Data | `0x0A955` |
| Used by | `FUN_15F8A` |

### Ignition_Idle

Ignition correction at idle engine speeds (RPM controlled with ICV)

| | |
|---|---|
| Type | Byte 3D, 8 × 3 |
| Struct (ROM) | `0x0A9B0` |
| Struct (32 KB partial) | `0x29A0` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A9BE` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x0A9C6` |
| Output | **Ignition_Idle** · x × 0.75 − 22.5 |
| Data | `0x0A9C9` |
| Used by | `FUN_15F8A` |
