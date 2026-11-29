# Idle control (ICV)
### ICV_Correction_AC

Calculates ICV compensation needed based on AC level and Engine_RPM

| | |
|---|---|
| Type | Byte 3D, 6 × 5 |
| Struct (ROM) | `0x0828A` |
| Struct (32 KB partial) | `0x027A` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08298` |
| Columns (Z) | **Vehicle_Torque_Correction_AC** [Nm] · raw — axis @ `0x0829E` |
| Output | **ICV_Correction_AC** · raw |
| Data | `0x082A3` |
| Used by | `FUN_28B26` |

### ICV_Correction_No_AC

Calculates ICV compensation needed when AC is not available / not equipped. It uses Intake Air Temp instead.

| | |
|---|---|
| Type | Byte 3D, 4 × 3 |
| Struct (ROM) | `0x082C2` |
| Struct (32 KB partial) | `0x02B2` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x082D0` |
| Columns (Z) | **Engine_IAT** [°C] · x × 0.75 − 48 — axis @ `0x082D4` |
| Output | **ICV_Correction_No_AC** · raw |
| Data | `0x082D7` |
| Used by | `FUN_1636A` |

### ICV_Correction_AFR

| | |
|---|---|
| Type | Word 2D, 18 × 1 |
| Struct (ROM) | `0x0882E` |
| Struct (32 KB partial) | `0x081E` |
| Input | **Engine_ICV_Target** [kg/h] · x × 0.0125 — axis @ `0x08838` |
| Output | `WORD_00ff838a` *(unidentified, raw)* |
| Data | `0x0885C` |
| Used by | `FUN_16452`, `FUN_17048` |

### ICV_Correction_Voltage

| | |
|---|---|
| Type | Byte 2D, 5 × 1 |
| Struct (ROM) | `0x08880` |
| Struct (32 KB partial) | `0x0870` |
| Input | **Engine_Alternator** [V] · x × 0.094 — axis @ `0x0888A` |
| Output | **Engine_ICV_Correction** [kg/h] · x × 0.078 |
| Data | `0x0888F` |
| Used by | `FUN_1636A` |

### ICV_Neutral_Min_Duty

Minimum ICV Duty needed to uphold stable RPM without any gear selected

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x088B6` |
| Struct (32 KB partial) | `0x08A6` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x088C0` |
| Output | **ICV_Neutral_Min_Duty** · raw |
| Data | `0x088C4` |
| Used by | `FUN_1636A` |

### ICV_Base_Duty

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x088C8` |
| Struct (32 KB partial) | `0x08B8` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x088D2` |
| Output | **ICV_Base_Duty** · raw |
| Data | `0x088D6` |
| Used by | `FUN_1636A` |

### ICV_InGear_Duty

ICV Base Duty when the gearbox is in gear

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x088DA` |
| Struct (32 KB partial) | `0x08CA` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x088E4` |
| Output | **ICV_InGear_Duty** · raw |
| Data | `0x088E8` |
| Used by | `FUN_1636A` |

### ICV_InGear_AC_Duty

ICV Base Duty when the gearbox is in gear and AC compressor is activated

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x088EC` |
| Struct (32 KB partial) | `0x08DC` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x088F6` |
| Output | **ICV_InGear_AC_Duty** · raw |
| Data | `0x088FA` |
| Used by | `FUN_1636A` |

### ICV_RPM_Slew_Rate

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x088FE` |
| Struct (32 KB partial) | `0x08EE` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08908` |
| Output | **Engine_RPM_Slew_Rate** · raw |
| Data | `0x0890C` |
| Used by | `FUN_1636A` |

### ICV_Crank_Max_RPM

Max Engine_RPM at which ICV subsystem recognizes cranking

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08914` |
| Struct (32 KB partial) | `0x0904` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x0891E` |
| Output | **ICV_Crank_Max_RPM** [RPM] · x × 10 |
| Data | `0x08924` |
| Used by | `FUN_1636A` |

### ICV_Crank_Coolant

ICV PWM Duty Correction when cranking indexed by Engine_Coolant_Temp

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x0892A` |
| Struct (32 KB partial) | `0x091A` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08934` |
| Output | **ICV_Duty_Crank1** · raw |
| Data | `0x0893A` |
| Used by | `FUN_1636A` |

### ICV_Crank_RPM

ICV PWM Duty Correction when cranking indexed by Engine_RPM

| | |
|---|---|
| Type | Byte 2D, 3 × 1 |
| Struct (ROM) | `0x08940` |
| Struct (32 KB partial) | `0x0930` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0894A` |
| Output | **ICV_Duty_Crank2** · raw |
| Data | `0x0894D` |
| Used by | `FUN_1636A` |

### ICV_Cutoff_Duty

| | |
|---|---|
| Type | Byte 3D, 4 × 6 |
| Struct (ROM) | `0x08950` |
| Struct (32 KB partial) | `0x0940` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0895E` |
| Columns (Z) | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08962` |
| Output | **ICV_Cutoff_Duty** · raw |
| Data | `0x08968` |
| Used by | `FUN_1636A` |

### ICV_Warm

ICV PWM Duty Correction when engine is `warm` (not cranking)

| | |
|---|---|
| Type | Byte 3D, 6 × 7 |
| Struct (ROM) | `0x08980` |
| Struct (32 KB partial) | `0x0970` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0898E` |
| Columns (Z) | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08994` |
| Output | **ICV_Duty_Warm** · raw |
| Data | `0x0899B` |
| Used by | `FUN_1636A` |

### ICV_Correction_Speed

ICV Correction when the vehicle is moving (slightly higher than when stationary)

| | |
|---|---|
| Type | Byte 2D, 5 × 1 |
| Struct (ROM) | `0x089C6` |
| Struct (32 KB partial) | `0x09B6` |
| Input | **Vehicle_Speed** [km/h] · raw — axis @ `0x089D0` |
| Output | **ICV_Correction_Speed** · x − 128 |
| Data | `0x089D5` |
| Used by | `FUN_1636A` |

### ICV_Gear_Duty_Base

ICV Duty when gear is selected

| | |
|---|---|
| Type | Byte 2D, 7 × 1 |
| Struct (ROM) | `0x089FC` |
| Struct (32 KB partial) | `0x09EC` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08A06` |
| Output | **ICV_Gear_Duty_Base** · raw |
| Data | `0x08A0D` |
| Used by | `FUN_1636A` |

### ICV_Gear_Slew_Neutral

ICV Slew rate when no gear is selected

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08A14` |
| Struct (32 KB partial) | `0x0A04` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08A1E` |
| Output | **ICV_Gear_Slew_Neutral** · raw |
| Data | `0x08A24` |
| Used by | `FUN_1636A` |

### ICV_Gear_Slew_InGear

ICV Slew rate when a gear is selected

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08A2A` |
| Struct (32 KB partial) | `0x0A1A` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08A34` |
| Output | **ICV_Gear_Slew_InGear** · raw |
| Data | `0x08A3A` |
| Used by | `FUN_1636A` |

### ICV_EFAN_Duty

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x08A40` |
| Struct (32 KB partial) | `0x0A30` |
| Input | **Engine_EFAN_Duty** [%] · x × 0.390625 — axis @ `0x08A4A` |
| Output | **ICV_EFAN_Duty** · raw |
| Data | `0x08A4E` |
| Used by | `FUN_1636A` |

### ICV_Base_PGain

| | |
|---|---|
| Type | Word 2D, 4 × 1 |
| Struct (ROM) | `0x08A62` |
| Struct (32 KB partial) | `0x0A52` |
| Input | **Engine_RPM_Idle_Error** [RPM] · x × 0.15625 — axis @ `0x08A6C` |
| Output | `WORD_00ff838a` *(unidentified, raw)* |
| Data | `0x08A74` |
| Used by | `FUN_16452` |

### ICV_Base_IGain_StepUp

| | |
|---|---|
| Type | Word 2D, 4 × 1 |
| Struct (ROM) | `0x08A7C` |
| Struct (32 KB partial) | `0x0A6C` |
| Input | **Engine_RPM_Idle_Error** [RPM] · x × 0.15625 — axis @ `0x08A86` |
| Output | `WORD_00ff838a` *(unidentified, raw)* |
| Data | `0x08A8E` |
| Used by | `FUN_16452` |

### ICV_Base_IGain_StepDown

| | |
|---|---|
| Type | Word 2D, 4 × 1 |
| Struct (ROM) | `0x08A96` |
| Struct (32 KB partial) | `0x0A86` |
| Input | **Engine_RPM_Idle_Error** [RPM] · x × 0.15625 — axis @ `0x08AA0` |
| Output | `WORD_00ff838a` *(unidentified, raw)* |
| Data | `0x08AA8` |
| Used by | `FUN_16452` |

### ICV_Base_DGain_Falling

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x08AB0` |
| Struct (32 KB partial) | `0x0AA0` |
| Input | **Engine_RPM_Delta** [RPM] · x × 40 — axis @ `0x08ABA` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08ABE` |
| Used by | `FUN_16452` |

### ICV_Base_DGain_Rising

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x08AC2` |
| Struct (32 KB partial) | `0x0AB2` |
| Input | **Engine_RPM_Delta** [RPM] · x × 40 — axis @ `0x08ACC` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08AD0` |
| Used by | `FUN_16452` |

### ICV_Overrun_Min_Load

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x08AD4` |
| Struct (32 KB partial) | `0x0AC4` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08ADE` |
| Output | **ICV_Overrun_Min_Load** [kg/h] · x × 0.715 |
| Data | `0x08AE2` |
| Used by | `FUN_1636A` |

### ICV_Crank_HoldOff_Time

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x08AE6` |
| Struct (32 KB partial) | `0x0AD6` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08AF0` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08AF4` |
| Used by | `FUN_162BA`, `FUN_16452` |

### ICV_PostCrank_HoldOff_Time

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08B0C` |
| Struct (32 KB partial) | `0x0AFC` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08B16` |
| Output | **ICV_PostCrank_Time** [ms] · x × 20 |
| Data | `0x08B1C` |
| Used by | `FUN_1636A` |

### ICV_Added_Min_Duty

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08B4A` |
| Struct (32 KB partial) | `0x0B3A` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08B54` |
| Output | **ICV_Added_Min_Duty** · raw |
| Data | `0x08B5A` |
| Used by | `FUN_1636A` |

### ICV_Duty_ASC

ICV PWM correction based on ASC requested Torque reduction

| | |
|---|---|
| Type | Byte 3D, 6 × 6 |
| Struct (ROM) | `0x09D22` |
| Struct (32 KB partial) | `0x1D12` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09D30` |
| Columns (Z) | **ASC_Torque_Reduction** [Nm] · raw — axis @ `0x09D36` |
| Output | **ICV_Duty_ASC** · x × 16 |
| Data | `0x09D3C` |
| Used by | `FUN_21180` |
