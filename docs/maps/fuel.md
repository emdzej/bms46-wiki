# Injection & fuel
### Crank_End_RPM_Threshold

Output is the minimum Engine_RPM indexed by Coolant_Temp at which ECU ends Cranking phase and recognizes the engine as running

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08C0C` |
| Struct (32 KB partial) | `0x0BFC` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08C16` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08C1C` |
| Used by | `FUN_1BE92` |

### Manifold_Drying_Delay

The time it takes after the engine starts running to dry intake manifold walls that were wetted on early cranking stage

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x08C4A` |
| Struct (32 KB partial) | `0x0C3A` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08C54` |
| Output | **Manifold_Drying_Delay** [ms] · x × 0.15625 |
| Data | `0x08C58` |
| Used by | `FUN_1BE92` |

### Desired_Injection

| | |
|---|---|
| Type | Byte 3D, 8 × 8 |
| Struct (ROM) | `0x08F02` |
| Struct (32 KB partial) | `0x0EF2` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08F10` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x08F18` |
| Output | `BYTE_00ff894c` *(unidentified, raw)* |
| Data | `0x08F20` |
| Used by | `FUN_2CA72` |

### Injection_DryWall_Priming

Injector Priming high-time multiplier when Manifold is dry

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x09394` |
| Struct (32 KB partial) | `0x1384` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x0939E` |
| Output | **Injection_DryWall_Priming** · raw |
| Data | `0x093A2` |
| Used by | `FUN_1A0D6` |

### Injection_WetWall_Priming

Injector Priming high-time multiplier (reducer) when Manifold is already wet

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x093A6` |
| Struct (32 KB partial) | `0x1396` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x093B0` |
| Output | **Injection_WetWall_Priming** · raw |
| Data | `0x093B4` |
| Used by | `FUN_1A0D6` |

### Injection_WOT

| | |
|---|---|
| Type | Byte 2D, 16 × 1 |
| Struct (ROM) | `0x093B8` |
| Struct (32 KB partial) | `0x13A8` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x093C2` |
| Output | **Injection_Correction** [ms] · x − 128 |
| Data | `0x093D2` |
| Used by | `FUN_1C052` |

### Injection_Idle_Coolant

Injection target on Idle indexed by Engine_Coolant_Temp, for some reason hard coded on every firmware

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x093E2` |
| Struct (32 KB partial) | `0x13D2` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x093EC` |
| Output | **Injection_Target** [ms] · x − 128 |
| Data | `0x093F2` |
| Used by | `FUN_1C052` |

### Injection_Cold_Enrichment

Injection correction indexed by Engine_Coolant_Temp

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x093F8` |
| Struct (32 KB partial) | `0x13E8` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x09402` |
| Output | **Injection_Cold_Enrich** [ms] · x − 128 |
| Data | `0x09408` |
| Used by | `FUN_1C052` |

### Injector_Latency

| | |
|---|---|
| Type | Byte 2D, 5 × 1 |
| Struct (ROM) | `0x0940E` |
| Struct (32 KB partial) | `0x13FE` |
| Input | **Engine_Alternator** [V] · x × 0.094 — axis @ `0x09418` |
| Output | **Injector_Latency** [ms] · raw |
| Data | `0x0941D` |
| Used by | `FUN_1A0D6`, `FUN_1C052` |

### Injector_Crank_Period

| | |
|---|---|
| Type | Word 2D, 10 × 1 |
| Struct (ROM) | `0x09422` |
| Struct (32 KB partial) | `0x1412` |
| Input | **Injector_Crank_Virtual** · raw — axis @ `0x0942C` |
| Output | **Injector_Crank_Period** [ms] · raw |
| Data | `0x09440` |
| Used by | `FUN_1A0D6`, `FUN_1C346`, `FUN_1C626` |

### Injection_Normal

| | |
|---|---|
| Type | Byte 3D, 16 × 12 |
| Struct (ROM) | `0x09454` |
| Struct (32 KB partial) | `0x1444` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09462` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x09472` |
| Output | **Injection_Correction** [ms] · x − 128 |
| Data | `0x0947E` |
| Used by | `FUN_1C052` |

### Injection_Idle

| | |
|---|---|
| Type | Byte 3D, 6 × 3 |
| Struct (ROM) | `0x0953E` |
| Struct (32 KB partial) | `0x152E` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0954C` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x09552` |
| Output | **Injection_Correction** [ms] · x − 128 |
| Data | `0x09555` |
| Used by | `FUN_1C052` |

### Injection_Idle_No_ICV

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x095C6` |
| Struct (32 KB partial) | `0x15B6` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x095D0` |
| Output | **Injection_Correction** [ms] · x − 128 |
| Data | `0x095D8` |
| Used by | `FUN_1C052` |

### Fallback_Injection

| | |
|---|---|
| Type | Byte 3D, 16 × 12 |
| Struct (ROM) | `0x0A28E` |
| Struct (32 KB partial) | `0x227E` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A29C` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x0A2AC` |
| Output | `BYTE_00ff83b7` *(unidentified, raw)* |
| Data | `0x0A2B8` |
| Used by | `FUN_200D8` |

### Deceleration_Delay

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x0A444` |
| Struct (32 KB partial) | `0x2434` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x0A44E` |
| Output | `BYTE_00ff84df` *(unidentified, raw)* |
| Data | `0x0A452` |
| Used by | `FUN_1CD5E` |

### Fuel_Cut_Deceleration

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x0A468` |
| Struct (32 KB partial) | `0x2458` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A472` |
| Output | `BYTE_00ff84e3` *(unidentified, raw)* |
| Data | `0x0A476` |
| Used by | `FUN_1CD5E` |
