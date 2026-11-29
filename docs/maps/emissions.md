# Emissions (SAI, EVAP)
### EVAP_Purge_Duty_Max

Max tank-purge valve duty (RPM x Load); scaled by the purge ramp state and sent to output channel 0xD (tank vent valve) in the purge controller.

::: tip Identified from the decompiled program (confidence: medium)
FUN_0001e26a looks it up next to EVAP_Load_Threshold; FUN_0001e2e4: uVar9=v_BYTE_00ff8537 (c_931F at idle), duty=uVar9*ramp>>16 ... FUN_00018c22(0xd,duty). The values rise with RPM and load (12..123).
:::

| | |
|---|---|
| Type | Byte 3D, 6 × 6 |
| Struct (ROM) | `0x09336` |
| Struct (32 KB partial) | `0x1326` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09344` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x0934A` |
| Output | **EVAP_Purge_Duty_Max** · raw |
| Data | `0x09350` |
| Used by | `FUN_1E26A` |

### EVAP_Load_Threshold

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x09374` |
| Struct (32 KB partial) | `0x1364` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0937E` |
| Output | **EVAP_Load_Thresh** [kg/h] · x × 0.715 |
| Data | `0x09384` |
| Used by | `FUN_1E26A` |

### SAI_Pump_Max_RunTime

| | |
|---|---|
| Type | Word 2D, 8 × 1 |
| Struct (ROM) | `0x098DA` |
| Struct (32 KB partial) | `0x18CA` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.00293 − 48 — axis @ `0x098E4` |
| Output | **SAI_Pump_Max_RunTime** · raw |
| Data | `0x098F4` |
| Used by | `FUN_2C118` |

### SAI_Pump_Min_RunTime

| | |
|---|---|
| Type | Word 2D, 8 × 1 |
| Struct (ROM) | `0x09904` |
| Struct (32 KB partial) | `0x18F4` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.00293 − 48 — axis @ `0x0990E` |
| Output | **SAI_Pump_Min_RunTime** · raw |
| Data | `0x0991E` |
| Used by | `FUN_2C118` |

### SAI_Valve_Open_Time

| | |
|---|---|
| Type | Word 2D, 4 × 1 |
| Struct (ROM) | `0x0992E` |
| Struct (32 KB partial) | `0x191E` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.00293 − 48 — axis @ `0x09938` |
| Output | **SAI_Valve_Open_Time** · raw |
| Data | `0x09940` |
| Used by | `FUN_2B9B6` |

### SAI_Enrich_Start_Time

Coolant-dependent time after start (DAT_00ff8254 ticks) after which the injection correction factor applied during secondary-air operation ramps up toward SAI_Enrich_Max.

::: tip Identified from the decompiled program (confidence: medium)
FUN_0002c336 (called every tick from FUN_000108c2, which also increments DAT_00ff8254): if (WORD_892c <= 8254 && DAT_00ff8928 < BYTE_8930) ramp up 891c by BYTE_8931; 8928 multiplies injection time in FUN_0001c346 when DAT_00ff8926&1 (SAI on). Data 0,3100,3100,0 over 10..35 degC.
:::

| | |
|---|---|
| Type | Word 2D, 4 × 1 |
| Struct (ROM) | `0x09950` |
| Struct (32 KB partial) | `0x1940` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.00293 − 48 — axis @ `0x0995A` |
| Output | **SAI_Enrich_Start_Time** · raw |
| Data | `0x09962` |
| Used by | `FUN_2C118` |

### SAI_Enrich_End_Time

Coolant-dependent time after start after which the SAI injection correction factor ramps back down to 1.0 (0x80).

::: tip Identified from the decompiled program (confidence: medium)
FUN_0002c336: if (WORD_892e <= DAT_00ff8254) 891c -= BYTE_8932 (floor 0); 8928 = 0x80 + 891c/256. Data 0,4100,4100,0.
:::

| | |
|---|---|
| Type | Word 2D, 4 × 1 |
| Struct (ROM) | `0x0996A` |
| Struct (32 KB partial) | `0x195A` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.00293 − 48 — axis @ `0x09974` |
| Output | **SAI_Enrich_End_Time** · raw |
| Data | `0x0997C` |
| Used by | `FUN_2C118` |

### SAI_Enrich_Max

Coolant-dependent upper limit of the SAI injection correction factor DAT_00ff8928 (128 = 1.0; 143 = +11.7 %).

::: tip Identified from the decompiled program (confidence: medium)
FUN_0002c336: ramp-up stops when 8928 reaches v_BYTE_00ff8930 (then 8928 = 8930); FUN_0001c346: ti = ti*8928>>7 when DAT_00ff8926&1 or &0x20. Data 0,143,143,0.
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x09984` |
| Struct (32 KB partial) | `0x1974` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x0998E` |
| Output | **SAI_Enrich_Max** · raw |
| Data | `0x09992` |
| Used by | `FUN_2C118` |

### SAI_Enrich_Ramp_Up

Coolant-dependent ramp-up step (1/256 of factor per tick) of the SAI injection correction factor.

::: tip Identified from the decompiled program (confidence: medium)
FUN_0002c336: DAT_00ff891c += v_BYTE_00ff8931 (capped 0xff00). Data 255,15,15,255.
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x09996` |
| Struct (32 KB partial) | `0x1986` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x099A0` |
| Output | **SAI_Enrich_Ramp_Up** · raw |
| Data | `0x099A4` |
| Used by | `FUN_2C118` |

### SAI_Enrich_Ramp_Down

Coolant-dependent ramp-down step of the SAI injection correction factor after SAI_Enrich_End_Time.

::: tip Identified from the decompiled program (confidence: medium)
FUN_0002c336: if (v_BYTE_00ff8932 < 891c) 891c -= 8932 else 0. Data 255,26,26,255.
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x099A8` |
| Struct (32 KB partial) | `0x1998` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x099B2` |
| Output | **SAI_Enrich_Ramp_Down** · raw |
| Data | `0x099B6` |
| Used by | `FUN_2C118` |

### SAI_Diag_Max_AirMass_Altitude

SAI plausibility-diagnosis enable threshold: max corrected MAF air mass (_DAT_00ff8372) vs altitude-adaptation factor v_WORD_00ff8654 (0x8000 = 1.0); diagnosis runs only while air mass < out (4000 raw, constant).

::: tip Identified from the decompiled program (confidence: medium)
FUN_0002d936 (diag init) / FUN_0002d96c look it up; FUN_0002d142 (SAI diagnosis, sets DTC 0x33 'Sekundaerluftsystem Plausibilitaet', abort code DAT_00ff8959 = 0xF when !(_DAT_00ff8372 < v_WORD_00ff8956)). 8372 = MAF value after MAF_Correction in FUN_0001cfe8; 8654 = clamped altitude factor from FUN_0002cd68. Axis all 32768, data all 4000.
:::

| | |
|---|---|
| Type | Word 2D, 4 × 1 |
| Struct (ROM) | `0x099E2` |
| Struct (32 KB partial) | `0x19D2` |
| Input | **Altitude_Adaptation_Factor** · raw — axis @ `0x099EC` |
| Output | **SAI_Diag_Max_AirMass** · raw |
| Data | `0x099F4` |
| Used by | `FUN_2D936`, `FUN_2D96C` |
