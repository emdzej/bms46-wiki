# RAM variables

Variables referenced by the maps (input axes and outputs). Address space `0xFF8000+` is on-chip RAM.
Scaling: `physical = raw × factor + offset`.

| Address | Name | Type | Scaling | Unit | Used as |
|---|---|---|---|---|---|
| `0xFF82B6` | Injection_DryWall_Priming | byte | raw |  | output of Injection_DryWall_Priming |
| `0xFF82B7` | Injection_WetWall_Priming | byte | raw |  | output of Injection_WetWall_Priming |
| `0xFF830A` | Engine_Coolant_Temp | word | x × 0.00293 − 48 | °C | input of SAI_Pump_Max_RunTime; input of SAI_Pump_Min_RunTime; input of SAI_Valve_Open_Time; input of Unknown_09950; input of Unknown_0996A |
| `0xFF8312` | Engine_Coolant_Temp_Raw | word | x × 8.4e-05 | V | input of Coolant_Temp |
| `0xFF8314` | Engine_Coolant_Temp_Word | word | x × 0.00293 − 48 | °C | output of Coolant_Temp |
| `0xFF8316` | Engine_Coolant_Temp | byte | x × 0.75 − 48 | °C | input of Crank_End_RPM_Threshold; input of Deceleration_Delay; input of ICV_Added_Min_Duty; input of ICV_Base_Duty; input of ICV_Crank_Coolant; input of ICV_Crank_HoldOff_Time; input of ICV_Crank_Max_RPM; input of ICV_Cutoff_Duty; input of ICV_Gear_Duty_Base; input of ICV_Gear_Slew_InGear; input of  |
| `0xFF8317` | Vehicle_Ambient_Temp | byte | raw |  | input of Lambda1; input of Lambda2 |
| `0xFF831E` | Engine_IAT_Raw | word | x × 8.4e-05 | V | input of Engine_IAT |
| `0xFF8320` | Engine_IAT_Word | word | x × 0.00293 − 48 | °C | output of Engine_IAT |
| `0xFF8322` | Engine_IAT | byte | x × 0.75 − 48 | °C | input of ICV_Correction_No_AC; input of Ignition_IAT; input of MAF_Correction_IAT; input of Throttle_Correction_IAT; input of Unknown_08C72; input of Unknown_08FCE; input of Unknown_09048; input of Unknown_09CFC; input of Unknown_09DA2; input of Unknown_0A16A |
| `0xFF8324` | Engine_Radiator_Temp_Raw | word | x × 8.4e-05 | V | input of Radiator_Temp |
| `0xFF8326` | Engine_Radiator_Temp_Target | word | x × 0.00293 − 48 | °C | output of Radiator_Temp |
| `0xFF8328` | Engine_Radiator_Temp | byte | x × 0.75 − 48 | °C | input of EFAN_Correction_Temp |
| `0xFF832A` | Engine_Alternator | byte | x × 0.094 | V | input of ICV_Correction_Voltage; input of Injector_Latency; input of Lambda1_Heating; input of Lambda2_Heating |
| `0xFF832C` | Engine_Voltage | byte | x × 0.094 | V | input of Dwell_Angle |
| `0xFF832D` | Vehicle_Speed | byte | raw | km/h | input of EFAN_Correction_Speed; input of ICV_Correction_Speed; input of RPM_AntiJerk_Speed; input of Unknown_084F4; input of Unknown_086E4 |
| `0xFF8334` | Engine_RPM | byte | x × 40 | RPM | input of Baro_Correction_Throttle_Max; input of Baro_Correction_Throttle_Min; input of DISA_Disable; input of DISA_Enable; input of Desired_Injection; input of Dwell_Angle; input of EVAP_Load_Threshold; input of Fallback_Injection; input of Fuel_Cut_Deceleration; input of ICV_Correction_AC; input of |
| `0xFF8336` | Engine_RPM_Word | word | x × 0.15625 | RPM | input of MAF_Filter_Idle; input of MAF_Filter_Normal |
| `0xFF8358` | Engine_RPM_Delta | byte | x × 40 | RPM | input of ICV_Base_DGain_Falling; input of ICV_Base_DGain_Rising; input of Unknown_0A432 |
| `0xFF8374` | Engine_TPS_Voltage_Byte | byte | raw |  | input of Lambda_Trans_Delay_Throttle; input of TPS_Temp_Gain; input of Unknown_097EE; input of Unknown_0A47A |
| `0xFF8378` | `BYTE_00ff8378` | byte | raw |  | input of Unknown_08FCE |
| `0xFF8379` | Engine_Lambda2_Target | byte | raw |  | output of Lambda2_Running |
| `0xFF837C` | Engine_Load | byte | x × 0.715 | kg/h | input of Desired_Injection; input of Fallback_Injection; input of Ignition_Idle; input of Ignition_Knock_Prevention; input of Ignition_Normal; input of Ignition_Normal_Coolant; input of Ignition_Normal_IAT; input of Ignition_WOT; input of Ignition_WOT_Coolant; input of Ignition_WOT_IAT; input of Inj |
| `0xFF8388` | Engine_Airflow | byte | raw |  | input of MAF_Correction |
| `0xFF8389` | Dummy_Result | byte | raw | * | output of Baro_Correction_Throttle_Max; output of Baro_Correction_Throttle_Min; output of Crank_End_RPM_Threshold; output of ICV_Base_DGain_Falling; output of ICV_Base_DGain_Rising; output of ICV_Crank_HoldOff_Time; output of Ignition_Idle_Trim_Falling; output of Ignition_Idle_Trim_Rising; output of |
| `0xFF838A` | `WORD_00ff838a` | word | raw |  | output of ICV_Base_IGain_StepDown; output of ICV_Base_IGain_StepUp; output of ICV_Base_PGain; output of ICV_Correction_AFR |
| `0xFF838C` | MAF_Filter_Normal | word | raw |  | output of MAF_Filter_Normal |
| `0xFF838E` | MAF_Filter_Idle | word | raw |  | output of MAF_Filter_Idle |
| `0xFF8390` | `BYTE_00ff8390` | byte | raw |  | output of MAF_Correction |
| `0xFF8391` | Engine_Lambda2_Correction | byte | raw |  | output of Unknown_09048 |
| `0xFF8392` | `BYTE_00ff8392` | byte | raw |  | output of Unknown_08FCE |
| `0xFF8393` | MAF_Correction_IAT | byte | raw |  | output of MAF_Correction_IAT |
| `0xFF8394` | MAF_Limp_Mode | byte | raw |  | output of MAF_Limp_Mode |
| `0xFF8395` | Engine_Crank_Load | byte | raw |  | output of MAF_Crank_Load |
| `0xFF8396` | `BYTE_00ff8396` | byte | raw |  | output of Unknown_08FB8 |
| `0xFF83A4` | `BYTE_00ff83a4` | byte | raw |  | output of Unknown_09F54 |
| `0xFF83A5` | Engine_Ignition_Closed | byte | x × 0.75 − 22.5 | ° | output of Ignition_Closed_Throttle |
| `0xFF83A6` | `BYTE_00ff83a6` | byte | raw |  | output of Unknown_09F88 |
| `0xFF83A7` | `BYTE_00ff83a7` | byte | raw |  | output of Unknown_09FA2 |
| `0xFF83A8` | `BYTE_00ff83a8` | byte | raw |  | output of Unknown_09FC0 |
| `0xFF83A9` | `BYTE_00ff83a9` | byte | raw |  | output of Unknown_09FDA |
| `0xFF83AA` | `BYTE_00ff83aa` | byte | raw |  | output of Unknown_0A16A |
| `0xFF83AB` | `BYTE_00ff83ab` | byte | raw |  | output of Unknown_0A19A |
| `0xFF83AC` | Engine_Knock1 | byte | raw |  | output of Knock1 |
| `0xFF83AD` | Engine_Knock2 | byte | raw |  | output of Knock2 |
| `0xFF83AE` | Engine_Knock3 | byte | raw |  | output of Knock3 |
| `0xFF83AF` | Engine_Knock4 | byte | raw |  | output of Knock4 |
| `0xFF83B0` | `BYTE_00ff83b0` | byte | raw |  | output of Unknown_09E0C |
| `0xFF83B2` | `BYTE_00ff83b2` | byte | raw |  | output of Unknown_0A038 |
| `0xFF83B3` | `BYTE_00ff83b3` | byte | raw |  | output of Unknown_0A052 |
| `0xFF83B4` | `BYTE_00ff83b4` | byte | raw |  | output of Unknown_0A06C |
| `0xFF83B5` | `BYTE_00ff83b5` | byte | raw |  | output of Unknown_0A00E |
| `0xFF83B6` | `BYTE_00ff83b6` | byte | raw |  | output of Unknown_0A230 |
| `0xFF83B7` | `BYTE_00ff83b7` | byte | raw |  | output of Fallback_Injection |
| `0xFF83B8` | `BYTE_00ff83b8` | byte | raw |  | output of Unknown_0A086 |
| `0xFF83B9` | `BYTE_00ff83b9` | byte | raw |  | output of Unknown_0A0A8 |
| `0xFF83BA` | `BYTE_00ff83ba` | byte | raw |  | output of Unknown_0A0CA |
| `0xFF83BB` | `BYTE_00ff83bb` | byte | raw |  | output of Unknown_0A0F4 |
| `0xFF83BC` | `BYTE_00ff83bc` | byte | raw |  | output of Unknown_0A11E |
| `0xFF83BD` | `BYTE_00ff83bd` | byte | raw |  | output of Unknown_09FF4 |
| `0xFF83BE` | `BYTE_00ff83be` | byte | raw |  | output of Unknown_0A148 |
| `0xFF8408` | `BYTE_00ff8408` | byte | raw |  | output of Unknown_0A37C |
| `0xFF8409` | `BYTE_00ff8409` | byte | raw |  | output of Unknown_0A392 |
| `0xFF840E` | `BYTE_00ff840e` | byte | raw |  | output of Unknown_09D78 |
| `0xFF840F` | `BYTE_00ff840f` | byte | raw |  | output of Unknown_09DA2 |
| `0xFF8410` | `BYTE_00ff8410` | byte | raw |  | output of Unknown_09DD8 |
| `0xFF8411` | `BYTE_00ff8411` | byte | raw |  | output of Unknown_09DB4 |
| `0xFF8412` | `BYTE_00ff8412` | byte | raw |  | output of Unknown_09DC6 |
| `0xFF841F` | Ignition_Crank_Temp | byte | x × 0.75 − 22.5 | ° | output of Ignition_Crank_Temp |
| `0xFF8420` | Ignition_Crank_RPM | byte | x × 0.75 − 22.5 | ° | output of Ignition_Crank_RPM |
| `0xFF8421` | Ignition_Edge | byte | x × 0.75 − 22.5 | ° | output of Ignition_Edge |
| `0xFF8422` | Ignition_Idle | byte | x × 0.75 − 22.5 |  | output of Ignition_Idle |
| `0xFF8423` | Ignition_Idle_No_ICV | byte | x × 0.75 − 22.5 | ° | output of Ignition_Idle_No_ICV |
| `0xFF8424` | Ignition_WOT | byte | x × 0.75 − 22.5 | ° | output of Ignition_WOT |
| `0xFF8425` | Ignition_Normal | byte | x × 0.75 − 22.5 | ° | output of Ignition_Normal |
| `0xFF8426` | Ignition_On_Knock | byte | x × 0.75 − 22.5 | ° | output of Ignition_Knock_Prevention |
| `0xFF8427` | Ignition_IAT | byte | x − 120 |  | output of Ignition_IAT |
| `0xFF8428` | Ignition_Coolant_Temp | byte | x − 120 |  | output of Ignition_Coolant_Temp |
| `0xFF8429` | Ignition_WOT_IAT | byte | raw |  | output of Ignition_WOT_IAT |
| `0xFF842A` | Ignition_Normal_IAT | byte | raw |  | output of Ignition_Normal_IAT |
| `0xFF842B` | Ignition_WOT_Coolant | byte | raw |  | output of Ignition_WOT_Coolant |
| `0xFF842C` | Ignition_Normal_Coolant | byte | raw |  | output of Ignition_Normal_Coolant |
| `0xFF842D` | Dwell_Angle | byte | x × 0.75 − 22.5 | ° | output of Dwell_Angle |
| `0xFF8430` | Engine_ICV_Target | word | x × 0.0125 | kg/h | input of ICV_Correction_AFR |
| `0xFF8432` | Engine_ICV_Correction | byte | x × 0.078 | kg/h | output of ICV_Correction_Voltage |
| `0xFF8434` | `BYTE_00ff8434` | byte | raw |  | output of Unknown_088A0 |
| `0xFF843E` | Engine_RPM_Idle_Error | word | x × 0.15625 | RPM | input of ICV_Base_IGain_StepDown; input of ICV_Base_IGain_StepUp; input of ICV_Base_PGain |
| `0xFF8440` | ICV_Neutral_Min_Duty | byte | raw |  | output of ICV_Neutral_Min_Duty |
| `0xFF8441` | ICV_Base_Duty | byte | raw |  | output of ICV_Base_Duty |
| `0xFF8442` | ICV_InGear_Duty | byte | raw |  | output of ICV_InGear_Duty |
| `0xFF8443` | ICV_InGear_AC_Duty | byte | raw |  | output of ICV_InGear_AC_Duty |
| `0xFF8444` | Engine_RPM_Slew_Rate | byte | raw |  | output of ICV_RPM_Slew_Rate |
| `0xFF8445` | ICV_Crank_Max_RPM | byte | x × 10 | RPM | output of ICV_Crank_Max_RPM |
| `0xFF8446` | ICV_Duty_Crank1 | byte | raw |  | output of ICV_Crank_Coolant |
| `0xFF8447` | ICV_Duty_Crank2 | byte | raw |  | output of ICV_Crank_RPM |
| `0xFF8448` | ICV_Cutoff_Duty | byte | raw |  | output of ICV_Cutoff_Duty |
| `0xFF8449` | ICV_Duty_Warm | byte | raw |  | output of ICV_Warm |
| `0xFF844A` | ICV_Correction_Speed | byte | x − 128 |  | output of ICV_Correction_Speed |
| `0xFF844B` | `BYTE_00ff844b` | byte | raw |  | output of Unknown_089DA |
| `0xFF8455` | ICV_Gear_Duty_Base | byte | raw |  | output of ICV_Gear_Duty_Base |
| `0xFF8456` | ICV_Gear_Slew_Neutral | byte | raw |  | output of ICV_Gear_Slew_Neutral |
| `0xFF8457` | ICV_Gear_Slew_InGear | byte | raw |  | output of ICV_Gear_Slew_InGear |
| `0xFF8458` | ICV_EFAN_Duty | byte | raw |  | output of ICV_EFAN_Duty |
| `0xFF8460` | ICV_Overrun_Min_Load | byte | x × 0.715 | kg/h | output of ICV_Overrun_Min_Load |
| `0xFF8465` | RPM_Idle_Error_Scaled | byte | raw | RPM | input of Ignition_Idle_Trim_Falling; input of Ignition_Idle_Trim_Rising |
| `0xFF8467` | ICV_PostCrank_Time | byte | x × 20 | ms | output of ICV_PostCrank_HoldOff_Time |
| `0xFF846C` | ICV_Added_Min_Duty | byte | raw |  | input of Unknown_08B60; output of ICV_Added_Min_Duty |
| `0xFF846D` | `BYTE_00ff846d` | byte | raw |  | output of Unknown_08B60 |
| `0xFF846E` | `BYTE_00ff846e` | byte | raw |  | output of Unknown_08B76 |
| `0xFF8476` | Engine_Ignition_Advance_CYL1 | byte | x × 0.75 − 22.5 | ° | input of Unknown_0A230 |
| `0xFF8478` | `BYTE_00ff8478` | byte | raw |  | input of Unknown_088A0; input of Unknown_089DA |
| `0xFF847D` | `BYTE_00ff847d` | byte | raw |  | output of Unknown_08D26 |
| `0xFF847E` | `BYTE_00ff847e` | byte | raw |  | output of Unknown_08D3A |
| `0xFF847F` | `BYTE_00ff847f` | byte | raw |  | output of Unknown_08D54 |
| `0xFF8480` | `BYTE_00ff8480` | byte | raw |  | output of Unknown_08E68 |
| `0xFF8481` | `BYTE_00ff8481` | byte | raw |  | output of Unknown_08D98 |
| `0xFF8482` | `BYTE_00ff8482` | byte | raw |  | output of Unknown_08DCC |
| `0xFF8483` | `BYTE_00ff8483` | byte | raw |  | output of Unknown_08CD8 |
| `0xFF8484` | `BYTE_00ff8484` | byte | raw |  | output of Unknown_08D10 |
| `0xFF8485` | `BYTE_00ff8485` | byte | raw |  | output of Unknown_08CFA |
| `0xFF8486` | `BYTE_00ff8486` | byte | raw |  | output of Unknown_08E1A |
| `0xFF8487` | `BYTE_00ff8487` | byte | raw |  | output of Unknown_08CE6 |
| `0xFF8489` | `BYTE_00ff8489` | byte | raw |  | input of Unknown_08B76 |
| `0xFF848E` | Engine_Throttle_Angle | byte | x × 0.391 | ° | input of Lambda2_Running; input of MAF_Correction; input of MAF_Limp_Mode; input of Throttle_Correction_AFR; input of Unknown_082E4 |
| `0xFF8499` | Throttle_Angle_Idle | byte | x × 0.898544 | ° | output of Throttle_Angle_Idle |
| `0xFF849A` | Throttle_Angle_WOT | byte | x × 0.898544 | ° | output of Throttle_Angle_WOT |
| `0xFF84A6` | Cranking_Timer | byte | x × 2 | ms | input of Unknown_08BF0 |
| `0xFF84A7` | `BYTE_00ff84a7` | byte | raw |  | output of Unknown_08BCC |
| `0xFF84A8` | `BYTE_00ff84a8` | byte | raw |  | output of Unknown_08BE2 |
| `0xFF84A9` | `BYTE_00ff84a9` | byte | raw |  | output of Unknown_08BF0 |
| `0xFF84AA` | Manifold_Drying_Delay | byte | x × 0.15625 | ms | output of Manifold_Drying_Delay |
| `0xFF84B0` | Injection_Correction | byte | x − 128 | ms | output of Injection_Idle; output of Injection_Idle_No_ICV; output of Injection_Normal; output of Injection_WOT |
| `0xFF84B1` | Injector_Latency | byte | raw | ms | output of Injector_Latency |
| `0xFF84B2` | Injection_Target | byte | x − 128 | ms | output of Injection_Idle_Coolant; output of Unknown_09568 |
| `0xFF84BC` | Injection_Cold_Enrich | byte | x − 128 | ms | output of Injection_Cold_Enrichment |
| `0xFF84C0` | `BYTE_00ff84c0` | byte | raw |  | output of Unknown_08C5C |
| `0xFF84C1` | `BYTE_00ff84c1` | byte | raw |  | output of Unknown_08C72 |
| `0xFF84CA` | Injector_Crank_Period | word | raw | ms | output of Injector_Crank_Period |
| `0xFF84DA` | Injector_Crank_Virtual | word | raw |  | input of Injector_Crank_Period |
| `0xFF84DC` | `BYTE_00ff84dc` | byte | raw |  | output of Unknown_0A420 |
| `0xFF84DD` | `BYTE_00ff84dd` | byte | raw |  | output of Unknown_0A432 |
| `0xFF84DE` | `BYTE_00ff84de` | byte | raw |  | output of Unknown_0A40E |
| `0xFF84DF` | `BYTE_00ff84df` | byte | raw |  | output of Deceleration_Delay |
| `0xFF84E0` | `BYTE_00ff84e0` | byte | raw |  | output of Unknown_0A3BA |
| `0xFF84E1` | `BYTE_00ff84e1` | byte | raw |  | output of Unknown_0A3E4 |
| `0xFF84E2` | `BYTE_00ff84e2` | byte | raw |  | output of Unknown_0A456 |
| `0xFF84E3` | `BYTE_00ff84e3` | byte | raw |  | output of Fuel_Cut_Deceleration |
| `0xFF84E4` | `BYTE_00ff84e4` | byte | raw |  | output of Unknown_0A47A |
| `0xFF84E7` | `BYTE_00ff84e7` | byte | raw |  | input of Unknown_0A3BA; input of Unknown_0A3E4 |
| `0xFF84F9` | Lambda_Base_PGain | byte | raw |  | output of Lambda_PGain |
| `0xFF84FA` | Lambda_Base_IGain | byte | raw |  | output of Lambda_IGain |
| `0xFF84FB` | Lambda_Base_DGain | byte | raw |  | output of Lambda_DGain |
| `0xFF8503` | Lambda_Load_Thresh | byte | x × 0.715 | kg/h | output of Lambda_OL_Load_Threshold |
| `0xFF8517` | Lambda_Crossing_Delay | byte | x × 10 | ms | output of Lambda_Crossing_Delay |
| `0xFF8520` | Lambda_Load_Thresh2 | byte | x × 0.715 | kg/h | output of Lambda_Load_Threshold |
| `0xFF8537` | `BYTE_00ff8537` | byte | raw |  | output of Unknown_09336 |
| `0xFF853D` | EVAP_Load_Thresh | byte | x × 0.715 | kg/h | output of EVAP_Load_Threshold |
| `0xFF856A` | `BYTE_00ff856a` | byte | raw |  | input of Unknown_0823C |
| `0xFF856C` | `BYTE_00ff856c` | byte | raw |  | input of Unknown_081FE |
| `0xFF856D` | `BYTE_00ff856d` | byte | raw |  | output of Unknown_0823C |
| `0xFF856E` | `BYTE_00ff856e` | byte | raw |  | output of Unknown_081FE |
| `0xFF8572` | Throttle_Angle_Max | byte | x × 0.898544 | ° | output of Throttle_Angle_Max |
| `0xFF8579` | Engine_DISA_ON_Load | byte | x × 0.715 | kg/h | output of DISA_Enable |
| `0xFF857A` | Engine_DISA_OFF_Load | byte | x × 0.715 | kg/h | output of DISA_Disable |
| `0xFF8582` | `BYTE_00ff8582` | byte | raw |  | output of Ignition_Efficiency |
| `0xFF8583` | `BYTE_00ff8583` | byte | raw |  | output of Unknown_09A82 |
| `0xFF8584` | `BYTE_00ff8584` | byte | raw |  | output of Unknown_09AA2 |
| `0xFF8585` | `BYTE_00ff8585` | byte | raw |  | output of Unknown_09AB8 |
| `0xFF8586` | Engine_Torque | byte | x × 2 | Nm | output of Torque |
| `0xFF8587` | `BYTE_00ff8587` | byte | raw |  | output of Unknown_09B72 |
| `0xFF8588` | `BYTE_00ff8588` | byte | raw |  | output of Unknown_09BE0 |
| `0xFF8589` | `BYTE_00ff8589` | byte | raw |  | output of Unknown_09C4E |
| `0xFF858A` | `BYTE_00ff858a` | byte | raw |  | output of Unknown_09CBC |
| `0xFF858B` | `BYTE_00ff858b` | byte | raw |  | output of Unknown_09CFC |
| `0xFF858C` | ICV_Duty_ASC | byte | x × 16 |  | output of ICV_Duty_ASC |
| `0xFF858D` | `BYTE_00ff858d` | byte | raw |  | output of Unknown_09D60 |
| `0xFF859F` | `BYTE_00ff859f` | byte | raw |  | input of Unknown_09A82 |
| `0xFF85A1` | `BYTE_00ff85a1` | byte | raw |  | input of Ignition_Efficiency |
| `0xFF85BC` | `BYTE_00ff85bc` | byte | raw |  | input of Unknown_086C0; input of Unknown_08762 |
| `0xFF85CE` | ASC_Torque_Reduction | byte | raw | Nm | input of ICV_Duty_ASC |
| `0xFF85CF` | `BYTE_00ff85cf` | byte | raw |  | output of Unknown_09ACE |
| `0xFF85DE` | Vehicle_Torque_Correction_AC | byte | raw | Nm | input of ICV_Correction_AC |
| `0xFF85DF` | ICV_Correction_AC | byte | raw |  | output of ICV_Correction_AC |
| `0xFF85E0` | ICV_Correction_No_AC | byte | raw |  | output of ICV_Correction_No_AC |
| `0xFF85E1` | `BYTE_00ff85e1` | byte | raw |  | output of Unknown_082E4 |
| `0xFF85E5` | Lambda1_Heating | byte | x × 0.390625 | % | output of Lambda1_Heating |
| `0xFF85E6` | Lambda2_Heating | byte | x × 0.390625 | % | output of Lambda2_Heating |
| `0xFF8603` | Min_Closed_Loop_Load | byte | x × 0.715 | kg/h | output of Min_Closed_Loop_Load |
| `0xFF8604` | `BYTE_00ff8604` | byte | raw |  | output of Unknown_097DC |
| `0xFF860E` | `BYTE_00ff860e` | byte | raw |  | output of Unknown_09802 |
| `0xFF860F` | `BYTE_00ff860f` | byte | raw |  | output of Unknown_09828 |
| `0xFF8614` | `BYTE_00ff8614` | byte | raw |  | output of Unknown_097EE |
| `0xFF8615` | Lambda_Trans_Delay_Throttle | byte | raw |  | output of Lambda_Trans_Delay_Throttle |
| `0xFF862A` | `BYTE_00ff862a` | byte | raw |  | output of Unknown_09896 |
| `0xFF8640` | `BYTE_00ff8640` | byte | raw |  | input of Unknown_098BC |
| `0xFF8641` | `BYTE_00ff8641` | byte | raw |  | input of Unknown_098BC |
| `0xFF8642` | `BYTE_00ff8642` | byte | raw |  | output of Unknown_098BC |
| `0xFF8654` | `WORD_00ff8654` | word | raw |  | input of Unknown_099E2 |
| `0xFF8656` | Engine_Throttle_Percentage2 | byte | x × 0.391 | % | input of Throttle_Response_Time; output of Throttle_Correction_AFR |
| `0xFF8657` | Engine_Throttle_Response_Time | byte | raw | ms | output of Throttle_Response_Time |
| `0xFF8658` | Engine_AFR2 | byte | x × 0.2 | kg/h | input of Throttle_Correction_AFR |
| `0xFF8754` | `WORD_00ff8754` | word | raw |  | output of Unknown_08524 |
| `0xFF8758` | `BYTE_00ff8758` | byte | raw |  | output of Unknown_08322 |
| `0xFF876C` | `BYTE_00ff876c` | byte | raw |  | output of Unknown_08344 |
| `0xFF876D` | `BYTE_00ff876d` | byte | raw |  | output of Unknown_0835A |
| `0xFF876E` | `BYTE_00ff876e` | byte | raw |  | output of Unknown_0836C |
| `0xFF876F` | `BYTE_00ff876f` | byte | raw |  | output of Unknown_083CA |
| `0xFF8770` | `BYTE_00ff8770` | byte | raw |  | output of Unknown_08428 |
| `0xFF8771` | `BYTE_00ff8771` | byte | raw |  | output of Unknown_08486 |
| `0xFF8772` | `BYTE_00ff8772` | byte | raw |  | output of Unknown_08498 |
| `0xFF8773` | `BYTE_00ff8773` | byte | raw |  | output of Unknown_084C8 |
| `0xFF87D8` | `BYTE_00ff87d8` | byte | raw |  | output of Unknown_086D2 |
| `0xFF87D9` | `BYTE_00ff87d9` | byte | raw |  | output of Unknown_086C0 |
| `0xFF87DA` | `BYTE_00ff87da` | byte | raw |  | output of Unknown_08774 |
| `0xFF87DB` | `BYTE_00ff87db` | byte | raw |  | output of Unknown_086E4 |
| `0xFF87DC` | `BYTE_00ff87dc` | byte | raw |  | output of Unknown_086F6 |
| `0xFF87DD` | `BYTE_00ff87dd` | byte | raw |  | output of Unknown_0873E |
| `0xFF87E6` | `BYTE_00ff87e6` | byte | raw |  | input of Unknown_086D2; input of Unknown_08750 |
| `0xFF87F2` | `WORD_00ff87f2` | word | raw |  | input of Unknown_08524 |
| `0xFF87F8` | `BYTE_00ff87f8` | byte | raw |  | output of Unknown_08708 |
| `0xFF87F9` | `BYTE_00ff87f9` | byte | raw |  | output of Unknown_08762 |
| `0xFF87FA` | `BYTE_00ff87fa` | byte | raw |  | output of Unknown_08750 |
| `0xFF87FB` | `BYTE_00ff87fb` | byte | raw |  | input of Unknown_086F6; input of Unknown_08708; input of Unknown_0873E |
| `0xFF87FE` | `BYTE_00ff87fe` | byte | raw |  | output of Lambda1 |
| `0xFF87FF` | `BYTE_00ff87ff` | byte | raw |  | output of Lambda2 |
| `0xFF8804` | Vehicle_AC_Fan_Level | byte | x × 6.67 | % | input of EFAN_Correction_AC |
| `0xFF880E` | Engine_EFAN_Duty | byte | x × 0.390625 | % | input of ICV_EFAN_Duty |
| `0xFF8812` | Engine_EFAN_Duty_AC | byte | x × 0.390625 | % | output of EFAN_Correction_AC |
| `0xFF8813` | Engine_EFAN_Duty_Temp | byte | x × 0.390625 | % | output of EFAN_Correction_Temp |
| `0xFF8814` | Engine_EFAN_Duty_Speed | byte | x × 0.390625 | % | output of EFAN_Correction_Speed |
| `0xFF883E` | `BYTE_00ff883e` | byte | raw |  | output of Unknown_09600 |
| `0xFF883F` | `BYTE_00ff883f` | byte | raw |  | output of Unknown_0962C |
| `0xFF8840` | `BYTE_00ff8840` | byte | raw |  | output of Unknown_09642 |
| `0xFF8841` | `BYTE_00ff8841` | byte | raw |  | output of Unknown_09658 |
| `0xFF8842` | `BYTE_00ff8842` | byte | raw |  | output of Unknown_0966E |
| `0xFF8843` | `BYTE_00ff8843` | byte | raw |  | output of Unknown_09684 |
| `0xFF8844` | `BYTE_00ff8844` | byte | raw |  | output of Unknown_096D0 |
| `0xFF8845` | `BYTE_00ff8845` | byte | raw |  | output of Unknown_0971C |
| `0xFF8846` | `BYTE_00ff8846` | byte | raw |  | output of Unknown_09732 |
| `0xFF88B2` | Engine_PeakAirflow_WOT | byte | raw |  | output of PeakAirflow_WOT |
| `0xFF88EE` | RPM_AntiJerk_Ratio | byte | raw |  | output of RPM_AntiJerk_Speed |
| `0xFF88EF` | RPM_AntiJerk_Gain | byte | raw |  | output of RPM_AntiJerk_RPM |
| `0xFF88F2` | RPM_AntiJerk_RPM | byte | x × 9.6 | RPM | input of RPM_AntiJerk_RPM |
| `0xFF891E` | SAI_Pump_Max_RunTime | word | raw |  | output of SAI_Pump_Max_RunTime |
| `0xFF8920` | SAI_Valve_Open_Time | word | raw |  | output of SAI_Valve_Open_Time |
| `0xFF8924` | SAI_Pump_Min_RunTime | word | raw |  | output of SAI_Pump_Min_RunTime |
| `0xFF892C` | `WORD_00ff892c` | word | raw |  | output of Unknown_09950 |
| `0xFF892E` | `WORD_00ff892e` | word | raw |  | output of Unknown_0996A |
| `0xFF8930` | `BYTE_00ff8930` | byte | raw |  | output of Unknown_09984 |
| `0xFF8931` | `BYTE_00ff8931` | byte | raw |  | output of Unknown_09996 |
| `0xFF8932` | `BYTE_00ff8932` | byte | raw |  | output of Unknown_099A8 |
| `0xFF894C` | `BYTE_00ff894c` | byte | raw |  | output of Desired_Injection |
| `0xFF8956` | `WORD_00ff8956` | word | raw |  | output of Unknown_099E2 |
