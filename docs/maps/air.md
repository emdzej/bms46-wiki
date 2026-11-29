# Air, load & throttle
### Throttle_Angle_Max

Indicates the maximum allowed Throttle_Angle (although the factors and units are not clear) at a given Engine_RPM

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08260` |
| Struct (32 KB partial) | `0x0250` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0826A` |
| Output | **Throttle_Angle_Max** [°] · x × 0.898544 |
| Data | `0x08270` |
| Used by | `FUN_1EE0E` |

### TPS_Temp_Gain

Calculates Engine_Temp increase when the Engine is not CUTOFF (only temporary result / dummy)

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x0855A` |
| Struct (32 KB partial) | `0x054A` |
| Input | **Engine_TPS_Voltage_Byte** · raw — axis @ `0x08564` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x0856C` |
| Used by | `FUN_177F0` |

### Throttle_Angle_Idle

Indicates the maximum Throttle_Angle to run IDLE, indexed by Engine_RPM

| | |
|---|---|
| Type | Byte 2D, 3 × 1 |
| Struct (ROM) | `0x0858A` |
| Struct (32 KB partial) | `0x057A` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08594` |
| Output | **Throttle_Angle_Idle** [°] · x × 0.898544 |
| Data | `0x08597` |
| Used by | `FUN_18156` |

### Throttle_Angle_WOT

Indicates the minimum Throttle_Angle to run WOT, indexed by Engine_RPM

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x0859A` |
| Struct (32 KB partial) | `0x058A` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x085A4` |
| Output | **Throttle_Angle_WOT** [°] · x × 0.898544 |
| Data | `0x085AA` |
| Used by | `FUN_18156` |

### Baro_Correction_Throttle_Min

Lowest Throttle Angle indexed by Engine_RPM at which Baro Correction coefficient can be calibrated

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x085EE` |
| Struct (32 KB partial) | `0x05DE` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x085F8` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x085FE` |
| Used by | `FUN_2CD68` |

### Baro_Correction_Throttle_Max

Highest Throttle Angle indexed by Engine_RPM at which Baro Correction coefficient can be calibrated

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08604` |
| Struct (32 KB partial) | `0x05F4` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0860E` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08614` |
| Used by | `FUN_2CD68` |

### Throttle_Correction_IAT

Multiplied by `Throttle_Response_Time` (only temporary result / dummy)

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x0861A` |
| Struct (32 KB partial) | `0x060A` |
| Input | **Engine_IAT** [°C] · x × 0.75 − 48 — axis @ `0x08624` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08628` |
| Used by | `FUN_25CE8`, `FUN_2CD68`, `FUN_3605E` |

### Throttle_Correction_AFR

Throttle_Angle corrected with Engine_AFR to produce Throttle_Percentage2

| | |
|---|---|
| Type | Byte 3D, 6 × 6 |
| Struct (ROM) | `0x0862C` |
| Struct (32 KB partial) | `0x061C` |
| Rows (X) | **Engine_Throttle_Angle** [°] · x × 0.391 — axis @ `0x0863A` |
| Columns (Z) | **Engine_AFR2** [kg/h] · x × 0.2 — axis @ `0x08640` |
| Output | **Engine_Throttle_Percentage2** [%] · x × 0.391 |
| Data | `0x08646` |
| Used by | `FUN_2CD68` |

### Throttle_Response_Time

Multiplied by `IAT_Correction`

| | |
|---|---|
| Type | Byte 3D, 6 × 7 |
| Struct (ROM) | `0x0866A` |
| Struct (32 KB partial) | `0x065A` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08678` |
| Columns (Z) | **Engine_Throttle_Percentage2** [%] · x × 0.391 — axis @ `0x0867E` |
| Output | **Engine_Throttle_Response_Time** [ms] · raw |
| Data | `0x08685` |
| Used by | `FUN_2CD68` |

### MAF_Filter_Idle

| | |
|---|---|
| Type | Word 2D, 10 × 1 |
| Struct (ROM) | `0x08F62` |
| Struct (32 KB partial) | `0x0F52` |
| Input | **Engine_RPM_Word** [RPM] · x × 0.15625 — axis @ `0x08F6C` |
| Output | **MAF_Filter_Idle** · raw |
| Data | `0x08F80` |
| Used by | `FUN_1D388` |

### MAF_Filter_Normal

| | |
|---|---|
| Type | Word 2D, 6 × 1 |
| Struct (ROM) | `0x08F94` |
| Struct (32 KB partial) | `0x0F84` |
| Input | **Engine_RPM_Word** [RPM] · x × 0.15625 — axis @ `0x08F9E` |
| Output | **MAF_Filter_Normal** · raw |
| Data | `0x08FAA` |
| Used by | `FUN_1D388` |

### MAF_Crank_Load

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x09036` |
| Struct (32 KB partial) | `0x1026` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x09040` |
| Output | **Engine_Crank_Load** · raw |
| Data | `0x09044` |
| Used by | `FUN_1D388` |

### MAF_Correction

| | |
|---|---|
| Type | Byte 3D, 12 × 12 |
| Struct (ROM) | `0x09058` |
| Struct (32 KB partial) | `0x1048` |
| Rows (X) | **Engine_Airflow** · raw — axis @ `0x09066` |
| Columns (Z) | **Engine_Throttle_Angle** [°] · x × 0.391 — axis @ `0x09072` |
| Output | `BYTE_00ff8390` *(unidentified, raw)* |
| Data | `0x0907E` |
| Used by | `FUN_1CFE8` |

### MAF_Correction_IAT

| | |
|---|---|
| Type | Byte 2D, 3 × 1 |
| Struct (ROM) | `0x0910E` |
| Struct (32 KB partial) | `0x10FE` |
| Input | **Engine_IAT** [°C] · x × 0.75 − 48 — axis @ `0x09118` |
| Output | **MAF_Correction_IAT** · raw |
| Data | `0x0911B` |
| Used by | `FUN_1D388` |

### MAF_Limp_Mode

| | |
|---|---|
| Type | Byte 3D, 6 × 8 |
| Struct (ROM) | `0x0912C` |
| Struct (32 KB partial) | `0x111C` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0913A` |
| Columns (Z) | **Engine_Throttle_Angle** [°] · x × 0.391 — axis @ `0x09140` |
| Output | **MAF_Limp_Mode** · raw |
| Data | `0x09148` |
| Used by | `FUN_1D388` |

### Min_Closed_Loop_Load

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x097CA` |
| Struct (32 KB partial) | `0x17BA` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x097D4` |
| Output | **Min_Closed_Loop_Load** [kg/h] · x × 0.715 |
| Data | `0x097D8` |
| Used by | `FUN_2AD0A` |

### Torque

| | |
|---|---|
| Type | Byte 3D, 11 × 10 |
| Struct (ROM) | `0x09AE0` |
| Struct (32 KB partial) | `0x1AD0` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09AEE` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x09AF9` |
| Output | **Engine_Torque** [Nm] · x × 2 |
| Data | `0x09B03` |
| Used by | `FUN_211D6` |

### PeakAirflow_WOT

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x0AE62` |
| Struct (32 KB partial) | `0x2E52` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0AE6C` |
| Output | **Engine_PeakAirflow_WOT** · raw |
| Data | `0x0AE72` |
| Used by | `FUN_25CE8`, `FUN_3605E` |
