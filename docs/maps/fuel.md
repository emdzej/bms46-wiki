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

### Injection_Timing_Idle_Coolant

Injection target on Idle indexed by Engine_Coolant_Temp, for some reason hard coded on every firmware

::: tip Identified from the decompiled program (confidence: high)
Same path in FUN_0001c052 (idle branch): injection phase angle, not quantity. Review: FUN_0001c052 idle branch: v_Injection_Target = lookup(93E2) -> clamp -> c_9390 + offset -> FUN_00019f96 TPU angle; never multiplies fuel.
:::

*Previously named `Injection_Idle_Coolant` (corrected).*

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x093E2` |
| Struct (32 KB partial) | `0x13D2` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x093EC` |
| Output | **Injection_Target** [ms] · x − 128 |
| Data | `0x093F2` |
| Used by | `FUN_1C052` |

### Injection_Timing_Coolant

Injection correction indexed by Engine_Coolant_Temp

::: tip Identified from the decompiled program (confidence: high)
FUN_0001c052: its value is summed with map 9568 into v_Injection_Target, clamped +-0x2F, added to c_9390 and sent via FUN_00019f96 as TPU angle to injector channels 6-9; it does not scale fuel quantity. Review: FUN_0001c052: 93F8 + 9568 + 0x80 -> 84b8 (+-0x2F) -> 84b4 = c_9390 + 84b8 -> FUN_00019f96 angle for ch 6-9.
:::

*Previously named `Injection_Cold_Enrichment` (corrected).*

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

### Injection_Timing_Base

Base injection phase-angle offset vs RPM x load (signed, -128 offset, +17..-35 units of ~3 deg CA), added to the coolant offset and c_9390 to give the injector TPU angle.

::: tip Identified from the decompiled program (confidence: medium)
FUN_0001c052 (running, off-idle): v_Injection_Target = Cold(CLT) + map9568 + 0x80; offset clamped +-0x2F; DAT_00ff84b4 = c_9390 + offset; FUN_00019f96(angle, ch 6..9, 0) writes it as a TPU angle (x0x80 counts, mod 0x7800=720 deg) for injector channels 6-9.
:::

| | |
|---|---|
| Type | Byte 3D, 8 × 8 |
| Struct (ROM) | `0x09568` |
| Struct (32 KB partial) | `0x1558` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09576` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x0957E` |
| Output | **Injection_Target** [ms] · x − 128 |
| Data | `0x09586` |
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

### Injection_Transient_Load_Film

Non-linear transform of Engine_Load (0..175 -> 0..99) into wall-film base quantity; its per-cycle change drives the transient (wall-film) fuel compensation. Return value used (output RAM var ff883e itself never read).

::: tip Identified from the decompiled program (confidence: medium)
FUN_0002414a: 'bVar6 = lookup2D_byte(&map_09600); iVar3 = bVar6 - prev(ff8823)'; iVar3 multiplied by accel/decel gains -> film states ff8830/ff8834 -> fuel factor ff884a (0x100 = 1.0) = (ff8382 + film correction)/ff8382.
:::

| | |
|---|---|
| Type | Byte 2D, 17 × 1 |
| Struct (ROM) | `0x09600` |
| Struct (32 KB partial) | `0x15F0` |
| Input | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x0960A` |
| Output | `BYTE_00ff883e` *(unidentified, raw)* |
| Data | `0x0961B` |
| Used by | `FUN_2414A` |

### Injection_Transient_Decel_FastFraction

Fraction (x1/256, constant 82 = 32%) of the deceleration film quantity assigned to the fast film state vs RPM.

::: tip Identified from the decompiled program (confidence: medium)
FUN_0002414a @0x24256 (decompiler shows it as DAT_00ff883c; disassembly reads 0xFF883F): D2 = film*ff883f, split as for 0x9642.
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x0962C` |
| Struct (32 KB partial) | `0x161C` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09636` |
| Output | `BYTE_00ff883f` *(unidentified, raw)* |
| Data | `0x0963C` |
| Used by | `FUN_247CC` |

### Injection_Transient_Accel_FastFraction

Fraction (x1/256, 64..90 = 25..35%) of the acceleration film quantity assigned to the fast (quickly decaying) film state vs RPM; rest goes to the slow state.

::: tip Identified from the decompiled program (confidence: medium)
FUN_0002414a @0x24298: D2 = film*ff8840; fast state ff8834 += D2>>4; slow state ff8830 += film*16 - (D2>>4).
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x09642` |
| Struct (32 KB partial) | `0x1632` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0964C` |
| Output | `BYTE_00ff8840` *(unidentified, raw)* |
| Data | `0x09652` |
| Used by | `FUN_247CC` |

### Injection_Transient_Decay_Neg

Per-cycle decay rate (x1/2048) of a negative (lean) slow wall-film state vs coolant temperature.

::: tip Identified from the decompiled program (confidence: medium)
FUN_0002414a @0x2431e: 'ff8826 = -((-state*ff8841 + 0x400) >> 11)' when state < 0; the decay amount is the fuel correction and is subtracted from the state next cycle.
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x09658` |
| Struct (32 KB partial) | `0x1648` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x09662` |
| Output | `BYTE_00ff8841` *(unidentified, raw)* |
| Data | `0x09668` |
| Used by | `FUN_247CC` |

### Injection_Transient_Decay_Pos

Per-cycle decay rate (x1/2048) of a positive (rich) slow wall-film state vs coolant temperature.

::: tip Identified from the decompiled program (confidence: medium)
FUN_0002414a @0x242fe: 'ff8826 = (state*ff8842 + 0x400) >> 11' when state > 0.
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x0966E` |
| Struct (32 KB partial) | `0x165E` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x09678` |
| Output | `BYTE_00ff8842` *(unidentified, raw)* |
| Data | `0x0967E` |
| Used by | `FUN_247CC` |

### Injection_Transient_Accel_Gain

Wall-film compensation gain for load increase (acceleration enrichment) vs RPM x Coolant (large cold, ~5 hot).

::: tip Identified from the decompiled program (confidence: high)
FUN_0002414a @0x24272: if delta(ff837a) > c_9749: film = dLoad * ff8843 * (1 + ff884d/128) (ff884d = after-start boost 0x974A); FUN_000247cc writes ff8843.
:::

| | |
|---|---|
| Type | Byte 3D, 6 × 8 |
| Struct (ROM) | `0x09684` |
| Struct (32 KB partial) | `0x1674` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09692` |
| Columns (Z) | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x09698` |
| Output | `BYTE_00ff8843` *(unidentified, raw)* |
| Data | `0x096A0` |
| Used by | `FUN_247CC` |

### Injection_Transient_Decel_Gain

Wall-film compensation gain for load decrease (deceleration enleanment) vs RPM x Coolant.

::: tip Identified from the decompiled program (confidence: high)
FUN_0002414a @0x24246: if delta(ff837a) < c_9748: film = dLoad * ff8844 * ff883f.
:::

| | |
|---|---|
| Type | Byte 3D, 6 × 8 |
| Struct (ROM) | `0x096D0` |
| Struct (32 KB partial) | `0x16C0` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x096DE` |
| Columns (Z) | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x096E4` |
| Output | `BYTE_00ff8844` *(unidentified, raw)* |
| Data | `0x096EC` |
| Used by | `FUN_247CC` |

### Injection_Async_RPM_Factor

RPM factor of the asynchronous (extra, between-cycle) acceleration injection pulse.

::: tip Identified from the decompiled program (confidence: high)
FUN_00024512: 'ff882a = ff883a * ff8845 * ff8846 * (1+ff884f/128) >> 9'; if ff882a >= c_95EC, FUN_0001c626(cyl, ff882a) fires an extra injector pulse for cylinders inside the crank-angle window (c_95E9..c_95EA). ff883a = accumulated positive change of ff8379.
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x0971C` |
| Struct (32 KB partial) | `0x170C` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09726` |
| Output | `BYTE_00ff8845` *(unidentified, raw)* |
| Data | `0x0972C` |
| Used by | `FUN_247CC` |

### Injection_Async_Coolant_Factor

Coolant factor of the asynchronous acceleration injection pulse (92 cold -> 15 hot).

::: tip Identified from the decompiled program (confidence: high)
FUN_00024512: product ff883a*ff8845*ff8846 (see 0x971C).
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x09732` |
| Struct (32 KB partial) | `0x1722` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x0973C` |
| Output | `BYTE_00ff8846` *(unidentified, raw)* |
| Data | `0x09742` |
| Used by | `FUN_247CC` |

### Injection_Transient_AfterStart_Gain

After-start extra gain for the acceleration wall-film compensation vs coolant (x1/128), initialised at start and decayed afterwards. Output var is v_Dummy_Result but return value is stored in ff884d.

::: tip Identified from the decompiled program (confidence: high)
FUN_000240b2: 'ff884d = lookup2D_byte(&map_0974A)'; FUN_0002414a: film*ff8843*(1+ff884d/128); FUN_00024748 decrements ff884d by ff8851 (~3/64 of initial) after delay ff884e.
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x0974A` |
| Struct (32 KB partial) | `0x173A` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x09754` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x0975A` |
| Used by | `FUN_240B2` |

### Injection_Transient_AfterStart_Delay

Hold time (calls) before the after-start accel-film gain 0x974A starts decaying, vs coolant.

::: tip Identified from the decompiled program (confidence: high)
FUN_000240b2: 'ff884e = lookup2D_byte(&map_09760)'; FUN_00024748: 'if (ff884e == 0) ff884d -= ff8851; else ff884e--'.
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x09760` |
| Struct (32 KB partial) | `0x1750` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x0976A` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x09770` |
| Used by | `FUN_240B2` |

### Injection_Async_AfterStart_Gain

After-start extra gain (x1/128) for the asynchronous acceleration injection pulse vs coolant; decays after delay 0x978C.

::: tip Identified from the decompiled program (confidence: high)
FUN_000240b2: 'ff884f = lookup2D_byte(&map_09776)'; FUN_00024512: amount += amount*ff884f>>7; FUN_00024748 decrements ff884f by ff8852.
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x09776` |
| Struct (32 KB partial) | `0x1766` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x09780` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x09786` |
| Used by | `FUN_240B2` |

### Injection_Async_AfterStart_Delay

Hold time before the after-start async-injection gain 0x9776 starts decaying, vs coolant.

::: tip Identified from the decompiled program (confidence: high)
FUN_000240b2: 'ff8850 = lookup2D_byte(&map_0978C)'; FUN_00024748: 'if (ff8850) ff8850--; else ff884f -= ff8852'.
:::

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x0978C` |
| Struct (32 KB partial) | `0x177C` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x09796` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x0979C` |
| Used by | `FUN_240B2` |

### Injection_Enrich_Ignition_Threshold_WOT

WOT version of the ignition-angle threshold for retard-protection enrichment (vs RPM). Used when the WOT flag is set and RPM > c_917F.

::: tip Identified from the decompiled program (confidence: medium)
FUN_0002034e: bVar6=(byte)83b6-word (=83b7, map 0A28E); if (8498&4)&&RPM>c_917F bVar6=v_BYTE_83b5; enrichment[cyl]=0x80+(bVar6-ign_cyl[8475..8472])*83b6>>6.
:::

| | |
|---|---|
| Type | Byte 2D, 16 × 1 |
| Struct (ROM) | `0x0A00E` |
| Struct (32 KB partial) | `0x1FFE` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A018` |
| Output | **Injection_Enrich_Ignition_Threshold_WOT** · raw |
| Data | `0x0A028` |
| Used by | `FUN_200D8` |

### Injection_Enrich_Ignition_Gain

Gain (vs mean ignition angle and RPM) that turns per-cylinder ignition retard below the threshold into fuel enrichment (component/exhaust-temperature protection). It is larger at retarded angles and higher RPM.

::: tip Identified from the decompiled program (confidence: medium)
FUN_0002034e: uVar2=(thr-ign_cyl)*v_BYTE_83b6(high byte)>>6; 83c4..83c7=min(0x80+uVar2,c_A37A); 83c4..7 are per-cylinder injection factors (x/128) in FUN_0001c346. Enabled only for RPM>c_9E01, no fuel-reinstatement phase, DAT_97ee>c_9DFF<<8 and 83e8==0.
:::

| | |
|---|---|
| Type | Byte 3D, 8 × 8 |
| Struct (ROM) | `0x0A230` |
| Struct (32 KB partial) | `0x2220` |
| Rows (X) | **Ignition_Advance_Mean** [°] · x × 0.75 − 22.5 — axis @ `0x0A23E` |
| Columns (Z) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A246` |
| Output | **Injection_Enrich_Ignition_Gain** · raw |
| Data | `0x0A24E` |
| Used by | `FUN_200D8` |

### Injection_Enrich_Ignition_Threshold

::: tip Identified from the decompiled program (confidence: high)
FUN_0002034e: when a cylinder's final ignition angle (8472..8475) is below this RPMxLoad value, enrichment = (thr-ign)*gain(0A230)/64 is added to the per-cylinder injection factor 83c4..83c7 (0x80 base). The data (0..62 in 0.75 deg/-22.5 scale) looks like an ignition map. Review: FUN_0002034e disasm: D5 = ff83b7 (this map's out) as threshold vs per-cylinder ignition 8472..8475; enrichment into 83c4..c7.
:::

*Previously named `Fallback_Injection` (corrected).*

| | |
|---|---|
| Type | Byte 3D, 16 × 12 |
| Struct (ROM) | `0x0A28E` |
| Struct (32 KB partial) | `0x227E` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A29C` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x0A2AC` |
| Output | **Injection_Enrich_Ignition_Threshold** · raw |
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

### Fuel_Vmax_Limiter_Load_Threshold

::: tip Identified from the decompiled program (confidence: high)
FUN_0001c80a: used only in `else if ((c_A3B7 < v_Vehicle_Speed) && (v_BYTE_00ff84e3 < v_Engine_Load))` with c_A3B7 = 205 km/h. This sets 84ed|=4 and gives injection factor 84ef = map 0A47A, i.e. a top-speed limiter, not overrun cut-off (that is 0A40E/0A420). Review: FUN_0001c80a: used only in 'c_A3B7(205 km/h) < speed && 84e3 < load' -> 84ed|=4, 84f7|=8, ignition retard step 84f0; data 176..125 vs RPM.
:::

*Previously named `Fuel_Cut_Deceleration` (corrected).*

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x0A468` |
| Struct (32 KB partial) | `0x2458` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A472` |
| Output | **Fuel_Vmax_Limiter_Load_Threshold** · raw |
| Data | `0x0A476` |
| Used by | `FUN_1CD5E` |

### Fuel_Vmax_Limiter_Injection_Factor

Stage-1 vehicle-speed-limiter injection factor (x/128, 98 = 0.77), vs TPS voltage (flat here).

::: tip Identified from the decompiled program (confidence: high)
FUN_0001c80a: speed > c_A3B7 (205 km/h) && load > 84e3 -> 84ed|=4 -> DAT_84ef = v_BYTE_84e4; above c_A3B7+c_A3B8 84ef=0. FUN_0001c346: injection *= 84ef>>7, and 84ef==0 cuts cylinders idx 1,2.
:::

| | |
|---|---|
| Type | Byte 2D, 2 × 1 |
| Struct (ROM) | `0x0A47A` |
| Struct (32 KB partial) | `0x246A` |
| Input | **MAF_AirFlow_Byte** · raw — axis @ `0x0A484` |
| Output | **Fuel_Vmax_Limiter_Injection_Factor** · raw |
| Data | `0x0A486` |
| Used by | `FUN_1CD5E` |
