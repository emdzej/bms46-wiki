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
| Input | **MAF_AirFlow_Byte** · raw — axis @ `0x08564` |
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

### MAF_Load_Max_RPM

Upper limit (x16) of the filtered MAF-derived load vs RPM (flat 255 = no limit in this cal).

::: tip Identified from the decompiled program (confidence: high)
FUN_0001cfe8: if ((8396<<4) < DAT_00ff837a) DAT_00ff837a = 8396<<4; 837a -> v_Engine_Load. Struct at 0x8FB8: in=ff8334 (RPM), out=ff8396. (The low-memory FUN_000012a8 etc. hits in the dossier are an unrelated pointer alias of the same RAM.)
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08FB8` |
| Struct (32 KB partial) | `0x0FA8` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08FC2` |
| Output | **MAF_Load_Max** · raw |
| Data | `0x08FC8` |
| Used by | `FUN_1D388` |

### MAF_Correction_IAT_Airmass

MAF signal multiplier (/128, 126..132) vs IAT x air mass flow (v_BYTE_00ff8378 = filtered load x RPM).

::: tip Identified from the decompiled program (confidence: medium)
Struct: in_x=ff8322 (IAT), in_z=ff8378, out=ff8392. FUN_0001cfe8: uVar7 = byte 0xff8392; raw MAF value = (raw*uVar7>>7)*MAF_Correction>>7; ff8378 = (RPMword*837a*2/c_8F60)>>4.
:::

| | |
|---|---|
| Type | Byte 3D, 3 × 4 |
| Struct (ROM) | `0x08FCE` |
| Struct (32 KB partial) | `0x0FBE` |
| Rows (X) | **Engine_IAT** [°C] · x × 0.75 − 48 — axis @ `0x08FDC` |
| Columns (Z) | `BYTE_00ff8378` *(unidentified, raw)* — axis @ `0x08FDF` |
| Output | **MAF_Correction_IAT_Airmass** · raw |
| Data | `0x08FE3` |
| Used by | `FUN_1D388` |

### MAF_AlphaN_Load

0fe0

::: tip Identified from the decompiled program (confidence: medium)
FUN_0001cf5c: output x IAT correction -> DAT_00ff8385/8386, replaced by v_Engine_Load in MAF fault states; data monotonic in throttle (17..230). No lambda use seen. Review: FUN_0001cf5c: RPM x throttle (ff848e), data 17..230 monotonic in throttle, x ff8391 (map 9048) -> 8385/8386; replaced by v_Engine_Load in MAF fault states. Caveat: no reader of 8385/8386 outside FUN_0001cf5c in app code.
:::

*Previously named `Lambda2_Running` (corrected).*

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

### MAF_AlphaN_Load_IAT_Correction

IAT density correction (/128, flat 1.0) of the throttle/RPM model load (map 0x8FF0 'Lambda2_Running').

::: tip Identified from the decompiled program (confidence: medium)
Struct: in=ff8322 (IAT), out=ff8391. FUN_0001cf5c: DAT_00ff8385 = Lambda2_Target(RPM,throttle) * byte ff8391 >> 7, filtered into 8386; replaced by v_Engine_Load in MAF fault states (96a4/96a8 flags).
:::

| | |
|---|---|
| Type | Byte 2D, 3 × 1 |
| Struct (ROM) | `0x09048` |
| Struct (32 KB partial) | `0x1038` |
| Input | **Engine_IAT** [°C] · x × 0.75 − 48 — axis @ `0x09052` |
| Output | **MAF_AlphaN_IAT_Correction** · raw |
| Data | `0x09055` |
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

### Torque_Ignition_Retard_Efficiency

Inverse of Ignition_Efficiency: maps the required torque ratio (requested/actual torque x256) to the ignition retard from optimum that produces it. Used for ASC/EGS torque reduction by ignition.

::: tip Identified from the decompiled program (confidence: high)
FUN_00020cc6: v_BYTE_00ff859f=(DAT_8598<<8)/DAT_8599 (requested/actual torque); DAT_85a2=lookup(9A82) only when an intervention flag is set (8594&0x40/0x10/0x08); target DAT_85c5=DAT_85a0 (optimum ignition, map 9B72)-DAT_85a2, limited by 8589/8588 -> DAT_85ae, which FUN_00017314 uses as the per-cylinder ignition cap when 8594&0x80. Its axis is exactly the reversed data of Ignition_Efficiency (9A62).
:::

| | |
|---|---|
| Type | Byte 2D, 11 × 1 |
| Struct (ROM) | `0x09A82` |
| Struct (32 KB partial) | `0x1A72` |
| Input | **Torque_Ratio_Request** · raw — axis @ `0x09A8C` |
| Output | **Torque_Ignition_Retard_Efficiency** · raw |
| Data | `0x09A97` |
| Used by | `FUN_20CC6` |

### Torque_FuelCut_Min_Steps

Coolant-dependent minimum number of injection-suppression steps (1/16 of injections, rounded-up lookup) needed before the torque intervention actually uses injection cut-off; all zero in Q28G.

::: tip Identified from the decompiled program (confidence: low)
FUN_00020a90: DAT_00ff85a7 = required cut fraction in 1/16 (from (1 - req/actual torque)*16, quantised to whole cylinders when cold/low rpm, max 16); if (v_BYTE_00ff8584 <= 85a7 && (ignition-limit flags 8596&4 or &8) && intervention enabled 85c8&0x80) -> 8596|=2, DAT_00ff85a5 = 85a7 (cut active). Data all 0.
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x09AA2` |
| Struct (32 KB partial) | `0x1A92` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x09AAC` |
| Output | **Torque_FuelCut_Min_Steps** · raw |
| Data | `0x09AB2` |
| Used by | `FUN_211D6` |

### Torque_Loss_Coolant

Coolant-dependent friction torque component (Nm, offset +20: 60 at -30 degC -> 20 at 100 degC, i.e. +40..0 Nm) of the engine torque loss sent on CAN.

::: tip Identified from the decompiled program (confidence: high)
FUN_00020f68: DAT_00ff85b8 = AC_loss(85b9) + v_BYTE_00ff858a + v_BYTE_00ff8585 - 20 (0..255). FUN_000333de sends 85b8/2 / c_9A5A in CAN byte DAT_00fe601c next to 8597 (actual torque) and 859c, i.e. the DME1 TQ_LOSS field; FUN_0001f74c skips misfire evaluation when 8597*2 <= 85b8.
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x09AB8` |
| Struct (32 KB partial) | `0x1AA8` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x09AC2` |
| Output | **Torque_Loss_Coolant** · raw |
| Data | `0x09AC8` |
| Used by | `FUN_211D6` |

### Torque_Loss_AC_CAN_RPM_Factor

RPM-dependent factor (64 = 1.0) applied to the A/C compressor torque received over CAN (v_Vehicle_Torque_Correction_AC) when c_85D4 bit3 is set.

::: tip Identified from the decompiled program (confidence: medium)
FUN_00020f68: if (c_85D4 & 8) iVar1 = Vehicle_Torque_Correction_AC*85cf>>6, times the engagement ramp (85ba>>8 + 0x100)>>8 -> DAT_00ff85b9 (AC loss) when AC on (DAT_00ff85d1&4). Data 64,59,54,52 over 800..4000 rpm.
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x09ACE` |
| Struct (32 KB partial) | `0x1ABE` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09AD8` |
| Output | **Torque_Loss_AC_CAN_RPM_Factor** · raw |
| Data | `0x09ADC` |
| Used by | `FUN_211D6` |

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

### Torque_Ignition_Optimum

Optimum (reference/MBT) ignition angle vs RPM x load used by the torque model: efficiency = Ignition_Efficiency(optimum - actual advance) scales v_Engine_Torque into actual torque, and the ASC/MSR ignition intervention retards from this angle.

::: tip Identified from the decompiled program (confidence: high)
FUN_000211d6: DAT_00ff85a0 = lookup 9B72; FUN_0002087c: 85a1 = 8587 - v_Engine_Ignition_Advance_CYL1 -> Ignition_Efficiency -> DAT_00ff859a = Torque*eff>>8 -> 8597 (sent on CAN). FUN_00020cc6: target 85c5 = 85a0 - retard request (map 9A82). Data 76..52 -> 34.5..16.5 deg (ignition scaling), falling with load.
:::

| | |
|---|---|
| Type | Byte 3D, 11 × 7 |
| Struct (ROM) | `0x09B72` |
| Struct (32 KB partial) | `0x1B62` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09B80` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x09B8B` |
| Output | **Torque_Ignition_Optimum** · raw |
| Data | `0x09B92` |
| Used by | `FUN_211D6` |

### Torque_Ignition_Min_Limit

Absolute minimum ignition angle (max retard) allowed for torque intervention vs RPM x load; the torque achievable at this angle decides whether injection cut-off is also needed. 1 = -21.75 deg everywhere in Q28G.

::: tip Identified from the decompiled program (confidence: high)
FUN_00020cc6: if (85c5 < v_BYTE_00ff8588) 8595|=4, intervention ignition DAT_00ff85ae = 8588 (85ae caps per-cylinder ignition in FUN_00017314 when 8594&0x80). FUN_00020a90: 85a1 = 85a0 - 8588 -> efficiency -> 85c0 = min torque by ignition; if requested 8598 < 85c0 -> 8596|=4 (needs fuel cut).
:::

| | |
|---|---|
| Type | Byte 3D, 11 × 7 |
| Struct (ROM) | `0x09BE0` |
| Struct (32 KB partial) | `0x1BD0` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09BEE` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x09BF9` |
| Output | **Torque_Ignition_Min_Limit** · raw |
| Data | `0x09C00` |
| Used by | `FUN_211D6` |

### Torque_Ignition_Min_FuelCut

Ignition retard limit used when torque intervention combines ignition retard with injection cut-off (RPM x load; 10..36 = -15..+4.5 deg); the remaining torque reduction below this angle is done by cutting injections.

::: tip Identified from the decompiled program (confidence: medium)
FUN_00020cc6: if (85c5 < v_BYTE_00ff8589) 8595|=2; if additionally fuel-cut mode (8596&8) and not 8594&0x10 -> 8595|=1 and DAT_00ff85ae = 8589. FUN_000209de: 85a1 = 85a0 - 8589 -> Ignition_Efficiency -> computes the cut fraction (85ac -> 85a7).
:::

| | |
|---|---|
| Type | Byte 3D, 11 × 7 |
| Struct (ROM) | `0x09C4E` |
| Struct (32 KB partial) | `0x1C3E` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09C5C` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x09C67` |
| Output | **Torque_Ignition_Min_FuelCut** · raw |
| Data | `0x09C6E` |
| Used by | `FUN_211D6` |

### Torque_Loss_Friction

Engine friction/pumping torque loss (Nm) vs RPM x load (14..50 Nm), main component of the torque-loss value DAT_00ff85b8 sent on CAN.

::: tip Identified from the decompiled program (confidence: high)
FUN_00020f68: DAT_00ff85b8 = 85b9 + v_BYTE_00ff858a + v_BYTE_00ff8585 - 20; 85b8 is transmitted (>>1, /c_9A5A) as the CAN torque-loss byte in FUN_000333de. Data rises with RPM: 20/19/15/14 at 1000 rpm -> ~50 at 6000 rpm.
:::

| | |
|---|---|
| Type | Byte 3D, 9 × 4 |
| Struct (ROM) | `0x09CBC` |
| Struct (32 KB partial) | `0x1CAC` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09CCA` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x09CD3` |
| Output | **Torque_Loss_Friction** · raw |
| Data | `0x09CD7` |
| Used by | `FUN_211D6` |

### Torque_Loss_AC_Compressor

Modelled A/C compressor torque loss (Nm) vs RPM x intake air temp, used when the A/C torque is not taken from CAN (c_85D4 bit3 clear); 2..22 Nm, rising with IAT, falling with RPM.

::: tip Identified from the decompiled program (confidence: high)
FUN_00020f68: if !(c_85D4&8) uVar2 = v_BYTE_00ff858b, times engagement ramp -> DAT_00ff85b9 only when AC on (DAT_00ff85d1&4) -> added into torque loss 85b8.
:::

| | |
|---|---|
| Type | Byte 3D, 4 × 4 |
| Struct (ROM) | `0x09CFC` |
| Struct (32 KB partial) | `0x1CEC` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09D0A` |
| Columns (Z) | **Engine_IAT** [°C] · x × 0.75 − 48 — axis @ `0x09D0E` |
| Output | **Torque_Loss_AC_Compressor** · raw |
| Data | `0x09D12` |
| Used by | `FUN_211D6` |

### Torque_Coolant_Factor_Unused

Coolant-dependent byte factor (128 = 1.0, all 128 in Q28G) computed in the torque block; output v_BYTE_00ff858d has no reader in the firmware.

::: tip Identified from the decompiled program (confidence: low)
Looked up in FUN_000211d6 only; ROM search finds the address 0x858D only inside the map struct (no abs.w/abs.l code reference). Neutral data suggests an unused or deactivated torque correction.
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x09D60` |
| Struct (32 KB partial) | `0x1D50` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x09D6A` |
| Output | **Torque_Coolant_Factor_Unused** · raw |
| Data | `0x09D70` |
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
