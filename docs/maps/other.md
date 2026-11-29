# Other named maps
### Thermostat_PTerm_TempError

Map-cooling thermostat P-term characteristic: (target coolant temp - coolant temp + 100) -> P value (100 = 0); P term = c_823A*(out*10-1000), clamped -200..+1000, summed with I/hot-start terms into the thermostat-heater duty (STAT_KFK_TV).

::: tip Identified from the decompiled program (confidence: high)
FUN_0001e934: v_BYTE_00ff856c = (DAT_00ff855c - coolant) + 100; lookup 81FE; DAT_00ff8556 = c_823A*(856e*10-1000) clamped c_8236/c_8238; DAT_00ff855a = sum of terms clamped -1000..0; DAT_00ff855e = -sum/10 (0..100 %). FUN_0001eaea turns 855e into a 100-step PWM on DAT_00ff89a6 bit1. DAT_00ff855c set in FUN_0001ebb8 from c_8225/8226/8227 (114/84.75/99.75 degC). Data: coolant 4+ counts (3 degC) above target -> 85 (-150 -> 15 % heating), 0..+2 dead band, 4+ counts below target -> 200 (+1000, cancels heating).
:::

| | |
|---|---|
| Type | Byte 2D, 13 × 1 |
| Struct (ROM) | `0x081FE` |
| Struct (32 KB partial) | `0x01EE` |
| Input | **Thermostat_Temp_Error** · raw — axis @ `0x08208` |
| Output | **Thermostat_PTerm_Raw** · raw |
| Data | `0x08215` |
| Used by | `FUN_1E934` |

### Thermostat_HotStart_IPreload

Hot-start (coolant >= c_8257 = 105 degC) thermostat logic: time the coolant took to fall halfway from start temp toward target -> I-term preload (DAT_00ff8558 = -10*out, i.e. 40..100 % heater duty) when switching to normal control.

::: tip Identified from the decompiled program (confidence: medium)
FUN_0001ecb8: in hot-start mode (DAT_00ff8555 & 0x20) counter DAT_00ff8569 runs until (start-target)/2 <= (start-coolant); v_BYTE_00ff856a = 8569*c_8276/4 (c_8256 if DAT_00ff9805&1); lookup 823C; DAT_00ff8558 (I accumulator of FUN_0001e934) = 856d * -10. Axis 20..120, data 40..100.
:::

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x0823C` |
| Struct (32 KB partial) | `0x022C` |
| Input | **Thermostat_HotStart_Cooldown_Time** · raw — axis @ `0x08246` |
| Output | **Thermostat_HotStart_IPreload** · raw |
| Data | `0x0824E` |
| Used by | `FUN_1ECB8` |

### Misfire_Detection_RPM_Delta_Max

Maximum engine-speed gradient (Engine_RPM_Delta) vs RPM x Load for misfire detection; larger dynamics suspend evaluation.

::: tip Identified from the decompiled program (confidence: high)
FUN_00022616 enable condition: 'v_BYTE_00ff8758 <= v_Engine_RPM_Delta' -> detection disabled (same block as min load 0x835A, RPM window c_8318..c_8319, torque-change limit c_833E).
:::

| | |
|---|---|
| Type | Byte 3D, 4 × 2 |
| Struct (ROM) | `0x08322` |
| Struct (32 KB partial) | `0x0312` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08330` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x08334` |
| Output | `BYTE_00ff8758` *(unidentified, raw)* |
| Data | `0x08336` |
| Used by | `FUN_2189E` |

### Misfire_Threshold_Coolant_Offset

Coolant-temperature-dependent additive offset to the roughness misfire threshold (all zeros in Q28G = inactive).

::: tip Identified from the decompiled program (confidence: high)
FUN_00022616: 'uVar11 = (ushort)v_BYTE_00ff876c + bVar16' (bVar16 = 0x836C/0x83CA output); axis Engine_Coolant_Temp, data all 0.
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08344` |
| Struct (32 KB partial) | `0x0334` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x0834E` |
| Output | `BYTE_00ff876c` *(unidentified, raw)* |
| Data | `0x08354` |
| Used by | `FUN_2189E` |

### Misfire_Detection_Load_Min

Minimum engine load vs RPM for misfire detection; at or below it the roughness evaluation is suspended (overrun/low load).

::: tip Identified from the decompiled program (confidence: high)
FUN_00022616 enable condition: '... || v_Engine_Load <= v_BYTE_00ff876d || ...' -> clears ff8732 bits0/1, reloads holdoff ff878b=c_831A and returns without evaluating.
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x0835A` |
| Struct (32 KB partial) | `0x034A` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08364` |
| Output | `BYTE_00ff876d` *(unidentified, raw)* |
| Data | `0x08368` |
| Used by | `FUN_2189E` |

### Misfire_Roughness_Threshold

Base running-roughness (LUT) misfire threshold vs RPM x Load, used when CAN-EGS flag (ff8736 bit0) is clear (manual gearbox / no EGS). Sum with 0x8344 (+0x8486, -0x8498 share) gives the per-event threshold ff8752 that each cylinder's roughness value ff8726[cyl] is compared to.

::: tip Identified from the decompiled program (confidence: high)
FUN_00022616: bVar16=ff876e (or ff876f if ff8736&1); thr=ff876c+bVar16(+ff8771); if thr < ff8726[cyl] -> misfire event: ++ff879e[cyl] (2000-ignition window -> DTC 0x2D..0x30/0x37) and ff87a8[cyl]+=ff8773 (400-ignition window -> DTC 0x38..0x3B/0x3C in FUN_0002189e). Same single threshold serves both DTC classes; selection bit0 of ff8736 is written only by CAN-EGS handler FUN_00033a5a (DTC 0x1C), cleared on EGS timeout.
:::

| | |
|---|---|
| Type | Byte 3D, 8 × 8 |
| Struct (ROM) | `0x0836C` |
| Struct (32 KB partial) | `0x035C` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0837A` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x08382` |
| Output | `BYTE_00ff876e` *(unidentified, raw)* |
| Data | `0x0838A` |
| Used by | `FUN_2189E` |

### Misfire_Roughness_Threshold_EGS

Alternative roughness misfire threshold vs RPM x Load used when CAN-EGS status flag ff8736 bit0 is set (automatic transmission message present, bit7 of EGS byte clear); values ~10-20% higher than 0x836C at mid/high load.

::: tip Identified from the decompiled program (confidence: high)
FUN_00022616: 'if (DAT_00ff8736 & 1) bVar16 = v_BYTE_00ff876f' replaces 0x836C output in the threshold sum. ff8736 bit0 set/cleared only in FUN_00033a5a (CAN EGS receive, DTC 0x1C/0x1D) from 'local_c & 0x80'. Role = high; 'EGS/automatic' qualifier = medium (exact EGS signal meaning unknown).
:::

| | |
|---|---|
| Type | Byte 3D, 8 × 8 |
| Struct (ROM) | `0x083CA` |
| Struct (32 KB partial) | `0x03BA` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x083D8` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x083E0` |
| Output | `BYTE_00ff876f` *(unidentified, raw)* |
| Data | `0x083E8` |
| Used by | `FUN_2189E` |

### Misfire_Roughness_Mean_Limit

RPM x Load level for the low-pass-filtered mean roughness: if the filtered roughness ff8786 exceeds this (slew-limited) level ff8787, the misfire threshold is reduced by the fraction 0x8498/256 (makes detection more sensitive when the whole engine runs rough, e.g. multiple/continuous misfire). Not a per-cylinder misfire threshold itself.

::: tip Identified from the decompiled program (confidence: medium)
FUN_00022616: ff8786 = FUN_00017e66(ff8726[cyl], ff8786, c_8320) (1st-order filter); ff8787 follows ff8770 upward immediately, downward by c_8341 per event; 'if (ff8787 < ff8786) thr -= thr*ff8772/256'.
:::

| | |
|---|---|
| Type | Byte 3D, 8 × 8 |
| Struct (ROM) | `0x08428` |
| Struct (32 KB partial) | `0x0418` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08436` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x0843E` |
| Output | `BYTE_00ff8770` *(unidentified, raw)* |
| Data | `0x08446` |
| Used by | `FUN_2189E` |

### Misfire_Threshold_Unadapted_Offset

RPM-dependent extra threshold added while the crank sensor-wheel segment adaptation is not within tolerance (ff8732 bit3 clear); 2/74/230/246 at 800/3000/4520/6000 rpm.

::: tip Identified from the decompiled program (confidence: medium)
FUN_00022616: 'if ((DAT_00ff8732 & 8) == 0) uVar11 = v_BYTE_00ff8771 + uVar11'. ff8732 bit3 is set in the segment-time adaptation block (ff97fc/ff9800/ff9801, counter ff97fe from c_8310) only when the adaption deviation <= c_8314, cleared otherwise.
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x08486` |
| Struct (32 KB partial) | `0x0476` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08490` |
| Output | `BYTE_00ff8771` *(unidentified, raw)* |
| Data | `0x08494` |
| Used by | `FUN_2189E` |

### Misfire_Threshold_Reduction_Factor

RPM x Load fraction (x1/256, 93..205 = 36..80%) by which the misfire threshold is lowered when the filtered mean roughness exceeds 0x8428.

::: tip Identified from the decompiled program (confidence: medium)
FUN_00022616: 'if (ff8787 < ff8786) uVar11 -= (ff8772*uVar11+0x80)>>8'.
:::

| | |
|---|---|
| Type | Byte 3D, 4 × 4 |
| Struct (ROM) | `0x08498` |
| Struct (32 KB partial) | `0x0488` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x084A6` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x084AA` |
| Output | `BYTE_00ff8772` *(unidentified, raw)* |
| Data | `0x084AE` |
| Used by | `FUN_2189E` |

### Misfire_CatDamage_Weight

Weight (RPM x Load, 19..244, rising strongly with load/RPM) added per detected misfire to the per-cylinder and total catalyst-damage accumulators of the 400-ignition window.

::: tip Identified from the decompiled program (confidence: high)
FUN_00022616 on misfire: 'ff87a8[cyl] += ff8773; ff87b0 += ff8773'. After 0x191 ignitions ff87b0 -> ff87bc; FUN_0002189e: if ff87bc > ff87be (c_84C4=3200 or c_84C2=4200) cylinders with ff87b4[cyl] > ff87bc/4 get DTC 0x38+cyl, >=2 cylinders DTC 0x3C (catalyst-damaging misfire).
:::

| | |
|---|---|
| Type | Byte 3D, 4 × 4 |
| Struct (ROM) | `0x084C8` |
| Struct (32 KB partial) | `0x04B8` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x084D6` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x084DA` |
| Output | `BYTE_00ff8773` *(unidentified, raw)* |
| Data | `0x084DE` |
| Used by | `FUN_2189E` |

### Misfire_RoughRoad_Threshold

Rough-road detection limit vs vehicle speed: if any wheel/vehicle-speed fluctuation index (ff8743, ff8744 from CAN ASC wheel speeds, ff874a from speed-sensor period) exceeds it, misfire detection is suspended. Output struct var is v_Dummy_Result but the lookup's return value IS used.

::: tip Identified from the decompiled program (confidence: high)
FUN_0002189e @0x223ac: 'bVar4 = lookup2D_byte(&map_084F4); if (bVar4 < ff8743 || bVar4 < ff8744 || bVar4 < ff874a) ff8734 |= 0x20'; FUN_00022616 disables evaluation when ff8734&0x20. ff8743/44 computed in FUN_0003383c (CAN ASC handler, DTC 0x1A) from wheel-speed deltas; ff874a in FUN_000110be from speed-signal period jitter.
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x084F4` |
| Struct (32 KB partial) | `0x04E4` |
| Input | **Vehicle_Speed** [km/h] · raw — axis @ `0x084FE` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08502` |
| Used by | `FUN_2189E` |

### Misfire_CatTemp_Class_Unused

Word map: modelled catalyst temperature ff87f2 (axis 0xD400..0xE580, i.e. hot) -> class 0/1/2 into ff8754. Looked up once per 400-ignition misfire window, but neither the return value nor ff8754 is read anywhere -> dead/vestigial in this software.

::: tip Identified from the decompiled program (confidence: medium)
FUN_00022616: bare 'lookup2D_word(&map_Unknown_08524);' (return discarded); Ghidra xrefs to 0xFF8754: none. Input ff87f2 = catalyst temperature model (FUN_00023a5e).
:::

| | |
|---|---|
| Type | Word 2D, 6 × 1 |
| Struct (ROM) | `0x08524` |
| Struct (32 KB partial) | `0x0514` |
| Input | **CatTemp_Model** · raw — axis @ `0x0852E` |
| Output | **Misfire_CatTemp_Class_Unused** · raw |
| Data | `0x0853A` |
| Used by | `FUN_22616` |

### ExhTemp_Model_IgnEff_Increase

Exhaust-temperature increase (relative, x1/256) vs ignition efficiency ff85bc (output of Ignition_Efficiency): 92 at 40% efficiency -> 0 at 100% (retarded ignition = hotter exhaust).

::: tip Identified from the decompiled program (confidence: medium)
FUN_0002379c: iVar5 = ff87d9 - ff87d8, scaled by base temp ff87f8; ff85bc written by FUN_0002087c 'v_BYTE_00ff85bc = lookup2D_byte(&map_Ignition_Efficiency)'.
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x086C0` |
| Struct (32 KB partial) | `0x06B0` |
| Input | `BYTE_00ff85bc` *(unidentified, raw)* — axis @ `0x086CA` |
| Output | `BYTE_00ff87d9` *(unidentified, raw)* |
| Data | `0x086CE` |
| Used by | `FUN_236F2` |

### ExhTemp_Model_Enrich_Decrease

Exhaust-temperature decrease (relative, x1/256) vs mean enrichment factor ff87e6 (128 = lambda 1.0; 0 at 1.0 -> 38 at 1.35): enrichment cools the exhaust.

::: tip Identified from the decompiled program (confidence: medium)
FUN_0002379c: ff87e6 = mean of per-cylinder knock-protection enrichment ff83c4..c7 (0x80-based, FUN_0002034e) + c_86BD at WOT; ff87d8 subtracted from ff87d9 in the temperature-correction term.
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x086D2` |
| Struct (32 KB partial) | `0x06C2` |
| Input | **ExhTemp_Model_Enrich_Mean** · raw — axis @ `0x086DC` |
| Output | `BYTE_00ff87d8` *(unidentified, raw)* |
| Data | `0x086E0` |
| Used by | `FUN_236F2` |

### ExhTemp_Model_Speed_Cooling

Vehicle-speed-dependent scaling (x1/128, 134..122 for 30..180 km/h) of the exhaust temperature above a 0x0C00 base: head-wind cooling of the exhaust pipe -> ff97ee.

::: tip Identified from the decompiled program (confidence: medium)
FUN_00023a5e: 'ff97ee = (ff87db*ff87e4 >> 7) - ((ff87db*0xC00 - 0x60000) >> 7)'.
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x086E4` |
| Struct (32 KB partial) | `0x06D4` |
| Input | **Vehicle_Speed** [km/h] · raw — axis @ `0x086EE` |
| Output | `BYTE_00ff87db` *(unidentified, raw)* |
| Data | `0x086F2` |
| Used by | `FUN_236F2` |

### ExhTemp_Model_Rate

Filter step (time constant) of the exhaust-temperature model vs averaged load ff87fb (4..21: faster at higher flow).

::: tip Identified from the decompiled program (confidence: medium)
FUN_00023a5e: 'ff87e4 = move_toward(ff87ee, ff87e4, v_BYTE_00ff87dc)' where ff87ee = window mean of ff87e0 (FUN_0002374e).
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x086F6` |
| Struct (32 KB partial) | `0x06E6` |
| Input | **ExhTemp_Model_Load_Mean** · raw — axis @ `0x08700` |
| Output | `BYTE_00ff87dc` *(unidentified, raw)* |
| Data | `0x08704` |
| Used by | `FUN_236F2` |

### ExhTemp_Model_Base

Steady-state exhaust-gas temperature base vs RPM x averaged load signal ff87fb (75..224, prob. ~4 degC/bit): core of the exhaust/catalyst temperature model.

::: tip Identified from the decompiled program (confidence: medium)
FUN_0002379c: ff87e2=(ff87d9-ff87d8)*(ff87f8-12)/256; ff87e0=(ff87f8+ff87e2)<<8 = steady target; FUN_00023a5e filters it into ff87e4/ff97ee (exhaust temp) and ff87f2 (cat temp). ff97ee/ff87f2 are compared vs temperature-like limits in many places (knock-protection enrichment FUN_0002034e, misfire re-test c_850E, post-cat sensor c_97B0, freeze frame FUN_0001cfe8).
:::

| | |
|---|---|
| Type | Byte 3D, 4 × 7 |
| Struct (ROM) | `0x08708` |
| Struct (32 KB partial) | `0x06F8` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08716` |
| Columns (Z) | **ExhTemp_Model_Load_Mean** · raw — axis @ `0x0871A` |
| Output | `BYTE_00ff87f8` *(unidentified, raw)* |
| Data | `0x08721` |
| Used by | `FUN_236F2` |

### CatTemp_Model_Rate

Filter step of the catalyst-temperature model ff87f2 vs averaged load ff87fb (1..51: thermal inertia, faster at high flow).

::: tip Identified from the decompiled program (confidence: medium)
FUN_00023a5e: 'v_WORD_00ff87f2 = move_toward(ff87f4, ff87f2, v_BYTE_00ff87dd)' (once ff97ee > c_8822, else held at c_86BA<<8).
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x0873E` |
| Struct (32 KB partial) | `0x072E` |
| Input | **ExhTemp_Model_Load_Mean** · raw — axis @ `0x08748` |
| Output | `BYTE_00ff87dd` *(unidentified, raw)* |
| Data | `0x0874C` |
| Used by | `FUN_236F2` |

### CatTemp_Model_Exotherm_Enrich

Catalyst exotherm temperature rise vs mean enrichment ff87e6 (24 at lambda 1.0 -> 8 when rich); min() with 0x8762 gives the exotherm target added to exhaust temperature.

::: tip Identified from the decompiled program (confidence: medium)
FUN_00023a5e: 'bVar1 = min(ff87fa, ff87f9); ff87f6 = move_toward(bVar1<<8, ff87f6, c_86BF); ff87f4 = ff87f6 + ff97ee'.
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x08750` |
| Struct (32 KB partial) | `0x0740` |
| Input | **ExhTemp_Model_Enrich_Mean** · raw — axis @ `0x0875A` |
| Output | `BYTE_00ff87fa` *(unidentified, raw)* |
| Data | `0x0875E` |
| Used by | `FUN_236F2` |

### CatTemp_Model_Exotherm_IgnEff

Catalyst exotherm temperature rise vs ignition efficiency ff85bc (13 at 40-60% -> 24 at 100%); min() with 0x8750.

::: tip Identified from the decompiled program (confidence: medium)
FUN_00023a5e: min(ff87f9, ff87fa) -> ff87f6 -> ff87f4 = ff87f6 + ff97ee (catalyst temp target).
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x08762` |
| Struct (32 KB partial) | `0x0752` |
| Input | `BYTE_00ff85bc` *(unidentified, raw)* — axis @ `0x0876C` |
| Output | `BYTE_00ff87f9` *(unidentified, raw)* |
| Data | `0x08770` |
| Used by | `FUN_236F2` |

### ExhTemp_Model_Overrun

Exhaust-temperature target vs RPM used during overrun fuel cut (ff84e5 bit7) instead of the fired model.

::: tip Identified from the decompiled program (confidence: medium)
FUN_0002379c: 'if (DAT_00ff84e5 & 0x80) ff87e0 = (ushort)v_BYTE_00ff87da << 8' else computed from 0x8708/0x86C0/0x86D2.
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x08774` |
| Struct (32 KB partial) | `0x0764` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0877E` |
| Output | `BYTE_00ff87da` *(unidentified, raw)* |
| Data | `0x08782` |
| Used by | `FUN_236F2` |

### Start_Crank_Fuel_Coolant

Base cranking fuel multiplier vs coolant temp (131 at -20 C -> 11 at 108 C; effective factor = value/8, i.e. ~16x cold to ~1.4x hot) applied to the load-based pulse while cranking.

::: tip Identified from the decompiled program (confidence: high)
FUN_0001be92: uVar2 = map8BCC*256 [* 8C22] [* 8BE2 * 8BF0] -> DAT_00ff84a4; FUN_0001c346 (pulse-width calc) uses uVar1*DAT_00ff84a4>>8 instead of v_Injection_Correction when DAT_00ff84a2 != 0 (cranking); load during crank = MAF_Crank_Load.
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08BCC` |
| Struct (32 KB partial) | `0x0BBC` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08BD6` |
| Output | `BYTE_00ff84a7` *(unidentified, raw)* |
| Data | `0x08BDC` |
| Used by | `FUN_1BE92` |

### Start_Crank_Fuel_RPM_Factor

Crank-fuel multiplier vs Engine_RPM (255 at 480 rpm -> 161 at 880 rpm): reduces cranking fuel as the engine speeds up.

::: tip Identified from the decompiled program (confidence: high)
FUN_0001be92: once start-phase bit 2 set, uVar2 = base * map8BE2 * map8BF0 and DAT_00ff84a4 = uVar2>>19 (i.e. factor a*b/65536 relative to pre-crank value).
:::

| | |
|---|---|
| Type | Byte 2D, 2 × 1 |
| Struct (ROM) | `0x08BE2` |
| Struct (32 KB partial) | `0x0BD2` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08BEC` |
| Output | `BYTE_00ff84a8` *(unidentified, raw)* |
| Data | `0x08BEE` |
| Used by | `FUN_1BE92` |

### Start_Crank_Fuel_Time_Factor

Crank-fuel multiplier vs v_Cranking_Timer (243 -> 92): decays cranking fuel the longer cranking lasts (anti-flooding).

::: tip Identified from the decompiled program (confidence: high)
FUN_0001be92: multiplied together with map8BE2 into DAT_00ff84a4 (crank fuel factor consumed in FUN_0001c346).
:::

| | |
|---|---|
| Type | Byte 2D, 2 × 1 |
| Struct (ROM) | `0x08BF0` |
| Struct (32 KB partial) | `0x0BE0` |
| Input | **Cranking_Timer** [ms] · x × 2 — axis @ `0x08BFA` |
| Output | `BYTE_00ff84a9` *(unidentified, raw)* |
| Data | `0x08BFC` |
| Used by | `FUN_1BE92` |

### Start_Crank_Detect_RPM

RPM threshold (x40 rpm; 360 rpm cold -> 440 rpm warm) vs coolant; when Engine_RPM exceeds it during start state, the crank-enrichment decay phase (DAT_00ff84a2 bit 2) begins.

::: tip Identified from the decompiled program (confidence: high)
FUN_0001be92: if (map8BFE < Engine_RPM && !(84a2&2)) 84a2 = (84a2&~1)|6; bit 2 then enables the RPM/time decay factors 8BE2/8BF0 on crank fuel.
:::

| | |
|---|---|
| Type | Byte 2D, 2 × 1 |
| Struct (ROM) | `0x08BFE` |
| Struct (32 KB partial) | `0x0BEE` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08C08` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08C0A` |
| Used by | `FUN_1BE92` |

### Start_Crank_Fuel_Restart_Factor

Crank-fuel reduction factor vs coolant (164/256=0.64 cold -> 1.0 hot) applied when the previous start was aborted before warm-up timers expired (manifold still wet) and the cranking timer is <= c_8BCB.

::: tip Identified from the decompiled program (confidence: medium)
FUN_0001be92: if ((DAT_00ff9804&0x40) && Cranking_Timer <= c_8BCB) uVar2 = uVar2*map8C22>>8; FUN_0001c160 (power-up init) sets 9804|0x40 when bit 0x10 survived from last run (bit 0x10 set at crank, cleared in FUN_0001c190 after c_8BC9 run time).
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x08C22` |
| Struct (32 KB partial) | `0x0C12` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08C2C` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08C30` |
| Used by | `FUN_1BE92` |

### Start_AfterStart_Enrich_Restart_Factor

Scaling of the after-start enrichment amount vs coolant (flat 205/256 = 0.8) used when the previous run ended before warm-up timer c_8C48 expired (repeat/hot restart).

::: tip Identified from the decompiled program (confidence: medium)
FUN_0001c190 (while cranking): DAT_00ff84c4 = (9804&0x20) ? map8C34*map8C5C : map8C5C<<8; FUN_0001c160 sets 9804|0x20 at power-up if bit 8 (set at crank, cleared after c_8C48 run time) survived.
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x08C34` |
| Struct (32 KB partial) | `0x0C24` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08C3E` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08C42` |
| Used by | `FUN_1C190` |

### Start_AfterStart_Enrich_Coolant

Initial after-start enrichment vs coolant (62 at -30 C -> 18 at 80 C; factor = 1 + value/128, i.e. +48%..+14%) latched at crank end and then decayed.

::: tip Identified from the decompiled program (confidence: high)
FUN_0001c190: DAT_00ff84c4 = DAT_00ff84c6 = map8C5C<<8; FUN_0001be92 at crank end sets DAT_00ff84be = (84c4>>7)+0x100 and 9804|1; FUN_0001c346 multiplies pulse by DAT_00ff84be>>8 while 9804&1.
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08C5C` |
| Struct (32 KB partial) | `0x0C4C` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08C66` |
| Output | `BYTE_00ff84c0` *(unidentified, raw)* |
| Data | `0x08C6C` |
| Used by | `FUN_1C190` |

### Start_AfterStart_Decay_Rate

Per-task exponential decay coefficient (/65536) of the after-start enrichment vs IAT (rows) x coolant (cols); larger when warm (27..110).

::: tip Identified from the decompiled program (confidence: high)
FUN_0001c190: DAT_00ff84c2 = lookup3D(8C72); FUN_0001c276 (called from fixed-rate task 108c2 while 9804&1): 84c6 -= 84c2*84c6/65536; when 84c6 < c_8C46/256*84c4 the rate switches to v_BYTE_00ff84c1*c_8C47>>6 (~4x faster).
:::

| | |
|---|---|
| Type | Byte 3D, 4 × 4 |
| Struct (ROM) | `0x08C72` |
| Struct (32 KB partial) | `0x0C62` |
| Rows (X) | **Engine_IAT** [°C] · x × 0.75 − 48 — axis @ `0x08C80` |
| Columns (Z) | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08C84` |
| Output | **Start_AfterStart_Decay_Rate_Map** · raw |
| Data | `0x08C88` |
| Used by | `FUN_1C190` |

### Start_AfterStart_Enrich_RPM_Load

RPM x load weighting of the remaining after-start enrichment (flat 128 = 1.0 in this cal).

::: tip Identified from the decompiled program (confidence: high)
FUN_0001c276: DAT_00ff84be = (map8C98 * (84c6>>7) >> 7) + 0x100 while 84c6 > 0x200; else enrichment ends (9804&=~1, 84be=0x100).
:::

| | |
|---|---|
| Type | Byte 3D, 6 × 6 |
| Struct (ROM) | `0x08C98` |
| Struct (32 KB partial) | `0x0C88` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08CA6` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x08CAC` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08CB2` |
| Used by | `FUN_1C276` |

### Warmup_Enrich_Idle_Load

Load weighting (64 -> 219 /128 over load raw 84-130) of idle/overrun warm-up enrichment.

::: tip Identified from the decompiled program (confidence: high)
FUN_000174e2 idle branch (8498&1 or 84e5&0x80): DAT_00ff847a = 0x100 + (map8CFA*map8CD8>>7); FUN_0001c346: pulse *= DAT_00ff847a>>8 when 847c&1.
:::

| | |
|---|---|
| Type | Byte 2D, 2 × 1 |
| Struct (ROM) | `0x08CD8` |
| Struct (32 KB partial) | `0x0CC8` |
| Input | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x08CE2` |
| Output | `BYTE_00ff8483` *(unidentified, raw)* |
| Data | `0x08CE4` |
| Used by | `FUN_174E2` |

### Warmup_Enrich_Coolant_Phase1

Off-idle warm-up enrichment amount vs coolant (167 -> 0) used during warm-up phase 1 (start-window timer 8D26 not expired); slightly leaner than 8D10 in the 18-31 C window.

::: tip Identified from the decompiled program (confidence: high)
FUN_000174e2: if !(847c&2) {uVar2 = map8CE6; table = 8E1A} -> 847a = 0x100 + uVar2*lookup3D(table)>>7.
:::

| | |
|---|---|
| Type | Byte 2D, 5 × 1 |
| Struct (ROM) | `0x08CE6` |
| Struct (32 KB partial) | `0x0CD6` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08CF0` |
| Output | `BYTE_00ff8487` *(unidentified, raw)* |
| Data | `0x08CF5` |
| Used by | `FUN_174E2` |

### Warmup_Enrich_Idle_Coolant

Idle warm-up enrichment amount vs coolant (103 at -30 C -> 0 at 80 C), multiplied by 8CD8; factor = 1 + a*b/32768.

::: tip Identified from the decompiled program (confidence: high)
FUN_000174e2 idle branch: uVar2 = map8CFA, uVar3 = map8CD8, 847a = 0x100 + uVar2*uVar3>>7; applied to fuel pulse in FUN_0001c346.
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08CFA` |
| Struct (32 KB partial) | `0x0CEA` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08D04` |
| Output | `BYTE_00ff8485` *(unidentified, raw)* |
| Data | `0x08D0A` |
| Used by | `FUN_174E2` |

### Warmup_Enrich_Coolant

Off-idle warm-up enrichment amount vs coolant (164 at -30 C -> 0 at 80 C), normal (post-phase-1) case, multiplied by RPM x load map 8DCC.

::: tip Identified from the decompiled program (confidence: high)
FUN_000174e2: if (847c&2) {uVar2 = map8D10; table = 8DCC}; DAT_00ff847a = 0x100 + uVar2*map>>7, multiplied into pulse width in FUN_0001c346.
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08D10` |
| Struct (32 KB partial) | `0x0D00` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08D1A` |
| Output | `BYTE_00ff8484` *(unidentified, raw)* |
| Data | `0x08D20` |
| Used by | `FUN_174E2` |

### Warmup_Phase1_Duration

Duration (x10, compared with run time since crank end >>8) of warm-up phase 1 vs coolant; non-zero (102) only in the 18.75-31.5 C start window (emissions-test cold-start window), 0 elsewhere.

::: tip Identified from the decompiled program (confidence: medium)
Looked up once at crank end in FUN_0001be92; FUN_000174e2: if (847d*10 < (timer-DAT_00ff84ac)>>8) 847c|=2. Bit 2 selects 8D10/8DCC instead of phase-1 maps 8CE6/8E1A.
:::

| | |
|---|---|
| Type | Byte 2D, 5 × 1 |
| Struct (ROM) | `0x08D26` |
| Struct (32 KB partial) | `0x0D16` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08D30` |
| Output | `BYTE_00ff847d` *(unidentified, raw)* |
| Data | `0x08D35` |
| Used by | `FUN_1BE92` |

### Warmup_Ignition_Offset_Idle_Duration

Duration (x10 run-time units) of the post-start idle ignition offset (map 8D6E) vs coolant; after it expires bit 0x10 of ff847c drops the offset.

::: tip Identified from the decompiled program (confidence: medium)
FUN_000174e2: time > 847e*10 sets 847c|0x10, which drops map 8D6E from the idle value of 8478. 8478 is an ignition offset (FUN_00017314: ign = 8489+8478+8419-60-84f0-840c), not an ICV/air index.
:::

*Previously named `Warmup_ICV_Idle_Duration`.*

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x08D3A` |
| Struct (32 KB partial) | `0x0D2A` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08D44` |
| Output | `BYTE_00ff847e` *(unidentified, raw)* |
| Data | `0x08D4C` |
| Used by | `FUN_1BE92` |

### Warmup_Ignition_Offset_PartLoad_Duration

Duration (x10 run-time units) of the post-start part-load ignition offset (map 8D98 x 8E68) vs coolant.

::: tip Identified from the decompiled program (confidence: medium)
FUN_000174e2: time > 847f*10 sets 847c|0x80, which skips (8D98-30)*8E68 term of ignition offset 8478 (see FUN_00017314).
:::

*Previously named `Warmup_ICV_PartLoad_Duration`.*

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x08D54` |
| Struct (32 KB partial) | `0x0D44` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08D5E` |
| Output | `BYTE_00ff847f` *(unidentified, raw)* |
| Data | `0x08D66` |
| Used by | `FUN_1BE92` |

### Warmup_Ignition_Offset_Idle

Post-start idle ignition offset vs coolant, written to ff8478 (30 raw = 0 deg, 0.75 deg/bit). 17 at ~18-40 C = about -9.75 deg: cold-start catalyst-heating retard. ICV map 89DA adds air to compensate.

::: tip Identified from the decompiled program (confidence: medium)
FUN_000174e2 idle branch: 8478 = 8D88 + 8D6E - 30 until 8D3A timer; 8478 is added to ignition in FUN_00017314 (30 = 0). Data 17 at 18..40 C = -13 counts (~-9.75 deg at 0.75 deg/bit) = cat-heating retard; ICV compensates via 89DA.
:::

*Previously named `Warmup_ICV_Idle_Offset`.*

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x08D6E` |
| Struct (32 KB partial) | `0x0D5E` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08D78` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08D80` |
| Used by | `FUN_174E2` |

### Warmup_Ignition_Offset_Idle_Base

Base value of the idle ignition offset ff8478 (30 = neutral; flat 30 in Q28G).

::: tip Identified from the decompiled program (confidence: medium)
FUN_000174e2: idle base of ignition offset 8478 (30 = neutral, flat 30 in Q28G). Output goes to ignition (FUN_00017314), not ICV.
:::

*Previously named `Warmup_ICV_Idle_Base`.*

| | |
|---|---|
| Type | Byte 2D, 3 × 1 |
| Struct (ROM) | `0x08D88` |
| Struct (32 KB partial) | `0x0D78` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08D92` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08D95` |
| Used by | `FUN_174E2` |

### Warmup_Ignition_Offset_PartLoad

Post-start part-load ignition offset vs coolant (30 = 0; down to about -22.5 deg at 36-50 C), weighted by 8E68 and added to ff8478 while timer 8D54 runs.

::: tip Identified from the decompiled program (confidence: medium)
FUN_000174e2 off-idle: 8478 += (8D98-30)*8E68/256 while 8D54 timer runs; data 30 -> 0 (up to -30 counts ~ -22.5 deg) at 36..50 C. Feeds ignition sum in FUN_00017314 (live), not only ICV map 88A0.
:::

*Previously named `Warmup_ICV_PartLoad_Offset`.*

| | |
|---|---|
| Type | Byte 2D, 10 × 1 |
| Struct (ROM) | `0x08D98` |
| Struct (32 KB partial) | `0x0D88` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08DA2` |
| Output | `BYTE_00ff8481` *(unidentified, raw)* |
| Data | `0x08DAC` |
| Used by | `FUN_174E2` |

### Warmup_Ignition_Offset_PartLoad_Base

Off-idle base of the ignition offset ff8478; only used when RPM <= c_8CD6 and load <= c_8CD7 (0 in Q28G), so effectively never.

::: tip Identified from the decompiled program (confidence: medium)
FUN_000174e2: off-idle base of 8478 used only when RPM <= c_8CD6(0xA3) and Load <= c_8CD7(0) -> effectively never; else 30. Ignition offset, not air index.
:::

*Previously named `Warmup_ICV_PartLoad_Base`.*

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08DB6` |
| Struct (32 KB partial) | `0x0DA6` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08DC0` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08DC6` |
| Used by | `FUN_174E2` |

### Warmup_Enrich_RPM_Load

RPM x load weighting (/128) of off-idle warm-up enrichment, normal phase (more at high load/low rpm, up to 218).

::: tip Identified from the decompiled program (confidence: high)
FUN_000174e2: uVar3 = lookup3D(8DCC) when 847c&2; product with 8D10 gives DAT_00ff847a.
:::

| | |
|---|---|
| Type | Byte 3D, 7 × 7 |
| Struct (ROM) | `0x08DCC` |
| Struct (32 KB partial) | `0x0DBC` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08DDA` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x08DE1` |
| Output | `BYTE_00ff8482` *(unidentified, raw)* |
| Data | `0x08DE8` |
| Used by | `FUN_174E2` |

### Warmup_Enrich_RPM_Load_Phase1

RPM x load weighting of off-idle warm-up enrichment during phase 1 (data identical to 8DCC in this cal).

::: tip Identified from the decompiled program (confidence: high)
FUN_000174e2: used with 8CE6 when !(847c&2); same axes and data as 8DCC.
:::

| | |
|---|---|
| Type | Byte 3D, 7 × 7 |
| Struct (ROM) | `0x08E1A` |
| Struct (32 KB partial) | `0x0E0A` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08E28` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x08E2F` |
| Output | `BYTE_00ff8486` *(unidentified, raw)* |
| Data | `0x08E36` |
| Used by | `FUN_174E2` |

### Warmup_Ignition_Offset_PartLoad_Weight

RPM x load weight (/256) applied to the part-load warm-up ignition offset 8D98; active window about 1200-2800 rpm / 23-69 load.

::: tip Identified from the decompiled program (confidence: medium)
FUN_000174e2: ((8D98-30)*lookup(8E68))>>8 added to ignition offset 8478; RPM x load window ~1200-2800 rpm / 23-69 load.
:::

*Previously named `Warmup_ICV_PartLoad_Weight`.*

| | |
|---|---|
| Type | Byte 3D, 6 × 6 |
| Struct (ROM) | `0x08E68` |
| Struct (32 KB partial) | `0x0E58` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08E76` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x08E7C` |
| Output | `BYTE_00ff8480` *(unidentified, raw)* |
| Data | `0x08E82` |
| Used by | `FUN_174E2` |

### Idle_Periodic_Ignition_Offset

Ignition offset written to ff8489 during the periodic idle intervention (30 = 0; flat 30 in Q28G, so inert). Also indexes ICV map 8B76.

::: tip Identified from the decompiled program (confidence: medium)
FUN_00017732: at pulse start 8489 = map8EA6, reset to 30 at end; 8489 is added to the ignition sum in FUN_00017314 (30 = 0). Also indexes ICV map 8B76. Flat 30 -> inert.
:::

*Previously named `Idle_Periodic_Pulse_Level`.*

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08EA6` |
| Struct (32 KB partial) | `0x0E96` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08EB0` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08EB6` |
| Used by | `FUN_17732` |

### Idle_Periodic_Pulse_Interval

Idle time (in 10-call ticks of FUN_00017732) between periodic idle-air interventions vs coolant (flat 24).

::: tip Identified from the decompiled program (confidence: medium)
FUN_00017732: while idling and !(8488&0x80), 848a counts down (every 10 calls); at 0 the pulse starts and 848a reloads from 8EBC. Preloaded at power-up in FUN_0001749a and re-armed when not idling.
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08EBC` |
| Struct (32 KB partial) | `0x0EAC` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08EC6` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08ECC` |
| Used by | `FUN_1749A`, `FUN_17732` |

### Idle_Periodic_Pulse_Duration

Duration (10-call ticks) of each periodic idle-air intervention vs coolant (flat 24).

::: tip Identified from the decompiled program (confidence: medium)
FUN_00017732: while 8488&0x80, 848b counts down; at 0 clears 0x80, reloads 848b from 8ED2, sets 8489=30.
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08ED2` |
| Struct (32 KB partial) | `0x0EC2` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08EDC` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08EE2` |
| Used by | `FUN_1749A`, `FUN_17732` |

### Catalyst_Monitor_Ratio_Threshold

Catalyst-efficiency monitor: expected post-cat/pre-cat sensor signal-activity ratio per RPM x Load cell (x1/256, 44..53 = ~0.17..0.21; 9 active cells, last row/col 0). Not interpolated: firmware picks cells via the map's own axis/data bytes (c_98A4..c_98B6).

::: tip Identified from the decompiled program (confidence: high)
FUN_0002b45a: RPM breakpoints c_98A4..A7 and load c_98A8..AB (= map axes) select cell ff8631 and 'ff862a = c_98AC..c_98B6' (= map data cells); ratio = (post-cat activity ff8628<<12)/pre-cat activity ff8626; deviation from ff862c (filtered ff862a) adapts ff982e[cell]; after c_97C4 samples, >= c_97C1 cells non-negative -> DTC 0x41 (Katalysatorkonvertierung).
:::

| | |
|---|---|
| Type | Byte 3D, 4 × 4 |
| Struct (ROM) | `0x09896` |
| Struct (32 KB partial) | `0x1886` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x098A4` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x098A8` |
| Output | `BYTE_00ff862a` *(unidentified, raw)* |
| Data | `0x098AC` |
| Used by | `FUN_2B45A` |

### Catalyst_Monitor_Cell_Adapt_Init

Init vector (9 bytes, -99/256 each) for the catalyst-monitor per-cell learned offsets ff9824/ff982e; copied at power-up (c_97C2 = 0) and on fault-memory clear. Never used as a lookup table.

::: tip Identified from the decompiled program (confidence: high)
FUN_0002aca2 @0x2acb2 'movea.l #0x98d0,A1' (0x98D0 = this struct's data area) copies the 9 data bytes to ff9824[9] and as sign-extended <<4 words to ff982e[9] whenever c_97C2 == 0 (it is 0 in Q28G). Callers: power-up init list at 0x107a8 and fault-memory/adaptation clear FUN_00026d3e @0x26fbe. ff982e[cell] is the per-cell learned offset of the catalyst-efficiency monitor FUN_0002b45a (cells chosen via map 0x9896, ratio post/pre-cat activity, DTC 0x41); ff9824 is the byte copy, saved to ff9790 by FUN_000251ce and read out by FUN_00033eaa/33f10. Data 9 x 0x9D = -99/256 (~-0.39 ratio) initial offset. The header (in_x ff8641, in_z ff8640, out ff8642, axes 1/2/3) is never interpreted: no pea/move of 0x98BC, no lookup call, and ff8640..42 have no code refs.
:::

| | |
|---|---|
| Type | Byte 3D, 3 × 3 |
| Struct (ROM) | `0x098BC` |
| Struct (32 KB partial) | `0x18AC` |
| Rows (X) | `BYTE_00ff8641` *(unidentified, raw)* — axis @ `0x098CA` |
| Columns (Z) | `BYTE_00ff8640` *(unidentified, raw)* — axis @ `0x098CD` |
| Output | `BYTE_00ff8642` *(unidentified, raw)* |
| Data | `0x098D0` |

### Decel_Reinstate_Fuel_Factor_Dyn

Injection factor ramp (x/64, 74->64) vs step count after fuel cut-off ends, used for a dynamic reinstatement (tip-in or fast RPM drop at idle).

::: tip Identified from the decompiled program (confidence: high)
FUN_0001cc7e: in reinstatement (84e5&0x40): if DAT_849b>c_A3AA || (RPM_Delta>c_A3A9 && idle) || 84e5&8 -> DAT_84e8=lookup(0A3BA)[84e7], ramp ends at c_A3AC; FUN_0001c346 multiplies injection by 84e8>>6 (0 = cut).
:::

| | |
|---|---|
| Type | Byte 2D, 16 × 1 |
| Struct (ROM) | `0x0A3BA` |
| Struct (32 KB partial) | `0x23AA` |
| Input | **Decel_Reinstate_Step_Counter** · raw — axis @ `0x0A3C4` |
| Output | **Decel_Reinstate_Fuel_Factor_Dyn** · raw |
| Data | `0x0A3D4` |
| Used by | `FUN_1CC7E` |

### Decel_Reinstate_Fuel_Factor

Injection factor ramp (x/64, 60->64) vs step count after fuel cut-off ends, normal (soft) reinstatement.

::: tip Identified from the decompiled program (confidence: high)
FUN_0001cc7e else-branch: DAT_84e8=lookup(0A3E4), ramp length c_A3AB.
:::

| | |
|---|---|
| Type | Byte 2D, 16 × 1 |
| Struct (ROM) | `0x0A3E4` |
| Struct (32 KB partial) | `0x23D4` |
| Input | **Decel_Reinstate_Step_Counter** · raw — axis @ `0x0A3EE` |
| Output | **Decel_Reinstate_Fuel_Factor** · raw |
| Data | `0x0A3FE` |
| Used by | `FUN_1CC7E` |

### Decel_Cut_Load_Threshold

Load threshold vs RPM below which overrun fuel cut-off may be entered (or with the idle switch). Cut-off ends if load rises above it + c_A3A8.

::: tip Identified from the decompiled program (confidence: high)
FUN_0001c80a: entry if (load < v_BYTE_84de || idle) && RPM > 84eb && 84ed&0x20; exit if RPM<84e9 || (!idle && load > c_A3A8+84de).
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x0A40E` |
| Struct (32 KB partial) | `0x23FE` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A418` |
| Output | **Decel_Cut_Load_Threshold** · raw |
| Data | `0x0A41C` |
| Used by | `FUN_1CD5E` |

### Decel_Cut_Resume_RPM_Coolant

Fuel cut-off reinstatement RPM vs coolant temperature (100/45/40/28 x40 = 4000..1120 rpm). The entry RPM is this + c_A3B1 + hysteresis.

::: tip Identified from the decompiled program (confidence: high)
FUN_0001c80a: DAT_84e9 = v_BYTE_84dc (+84dd); exit when RPM < 84e9; entry needs RPM > 84e9+c_A3B1+84ec.
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x0A420` |
| Struct (32 KB partial) | `0x2410` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x0A42A` |
| Output | **Decel_Cut_Resume_RPM_Coolant** · raw |
| Data | `0x0A42E` |
| Used by | `FUN_1CD5E` |

### Decel_Cut_Resume_RPM_Delta

Add-on to the fuel cut-off resume RPM vs RPM drop rate (0..15 x40 rpm). Applied only when DAT_8359==0xFF.

::: tip Identified from the decompiled program (confidence: medium)
FUN_0001c80a: if DAT_8359==-1 then 84e9 = 84dd+84dc. The meaning of the 8359 condition is not identified.
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x0A432` |
| Struct (32 KB partial) | `0x2422` |
| Input | **Engine_RPM_Delta** [RPM] · x × 40 — axis @ `0x0A43C` |
| Output | **Decel_Cut_Resume_RPM_Delta** · raw |
| Data | `0x0A440` |
| Used by | `FUN_1CD5E` |

### Decel_Reinstate_Ignition_Retard

Retard from idle ignition used as the starting ignition angle when fuel is reinstated after overrun cut-off (vs RPM, 9..27 x0.75 deg).

::: tip Identified from the decompiled program (confidence: high)
FUN_0001cd5e: DAT_84f2 = max(0, v_Ignition_Idle - v_BYTE_84e2); FUN_00017314: if c_85C9 && 84e5&1 (just reinstated) DAT_8418=DAT_84f2, then ramped by FUN_00015e00.
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x0A456` |
| Struct (32 KB partial) | `0x2446` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A460` |
| Output | **Decel_Reinstate_Ignition_Retard** · raw |
| Data | `0x0A464` |
| Used by | `FUN_1CD5E` |
