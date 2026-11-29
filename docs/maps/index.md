# Map catalogue

All 239 map structures in the `01119700F000` calibration family, grouped by function.
Every map is a self-describing struct (see [Map structures](/layout/map-structures)); the input and
output RAM variables give the physical scaling. Stock values are intentionally not published —
open your own dump with the [XDF](/tuning/xdf).

| Category | Maps |
|---|---|
| [Ignition & knock](/maps/ignition) | 48 |
| [Injection & fuel](/maps/fuel) | 33 |
| [Air, load & throttle](/maps/air) | 32 |
| [Idle control (ICV)](/maps/idle) | 34 |
| [Lambda control](/maps/lambda) | 15 |
| [DISA / intake](/maps/intake) | 2 |
| [Cooling fan](/maps/cooling) | 3 |
| [Emissions (SAI, EVAP)](/maps/emissions) | 11 |
| [RPM & drivability](/maps/drivability) | 2 |
| [Sensor linearisation](/maps/sensors) | 3 |
| [Other named maps](/maps/other) | 56 |

## All maps

| ROM | Partial | Name | Type | Size | Category |
|---|---|---|---|---|---|
| `0x08164` | `0x0154` | [DISA_Enable](/maps/intake#disa-enable) | Byte 2D | 8×1 | DISA / intake |
| `0x0817E` | `0x016E` | [DISA_Disable](/maps/intake#disa-disable) | Byte 2D | 8×1 | DISA / intake |
| `0x08198` | `0x0188` | [EFAN_Correction_AC](/maps/cooling#efan-correction-ac) | Byte 2D | 10×1 | Cooling fan |
| `0x081B6` | `0x01A6` | [EFAN_Correction_Temp](/maps/cooling#efan-correction-temp) | Byte 2D | 10×1 | Cooling fan |
| `0x081D4` | `0x01C4` | [EFAN_Correction_Speed](/maps/cooling#efan-correction-speed) | Byte 2D | 4×1 | Cooling fan |
| `0x081FE` | `0x01EE` | [Thermostat_PTerm_TempError](/maps/other#thermostat-pterm-temperror) | Byte 2D | 13×1 | Other named maps |
| `0x0823C` | `0x022C` | [Thermostat_HotStart_IPreload](/maps/other#thermostat-hotstart-ipreload) | Byte 2D | 8×1 | Other named maps |
| `0x08260` | `0x0250` | [Throttle_Angle_Max](/maps/air#throttle-angle-max) | Byte 2D | 6×1 | Air, load & throttle |
| `0x0828A` | `0x027A` | [ICV_Correction_AC](/maps/idle#icv-correction-ac) | Byte 3D | 6×5 | Idle control (ICV) |
| `0x082C2` | `0x02B2` | [ICV_Correction_No_AC](/maps/idle#icv-correction-no-ac) | Byte 3D | 4×3 | Idle control (ICV) |
| `0x082E4` | `0x02D4` | [ICV_AC_Correction_Throttle](/maps/idle#icv-ac-correction-throttle) | Byte 3D | 3×4 | Idle control (ICV) |
| `0x08322` | `0x0312` | [Misfire_Detection_RPM_Delta_Max](/maps/other#misfire-detection-rpm-delta-max) | Byte 3D | 4×2 | Other named maps |
| `0x08344` | `0x0334` | [Misfire_Threshold_Coolant_Offset](/maps/other#misfire-threshold-coolant-offset) | Byte 2D | 6×1 | Other named maps |
| `0x0835A` | `0x034A` | [Misfire_Detection_Load_Min](/maps/other#misfire-detection-load-min) | Byte 2D | 4×1 | Other named maps |
| `0x0836C` | `0x035C` | [Misfire_Roughness_Threshold](/maps/other#misfire-roughness-threshold) | Byte 3D | 8×8 | Other named maps |
| `0x083CA` | `0x03BA` | [Misfire_Roughness_Threshold_EGS](/maps/other#misfire-roughness-threshold-egs) | Byte 3D | 8×8 | Other named maps |
| `0x08428` | `0x0418` | [Misfire_Roughness_Mean_Limit](/maps/other#misfire-roughness-mean-limit) | Byte 3D | 8×8 | Other named maps |
| `0x08486` | `0x0476` | [Misfire_Threshold_Unadapted_Offset](/maps/other#misfire-threshold-unadapted-offset) | Byte 2D | 4×1 | Other named maps |
| `0x08498` | `0x0488` | [Misfire_Threshold_Reduction_Factor](/maps/other#misfire-threshold-reduction-factor) | Byte 3D | 4×4 | Other named maps |
| `0x084C8` | `0x04B8` | [Misfire_CatDamage_Weight](/maps/other#misfire-catdamage-weight) | Byte 3D | 4×4 | Other named maps |
| `0x084F4` | `0x04E4` | [Misfire_RoughRoad_Threshold](/maps/other#misfire-roughroad-threshold) | Byte 2D | 4×1 | Other named maps |
| `0x08524` | `0x0514` | [Misfire_CatTemp_Class_Unused](/maps/other#misfire-cattemp-class-unused) | Word 2D | 6×1 | Other named maps |
| `0x0855A` | `0x054A` | [TPS_Temp_Gain](/maps/air#tps-temp-gain) | Byte 2D | 8×1 | Air, load & throttle |
| `0x0858A` | `0x057A` | [Throttle_Angle_Idle](/maps/air#throttle-angle-idle) | Byte 2D | 3×1 | Air, load & throttle |
| `0x0859A` | `0x058A` | [Throttle_Angle_WOT](/maps/air#throttle-angle-wot) | Byte 2D | 6×1 | Air, load & throttle |
| `0x085EE` | `0x05DE` | [Baro_Correction_Throttle_Min](/maps/air#baro-correction-throttle-min) | Byte 2D | 6×1 | Air, load & throttle |
| `0x08604` | `0x05F4` | [Baro_Correction_Throttle_Max](/maps/air#baro-correction-throttle-max) | Byte 2D | 6×1 | Air, load & throttle |
| `0x0861A` | `0x060A` | [Throttle_Correction_IAT](/maps/air#throttle-correction-iat) | Byte 2D | 4×1 | Air, load & throttle |
| `0x0862C` | `0x061C` | [Throttle_Correction_AFR](/maps/air#throttle-correction-afr) | Byte 3D | 6×6 | Air, load & throttle |
| `0x0866A` | `0x065A` | [Throttle_Response_Time](/maps/air#throttle-response-time) | Byte 3D | 6×7 | Air, load & throttle |
| `0x086C0` | `0x06B0` | [ExhTemp_Model_IgnEff_Increase](/maps/other#exhtemp-model-igneff-increase) | Byte 2D | 4×1 | Other named maps |
| `0x086D2` | `0x06C2` | [ExhTemp_Model_Enrich_Decrease](/maps/other#exhtemp-model-enrich-decrease) | Byte 2D | 4×1 | Other named maps |
| `0x086E4` | `0x06D4` | [ExhTemp_Model_Speed_Cooling](/maps/other#exhtemp-model-speed-cooling) | Byte 2D | 4×1 | Other named maps |
| `0x086F6` | `0x06E6` | [ExhTemp_Model_Rate](/maps/other#exhtemp-model-rate) | Byte 2D | 4×1 | Other named maps |
| `0x08708` | `0x06F8` | [ExhTemp_Model_Base](/maps/other#exhtemp-model-base) | Byte 3D | 4×7 | Other named maps |
| `0x0873E` | `0x072E` | [CatTemp_Model_Rate](/maps/other#cattemp-model-rate) | Byte 2D | 4×1 | Other named maps |
| `0x08750` | `0x0740` | [CatTemp_Model_Exotherm_Enrich](/maps/other#cattemp-model-exotherm-enrich) | Byte 2D | 4×1 | Other named maps |
| `0x08762` | `0x0752` | [CatTemp_Model_Exotherm_IgnEff](/maps/other#cattemp-model-exotherm-igneff) | Byte 2D | 4×1 | Other named maps |
| `0x08774` | `0x0764` | [ExhTemp_Model_Overrun](/maps/other#exhtemp-model-overrun) | Byte 2D | 4×1 | Other named maps |
| `0x08786` | `0x0776` | [Lambda1](/maps/lambda#lambda1) | Byte 3D | 6×8 | Lambda control |
| `0x087D2` | `0x07C2` | [Lambda2](/maps/lambda#lambda2) | Byte 3D | 6×8 | Lambda control |
| `0x0882E` | `0x081E` | [ICV_Correction_AFR](/maps/idle#icv-correction-afr) | Word 2D | 18×1 | Idle control (ICV) |
| `0x08880` | `0x0870` | [ICV_Correction_Voltage](/maps/idle#icv-correction-voltage) | Byte 2D | 5×1 | Idle control (ICV) |
| `0x088A0` | `0x0890` | [ICV_CatHeat_Min_Duty](/maps/idle#icv-catheat-min-duty) | Byte 2D | 6×1 | Idle control (ICV) |
| `0x088B6` | `0x08A6` | [ICV_Neutral_Min_Duty](/maps/idle#icv-neutral-min-duty) | Byte 2D | 4×1 | Idle control (ICV) |
| `0x088C8` | `0x08B8` | [ICV_Base_Duty](/maps/idle#icv-base-duty) | Byte 2D | 4×1 | Idle control (ICV) |
| `0x088DA` | `0x08CA` | [ICV_InGear_Duty](/maps/idle#icv-ingear-duty) | Byte 2D | 4×1 | Idle control (ICV) |
| `0x088EC` | `0x08DC` | [ICV_InGear_AC_Duty](/maps/idle#icv-ingear-ac-duty) | Byte 2D | 4×1 | Idle control (ICV) |
| `0x088FE` | `0x08EE` | [ICV_RPM_Slew_Rate](/maps/idle#icv-rpm-slew-rate) | Byte 2D | 4×1 | Idle control (ICV) |
| `0x08914` | `0x0904` | [ICV_Crank_Max_RPM](/maps/idle#icv-crank-max-rpm) | Byte 2D | 6×1 | Idle control (ICV) |
| `0x0892A` | `0x091A` | [ICV_Crank_Coolant](/maps/idle#icv-crank-coolant) | Byte 2D | 6×1 | Idle control (ICV) |
| `0x08940` | `0x0930` | [ICV_Crank_RPM](/maps/idle#icv-crank-rpm) | Byte 2D | 3×1 | Idle control (ICV) |
| `0x08950` | `0x0940` | [ICV_Cutoff_Duty](/maps/idle#icv-cutoff-duty) | Byte 3D | 4×6 | Idle control (ICV) |
| `0x08980` | `0x0970` | [ICV_Warm](/maps/idle#icv-warm) | Byte 3D | 6×7 | Idle control (ICV) |
| `0x089C6` | `0x09B6` | [ICV_Correction_Speed](/maps/idle#icv-correction-speed) | Byte 2D | 5×1 | Idle control (ICV) |
| `0x089DA` | `0x09CA` | [ICV_CatHeat_Retard_Duty](/maps/idle#icv-catheat-retard-duty) | Byte 2D | 8×1 | Idle control (ICV) |
| `0x089FC` | `0x09EC` | [ICV_Gear_Duty_Base](/maps/idle#icv-gear-duty-base) | Byte 2D | 7×1 | Idle control (ICV) |
| `0x08A14` | `0x0A04` | [ICV_Gear_Slew_Neutral](/maps/idle#icv-gear-slew-neutral) | Byte 2D | 6×1 | Idle control (ICV) |
| `0x08A2A` | `0x0A1A` | [ICV_Gear_Slew_InGear](/maps/idle#icv-gear-slew-ingear) | Byte 2D | 6×1 | Idle control (ICV) |
| `0x08A40` | `0x0A30` | [ICV_EFAN_Duty](/maps/idle#icv-efan-duty) | Byte 2D | 4×1 | Idle control (ICV) |
| `0x08A62` | `0x0A52` | [ICV_Base_PGain](/maps/idle#icv-base-pgain) | Word 2D | 4×1 | Idle control (ICV) |
| `0x08A7C` | `0x0A6C` | [ICV_Base_IGain_StepUp](/maps/idle#icv-base-igain-stepup) | Word 2D | 4×1 | Idle control (ICV) |
| `0x08A96` | `0x0A86` | [ICV_Base_IGain_StepDown](/maps/idle#icv-base-igain-stepdown) | Word 2D | 4×1 | Idle control (ICV) |
| `0x08AB0` | `0x0AA0` | [ICV_Base_DGain_Falling](/maps/idle#icv-base-dgain-falling) | Byte 2D | 4×1 | Idle control (ICV) |
| `0x08AC2` | `0x0AB2` | [ICV_Base_DGain_Rising](/maps/idle#icv-base-dgain-rising) | Byte 2D | 4×1 | Idle control (ICV) |
| `0x08AD4` | `0x0AC4` | [ICV_Overrun_Min_Load](/maps/idle#icv-overrun-min-load) | Byte 2D | 4×1 | Idle control (ICV) |
| `0x08AE6` | `0x0AD6` | [ICV_Crank_HoldOff_Time](/maps/idle#icv-crank-holdoff-time) | Byte 2D | 4×1 | Idle control (ICV) |
| `0x08B0C` | `0x0AFC` | [ICV_PostCrank_HoldOff_Time](/maps/idle#icv-postcrank-holdoff-time) | Byte 2D | 6×1 | Idle control (ICV) |
| `0x08B22` | `0x0B12` | [Ignition_Idle_Trim_Rising](/maps/ignition#ignition-idle-trim-rising) | Byte 2D | 4×1 | Ignition & knock |
| `0x08B34` | `0x0B24` | [Ignition_Idle_Trim_Falling](/maps/ignition#ignition-idle-trim-falling) | Byte 2D | 4×1 | Ignition & knock |
| `0x08B4A` | `0x0B3A` | [ICV_Added_Min_Duty](/maps/idle#icv-added-min-duty) | Byte 2D | 6×1 | Idle control (ICV) |
| `0x08B60` | `0x0B50` | [ICV_IdlePulse_Duty_Ramp](/maps/idle#icv-idlepulse-duty-ramp) | Byte 2D | 6×1 | Idle control (ICV) |
| `0x08B76` | `0x0B66` | [ICV_IdlePulse_Ignition_Duty](/maps/idle#icv-idlepulse-ignition-duty) | Byte 2D | 6×1 | Idle control (ICV) |
| `0x08B92` | `0x0B82` | [Lambda1_Heating](/maps/lambda#lambda1-heating) | Byte 2D | 4×1 | Lambda control |
| `0x08BA4` | `0x0B94` | [Lambda2_Heating](/maps/lambda#lambda2-heating) | Byte 2D | 4×1 | Lambda control |
| `0x08BCC` | `0x0BBC` | [Start_Crank_Fuel_Coolant](/maps/other#start-crank-fuel-coolant) | Byte 2D | 6×1 | Other named maps |
| `0x08BE2` | `0x0BD2` | [Start_Crank_Fuel_RPM_Factor](/maps/other#start-crank-fuel-rpm-factor) | Byte 2D | 2×1 | Other named maps |
| `0x08BF0` | `0x0BE0` | [Start_Crank_Fuel_Time_Factor](/maps/other#start-crank-fuel-time-factor) | Byte 2D | 2×1 | Other named maps |
| `0x08BFE` | `0x0BEE` | [Start_Crank_Detect_RPM](/maps/other#start-crank-detect-rpm) | Byte 2D | 2×1 | Other named maps |
| `0x08C0C` | `0x0BFC` | [Crank_End_RPM_Threshold](/maps/fuel#crank-end-rpm-threshold) | Byte 2D | 6×1 | Injection & fuel |
| `0x08C22` | `0x0C12` | [Start_Crank_Fuel_Restart_Factor](/maps/other#start-crank-fuel-restart-factor) | Byte 2D | 4×1 | Other named maps |
| `0x08C34` | `0x0C24` | [Start_AfterStart_Enrich_Restart_Factor](/maps/other#start-afterstart-enrich-restart-factor) | Byte 2D | 4×1 | Other named maps |
| `0x08C4A` | `0x0C3A` | [Manifold_Drying_Delay](/maps/fuel#manifold-drying-delay) | Byte 2D | 4×1 | Injection & fuel |
| `0x08C5C` | `0x0C4C` | [Start_AfterStart_Enrich_Coolant](/maps/other#start-afterstart-enrich-coolant) | Byte 2D | 6×1 | Other named maps |
| `0x08C72` | `0x0C62` | [Start_AfterStart_Decay_Rate](/maps/other#start-afterstart-decay-rate) | Byte 3D | 4×4 | Other named maps |
| `0x08C98` | `0x0C88` | [Start_AfterStart_Enrich_RPM_Load](/maps/other#start-afterstart-enrich-rpm-load) | Byte 3D | 6×6 | Other named maps |
| `0x08CD8` | `0x0CC8` | [Warmup_Enrich_Idle_Load](/maps/other#warmup-enrich-idle-load) | Byte 2D | 2×1 | Other named maps |
| `0x08CE6` | `0x0CD6` | [Warmup_Enrich_Coolant_Phase1](/maps/other#warmup-enrich-coolant-phase1) | Byte 2D | 5×1 | Other named maps |
| `0x08CFA` | `0x0CEA` | [Warmup_Enrich_Idle_Coolant](/maps/other#warmup-enrich-idle-coolant) | Byte 2D | 6×1 | Other named maps |
| `0x08D10` | `0x0D00` | [Warmup_Enrich_Coolant](/maps/other#warmup-enrich-coolant) | Byte 2D | 6×1 | Other named maps |
| `0x08D26` | `0x0D16` | [Warmup_Phase1_Duration](/maps/other#warmup-phase1-duration) | Byte 2D | 5×1 | Other named maps |
| `0x08D3A` | `0x0D2A` | [Warmup_Ignition_Offset_Idle_Duration](/maps/other#warmup-ignition-offset-idle-duration) | Byte 2D | 8×1 | Other named maps |
| `0x08D54` | `0x0D44` | [Warmup_Ignition_Offset_PartLoad_Duration](/maps/other#warmup-ignition-offset-partload-duration) | Byte 2D | 8×1 | Other named maps |
| `0x08D6E` | `0x0D5E` | [Warmup_Ignition_Offset_Idle](/maps/other#warmup-ignition-offset-idle) | Byte 2D | 8×1 | Other named maps |
| `0x08D88` | `0x0D78` | [Warmup_Ignition_Offset_Idle_Base](/maps/other#warmup-ignition-offset-idle-base) | Byte 2D | 3×1 | Other named maps |
| `0x08D98` | `0x0D88` | [Warmup_Ignition_Offset_PartLoad](/maps/other#warmup-ignition-offset-partload) | Byte 2D | 10×1 | Other named maps |
| `0x08DB6` | `0x0DA6` | [Warmup_Ignition_Offset_PartLoad_Base](/maps/other#warmup-ignition-offset-partload-base) | Byte 2D | 6×1 | Other named maps |
| `0x08DCC` | `0x0DBC` | [Warmup_Enrich_RPM_Load](/maps/other#warmup-enrich-rpm-load) | Byte 3D | 7×7 | Other named maps |
| `0x08E1A` | `0x0E0A` | [Warmup_Enrich_RPM_Load_Phase1](/maps/other#warmup-enrich-rpm-load-phase1) | Byte 3D | 7×7 | Other named maps |
| `0x08E68` | `0x0E58` | [Warmup_Ignition_Offset_PartLoad_Weight](/maps/other#warmup-ignition-offset-partload-weight) | Byte 3D | 6×6 | Other named maps |
| `0x08EA6` | `0x0E96` | [Idle_Periodic_Ignition_Offset](/maps/other#idle-periodic-ignition-offset) | Byte 2D | 6×1 | Other named maps |
| `0x08EBC` | `0x0EAC` | [Idle_Periodic_Pulse_Interval](/maps/other#idle-periodic-pulse-interval) | Byte 2D | 6×1 | Other named maps |
| `0x08ED2` | `0x0EC2` | [Idle_Periodic_Pulse_Duration](/maps/other#idle-periodic-pulse-duration) | Byte 2D | 6×1 | Other named maps |
| `0x08F02` | `0x0EF2` | [Desired_Injection](/maps/fuel#desired-injection) | Byte 3D | 8×8 | Injection & fuel |
| `0x08F62` | `0x0F52` | [MAF_Filter_Idle](/maps/air#maf-filter-idle) | Word 2D | 10×1 | Air, load & throttle |
| `0x08F94` | `0x0F84` | [MAF_Filter_Normal](/maps/air#maf-filter-normal) | Word 2D | 6×1 | Air, load & throttle |
| `0x08FB8` | `0x0FA8` | [MAF_Load_Max_RPM](/maps/air#maf-load-max-rpm) | Byte 2D | 6×1 | Air, load & throttle |
| `0x08FCE` | `0x0FBE` | [MAF_Correction_IAT_Airmass](/maps/air#maf-correction-iat-airmass) | Byte 3D | 3×4 | Air, load & throttle |
| `0x08FF0` | `0x0FE0` | [MAF_AlphaN_Load](/maps/air#maf-alphan-load) | Byte 3D | 6×7 | Air, load & throttle |
| `0x09036` | `0x1026` | [MAF_Crank_Load](/maps/air#maf-crank-load) | Byte 2D | 4×1 | Air, load & throttle |
| `0x09048` | `0x1038` | [MAF_AlphaN_Load_IAT_Correction](/maps/air#maf-alphan-load-iat-correction) | Byte 2D | 3×1 | Air, load & throttle |
| `0x09058` | `0x1048` | [MAF_Correction](/maps/air#maf-correction) | Byte 3D | 12×12 | Air, load & throttle |
| `0x0910E` | `0x10FE` | [MAF_Correction_IAT](/maps/air#maf-correction-iat) | Byte 2D | 3×1 | Air, load & throttle |
| `0x0912C` | `0x111C` | [MAF_Limp_Mode](/maps/air#maf-limp-mode) | Byte 3D | 6×8 | Air, load & throttle |
| `0x0918E` | `0x117E` | [Lambda_OL_Load_Threshold](/maps/lambda#lambda-ol-load-threshold) | Byte 2D | 6×1 | Lambda control |
| `0x091A4` | `0x1194` | [Lambda_IGain](/maps/lambda#lambda-igain) | Byte 3D | 10×6 | Lambda control |
| `0x091FE` | `0x11EE` | [Lambda_PGain](/maps/lambda#lambda-pgain) | Byte 3D | 10×6 | Lambda control |
| `0x09258` | `0x1248` | [Lambda_DGain](/maps/lambda#lambda-dgain) | Byte 3D | 10×6 | Lambda control |
| `0x092C8` | `0x12B8` | [Lambda_Load_Threshold](/maps/lambda#lambda-load-threshold) | Byte 2D | 4×1 | Lambda control |
| `0x092DA` | `0x12CA` | [Lambda_Crossing_Delay](/maps/lambda#lambda-crossing-delay) | Byte 3D | 6×6 | Lambda control |
| `0x09336` | `0x1326` | [EVAP_Purge_Duty_Max](/maps/emissions#evap-purge-duty-max) | Byte 3D | 6×6 | Emissions (SAI, EVAP) |
| `0x09374` | `0x1364` | [EVAP_Load_Threshold](/maps/emissions#evap-load-threshold) | Byte 2D | 6×1 | Emissions (SAI, EVAP) |
| `0x09394` | `0x1384` | [Injection_DryWall_Priming](/maps/fuel#injection-drywall-priming) | Byte 2D | 4×1 | Injection & fuel |
| `0x093A6` | `0x1396` | [Injection_WetWall_Priming](/maps/fuel#injection-wetwall-priming) | Byte 2D | 4×1 | Injection & fuel |
| `0x093B8` | `0x13A8` | [Injection_WOT](/maps/fuel#injection-wot) | Byte 2D | 16×1 | Injection & fuel |
| `0x093E2` | `0x13D2` | [Injection_Timing_Idle_Coolant](/maps/fuel#injection-timing-idle-coolant) | Byte 2D | 6×1 | Injection & fuel |
| `0x093F8` | `0x13E8` | [Injection_Timing_Coolant](/maps/fuel#injection-timing-coolant) | Byte 2D | 6×1 | Injection & fuel |
| `0x0940E` | `0x13FE` | [Injector_Latency](/maps/fuel#injector-latency) | Byte 2D | 5×1 | Injection & fuel |
| `0x09422` | `0x1412` | [Injector_Crank_Period](/maps/fuel#injector-crank-period) | Word 2D | 10×1 | Injection & fuel |
| `0x09454` | `0x1444` | [Injection_Normal](/maps/fuel#injection-normal) | Byte 3D | 16×12 | Injection & fuel |
| `0x0953E` | `0x152E` | [Injection_Idle](/maps/fuel#injection-idle) | Byte 3D | 6×3 | Injection & fuel |
| `0x09568` | `0x1558` | [Injection_Timing_Base](/maps/fuel#injection-timing-base) | Byte 3D | 8×8 | Injection & fuel |
| `0x095C6` | `0x15B6` | [Injection_Idle_No_ICV](/maps/fuel#injection-idle-no-icv) | Byte 2D | 8×1 | Injection & fuel |
| `0x09600` | `0x15F0` | [Injection_Transient_Load_Film](/maps/fuel#injection-transient-load-film) | Byte 2D | 17×1 | Injection & fuel |
| `0x0962C` | `0x161C` | [Injection_Transient_Decel_FastFraction](/maps/fuel#injection-transient-decel-fastfraction) | Byte 2D | 6×1 | Injection & fuel |
| `0x09642` | `0x1632` | [Injection_Transient_Accel_FastFraction](/maps/fuel#injection-transient-accel-fastfraction) | Byte 2D | 6×1 | Injection & fuel |
| `0x09658` | `0x1648` | [Injection_Transient_Decay_Neg](/maps/fuel#injection-transient-decay-neg) | Byte 2D | 6×1 | Injection & fuel |
| `0x0966E` | `0x165E` | [Injection_Transient_Decay_Pos](/maps/fuel#injection-transient-decay-pos) | Byte 2D | 6×1 | Injection & fuel |
| `0x09684` | `0x1674` | [Injection_Transient_Accel_Gain](/maps/fuel#injection-transient-accel-gain) | Byte 3D | 6×8 | Injection & fuel |
| `0x096D0` | `0x16C0` | [Injection_Transient_Decel_Gain](/maps/fuel#injection-transient-decel-gain) | Byte 3D | 6×8 | Injection & fuel |
| `0x0971C` | `0x170C` | [Injection_Async_RPM_Factor](/maps/fuel#injection-async-rpm-factor) | Byte 2D | 6×1 | Injection & fuel |
| `0x09732` | `0x1722` | [Injection_Async_Coolant_Factor](/maps/fuel#injection-async-coolant-factor) | Byte 2D | 6×1 | Injection & fuel |
| `0x0974A` | `0x173A` | [Injection_Transient_AfterStart_Gain](/maps/fuel#injection-transient-afterstart-gain) | Byte 2D | 6×1 | Injection & fuel |
| `0x09760` | `0x1750` | [Injection_Transient_AfterStart_Delay](/maps/fuel#injection-transient-afterstart-delay) | Byte 2D | 6×1 | Injection & fuel |
| `0x09776` | `0x1766` | [Injection_Async_AfterStart_Gain](/maps/fuel#injection-async-afterstart-gain) | Byte 2D | 6×1 | Injection & fuel |
| `0x0978C` | `0x177C` | [Injection_Async_AfterStart_Delay](/maps/fuel#injection-async-afterstart-delay) | Byte 2D | 6×1 | Injection & fuel |
| `0x097CA` | `0x17BA` | [Min_Closed_Loop_Load](/maps/air#min-closed-loop-load) | Byte 2D | 4×1 | Air, load & throttle |
| `0x097DC` | `0x17CC` | [Lambda2_Diag_Load_Max](/maps/lambda#lambda2-diag-load-max) | Byte 2D | 4×1 | Lambda control |
| `0x097EE` | `0x17DE` | [Lambda2_Trim_Step](/maps/lambda#lambda2-trim-step) | Byte 2D | 5×1 | Lambda control |
| `0x09802` | `0x17F2` | [Lambda2_Trim_Voltage_Target](/maps/lambda#lambda2-trim-voltage-target) | Byte 3D | 4×4 | Lambda control |
| `0x09828` | `0x1818` | [Lambda2_Trim_Gain](/maps/lambda#lambda2-trim-gain) | Byte 3D | 10×6 | Lambda control |
| `0x09882` | `0x1872` | [Lambda_Trans_Delay_Throttle](/maps/lambda#lambda-trans-delay-throttle) | Byte 2D | 5×1 | Lambda control |
| `0x09896` | `0x1886` | [Catalyst_Monitor_Ratio_Threshold](/maps/other#catalyst-monitor-ratio-threshold) | Byte 3D | 4×4 | Other named maps |
| `0x098BC` | `0x18AC` | [Catalyst_Monitor_Cell_Adapt_Init](/maps/other#catalyst-monitor-cell-adapt-init) | Byte 3D | 3×3 | Other named maps |
| `0x098DA` | `0x18CA` | [SAI_Pump_Max_RunTime](/maps/emissions#sai-pump-max-runtime) | Word 2D | 8×1 | Emissions (SAI, EVAP) |
| `0x09904` | `0x18F4` | [SAI_Pump_Min_RunTime](/maps/emissions#sai-pump-min-runtime) | Word 2D | 8×1 | Emissions (SAI, EVAP) |
| `0x0992E` | `0x191E` | [SAI_Valve_Open_Time](/maps/emissions#sai-valve-open-time) | Word 2D | 4×1 | Emissions (SAI, EVAP) |
| `0x09950` | `0x1940` | [SAI_Enrich_Start_Time](/maps/emissions#sai-enrich-start-time) | Word 2D | 4×1 | Emissions (SAI, EVAP) |
| `0x0996A` | `0x195A` | [SAI_Enrich_End_Time](/maps/emissions#sai-enrich-end-time) | Word 2D | 4×1 | Emissions (SAI, EVAP) |
| `0x09984` | `0x1974` | [SAI_Enrich_Max](/maps/emissions#sai-enrich-max) | Byte 2D | 4×1 | Emissions (SAI, EVAP) |
| `0x09996` | `0x1986` | [SAI_Enrich_Ramp_Up](/maps/emissions#sai-enrich-ramp-up) | Byte 2D | 4×1 | Emissions (SAI, EVAP) |
| `0x099A8` | `0x1998` | [SAI_Enrich_Ramp_Down](/maps/emissions#sai-enrich-ramp-down) | Byte 2D | 4×1 | Emissions (SAI, EVAP) |
| `0x099E2` | `0x19D2` | [SAI_Diag_Max_AirMass_Altitude](/maps/emissions#sai-diag-max-airmass-altitude) | Word 2D | 4×1 | Emissions (SAI, EVAP) |
| `0x09A10` | `0x1A00` | [RPM_AntiJerk_RPM](/maps/drivability#rpm-antijerk-rpm) | Byte 2D | 16×1 | RPM & drivability |
| `0x09A3A` | `0x1A2A` | [RPM_AntiJerk_Speed](/maps/drivability#rpm-antijerk-speed) | Byte 2D | 5×1 | RPM & drivability |
| `0x09A62` | `0x1A52` | [Ignition_Efficiency](/maps/ignition#ignition-efficiency) | Byte 2D | 11×1 | Ignition & knock |
| `0x09A82` | `0x1A72` | [Torque_Ignition_Retard_Efficiency](/maps/air#torque-ignition-retard-efficiency) | Byte 2D | 11×1 | Air, load & throttle |
| `0x09AA2` | `0x1A92` | [Torque_FuelCut_Min_Steps](/maps/air#torque-fuelcut-min-steps) | Byte 2D | 6×1 | Air, load & throttle |
| `0x09AB8` | `0x1AA8` | [Torque_Loss_Coolant](/maps/air#torque-loss-coolant) | Byte 2D | 6×1 | Air, load & throttle |
| `0x09ACE` | `0x1ABE` | [Torque_Loss_AC_CAN_RPM_Factor](/maps/air#torque-loss-ac-can-rpm-factor) | Byte 2D | 4×1 | Air, load & throttle |
| `0x09AE0` | `0x1AD0` | [Torque](/maps/air#torque) | Byte 3D | 11×10 | Air, load & throttle |
| `0x09B72` | `0x1B62` | [Torque_Ignition_Optimum](/maps/air#torque-ignition-optimum) | Byte 3D | 11×7 | Air, load & throttle |
| `0x09BE0` | `0x1BD0` | [Torque_Ignition_Min_Limit](/maps/air#torque-ignition-min-limit) | Byte 3D | 11×7 | Air, load & throttle |
| `0x09C4E` | `0x1C3E` | [Torque_Ignition_Min_FuelCut](/maps/air#torque-ignition-min-fuelcut) | Byte 3D | 11×7 | Air, load & throttle |
| `0x09CBC` | `0x1CAC` | [Torque_Loss_Friction](/maps/air#torque-loss-friction) | Byte 3D | 9×4 | Air, load & throttle |
| `0x09CFC` | `0x1CEC` | [Torque_Loss_AC_Compressor](/maps/air#torque-loss-ac-compressor) | Byte 3D | 4×4 | Air, load & throttle |
| `0x09D22` | `0x1D12` | [ICV_Duty_ASC](/maps/idle#icv-duty-asc) | Byte 3D | 6×6 | Idle control (ICV) |
| `0x09D60` | `0x1D50` | [Torque_Coolant_Factor_Unused](/maps/air#torque-coolant-factor-unused) | Byte 2D | 6×1 | Air, load & throttle |
| `0x09D78` | `0x1D68` | [Knock_TipIn_Throttle_Rate_Threshold](/maps/ignition#knock-tipin-throttle-rate-threshold) | Byte 2D | 16×1 | Ignition & knock |
| `0x09DA2` | `0x1D92` | [Knock_TipIn_Ignition_Retard_IAT](/maps/ignition#knock-tipin-ignition-retard-iat) | Byte 2D | 4×1 | Ignition & knock |
| `0x09DB4` | `0x1DA4` | [Knock_TipIn_Hold_Time](/maps/ignition#knock-tipin-hold-time) | Byte 2D | 4×1 | Ignition & knock |
| `0x09DC6` | `0x1DB6` | [Knock_RPM_Dynamic_Hold_Time](/maps/ignition#knock-rpm-dynamic-hold-time) | Byte 2D | 4×1 | Ignition & knock |
| `0x09DD8` | `0x1DC8` | [Knock_RPM_Dynamic_Threshold](/maps/ignition#knock-rpm-dynamic-threshold) | Byte 2D | 5×1 | Ignition & knock |
| `0x09E0C` | `0x1DFC` | [Knock_IC_Config_RPM](/maps/ignition#knock-ic-config-rpm) | Byte 2D | 3×1 | Ignition & knock |
| `0x09E1C` | `0x1E0C` | [Knock1](/maps/ignition#knock1) | Byte 3D | 12×4 | Ignition & knock |
| `0x09E6A` | `0x1E5A` | [Knock2](/maps/ignition#knock2) | Byte 3D | 12×4 | Ignition & knock |
| `0x09EB8` | `0x1EA8` | [Knock3](/maps/ignition#knock3) | Byte 3D | 12×4 | Ignition & knock |
| `0x09F06` | `0x1EF6` | [Knock4](/maps/ignition#knock4) | Byte 3D | 12×4 | Ignition & knock |
| `0x09F54` | `0x1F44` | [Knock_Window_Start](/maps/ignition#knock-window-start) | Byte 2D | 8×1 | Ignition & knock |
| `0x09F6E` | `0x1F5E` | [Knock_Window_Length](/maps/ignition#knock-window-length) | Byte 2D | 8×1 | Ignition & knock |
| `0x09F88` | `0x1F78` | [Knock_Retard_Recovery_Count](/maps/ignition#knock-retard-recovery-count) | Byte 2D | 8×1 | Ignition & knock |
| `0x09FA2` | `0x1F92` | [Knock_Retard_Recovery_Count_Dyn](/maps/ignition#knock-retard-recovery-count-dyn) | Byte 2D | 10×1 | Ignition & knock |
| `0x09FC0` | `0x1FB0` | [Knock_Retard_Step](/maps/ignition#knock-retard-step) | Byte 2D | 8×1 | Ignition & knock |
| `0x09FDA` | `0x1FCA` | [Knock_Retard_Max](/maps/ignition#knock-retard-max) | Byte 2D | 8×1 | Ignition & knock |
| `0x09FF4` | `0x1FE4` | [Knock_Retard_Max_Sensor_Fault](/maps/ignition#knock-retard-max-sensor-fault) | Byte 2D | 8×1 | Ignition & knock |
| `0x0A00E` | `0x1FFE` | [Injection_Enrich_Ignition_Threshold_WOT](/maps/fuel#injection-enrich-ignition-threshold-wot) | Byte 2D | 16×1 | Injection & fuel |
| `0x0A038` | `0x2028` | [Knock_Control_Load_Min](/maps/ignition#knock-control-load-min) | Byte 2D | 8×1 | Ignition & knock |
| `0x0A052` | `0x2042` | [Knock_Adapt_Load_Breakpoint1](/maps/ignition#knock-adapt-load-breakpoint1) | Byte 2D | 8×1 | Ignition & knock |
| `0x0A06C` | `0x205C` | [Knock_Adapt_Load_Breakpoint2](/maps/ignition#knock-adapt-load-breakpoint2) | Byte 2D | 8×1 | Ignition & knock |
| `0x0A086` | `0x2076` | [Knock_Sensor_Diag_Noise_Max](/maps/ignition#knock-sensor-diag-noise-max) | Byte 2D | 12×1 | Ignition & knock |
| `0x0A0A8` | `0x2098` | [Knock_Sensor_Diag_Signal_Min](/maps/ignition#knock-sensor-diag-signal-min) | Byte 2D | 12×1 | Ignition & knock |
| `0x0A0CA` | `0x20BA` | [Knock_Noise_Level_Band1](/maps/ignition#knock-noise-level-band1) | Byte 2D | 16×1 | Ignition & knock |
| `0x0A0F4` | `0x20E4` | [Knock_Noise_Level_Band2](/maps/ignition#knock-noise-level-band2) | Byte 2D | 16×1 | Ignition & knock |
| `0x0A11E` | `0x210E` | [Knock_Noise_Level_Band3](/maps/ignition#knock-noise-level-band3) | Byte 2D | 16×1 | Ignition & knock |
| `0x0A148` | `0x2138` | [Knock_Retard_Max_Above_Mean](/maps/ignition#knock-retard-max-above-mean) | Byte 2D | 12×1 | Ignition & knock |
| `0x0A16A` | `0x215A` | [Knock_Safety_Retard_Temp_Factor](/maps/ignition#knock-safety-retard-temp-factor) | Byte 3D | 4×6 | Ignition & knock |
| `0x0A19A` | `0x218A` | [Knock_Safety_Retard_Base](/maps/ignition#knock-safety-retard-base) | Byte 3D | 16×7 | Ignition & knock |
| `0x0A230` | `0x2220` | [Injection_Enrich_Ignition_Gain](/maps/fuel#injection-enrich-ignition-gain) | Byte 3D | 8×8 | Injection & fuel |
| `0x0A28E` | `0x227E` | [Injection_Enrich_Ignition_Threshold](/maps/fuel#injection-enrich-ignition-threshold) | Byte 3D | 16×12 | Injection & fuel |
| `0x0A37C` | `0x236C` | [Knock_Reference_Adapt_Rate_Dyn](/maps/ignition#knock-reference-adapt-rate-dyn) | Byte 2D | 6×1 | Ignition & knock |
| `0x0A392` | `0x2382` | [Knock_Reference_Adapt_Rate](/maps/ignition#knock-reference-adapt-rate) | Byte 2D | 6×1 | Ignition & knock |
| `0x0A3BA` | `0x23AA` | [Decel_Reinstate_Fuel_Factor_Dyn](/maps/other#decel-reinstate-fuel-factor-dyn) | Byte 2D | 16×1 | Other named maps |
| `0x0A3E4` | `0x23D4` | [Decel_Reinstate_Fuel_Factor](/maps/other#decel-reinstate-fuel-factor) | Byte 2D | 16×1 | Other named maps |
| `0x0A40E` | `0x23FE` | [Decel_Cut_Load_Threshold](/maps/other#decel-cut-load-threshold) | Byte 2D | 4×1 | Other named maps |
| `0x0A420` | `0x2410` | [Decel_Cut_Resume_RPM_Coolant](/maps/other#decel-cut-resume-rpm-coolant) | Byte 2D | 4×1 | Other named maps |
| `0x0A432` | `0x2422` | [Decel_Cut_Resume_RPM_Delta](/maps/other#decel-cut-resume-rpm-delta) | Byte 2D | 4×1 | Other named maps |
| `0x0A444` | `0x2434` | [Deceleration_Delay](/maps/fuel#deceleration-delay) | Byte 2D | 4×1 | Injection & fuel |
| `0x0A456` | `0x2446` | [Decel_Reinstate_Ignition_Retard](/maps/other#decel-reinstate-ignition-retard) | Byte 2D | 4×1 | Other named maps |
| `0x0A468` | `0x2458` | [Fuel_Vmax_Limiter_Load_Threshold](/maps/fuel#fuel-vmax-limiter-load-threshold) | Byte 2D | 4×1 | Injection & fuel |
| `0x0A47A` | `0x246A` | [Fuel_Vmax_Limiter_Injection_Factor](/maps/fuel#fuel-vmax-limiter-injection-factor) | Byte 2D | 2×1 | Injection & fuel |
| `0x0A4A2` | `0x2492` | [Ignition_Idle_No_ICV](/maps/ignition#ignition-idle-no-icv) | Byte 2D | 8×1 | Ignition & knock |
| `0x0A4BC` | `0x24AC` | [Ignition_IAT](/maps/ignition#ignition-iat) | Byte 2D | 6×1 | Ignition & knock |
| `0x0A4D2` | `0x24C2` | [Ignition_Coolant_Temp](/maps/ignition#ignition-coolant-temp) | Byte 2D | 6×1 | Ignition & knock |
| `0x0A4E8` | `0x24D8` | [Ignition_Crank_Temp](/maps/ignition#ignition-crank-temp) | Byte 2D | 3×1 | Ignition & knock |
| `0x0A4F8` | `0x24E8` | [Ignition_Crank_RPM](/maps/ignition#ignition-crank-rpm) | Byte 2D | 3×1 | Ignition & knock |
| `0x0A508` | `0x24F8` | [Ignition_Edge](/maps/ignition#ignition-edge) | Byte 2D | 4×1 | Ignition & knock |
| `0x0A51A` | `0x250A` | [Ignition_WOT](/maps/ignition#ignition-wot) | Byte 3D | 16×6 | Ignition & knock |
| `0x0A59E` | `0x258E` | [Ignition_Normal](/maps/ignition#ignition-normal) | Byte 3D | 16×14 | Ignition & knock |
| `0x0A6AA` | `0x269A` | [Ignition_WOT_IAT](/maps/ignition#ignition-wot-iat) | Byte 3D | 12×4 | Ignition & knock |
| `0x0A6F8` | `0x26E8` | [Ignition_Normal_IAT](/maps/ignition#ignition-normal-iat) | Byte 3D | 12×9 | Ignition & knock |
| `0x0A788` | `0x2778` | [Ignition_WOT_Coolant](/maps/ignition#ignition-wot-coolant) | Byte 3D | 10×3 | Ignition & knock |
| `0x0A7C2` | `0x27B2` | [Ignition_Normal_Coolant](/maps/ignition#ignition-normal-coolant) | Byte 3D | 10×7 | Ignition & knock |
| `0x0A828` | `0x2818` | [Ignition_Knock_Prevention](/maps/ignition#ignition-knock-prevention) | Byte 3D | 16×14 | Ignition & knock |
| `0x0A934` | `0x2924` | [Dwell_Angle](/maps/ignition#dwell-angle) | Byte 3D | 7×12 | Ignition & knock |
| `0x0A9B0` | `0x29A0` | [Ignition_Idle](/maps/ignition#ignition-idle) | Byte 3D | 8×3 | Ignition & knock |
| `0x0AE62` | `0x2E52` | [PeakAirflow_WOT](/maps/air#peakairflow-wot) | Byte 2D | 6×1 | Air, load & throttle |
| `0x150F2` | `—` | [Coolant_Temp](/maps/sensors#coolant-temp) | Word 2D | 13×1 | Sensor linearisation |
| `0x15130` | `—` | [Radiator_Temp](/maps/sensors#radiator-temp) | Word 2D | 11×1 | Sensor linearisation |
| `0x15166` | `—` | [Engine_IAT](/maps/sensors#engine-iat) | Word 2D | 10×1 | Sensor linearisation |
