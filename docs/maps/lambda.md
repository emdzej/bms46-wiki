# Lambda control
### Lambda1

| | |
|---|---|
| Type | Byte 3D, 6 × 8 |
| Struct (ROM) | `0x08786` |
| Struct (32 KB partial) | `0x0776` |
| Rows (X) | **Vehicle_Ambient_Temp** · raw — axis @ `0x08794` |
| Columns (Z) | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x0879A` |
| Output | `BYTE_00ff87fe` *(unidentified, raw)* |
| Data | `0x087A2` |
| Used by | `FUN_2379C` |

### Lambda2

| | |
|---|---|
| Type | Byte 3D, 6 × 8 |
| Struct (ROM) | `0x087D2` |
| Struct (32 KB partial) | `0x07C2` |
| Rows (X) | **Vehicle_Ambient_Temp** · raw — axis @ `0x087E0` |
| Columns (Z) | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x087E6` |
| Output | `BYTE_00ff87ff` *(unidentified, raw)* |
| Data | `0x087EE` |
| Used by | `FUN_2379C` |

### Lambda1_Heating

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x08B92` |
| Struct (32 KB partial) | `0x0B82` |
| Input | **Engine_Alternator** [V] · x × 0.094 — axis @ `0x08B9C` |
| Output | **Lambda1_Heating** [%] · x × 0.390625 |
| Data | `0x08BA0` |
| Used by | `FUN_29EC6` |

### Lambda2_Heating

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x08BA4` |
| Struct (32 KB partial) | `0x0B94` |
| Input | **Engine_Alternator** [V] · x × 0.094 — axis @ `0x08BAE` |
| Output | **Lambda2_Heating** [%] · x × 0.390625 |
| Data | `0x08BB2` |
| Used by | `FUN_29EC6` |

### Lambda2_Running

0fe0

| | |
|---|---|
| Type | Byte 3D, 6 × 7 |
| Struct (ROM) | `0x08FF0` |
| Struct (32 KB partial) | `0x0FE0` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08FFE` |
| Columns (Z) | **Engine_Throttle_Angle** [°] · x × 0.391 — axis @ `0x09004` |
| Output | **Engine_Lambda2_Target** · raw |
| Data | `0x0900B` |
| Used by | `FUN_1CF5C` |

### Lambda_OL_Load_Threshold

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x0918E` |
| Struct (32 KB partial) | `0x117E` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09198` |
| Output | **Lambda_Load_Thresh** [kg/h] · x × 0.715 |
| Data | `0x0919E` |
| Used by | `FUN_1D50A` |

### Lambda_IGain

| | |
|---|---|
| Type | Byte 3D, 10 × 6 |
| Struct (ROM) | `0x091A4` |
| Struct (32 KB partial) | `0x1194` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x091B2` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x091BC` |
| Output | **Lambda_Base_IGain** · raw |
| Data | `0x091C2` |
| Used by | `FUN_1D50A` |

### Lambda_PGain

| | |
|---|---|
| Type | Byte 3D, 10 × 6 |
| Struct (ROM) | `0x091FE` |
| Struct (32 KB partial) | `0x11EE` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0920C` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x09216` |
| Output | **Lambda_Base_PGain** · raw |
| Data | `0x0921C` |
| Used by | `FUN_1D50A` |

### Lambda_DGain

| | |
|---|---|
| Type | Byte 3D, 10 × 6 |
| Struct (ROM) | `0x09258` |
| Struct (32 KB partial) | `0x1248` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09266` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x09270` |
| Output | **Lambda_Base_DGain** · raw |
| Data | `0x09276` |
| Used by | `FUN_1D50A` |

### Lambda_Load_Threshold

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x092C8` |
| Struct (32 KB partial) | `0x12B8` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x092D2` |
| Output | **Lambda_Load_Thresh2** [kg/h] · x × 0.715 |
| Data | `0x092D6` |
| Used by | `FUN_1D50A` |

### Lambda_Crossing_Delay

| | |
|---|---|
| Type | Byte 3D, 6 × 6 |
| Struct (ROM) | `0x092DA` |
| Struct (32 KB partial) | `0x12CA` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x092E8` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x092EE` |
| Output | **Lambda_Crossing_Delay** [ms] · x × 10 |
| Data | `0x092F4` |
| Used by | `FUN_1D50A` |

### Lambda2_Diag_Load_Max

Upper engine-load limit vs RPM of the operating window for the post-catalyst lambda sensor monitoring/trim (lower limit = Min_Closed_Loop_Load).

::: tip Identified from the decompiled program (confidence: high)
FUN_0002ad0a: 'if (v_Engine_Load < v_Min_Closed_Loop_Load || v_BYTE_00ff8604 < v_Engine_Load) ff85fd |= 0x80' -> resets post-cat sensor diag counters (DTC 0x27) and blocks ff85fc bit0 (enables post-cat trim FUN_0002b212).
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x097DC` |
| Struct (32 KB partial) | `0x17CC` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x097E6` |
| Output | `BYTE_00ff8604` *(unidentified, raw)* |
| Data | `0x097EA` |
| Used by | `FUN_2AD0A` |

### Lambda2_Trim_Step

Integration step of the post-cat lambda trim integrator ff8610 vs signal ff8374 (labelled Engine_TPS_Voltage_Byte).

::: tip Identified from the decompiled program (confidence: high)
FUN_0002b212 disassembly @0x2b262/0x2b274: 'move.b (0x18,A2)=ff8614' pushed as step argument to FUN_0002ac5c(ff8610, dir, step).
:::

| | |
|---|---|
| Type | Byte 2D, 5 × 1 |
| Struct (ROM) | `0x097EE` |
| Struct (32 KB partial) | `0x17DE` |
| Input | **Engine_TPS_Voltage_Byte** · raw — axis @ `0x097F8` |
| Output | `BYTE_00ff8614` *(unidentified, raw)* |
| Data | `0x097FD` |
| Used by | `FUN_2B212` |

### Lambda2_Trim_Voltage_Target

Post-catalyst sensor voltage setpoint (8-bit, ff8608>>6) vs RPM x Load for the post-cat lambda trim: sensor below target = lean -> integrator up, above = rich -> down.

::: tip Identified from the decompiled program (confidence: high)
FUN_0002b212: 'if ((ff8608>>6) < v_BYTE_00ff860e) {ff860d=1; ff8610 += ff8614} else {ff860d=0xff; ff8610 -= ff8614}' (FUN_0002ac5c); ff8608 = filtered post-cat ADC (fff3e2) in FUN_0001d9ce.
:::

| | |
|---|---|
| Type | Byte 3D, 4 × 4 |
| Struct (ROM) | `0x09802` |
| Struct (32 KB partial) | `0x17F2` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09810` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x09814` |
| Output | `BYTE_00ff860e` *(unidentified, raw)* |
| Data | `0x09818` |
| Used by | `FUN_2B212` |

### Lambda2_Trim_Gain

Gain (RPM x Load) converting the post-cat trim integrator (ff8610-0x8000) into the pre-cat controller offset ff8612; all zeros in Q28G = post-cat trim has no effect.

::: tip Identified from the decompiled program (confidence: high)
FUN_0002b212: 'ff8612 = (ff8610-0x8000)*ff860f >> 15'; FUN_0001d9ce: 'DAT_00ff850c = DAT_00ff8612 + (v_Lambda_Base_DGain-0x80)' (lambda jump-delay/asymmetry).
:::

| | |
|---|---|
| Type | Byte 3D, 10 × 6 |
| Struct (ROM) | `0x09828` |
| Struct (32 KB partial) | `0x1818` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09836` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x09840` |
| Output | `BYTE_00ff860f` *(unidentified, raw)* |
| Data | `0x09846` |
| Used by | `FUN_2B212` |

### Lambda_Trans_Delay_Throttle

Throttle based correction of delay of exhaust gas propagation to the Lambda sensor

| | |
|---|---|
| Type | Byte 2D, 5 × 1 |
| Struct (ROM) | `0x09882` |
| Struct (32 KB partial) | `0x1872` |
| Input | **Engine_TPS_Voltage_Byte** · raw — axis @ `0x0988C` |
| Output | **Lambda_Trans_Delay_Throttle** · raw |
| Data | `0x09891` |
| Used by | `FUN_2B2AE` |
