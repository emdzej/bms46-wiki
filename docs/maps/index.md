# Map catalogue

All 239 map structures in the `01119700F000` calibration family, grouped by function.
Every map is a self-describing struct (see [Map structures](/layout/map-structures)); the input and
output RAM variables give the physical scaling. Stock values are intentionally not published —
open your own dump with the [XDF](/tuning/xdf).

| Category | Maps |
|---|---|
| [Ignition & knock](/maps/ignition) | 23 |
| [Injection & fuel](/maps/fuel) | 16 |
| [Air, load & throttle](/maps/air) | 18 |
| [Idle control (ICV)](/maps/idle) | 29 |
| [Lambda control](/maps/lambda) | 12 |
| [DISA / intake](/maps/intake) | 2 |
| [Cooling fan](/maps/cooling) | 3 |
| [Emissions (SAI, EVAP)](/maps/emissions) | 4 |
| [RPM & drivability](/maps/drivability) | 2 |
| [Sensor linearisation](/maps/sensors) | 3 |
| [Unidentified maps](/maps/unidentified) | 127 |

## All maps

| ROM | Partial | Name | Type | Size | Category |
|---|---|---|---|---|---|
| `0x08164` | `0x0154` | [DISA_Enable](/maps/intake#disa-enable) | Byte 2D | 8×1 | DISA / intake |
| `0x0817E` | `0x016E` | [DISA_Disable](/maps/intake#disa-disable) | Byte 2D | 8×1 | DISA / intake |
| `0x08198` | `0x0188` | [EFAN_Correction_AC](/maps/cooling#efan-correction-ac) | Byte 2D | 10×1 | Cooling fan |
| `0x081B6` | `0x01A6` | [EFAN_Correction_Temp](/maps/cooling#efan-correction-temp) | Byte 2D | 10×1 | Cooling fan |
| `0x081D4` | `0x01C4` | [EFAN_Correction_Speed](/maps/cooling#efan-correction-speed) | Byte 2D | 4×1 | Cooling fan |
| `0x081FE` | `0x01EE` | [Unknown_081FE](/maps/unidentified#unknown-081fe) | Byte 2D | 13×1 | Unidentified maps |
| `0x0823C` | `0x022C` | [Unknown_0823C](/maps/unidentified#unknown-0823c) | Byte 2D | 8×1 | Unidentified maps |
| `0x08260` | `0x0250` | [Throttle_Angle_Max](/maps/air#throttle-angle-max) | Byte 2D | 6×1 | Air, load & throttle |
| `0x0828A` | `0x027A` | [ICV_Correction_AC](/maps/idle#icv-correction-ac) | Byte 3D | 6×5 | Idle control (ICV) |
| `0x082C2` | `0x02B2` | [ICV_Correction_No_AC](/maps/idle#icv-correction-no-ac) | Byte 3D | 4×3 | Idle control (ICV) |
| `0x082E4` | `0x02D4` | [Unknown_082E4](/maps/unidentified#unknown-082e4) | Byte 3D | 3×4 | Unidentified maps |
| `0x08322` | `0x0312` | [Unknown_08322](/maps/unidentified#unknown-08322) | Byte 3D | 4×2 | Unidentified maps |
| `0x08344` | `0x0334` | [Unknown_08344](/maps/unidentified#unknown-08344) | Byte 2D | 6×1 | Unidentified maps |
| `0x0835A` | `0x034A` | [Unknown_0835A](/maps/unidentified#unknown-0835a) | Byte 2D | 4×1 | Unidentified maps |
| `0x0836C` | `0x035C` | [Unknown_0836C](/maps/unidentified#unknown-0836c) | Byte 3D | 8×8 | Unidentified maps |
| `0x083CA` | `0x03BA` | [Unknown_083CA](/maps/unidentified#unknown-083ca) | Byte 3D | 8×8 | Unidentified maps |
| `0x08428` | `0x0418` | [Unknown_08428](/maps/unidentified#unknown-08428) | Byte 3D | 8×8 | Unidentified maps |
| `0x08486` | `0x0476` | [Unknown_08486](/maps/unidentified#unknown-08486) | Byte 2D | 4×1 | Unidentified maps |
| `0x08498` | `0x0488` | [Unknown_08498](/maps/unidentified#unknown-08498) | Byte 3D | 4×4 | Unidentified maps |
| `0x084C8` | `0x04B8` | [Unknown_084C8](/maps/unidentified#unknown-084c8) | Byte 3D | 4×4 | Unidentified maps |
| `0x084F4` | `0x04E4` | [Unknown_084F4](/maps/unidentified#unknown-084f4) | Byte 2D | 4×1 | Unidentified maps |
| `0x08524` | `0x0514` | [Unknown_08524](/maps/unidentified#unknown-08524) | Word 2D | 6×1 | Unidentified maps |
| `0x0855A` | `0x054A` | [TPS_Temp_Gain](/maps/air#tps-temp-gain) | Byte 2D | 8×1 | Air, load & throttle |
| `0x0858A` | `0x057A` | [Throttle_Angle_Idle](/maps/air#throttle-angle-idle) | Byte 2D | 3×1 | Air, load & throttle |
| `0x0859A` | `0x058A` | [Throttle_Angle_WOT](/maps/air#throttle-angle-wot) | Byte 2D | 6×1 | Air, load & throttle |
| `0x085EE` | `0x05DE` | [Baro_Correction_Throttle_Min](/maps/air#baro-correction-throttle-min) | Byte 2D | 6×1 | Air, load & throttle |
| `0x08604` | `0x05F4` | [Baro_Correction_Throttle_Max](/maps/air#baro-correction-throttle-max) | Byte 2D | 6×1 | Air, load & throttle |
| `0x0861A` | `0x060A` | [Throttle_Correction_IAT](/maps/air#throttle-correction-iat) | Byte 2D | 4×1 | Air, load & throttle |
| `0x0862C` | `0x061C` | [Throttle_Correction_AFR](/maps/air#throttle-correction-afr) | Byte 3D | 6×6 | Air, load & throttle |
| `0x0866A` | `0x065A` | [Throttle_Response_Time](/maps/air#throttle-response-time) | Byte 3D | 6×7 | Air, load & throttle |
| `0x086C0` | `0x06B0` | [Unknown_086C0](/maps/unidentified#unknown-086c0) | Byte 2D | 4×1 | Unidentified maps |
| `0x086D2` | `0x06C2` | [Unknown_086D2](/maps/unidentified#unknown-086d2) | Byte 2D | 4×1 | Unidentified maps |
| `0x086E4` | `0x06D4` | [Unknown_086E4](/maps/unidentified#unknown-086e4) | Byte 2D | 4×1 | Unidentified maps |
| `0x086F6` | `0x06E6` | [Unknown_086F6](/maps/unidentified#unknown-086f6) | Byte 2D | 4×1 | Unidentified maps |
| `0x08708` | `0x06F8` | [Unknown_08708](/maps/unidentified#unknown-08708) | Byte 3D | 4×7 | Unidentified maps |
| `0x0873E` | `0x072E` | [Unknown_0873E](/maps/unidentified#unknown-0873e) | Byte 2D | 4×1 | Unidentified maps |
| `0x08750` | `0x0740` | [Unknown_08750](/maps/unidentified#unknown-08750) | Byte 2D | 4×1 | Unidentified maps |
| `0x08762` | `0x0752` | [Unknown_08762](/maps/unidentified#unknown-08762) | Byte 2D | 4×1 | Unidentified maps |
| `0x08774` | `0x0764` | [Unknown_08774](/maps/unidentified#unknown-08774) | Byte 2D | 4×1 | Unidentified maps |
| `0x08786` | `0x0776` | [Lambda1](/maps/lambda#lambda1) | Byte 3D | 6×8 | Lambda control |
| `0x087D2` | `0x07C2` | [Lambda2](/maps/lambda#lambda2) | Byte 3D | 6×8 | Lambda control |
| `0x0882E` | `0x081E` | [ICV_Correction_AFR](/maps/idle#icv-correction-afr) | Word 2D | 18×1 | Idle control (ICV) |
| `0x08880` | `0x0870` | [ICV_Correction_Voltage](/maps/idle#icv-correction-voltage) | Byte 2D | 5×1 | Idle control (ICV) |
| `0x088A0` | `0x0890` | [Unknown_088A0](/maps/unidentified#unknown-088a0) | Byte 2D | 6×1 | Unidentified maps |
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
| `0x089DA` | `0x09CA` | [Unknown_089DA](/maps/unidentified#unknown-089da) | Byte 2D | 8×1 | Unidentified maps |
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
| `0x08B60` | `0x0B50` | [Unknown_08B60](/maps/unidentified#unknown-08b60) | Byte 2D | 6×1 | Unidentified maps |
| `0x08B76` | `0x0B66` | [Unknown_08B76](/maps/unidentified#unknown-08b76) | Byte 2D | 6×1 | Unidentified maps |
| `0x08B92` | `0x0B82` | [Lambda1_Heating](/maps/lambda#lambda1-heating) | Byte 2D | 4×1 | Lambda control |
| `0x08BA4` | `0x0B94` | [Lambda2_Heating](/maps/lambda#lambda2-heating) | Byte 2D | 4×1 | Lambda control |
| `0x08BCC` | `0x0BBC` | [Unknown_08BCC](/maps/unidentified#unknown-08bcc) | Byte 2D | 6×1 | Unidentified maps |
| `0x08BE2` | `0x0BD2` | [Unknown_08BE2](/maps/unidentified#unknown-08be2) | Byte 2D | 2×1 | Unidentified maps |
| `0x08BF0` | `0x0BE0` | [Unknown_08BF0](/maps/unidentified#unknown-08bf0) | Byte 2D | 2×1 | Unidentified maps |
| `0x08BFE` | `0x0BEE` | [Unknown_08BFE](/maps/unidentified#unknown-08bfe) | Byte 2D | 2×1 | Unidentified maps |
| `0x08C0C` | `0x0BFC` | [Crank_End_RPM_Threshold](/maps/fuel#crank-end-rpm-threshold) | Byte 2D | 6×1 | Injection & fuel |
| `0x08C22` | `0x0C12` | [Unknown_08C22](/maps/unidentified#unknown-08c22) | Byte 2D | 4×1 | Unidentified maps |
| `0x08C34` | `0x0C24` | [Unknown_08C34](/maps/unidentified#unknown-08c34) | Byte 2D | 4×1 | Unidentified maps |
| `0x08C4A` | `0x0C3A` | [Manifold_Drying_Delay](/maps/fuel#manifold-drying-delay) | Byte 2D | 4×1 | Injection & fuel |
| `0x08C5C` | `0x0C4C` | [Unknown_08C5C](/maps/unidentified#unknown-08c5c) | Byte 2D | 6×1 | Unidentified maps |
| `0x08C72` | `0x0C62` | [Unknown_08C72](/maps/unidentified#unknown-08c72) | Byte 3D | 4×4 | Unidentified maps |
| `0x08C98` | `0x0C88` | [Unknown_08C98](/maps/unidentified#unknown-08c98) | Byte 3D | 6×6 | Unidentified maps |
| `0x08CD8` | `0x0CC8` | [Unknown_08CD8](/maps/unidentified#unknown-08cd8) | Byte 2D | 2×1 | Unidentified maps |
| `0x08CE6` | `0x0CD6` | [Unknown_08CE6](/maps/unidentified#unknown-08ce6) | Byte 2D | 5×1 | Unidentified maps |
| `0x08CFA` | `0x0CEA` | [Unknown_08CFA](/maps/unidentified#unknown-08cfa) | Byte 2D | 6×1 | Unidentified maps |
| `0x08D10` | `0x0D00` | [Unknown_08D10](/maps/unidentified#unknown-08d10) | Byte 2D | 6×1 | Unidentified maps |
| `0x08D26` | `0x0D16` | [Unknown_08D26](/maps/unidentified#unknown-08d26) | Byte 2D | 5×1 | Unidentified maps |
| `0x08D3A` | `0x0D2A` | [Unknown_08D3A](/maps/unidentified#unknown-08d3a) | Byte 2D | 8×1 | Unidentified maps |
| `0x08D54` | `0x0D44` | [Unknown_08D54](/maps/unidentified#unknown-08d54) | Byte 2D | 8×1 | Unidentified maps |
| `0x08D6E` | `0x0D5E` | [Unknown_08D6E](/maps/unidentified#unknown-08d6e) | Byte 2D | 8×1 | Unidentified maps |
| `0x08D88` | `0x0D78` | [Unknown_08D88](/maps/unidentified#unknown-08d88) | Byte 2D | 3×1 | Unidentified maps |
| `0x08D98` | `0x0D88` | [Unknown_08D98](/maps/unidentified#unknown-08d98) | Byte 2D | 10×1 | Unidentified maps |
| `0x08DB6` | `0x0DA6` | [Unknown_08DB6](/maps/unidentified#unknown-08db6) | Byte 2D | 6×1 | Unidentified maps |
| `0x08DCC` | `0x0DBC` | [Unknown_08DCC](/maps/unidentified#unknown-08dcc) | Byte 3D | 7×7 | Unidentified maps |
| `0x08E1A` | `0x0E0A` | [Unknown_08E1A](/maps/unidentified#unknown-08e1a) | Byte 3D | 7×7 | Unidentified maps |
| `0x08E68` | `0x0E58` | [Unknown_08E68](/maps/unidentified#unknown-08e68) | Byte 3D | 6×6 | Unidentified maps |
| `0x08EA6` | `0x0E96` | [Unknown_08EA6](/maps/unidentified#unknown-08ea6) | Byte 2D | 6×1 | Unidentified maps |
| `0x08EBC` | `0x0EAC` | [Unknown_08EBC](/maps/unidentified#unknown-08ebc) | Byte 2D | 6×1 | Unidentified maps |
| `0x08ED2` | `0x0EC2` | [Unknown_08ED2](/maps/unidentified#unknown-08ed2) | Byte 2D | 6×1 | Unidentified maps |
| `0x08F02` | `0x0EF2` | [Desired_Injection](/maps/fuel#desired-injection) | Byte 3D | 8×8 | Injection & fuel |
| `0x08F62` | `0x0F52` | [MAF_Filter_Idle](/maps/air#maf-filter-idle) | Word 2D | 10×1 | Air, load & throttle |
| `0x08F94` | `0x0F84` | [MAF_Filter_Normal](/maps/air#maf-filter-normal) | Word 2D | 6×1 | Air, load & throttle |
| `0x08FB8` | `0x0FA8` | [Unknown_08FB8](/maps/unidentified#unknown-08fb8) | Byte 2D | 6×1 | Unidentified maps |
| `0x08FCE` | `0x0FBE` | [Unknown_08FCE](/maps/unidentified#unknown-08fce) | Byte 3D | 3×4 | Unidentified maps |
| `0x08FF0` | `0x0FE0` | [Lambda2_Running](/maps/lambda#lambda2-running) | Byte 3D | 6×7 | Lambda control |
| `0x09036` | `0x1026` | [MAF_Crank_Load](/maps/air#maf-crank-load) | Byte 2D | 4×1 | Air, load & throttle |
| `0x09048` | `0x1038` | [Unknown_09048](/maps/unidentified#unknown-09048) | Byte 2D | 3×1 | Unidentified maps |
| `0x09058` | `0x1048` | [MAF_Correction](/maps/air#maf-correction) | Byte 3D | 12×12 | Air, load & throttle |
| `0x0910E` | `0x10FE` | [MAF_Correction_IAT](/maps/air#maf-correction-iat) | Byte 2D | 3×1 | Air, load & throttle |
| `0x0912C` | `0x111C` | [MAF_Limp_Mode](/maps/air#maf-limp-mode) | Byte 3D | 6×8 | Air, load & throttle |
| `0x0918E` | `0x117E` | [Lambda_OL_Load_Threshold](/maps/lambda#lambda-ol-load-threshold) | Byte 2D | 6×1 | Lambda control |
| `0x091A4` | `0x1194` | [Lambda_IGain](/maps/lambda#lambda-igain) | Byte 3D | 10×6 | Lambda control |
| `0x091FE` | `0x11EE` | [Lambda_PGain](/maps/lambda#lambda-pgain) | Byte 3D | 10×6 | Lambda control |
| `0x09258` | `0x1248` | [Lambda_DGain](/maps/lambda#lambda-dgain) | Byte 3D | 10×6 | Lambda control |
| `0x092C8` | `0x12B8` | [Lambda_Load_Threshold](/maps/lambda#lambda-load-threshold) | Byte 2D | 4×1 | Lambda control |
| `0x092DA` | `0x12CA` | [Lambda_Crossing_Delay](/maps/lambda#lambda-crossing-delay) | Byte 3D | 6×6 | Lambda control |
| `0x09336` | `0x1326` | [Unknown_09336](/maps/unidentified#unknown-09336) | Byte 3D | 6×6 | Unidentified maps |
| `0x09374` | `0x1364` | [EVAP_Load_Threshold](/maps/emissions#evap-load-threshold) | Byte 2D | 6×1 | Emissions (SAI, EVAP) |
| `0x09394` | `0x1384` | [Injection_DryWall_Priming](/maps/fuel#injection-drywall-priming) | Byte 2D | 4×1 | Injection & fuel |
| `0x093A6` | `0x1396` | [Injection_WetWall_Priming](/maps/fuel#injection-wetwall-priming) | Byte 2D | 4×1 | Injection & fuel |
| `0x093B8` | `0x13A8` | [Injection_WOT](/maps/fuel#injection-wot) | Byte 2D | 16×1 | Injection & fuel |
| `0x093E2` | `0x13D2` | [Injection_Idle_Coolant](/maps/fuel#injection-idle-coolant) | Byte 2D | 6×1 | Injection & fuel |
| `0x093F8` | `0x13E8` | [Injection_Cold_Enrichment](/maps/fuel#injection-cold-enrichment) | Byte 2D | 6×1 | Injection & fuel |
| `0x0940E` | `0x13FE` | [Injector_Latency](/maps/fuel#injector-latency) | Byte 2D | 5×1 | Injection & fuel |
| `0x09422` | `0x1412` | [Injector_Crank_Period](/maps/fuel#injector-crank-period) | Word 2D | 10×1 | Injection & fuel |
| `0x09454` | `0x1444` | [Injection_Normal](/maps/fuel#injection-normal) | Byte 3D | 16×12 | Injection & fuel |
| `0x0953E` | `0x152E` | [Injection_Idle](/maps/fuel#injection-idle) | Byte 3D | 6×3 | Injection & fuel |
| `0x09568` | `0x1558` | [Unknown_09568](/maps/unidentified#unknown-09568) | Byte 3D | 8×8 | Unidentified maps |
| `0x095C6` | `0x15B6` | [Injection_Idle_No_ICV](/maps/fuel#injection-idle-no-icv) | Byte 2D | 8×1 | Injection & fuel |
| `0x09600` | `0x15F0` | [Unknown_09600](/maps/unidentified#unknown-09600) | Byte 2D | 17×1 | Unidentified maps |
| `0x0962C` | `0x161C` | [Unknown_0962C](/maps/unidentified#unknown-0962c) | Byte 2D | 6×1 | Unidentified maps |
| `0x09642` | `0x1632` | [Unknown_09642](/maps/unidentified#unknown-09642) | Byte 2D | 6×1 | Unidentified maps |
| `0x09658` | `0x1648` | [Unknown_09658](/maps/unidentified#unknown-09658) | Byte 2D | 6×1 | Unidentified maps |
| `0x0966E` | `0x165E` | [Unknown_0966E](/maps/unidentified#unknown-0966e) | Byte 2D | 6×1 | Unidentified maps |
| `0x09684` | `0x1674` | [Unknown_09684](/maps/unidentified#unknown-09684) | Byte 3D | 6×8 | Unidentified maps |
| `0x096D0` | `0x16C0` | [Unknown_096D0](/maps/unidentified#unknown-096d0) | Byte 3D | 6×8 | Unidentified maps |
| `0x0971C` | `0x170C` | [Unknown_0971C](/maps/unidentified#unknown-0971c) | Byte 2D | 6×1 | Unidentified maps |
| `0x09732` | `0x1722` | [Unknown_09732](/maps/unidentified#unknown-09732) | Byte 2D | 6×1 | Unidentified maps |
| `0x0974A` | `0x173A` | [Unknown_0974A](/maps/unidentified#unknown-0974a) | Byte 2D | 6×1 | Unidentified maps |
| `0x09760` | `0x1750` | [Unknown_09760](/maps/unidentified#unknown-09760) | Byte 2D | 6×1 | Unidentified maps |
| `0x09776` | `0x1766` | [Unknown_09776](/maps/unidentified#unknown-09776) | Byte 2D | 6×1 | Unidentified maps |
| `0x0978C` | `0x177C` | [Unknown_0978C](/maps/unidentified#unknown-0978c) | Byte 2D | 6×1 | Unidentified maps |
| `0x097CA` | `0x17BA` | [Min_Closed_Loop_Load](/maps/air#min-closed-loop-load) | Byte 2D | 4×1 | Air, load & throttle |
| `0x097DC` | `0x17CC` | [Unknown_097DC](/maps/unidentified#unknown-097dc) | Byte 2D | 4×1 | Unidentified maps |
| `0x097EE` | `0x17DE` | [Unknown_097EE](/maps/unidentified#unknown-097ee) | Byte 2D | 5×1 | Unidentified maps |
| `0x09802` | `0x17F2` | [Unknown_09802](/maps/unidentified#unknown-09802) | Byte 3D | 4×4 | Unidentified maps |
| `0x09828` | `0x1818` | [Unknown_09828](/maps/unidentified#unknown-09828) | Byte 3D | 10×6 | Unidentified maps |
| `0x09882` | `0x1872` | [Lambda_Trans_Delay_Throttle](/maps/lambda#lambda-trans-delay-throttle) | Byte 2D | 5×1 | Lambda control |
| `0x09896` | `0x1886` | [Unknown_09896](/maps/unidentified#unknown-09896) | Byte 3D | 4×4 | Unidentified maps |
| `0x098BC` | `0x18AC` | [Unknown_098BC](/maps/unidentified#unknown-098bc) | Byte 3D | 3×3 | Unidentified maps |
| `0x098DA` | `0x18CA` | [SAI_Pump_Max_RunTime](/maps/emissions#sai-pump-max-runtime) | Word 2D | 8×1 | Emissions (SAI, EVAP) |
| `0x09904` | `0x18F4` | [SAI_Pump_Min_RunTime](/maps/emissions#sai-pump-min-runtime) | Word 2D | 8×1 | Emissions (SAI, EVAP) |
| `0x0992E` | `0x191E` | [SAI_Valve_Open_Time](/maps/emissions#sai-valve-open-time) | Word 2D | 4×1 | Emissions (SAI, EVAP) |
| `0x09950` | `0x1940` | [Unknown_09950](/maps/unidentified#unknown-09950) | Word 2D | 4×1 | Unidentified maps |
| `0x0996A` | `0x195A` | [Unknown_0996A](/maps/unidentified#unknown-0996a) | Word 2D | 4×1 | Unidentified maps |
| `0x09984` | `0x1974` | [Unknown_09984](/maps/unidentified#unknown-09984) | Byte 2D | 4×1 | Unidentified maps |
| `0x09996` | `0x1986` | [Unknown_09996](/maps/unidentified#unknown-09996) | Byte 2D | 4×1 | Unidentified maps |
| `0x099A8` | `0x1998` | [Unknown_099A8](/maps/unidentified#unknown-099a8) | Byte 2D | 4×1 | Unidentified maps |
| `0x099E2` | `0x19D2` | [Unknown_099E2](/maps/unidentified#unknown-099e2) | Word 2D | 4×1 | Unidentified maps |
| `0x09A10` | `0x1A00` | [RPM_AntiJerk_RPM](/maps/drivability#rpm-antijerk-rpm) | Byte 2D | 16×1 | RPM & drivability |
| `0x09A3A` | `0x1A2A` | [RPM_AntiJerk_Speed](/maps/drivability#rpm-antijerk-speed) | Byte 2D | 5×1 | RPM & drivability |
| `0x09A62` | `0x1A52` | [Ignition_Efficiency](/maps/ignition#ignition-efficiency) | Byte 2D | 11×1 | Ignition & knock |
| `0x09A82` | `0x1A72` | [Unknown_09A82](/maps/unidentified#unknown-09a82) | Byte 2D | 11×1 | Unidentified maps |
| `0x09AA2` | `0x1A92` | [Unknown_09AA2](/maps/unidentified#unknown-09aa2) | Byte 2D | 6×1 | Unidentified maps |
| `0x09AB8` | `0x1AA8` | [Unknown_09AB8](/maps/unidentified#unknown-09ab8) | Byte 2D | 6×1 | Unidentified maps |
| `0x09ACE` | `0x1ABE` | [Unknown_09ACE](/maps/unidentified#unknown-09ace) | Byte 2D | 4×1 | Unidentified maps |
| `0x09AE0` | `0x1AD0` | [Torque](/maps/air#torque) | Byte 3D | 11×10 | Air, load & throttle |
| `0x09B72` | `0x1B62` | [Unknown_09B72](/maps/unidentified#unknown-09b72) | Byte 3D | 11×7 | Unidentified maps |
| `0x09BE0` | `0x1BD0` | [Unknown_09BE0](/maps/unidentified#unknown-09be0) | Byte 3D | 11×7 | Unidentified maps |
| `0x09C4E` | `0x1C3E` | [Unknown_09C4E](/maps/unidentified#unknown-09c4e) | Byte 3D | 11×7 | Unidentified maps |
| `0x09CBC` | `0x1CAC` | [Unknown_09CBC](/maps/unidentified#unknown-09cbc) | Byte 3D | 9×4 | Unidentified maps |
| `0x09CFC` | `0x1CEC` | [Unknown_09CFC](/maps/unidentified#unknown-09cfc) | Byte 3D | 4×4 | Unidentified maps |
| `0x09D22` | `0x1D12` | [ICV_Duty_ASC](/maps/idle#icv-duty-asc) | Byte 3D | 6×6 | Idle control (ICV) |
| `0x09D60` | `0x1D50` | [Unknown_09D60](/maps/unidentified#unknown-09d60) | Byte 2D | 6×1 | Unidentified maps |
| `0x09D78` | `0x1D68` | [Unknown_09D78](/maps/unidentified#unknown-09d78) | Byte 2D | 16×1 | Unidentified maps |
| `0x09DA2` | `0x1D92` | [Unknown_09DA2](/maps/unidentified#unknown-09da2) | Byte 2D | 4×1 | Unidentified maps |
| `0x09DB4` | `0x1DA4` | [Unknown_09DB4](/maps/unidentified#unknown-09db4) | Byte 2D | 4×1 | Unidentified maps |
| `0x09DC6` | `0x1DB6` | [Unknown_09DC6](/maps/unidentified#unknown-09dc6) | Byte 2D | 4×1 | Unidentified maps |
| `0x09DD8` | `0x1DC8` | [Unknown_09DD8](/maps/unidentified#unknown-09dd8) | Byte 2D | 5×1 | Unidentified maps |
| `0x09E0C` | `0x1DFC` | [Unknown_09E0C](/maps/unidentified#unknown-09e0c) | Byte 2D | 3×1 | Unidentified maps |
| `0x09E1C` | `0x1E0C` | [Knock1](/maps/ignition#knock1) | Byte 3D | 12×4 | Ignition & knock |
| `0x09E6A` | `0x1E5A` | [Knock2](/maps/ignition#knock2) | Byte 3D | 12×4 | Ignition & knock |
| `0x09EB8` | `0x1EA8` | [Knock3](/maps/ignition#knock3) | Byte 3D | 12×4 | Ignition & knock |
| `0x09F06` | `0x1EF6` | [Knock4](/maps/ignition#knock4) | Byte 3D | 12×4 | Ignition & knock |
| `0x09F54` | `0x1F44` | [Unknown_09F54](/maps/unidentified#unknown-09f54) | Byte 2D | 8×1 | Unidentified maps |
| `0x09F6E` | `0x1F5E` | [Ignition_Closed_Throttle](/maps/ignition#ignition-closed-throttle) | Byte 2D | 8×1 | Ignition & knock |
| `0x09F88` | `0x1F78` | [Unknown_09F88](/maps/unidentified#unknown-09f88) | Byte 2D | 8×1 | Unidentified maps |
| `0x09FA2` | `0x1F92` | [Unknown_09FA2](/maps/unidentified#unknown-09fa2) | Byte 2D | 10×1 | Unidentified maps |
| `0x09FC0` | `0x1FB0` | [Unknown_09FC0](/maps/unidentified#unknown-09fc0) | Byte 2D | 8×1 | Unidentified maps |
| `0x09FDA` | `0x1FCA` | [Unknown_09FDA](/maps/unidentified#unknown-09fda) | Byte 2D | 8×1 | Unidentified maps |
| `0x09FF4` | `0x1FE4` | [Unknown_09FF4](/maps/unidentified#unknown-09ff4) | Byte 2D | 8×1 | Unidentified maps |
| `0x0A00E` | `0x1FFE` | [Unknown_0A00E](/maps/unidentified#unknown-0a00e) | Byte 2D | 16×1 | Unidentified maps |
| `0x0A038` | `0x2028` | [Unknown_0A038](/maps/unidentified#unknown-0a038) | Byte 2D | 8×1 | Unidentified maps |
| `0x0A052` | `0x2042` | [Unknown_0A052](/maps/unidentified#unknown-0a052) | Byte 2D | 8×1 | Unidentified maps |
| `0x0A06C` | `0x205C` | [Unknown_0A06C](/maps/unidentified#unknown-0a06c) | Byte 2D | 8×1 | Unidentified maps |
| `0x0A086` | `0x2076` | [Unknown_0A086](/maps/unidentified#unknown-0a086) | Byte 2D | 12×1 | Unidentified maps |
| `0x0A0A8` | `0x2098` | [Unknown_0A0A8](/maps/unidentified#unknown-0a0a8) | Byte 2D | 12×1 | Unidentified maps |
| `0x0A0CA` | `0x20BA` | [Unknown_0A0CA](/maps/unidentified#unknown-0a0ca) | Byte 2D | 16×1 | Unidentified maps |
| `0x0A0F4` | `0x20E4` | [Unknown_0A0F4](/maps/unidentified#unknown-0a0f4) | Byte 2D | 16×1 | Unidentified maps |
| `0x0A11E` | `0x210E` | [Unknown_0A11E](/maps/unidentified#unknown-0a11e) | Byte 2D | 16×1 | Unidentified maps |
| `0x0A148` | `0x2138` | [Unknown_0A148](/maps/unidentified#unknown-0a148) | Byte 2D | 12×1 | Unidentified maps |
| `0x0A16A` | `0x215A` | [Unknown_0A16A](/maps/unidentified#unknown-0a16a) | Byte 3D | 4×6 | Unidentified maps |
| `0x0A19A` | `0x218A` | [Unknown_0A19A](/maps/unidentified#unknown-0a19a) | Byte 3D | 16×7 | Unidentified maps |
| `0x0A230` | `0x2220` | [Unknown_0A230](/maps/unidentified#unknown-0a230) | Byte 3D | 8×8 | Unidentified maps |
| `0x0A28E` | `0x227E` | [Fallback_Injection](/maps/fuel#fallback-injection) | Byte 3D | 16×12 | Injection & fuel |
| `0x0A37C` | `0x236C` | [Unknown_0A37C](/maps/unidentified#unknown-0a37c) | Byte 2D | 6×1 | Unidentified maps |
| `0x0A392` | `0x2382` | [Unknown_0A392](/maps/unidentified#unknown-0a392) | Byte 2D | 6×1 | Unidentified maps |
| `0x0A3BA` | `0x23AA` | [Unknown_0A3BA](/maps/unidentified#unknown-0a3ba) | Byte 2D | 16×1 | Unidentified maps |
| `0x0A3E4` | `0x23D4` | [Unknown_0A3E4](/maps/unidentified#unknown-0a3e4) | Byte 2D | 16×1 | Unidentified maps |
| `0x0A40E` | `0x23FE` | [Unknown_0A40E](/maps/unidentified#unknown-0a40e) | Byte 2D | 4×1 | Unidentified maps |
| `0x0A420` | `0x2410` | [Unknown_0A420](/maps/unidentified#unknown-0a420) | Byte 2D | 4×1 | Unidentified maps |
| `0x0A432` | `0x2422` | [Unknown_0A432](/maps/unidentified#unknown-0a432) | Byte 2D | 4×1 | Unidentified maps |
| `0x0A444` | `0x2434` | [Deceleration_Delay](/maps/fuel#deceleration-delay) | Byte 2D | 4×1 | Injection & fuel |
| `0x0A456` | `0x2446` | [Unknown_0A456](/maps/unidentified#unknown-0a456) | Byte 2D | 4×1 | Unidentified maps |
| `0x0A468` | `0x2458` | [Fuel_Cut_Deceleration](/maps/fuel#fuel-cut-deceleration) | Byte 2D | 4×1 | Injection & fuel |
| `0x0A47A` | `0x246A` | [Unknown_0A47A](/maps/unidentified#unknown-0a47a) | Byte 2D | 2×1 | Unidentified maps |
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
