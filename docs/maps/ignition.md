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

### Knock_TipIn_Throttle_Rate_Threshold

RPM-dependent throttle-opening-rate threshold. When DAT_849b (dTPS/dt) exceeds it, the tip-in transient is detected (dynamic knock mode plus transient ignition retard).

::: tip Identified from the decompiled program (confidence: high)
FUN_00015cba: if !cranking && v_BYTE_840e < DAT_849b && throttle < c_9D77 && no decel cut -> DAT_840d|=3, DAT_840c=840f (retard), DAT_8413=8411 (hold). DAT_849b is set in FUN_000182c8 as the clamped positive throttle delta.
:::

| | |
|---|---|
| Type | Byte 2D, 16 × 1 |
| Struct (ROM) | `0x09D78` |
| Struct (32 KB partial) | `0x1D68` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09D82` |
| Output | **Knock_TipIn_Throttle_Rate_Threshold** · raw |
| Data | `0x09D92` |
| Used by | `FUN_15DC6` |

### Knock_TipIn_Ignition_Retard_IAT

Ignition retard applied during and after a tip-in transient, vs intake air temp (8..21 counts = 6..15.75 deg).

::: tip Identified from the decompiled program (confidence: high)
FUN_00015cba: DAT_840c=v_BYTE_840f; FUN_00017314: ignition = ... - DAT_840c; FUN_00015d88 clears 840c when the hold time expires.
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x09DA2` |
| Struct (32 KB partial) | `0x1D92` |
| Input | **Engine_IAT** [°C] · x × 0.75 − 48 — axis @ `0x09DAC` |
| Output | **Knock_TipIn_Ignition_Retard** · raw |
| Data | `0x09DB0` |
| Used by | `FUN_15DC6` |

### Knock_TipIn_Hold_Time

Hold-off counter loaded at the start of a tip-in transient (RPM-dependent, 4..12). It keeps the dynamic knock mode and the transient retard active after the trigger ends.

::: tip Identified from the decompiled program (confidence: high)
FUN_00015cba: on first detection (840d bit1 clear) DAT_8413=v_BYTE_8411; FUN_00015d88 decrements 8413 and, at 0, clears 840d bits and DAT_840c.
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x09DB4` |
| Struct (32 KB partial) | `0x1DA4` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09DBE` |
| Output | **Knock_TipIn_Hold_Time** · raw |
| Data | `0x09DC2` |
| Used by | `FUN_15DC6` |

### Knock_RPM_Dynamic_Hold_Time

Hold-off counter (RPM-dependent, 4..25) loaded when a fast RPM rise is detected. It keeps the dynamic knock-detection mode (840d bits 2/3) active.

::: tip Identified from the decompiled program (confidence: high)
FUN_00015d3a: if v_Engine_RPM_Delta > v_BYTE_8410 && no tip-in -> DAT_840d|=0xC, DAT_8413=v_BYTE_8412; decremented in FUN_00015d88.
:::

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x09DC6` |
| Struct (32 KB partial) | `0x1DB6` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09DD0` |
| Output | **Knock_RPM_Dynamic_Hold_Time** · raw |
| Data | `0x09DD4` |
| Used by | `FUN_15DC6` |

### Knock_RPM_Dynamic_Threshold

RPM-gradient threshold vs RPM. A larger v_Engine_RPM_Delta switches knock control into dynamic mode (detection-threshold factor c_9DF9, faster reference adaptation 0A37C).

::: tip Identified from the decompiled program (confidence: high)
FUN_00015d3a: v_BYTE_8410 < v_Engine_RPM_Delta -> 840d|=0xC; FUN_0001f74c uses 840d&8 to select c_9DF9 and v_BYTE_8408.
:::

| | |
|---|---|
| Type | Byte 2D, 5 × 1 |
| Struct (ROM) | `0x09DD8` |
| Struct (32 KB partial) | `0x1DC8` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09DE2` |
| Output | **Knock_RPM_Dynamic_Threshold** · raw |
| Data | `0x09DE7` |
| Used by | `FUN_15DC6` |

### Knock_IC_Config_RPM

4-bit knock-IC setting vs RPM (step lookup: 11/2/4). Written to SIM port E bits 2..5 (0xFFFA11) on every knock-window event; probably the knock IC's integrator time-constant or filter select.

::: tip Identified from the decompiled program (confidence: low)
FUN_0001f460: DAT_fffa11 = (fffa11&0xC3) | v_BYTE_83b0<<2; FUN_00020472 init 83b0=0x0B. The exact HIP9010-style meaning of the 4 bits is not proven.
:::

| | |
|---|---|
| Type | Byte 2D, 3 × 1 |
| Struct (ROM) | `0x09E0C` |
| Struct (32 KB partial) | `0x1DFC` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09E16` |
| Output | **Knock_IC_Config** · raw |
| Data | `0x09E19` |
| Used by | `FUN_200D8` |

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

### Knock_Window_Start

Knock measurement window start angle vs RPM. The TPU angle is 83a4*0x20+0x1400; the window end is start + length (v_Engine_Ignition_Closed*0x20).

::: tip Identified from the decompiled program (confidence: high)
FUN_0001f460: uVar11=v_BYTE_83a4*0x20+0x1400; DAT_ffffa0=uVar11; DAT_ffffa4=uVar11+v_Engine_Ignition_Closed*0x20; FUN_00018530(10,3). Init 0x15 in FUN_00020472.
:::

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x09F54` |
| Struct (32 KB partial) | `0x1F44` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09F5E` |
| Output | **Knock_Window_Start** · raw |
| Data | `0x09F66` |
| Used by | `FUN_200D8` |

### Knock_Window_Length

::: tip Identified from the decompiled program (confidence: high)
Its only consumers are knock code. FUN_0001f460: window end DAT_ffffa4 = start(83a4*0x20+0x1400) + v_Engine_Ignition_Closed*0x20; the knock self-test normalises by it (83f4 = RPM*(sig-ref)/83a5). FUN_00020472 inits it to 0x38 together with the other knock params. It is not used in the ignition calculation (FUN_00015f8a/FUN_00017314). Review: FUN_0001f460: ffffa4 = start(83a4*0x20+0x1400) + 83a5*0x20; also normaliser in knock self-test (83f4). Not in ignition sum FUN_00017314. Data 49..68 x0.75 deg = ~37..51 deg CA window.
:::

*Previously named `Ignition_Closed_Throttle` (corrected).*

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x09F6E` |
| Struct (32 KB partial) | `0x1F5E` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09F78` |
| Output | **Engine_Ignition_Closed** [°] · x × 0.75 − 22.5 |
| Data | `0x09F80` |
| Used by | `FUN_200D8` |

### Knock_Retard_Recovery_Count

Number of knock-free combustions (vs RPM, 14..78) before a cylinder's knock retard is reduced by one step (normal mode).

::: tip Identified from the decompiled program (confidence: high)
FUN_0001f74c: if no knock on the cylinder, counter 83dc[cyl]++; when >= v_BYTE_83a6 (83a7 in dynamic/cell-change) retard[cyl]-- and the counter resets.
:::

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x09F88` |
| Struct (32 KB partial) | `0x1F78` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09F92` |
| Output | **Knock_Retard_Recovery_Count** · raw |
| Data | `0x09F9A` |
| Used by | `FUN_200D8` |

### Knock_Retard_Recovery_Count_Dyn

Knock-free combustion count before retard decay, used in dynamic mode (tip-in, 840d&2) or right after an adaptation-cell change (83bf&0x20).

::: tip Identified from the decompiled program (confidence: high)
FUN_0001f74c: bVar7=v_BYTE_83a7; if (840d&2)==0 && (83bf&0x20)==0 then bVar7=v_BYTE_83a6.
:::

| | |
|---|---|
| Type | Byte 2D, 10 × 1 |
| Struct (ROM) | `0x09FA2` |
| Struct (32 KB partial) | `0x1F92` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09FAC` |
| Output | **Knock_Retard_Recovery_Count_Dyn** · raw |
| Data | `0x09FB6` |
| Used by | `FUN_200D8` |

### Knock_Retard_Step

Ignition retard added to a cylinder per detected knock event, vs RPM (3..5 counts of 0.75 deg).

::: tip Identified from the decompiled program (confidence: high)
FUN_0001f74c: on knock detection abStack_a[cyl] += v_BYTE_83a8, limited to 83a9/83bd; the retard is subtracted from the per-cylinder angle in FUN_00017314.
:::

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x09FC0` |
| Struct (32 KB partial) | `0x1FB0` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09FCA` |
| Output | **Knock_Retard_Step** · raw |
| Data | `0x09FD2` |
| Used by | `FUN_200D8` |

### Knock_Retard_Max

Maximum per-cylinder knock retard vs RPM (34..21 counts = 25.5..15.75 deg), normal case.

::: tip Identified from the decompiled program (confidence: high)
FUN_0001f74c: limit = v_BYTE_83a9 unless (96a4&0x300000)||(96a8&1), then 83bd; if retard>limit then retard=limit.
:::

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x09FDA` |
| Struct (32 KB partial) | `0x1FCA` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09FE4` |
| Output | **Knock_Retard_Max** · raw |
| Data | `0x09FEC` |
| Used by | `FUN_200D8` |

### Knock_Retard_Max_Sensor_Fault

Alternate (larger) maximum knock retard vs RPM. Used when substitute-value/fault flags in 96a4 (0x200000 = IAT substitute, as in FUN_00015f8a, or 0x100000) or 96a8 bit0 are set.

::: tip Identified from the decompiled program (confidence: medium)
FUN_0001f74c: bVar7=v_BYTE_83bd; if !(96a4&0x200000)&&!(96a4&0x100000)&&!(96a8&1) bVar7=v_BYTE_83a9. The meaning of the flags is inferred from the IAT substitution in FUN_00015f8a.
:::

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x09FF4` |
| Struct (32 KB partial) | `0x1FE4` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09FFE` |
| Output | **Knock_Retard_Max_Sensor_Fault** · raw |
| Data | `0x0A006` |
| Used by | `FUN_200D8` |

### Knock_Control_Load_Min

Minimum load vs RPM for active knock control. It is also the lower load boundary of the knock-adaptation cell grid and the load below which the knock-fault safety mode (83c0 bit7) is released.

::: tip Identified from the decompiled program (confidence: high)
FUN_0001f74c: closed-loop knock control only if coolant>=c_9DEE && load >= v_BYTE_83b0._2_1_ (=83b2) && RPM_Word>=c_9DFA, otherwise retards are zeroed; FUN_000200d8: if load < 83b2 then 83c0&=0x7F.
:::

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x0A038` |
| Struct (32 KB partial) | `0x2028` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A042` |
| Output | **Knock_Control_Load_Min** · raw |
| Data | `0x0A04A` |
| Used by | `FUN_200D8` |

### Knock_Adapt_Load_Breakpoint1

First load breakpoint (vs RPM) of the 3x5 knock-adaptation cell grid (ff97b0, 4 cylinders per cell).

::: tip Identified from the decompiled program (confidence: high)
FUN_0001f74c: loop from &83b0+3 (83b3,83b4): while (*p - hyst) < load row+=0x10; cell=col+row*5; the learned retard is stored in DAT_ff97b0[cyl+cell*4].
:::

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x0A052` |
| Struct (32 KB partial) | `0x2042` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A05C` |
| Output | **Knock_Adapt_Load_Breakpoint1** · raw |
| Data | `0x0A064` |
| Used by | `FUN_200D8` |

### Knock_Adapt_Load_Breakpoint2

Second load breakpoint (vs RPM) of the knock-adaptation cell grid.

::: tip Identified from the decompiled program (confidence: high)
Same loop as 0A052 in FUN_0001f74c (83b4 = second entry).
:::

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x0A06C` |
| Struct (32 KB partial) | `0x205C` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A076` |
| Output | **Knock_Adapt_Load_Breakpoint2** · raw |
| Data | `0x0A07E` |
| Used by | `FUN_200D8` |

### Knock_Sensor_Diag_Noise_Max

Upper limit (vs RPM) of the knock-sensor background-noise reference. Above it the knock sensor 1/2 DTC is reported as 'signal too high'.

::: tip Identified from the decompiled program (confidence: high)
FUN_0001f74c diag: if (83b8<<gain) < ref>>5 -> 83e5 bit0/bit2 -> FUN_000254ce(0x25/0x26,1,1) (DTC 0x25/0x26 = Klopfsensor 1/2). 254 at the axis ends = disabled.
:::

| | |
|---|---|
| Type | Byte 2D, 12 × 1 |
| Struct (ROM) | `0x0A086` |
| Struct (32 KB partial) | `0x2076` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A090` |
| Output | **Knock_Sensor_Diag_Noise_Max** · raw |
| Data | `0x0A09C` |
| Used by | `FUN_200D8` |

### Knock_Sensor_Diag_Signal_Min

Lower limit (vs RPM) of the knock integrator signal. Below it the knock sensor 1/2 DTC is reported as 'signal too low / open'.

::: tip Identified from the decompiled program (confidence: high)
FUN_0001f74c: if signal*0x20 < (83b9<<gain) -> 83e5 bit1/bit3 -> FUN_000254ce(0x25/0x26,2,4). Enabled above c_9DFE RPM and c_9DFC coolant.
:::

| | |
|---|---|
| Type | Byte 2D, 12 × 1 |
| Struct (ROM) | `0x0A0A8` |
| Struct (32 KB partial) | `0x2098` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A0B2` |
| Output | **Knock_Sensor_Diag_Signal_Min** · raw |
| Data | `0x0A0BE` |
| Used by | `FUN_200D8` |

### Knock_Noise_Level_Band1

Lowest noise-reference band limit (vs RPM). Selects the knock detection threshold factor c_9DF5 (reference <= this) or the next band.

::: tip Identified from the decompiled program (confidence: high)
FUN_0001f74c: ref=(83ea[cyl]>>5)>>gain; if ref<=83ba f=c_9DF5; elif <=83bb f=c_9DF6; elif <=83bc f=c_9DF7; else c_9DF8; threshold = Knock_cyl*f>>7.
:::

| | |
|---|---|
| Type | Byte 2D, 16 × 1 |
| Struct (ROM) | `0x0A0CA` |
| Struct (32 KB partial) | `0x20BA` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A0D4` |
| Output | **Knock_Noise_Level_Band1** · raw |
| Data | `0x0A0E4` |
| Used by | `FUN_200D8` |

### Knock_Noise_Level_Band2

Second noise-reference band limit (vs RPM) for selecting the knock threshold factor (c_9DF6 vs c_9DF7).

::: tip Identified from the decompiled program (confidence: high)
FUN_0001f74c, same cascade as 0A0CA.
:::

| | |
|---|---|
| Type | Byte 2D, 16 × 1 |
| Struct (ROM) | `0x0A0F4` |
| Struct (32 KB partial) | `0x20E4` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A0FE` |
| Output | **Knock_Noise_Level_Band2** · raw |
| Data | `0x0A10E` |
| Used by | `FUN_200D8` |

### Knock_Noise_Level_Band3

Third noise-reference band limit (vs RPM). Above it the lowest threshold factor c_9DF8 is used.

::: tip Identified from the decompiled program (confidence: high)
FUN_0001f74c, same cascade as 0A0CA.
:::

| | |
|---|---|
| Type | Byte 2D, 16 × 1 |
| Struct (ROM) | `0x0A11E` |
| Struct (32 KB partial) | `0x210E` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A128` |
| Output | **Knock_Noise_Level_Band3** · raw |
| Data | `0x0A138` |
| Used by | `FUN_200D8` |

### Knock_Retard_Max_Above_Mean

Maximum amount a single cylinder's knock retard may exceed the mean retard of the healthy cylinders (vs RPM, 8..12 counts).

::: tip Identified from the decompiled program (confidence: high)
FUN_0001f74c: DAT_8407=mean(retard[cyl] where 8280[..]&0x8000==0); if retard[cyl] > 83be+8407 then retard[cyl]=83be+8407.
:::

| | |
|---|---|
| Type | Byte 2D, 12 × 1 |
| Struct (ROM) | `0x0A148` |
| Struct (32 KB partial) | `0x2138` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A152` |
| Output | **Knock_Retard_Max_Above_Mean** · raw |
| Data | `0x0A15E` |
| Used by | `FUN_200D8` |

### Knock_Safety_Retard_Temp_Factor

Temperature factor (coolant x IAT) for the uniform safety retard applied when knock control is faulty or disabled. It is zero at normal temperatures and grows when hot.

::: tip Identified from the decompiled program (confidence: high)
FUN_000200d8: DAT_83c8=(map0A16A*map0A19A+2)>>9; FUN_00017314: if 83c0&0x80 (knock DTC 0x25/0x26/0x2A flags or forced) every cylinder uses 83c8 instead of its own knock retard.
:::

| | |
|---|---|
| Type | Byte 3D, 4 × 6 |
| Struct (ROM) | `0x0A16A` |
| Struct (32 KB partial) | `0x215A` |
| Rows (X) | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x0A178` |
| Columns (Z) | **Engine_IAT** [°C] · x × 0.75 − 48 — axis @ `0x0A17C` |
| Output | **Knock_Safety_Retard_Temp_Factor** · raw |
| Data | `0x0A182` |
| Used by | `FUN_200D8` |

### Knock_Safety_Retard_Base

Base safety ignition retard (RPM x Load) used when knock control is in fault/safety mode. Multiplied by the temperature factor 0A16A.

::: tip Identified from the decompiled program (confidence: high)
FUN_000200d8 product into DAT_83c8, consumed in FUN_00017314 as the per-cylinder retard when DAT_83c0&0x80. 83c0 bit7 is set when 83c0&0x1F (knock sensor/self-test faults) or 8276&1.
:::

| | |
|---|---|
| Type | Byte 3D, 16 × 7 |
| Struct (ROM) | `0x0A19A` |
| Struct (32 KB partial) | `0x218A` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A1A8` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x0A1B8` |
| Output | **Knock_Safety_Retard_Base** · raw |
| Data | `0x0A1BF` |
| Used by | `FUN_200D8` |

### Knock_Reference_Adapt_Rate_Dyn

Adaptation step of the per-cylinder knock background-noise reference (move_toward rate) in dynamic mode (tip-in or RPM gradient).

::: tip Identified from the decompiled program (confidence: high)
FUN_0001f74c: uVar1=(840d&2||840d&8)?v_BYTE_8408:v_BYTE_8409; ref=move_toward(sample,ref,uVar1). Init 0x40.
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x0A37C` |
| Struct (32 KB partial) | `0x236C` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A386` |
| Output | **Knock_Reference_Adapt_Rate_Dyn** · raw |
| Data | `0x0A38C` |
| Used by | `FUN_200D8` |

### Knock_Reference_Adapt_Rate

Adaptation step of the per-cylinder knock noise reference in steady-state operation.

::: tip Identified from the decompiled program (confidence: high)
FUN_0001f74c, see 0A37C (v_BYTE_8409, init 0x10).
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x0A392` |
| Struct (32 KB partial) | `0x2382` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A39C` |
| Output | **Knock_Reference_Adapt_Rate** · raw |
| Data | `0x0A3A2` |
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
