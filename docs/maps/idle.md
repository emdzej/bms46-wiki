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

### ICV_AC_Correction_Throttle

Extra ICV duty with the A/C compressor on, as a function of RPM x throttle angle; added to ICV_Correction_AC/No_AC and ramped into the ICV feed-forward term DAT_00ff85dc.

::: tip Identified from the decompiled program (confidence: medium)
FUN_00016452: if (DAT_00ff85d1 & 4) [AC on]: uVar10 = v_BYTE_00ff85e1 + (c_85D4&8 ? ICV_Correction_AC : ICV_Correction_No_AC), <<4, move_toward(... DAT_00ff85dc, rate c_8287); 85dc is summed into ICV duty. Data 0 at closed throttle and WOT, 15..150 at 40 deg, 250 at 80 deg.
:::

| | |
|---|---|
| Type | Byte 3D, 3 × 4 |
| Struct (ROM) | `0x082E4` |
| Struct (32 KB partial) | `0x02D4` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x082F2` |
| Columns (Z) | **Engine_Throttle_Angle** [°] · x × 0.391 — axis @ `0x082F5` |
| Output | **ICV_AC_Correction_Throttle** · raw |
| Data | `0x082F9` |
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

### ICV_CatHeat_Min_Duty

Minimum ICV base duty while the warm-up (catalyst-heating) ignition offset v_BYTE_00ff8478 is active, as a function of that offset; all zero in Q28G (disabled).

::: tip Identified from the decompiled program (confidence: medium)
FUN_00016452: bVar15 = v_BYTE_00ff8434 only if DAT_00ff847c & 0x40 (set by FUN_000174e2 when 8478 != 30), raised to ICV_Added_Min_Duty if DAT_00ff8488&0x80; base duty bVar11 = max(..., bVar15). 8478 is an ignition offset (30 = 0) added to the ignition angle in FUN_00017314. Axis 24..157 looks copied from a coolant axis; data all 0.
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x088A0` |
| Struct (32 KB partial) | `0x0890` |
| Input | **Warmup_Ignition_Offset** [°] · x × 0.75 − 22.5 — axis @ `0x088AA` |
| Output | **ICV_CatHeat_Min_Duty** · raw |
| Data | `0x088B0` |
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

### ICV_CatHeat_Retard_Duty

ICV duty addition compensating the warm-up/catalyst-heating ignition retard: offset v_BYTE_00ff8478 (30 = 0 deg, lower = retard) -> added duty (40 at >=17 deg retard, 0 at none), applied at idle.

::: tip Identified from the decompiled program (confidence: medium)
FUN_00016452: if (DAT_00ff847c&0x40) && (DAT_00ff8498&1 idle) uVar9 = v_BYTE_00ff844b + ICV warm duty. FUN_00017314: ignition = 8489 + 8478 + 8419 - 60 ..., so 8478 is an ignition offset. Data axis 5..30 -> 40,40,40,33,24,16,8,0: more retard, more air.
:::

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x089DA` |
| Struct (32 KB partial) | `0x09CA` |
| Input | **Warmup_Ignition_Offset** [°] · x × 0.75 − 22.5 — axis @ `0x089E4` |
| Output | **ICV_CatHeat_Retard_Duty** · raw |
| Data | `0x089EC` |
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

### ICV_IdlePulse_Duty_Ramp

ICV duty target (ramped at c_8B8C into DAT_00ff8470, a summed ICV term) during the periodic idle ignition-offset phase (DAT_00ff8488 bit7), as a function of v_ICV_Added_Min_Duty; all zero in Q28G.

::: tip Identified from the decompiled program (confidence: low)
FUN_00016452: if (DAT_00ff8488&0x80) uVar9 = v_BYTE_00ff846d<<4; DAT_00ff8470 = move_toward(uVar9, 8470, c_8B8C); 8470 added to final ICV duty. Odd input: another map output (ICV_Added_Min_Duty). Axis 60..120, data all 0.
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08B60` |
| Struct (32 KB partial) | `0x0B50` |
| Input | **ICV_Added_Min_Duty** · raw — axis @ `0x08B6A` |
| Output | **ICV_IdlePulse_Duty_Ramp** · raw |
| Data | `0x08B70` |
| Used by | `FUN_1636A` |

### ICV_IdlePulse_Ignition_Duty

ICV duty addition at idle during the periodic idle ignition-offset phase: ignition offset v_BYTE_00ff8489 (30 = 0) -> added duty; all zero in Q28G.

::: tip Identified from the decompiled program (confidence: medium)
FUN_00016452: if (DAT_00ff8488&0x80) && idle: uVar9 = v_BYTE_00ff846e + uVar9. 8489 comes from FUN_00017732 (map 8EA6 while the on/off timers 8EBC/8ED2 cycle at idle, else 30) and is added to the ignition angle in FUN_00017314. Axis 20..70, data 0.
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08B76` |
| Struct (32 KB partial) | `0x0B66` |
| Input | **Idle_Periodic_Ignition_Offset** [°] · x × 0.75 − 22.5 — axis @ `0x08B80` |
| Output | **ICV_IdlePulse_Ignition_Duty** · raw |
| Data | `0x08B86` |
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
