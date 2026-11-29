# RAM variables

Variables referenced by the maps (input axes and outputs). Address space `0xFF8000+` is on-chip RAM.
Scaling: `physical = raw × factor + offset`.

| Address | Name | Type | Scaling | Unit | Used as |
|---|---|---|---|---|---|
| `0xFF82B6` | Injection_DryWall_Priming | byte | raw |  | output of Injection_DryWall_Priming |
| `0xFF82B7` | Injection_WetWall_Priming | byte | raw |  | output of Injection_WetWall_Priming |
| `0xFF830A` | Engine_Coolant_Temp | word | x × 0.00293 − 48 | °C | input of SAI_Enrich_End_Time; input of SAI_Enrich_Start_Time; input of SAI_Pump_Max_RunTime; input of SAI_Pump_Min_RunTime; input of SAI_Valve_Open_Time |
| `0xFF8312` | Engine_Coolant_Temp_Raw | word | x × 8.4e-05 | V | input of Coolant_Temp |
| `0xFF8314` | Engine_Coolant_Temp_Word | word | x × 0.00293 − 48 | °C | output of Coolant_Temp |
| `0xFF8316` | Engine_Coolant_Temp | byte | x × 0.75 − 48 | °C | input of Crank_End_RPM_Threshold; input of Decel_Cut_Resume_RPM_Coolant; input of Deceleration_Delay; input of ICV_Added_Min_Duty; input of ICV_Base_Duty; input of ICV_Crank_Coolant; input of ICV_Crank_HoldOff_Time; input of ICV_Crank_Max_RPM; input of ICV_Cutoff_Duty; input of ICV_Gear_Duty_Base; i |
| `0xFF8317` | Vehicle_Ambient_Temp | byte | raw |  | input of Lambda1; input of Lambda2 |
| `0xFF831E` | Engine_IAT_Raw | word | x × 8.4e-05 | V | input of Engine_IAT |
| `0xFF8320` | Engine_IAT_Word | word | x × 0.00293 − 48 | °C | output of Engine_IAT |
| `0xFF8322` | Engine_IAT | byte | x × 0.75 − 48 | °C | input of ICV_Correction_No_AC; input of Ignition_IAT; input of Knock_Safety_Retard_Temp_Factor; input of Knock_TipIn_Ignition_Retard_IAT; input of MAF_AlphaN_Load_IAT_Correction; input of MAF_Correction_IAT; input of MAF_Correction_IAT_Airmass; input of Start_AfterStart_Decay_Rate; input of Throttle |
| `0xFF8324` | Engine_Radiator_Temp_Raw | word | x × 8.4e-05 | V | input of Radiator_Temp |
| `0xFF8326` | Engine_Radiator_Temp_Target | word | x × 0.00293 − 48 | °C | output of Radiator_Temp |
| `0xFF8328` | Engine_Radiator_Temp | byte | x × 0.75 − 48 | °C | input of EFAN_Correction_Temp |
| `0xFF832A` | Engine_Alternator | byte | x × 0.094 | V | input of ICV_Correction_Voltage; input of Injector_Latency; input of Lambda1_Heating; input of Lambda2_Heating |
| `0xFF832C` | Engine_Voltage | byte | x × 0.094 | V | input of Dwell_Angle |
| `0xFF832D` | Vehicle_Speed | byte | raw | km/h | input of EFAN_Correction_Speed; input of ExhTemp_Model_Speed_Cooling; input of ICV_Correction_Speed; input of Misfire_RoughRoad_Threshold; input of RPM_AntiJerk_Speed |
| `0xFF8334` | Engine_RPM | byte | x × 40 | RPM | input of Baro_Correction_Throttle_Max; input of Baro_Correction_Throttle_Min; input of Catalyst_Monitor_Ratio_Threshold; input of DISA_Disable; input of DISA_Enable; input of Decel_Cut_Load_Threshold; input of Decel_Reinstate_Ignition_Retard; input of Desired_Injection; input of Dwell_Angle; input o |
| `0xFF8336` | Engine_RPM_Word | word | x × 0.15625 | RPM | input of MAF_Filter_Idle; input of MAF_Filter_Normal |
| `0xFF8358` | Engine_RPM_Delta | byte | x × 40 | RPM | input of Decel_Cut_Resume_RPM_Delta; input of ICV_Base_DGain_Falling; input of ICV_Base_DGain_Rising |
| `0xFF8374` | MAF_AirFlow_Byte | byte | raw |  | input of Fuel_Vmax_Limiter_Injection_Factor; input of Lambda2_Trim_Step; input of Lambda_Trans_Delay_Throttle; input of TPS_Temp_Gain |
| `0xFF8378` | `BYTE_00ff8378` | byte | raw |  | input of MAF_Correction_IAT_Airmass |
| `0xFF8379` | Engine_Lambda2_Target | byte | raw |  | output of MAF_AlphaN_Load |
| `0xFF837C` | Engine_Load | byte | x × 0.715 | kg/h | input of Catalyst_Monitor_Ratio_Threshold; input of Desired_Injection; input of EVAP_Purge_Duty_Max; input of Ignition_Idle; input of Ignition_Knock_Prevention; input of Ignition_Normal; input of Ignition_Normal_Coolant; input of Ignition_Normal_IAT; input of Ignition_WOT; input of Ignition_WOT_Cool |
| `0xFF8388` | Engine_Airflow | byte | raw |  | input of MAF_Correction |
| `0xFF8389` | Dummy_Result | byte | raw | * | output of Baro_Correction_Throttle_Max; output of Baro_Correction_Throttle_Min; output of Crank_End_RPM_Threshold; output of ICV_Base_DGain_Falling; output of ICV_Base_DGain_Rising; output of ICV_Crank_HoldOff_Time; output of Idle_Periodic_Ignition_Offset; output of Idle_Periodic_Pulse_Duration; out |
| `0xFF838A` | `WORD_00ff838a` | word | raw |  | output of ICV_Base_IGain_StepDown; output of ICV_Base_IGain_StepUp; output of ICV_Base_PGain; output of ICV_Correction_AFR |
| `0xFF838C` | MAF_Filter_Normal | word | raw |  | output of MAF_Filter_Normal |
| `0xFF838E` | MAF_Filter_Idle | word | raw |  | output of MAF_Filter_Idle |
| `0xFF8390` | `BYTE_00ff8390` | byte | raw |  | output of MAF_Correction |
| `0xFF8391` | MAF_AlphaN_IAT_Correction | byte | raw |  | output of MAF_AlphaN_Load_IAT_Correction |
| `0xFF8392` | MAF_Correction_IAT_Airmass | byte | raw |  | output of MAF_Correction_IAT_Airmass |
| `0xFF8393` | MAF_Correction_IAT | byte | raw |  | output of MAF_Correction_IAT |
| `0xFF8394` | MAF_Limp_Mode | byte | raw |  | output of MAF_Limp_Mode |
| `0xFF8395` | Engine_Crank_Load | byte | raw |  | output of MAF_Crank_Load |
| `0xFF8396` | MAF_Load_Max | byte | raw |  | output of MAF_Load_Max_RPM |
| `0xFF83A4` | Knock_Window_Start | byte | raw |  | output of Knock_Window_Start |
| `0xFF83A5` | Engine_Ignition_Closed | byte | x × 0.75 − 22.5 | ° | output of Knock_Window_Length |
| `0xFF83A6` | Knock_Retard_Recovery_Count | byte | raw |  | output of Knock_Retard_Recovery_Count |
| `0xFF83A7` | Knock_Retard_Recovery_Count_Dyn | byte | raw |  | output of Knock_Retard_Recovery_Count_Dyn |
| `0xFF83A8` | Knock_Retard_Step | byte | raw |  | output of Knock_Retard_Step |
| `0xFF83A9` | Knock_Retard_Max | byte | raw |  | output of Knock_Retard_Max |
| `0xFF83AA` | Knock_Safety_Retard_Temp_Factor | byte | raw |  | output of Knock_Safety_Retard_Temp_Factor |
| `0xFF83AB` | Knock_Safety_Retard_Base | byte | raw |  | output of Knock_Safety_Retard_Base |
| `0xFF83AC` | Engine_Knock1 | byte | raw |  | output of Knock1 |
| `0xFF83AD` | Engine_Knock2 | byte | raw |  | output of Knock2 |
| `0xFF83AE` | Engine_Knock3 | byte | raw |  | output of Knock3 |
| `0xFF83AF` | Engine_Knock4 | byte | raw |  | output of Knock4 |
| `0xFF83B0` | Knock_IC_Config | byte | raw |  | output of Knock_IC_Config_RPM |
| `0xFF83B2` | Knock_Control_Load_Min | byte | raw |  | output of Knock_Control_Load_Min |
| `0xFF83B3` | Knock_Adapt_Load_Breakpoint1 | byte | raw |  | output of Knock_Adapt_Load_Breakpoint1 |
| `0xFF83B4` | Knock_Adapt_Load_Breakpoint2 | byte | raw |  | output of Knock_Adapt_Load_Breakpoint2 |
| `0xFF83B5` | Injection_Enrich_Ignition_Threshold_WOT | byte | raw |  | output of Injection_Enrich_Ignition_Threshold_WOT |
| `0xFF83B6` | Injection_Enrich_Ignition_Gain | byte | raw |  | output of Injection_Enrich_Ignition_Gain |
| `0xFF83B7` | Injection_Enrich_Ignition_Threshold | byte | raw |  | output of Injection_Enrich_Ignition_Threshold |
| `0xFF83B8` | Knock_Sensor_Diag_Noise_Max | byte | raw |  | output of Knock_Sensor_Diag_Noise_Max |
| `0xFF83B9` | Knock_Sensor_Diag_Signal_Min | byte | raw |  | output of Knock_Sensor_Diag_Signal_Min |
| `0xFF83BA` | Knock_Noise_Level_Band1 | byte | raw |  | output of Knock_Noise_Level_Band1 |
| `0xFF83BB` | Knock_Noise_Level_Band2 | byte | raw |  | output of Knock_Noise_Level_Band2 |
| `0xFF83BC` | Knock_Noise_Level_Band3 | byte | raw |  | output of Knock_Noise_Level_Band3 |
| `0xFF83BD` | Knock_Retard_Max_Sensor_Fault | byte | raw |  | output of Knock_Retard_Max_Sensor_Fault |
| `0xFF83BE` | Knock_Retard_Max_Above_Mean | byte | raw |  | output of Knock_Retard_Max_Above_Mean |
| `0xFF8408` | Knock_Reference_Adapt_Rate_Dyn | byte | raw |  | output of Knock_Reference_Adapt_Rate_Dyn |
| `0xFF8409` | Knock_Reference_Adapt_Rate | byte | raw |  | output of Knock_Reference_Adapt_Rate |
| `0xFF840E` | Knock_TipIn_Throttle_Rate_Threshold | byte | raw |  | output of Knock_TipIn_Throttle_Rate_Threshold |
| `0xFF840F` | Knock_TipIn_Ignition_Retard | byte | raw |  | output of Knock_TipIn_Ignition_Retard_IAT |
| `0xFF8410` | Knock_RPM_Dynamic_Threshold | byte | raw |  | output of Knock_RPM_Dynamic_Threshold |
| `0xFF8411` | Knock_TipIn_Hold_Time | byte | raw |  | output of Knock_TipIn_Hold_Time |
| `0xFF8412` | Knock_RPM_Dynamic_Hold_Time | byte | raw |  | output of Knock_RPM_Dynamic_Hold_Time |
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
| `0xFF8434` | ICV_CatHeat_Min_Duty | byte | raw |  | output of ICV_CatHeat_Min_Duty |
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
| `0xFF844B` | ICV_CatHeat_Retard_Duty | byte | raw |  | output of ICV_CatHeat_Retard_Duty |
| `0xFF8455` | ICV_Gear_Duty_Base | byte | raw |  | output of ICV_Gear_Duty_Base |
| `0xFF8456` | ICV_Gear_Slew_Neutral | byte | raw |  | output of ICV_Gear_Slew_Neutral |
| `0xFF8457` | ICV_Gear_Slew_InGear | byte | raw |  | output of ICV_Gear_Slew_InGear |
| `0xFF8458` | ICV_EFAN_Duty | byte | raw |  | output of ICV_EFAN_Duty |
| `0xFF8460` | ICV_Overrun_Min_Load | byte | x × 0.715 | kg/h | output of ICV_Overrun_Min_Load |
| `0xFF8465` | RPM_Idle_Error_Scaled | byte | raw | RPM | input of Ignition_Idle_Trim_Falling; input of Ignition_Idle_Trim_Rising |
| `0xFF8467` | ICV_PostCrank_Time | byte | x × 20 | ms | output of ICV_PostCrank_HoldOff_Time |
| `0xFF846C` | ICV_Added_Min_Duty | byte | raw |  | input of ICV_IdlePulse_Duty_Ramp; output of ICV_Added_Min_Duty |
| `0xFF846D` | ICV_IdlePulse_Duty_Ramp | byte | raw |  | output of ICV_IdlePulse_Duty_Ramp |
| `0xFF846E` | ICV_IdlePulse_Ignition_Duty | byte | raw |  | output of ICV_IdlePulse_Ignition_Duty |
| `0xFF8476` | Ignition_Advance_Mean | byte | x × 0.75 − 22.5 | ° | input of Injection_Enrich_Ignition_Gain |
| `0xFF8478` | Warmup_Ignition_Offset | byte | x × 0.75 − 22.5 | ° | input of ICV_CatHeat_Min_Duty; input of ICV_CatHeat_Retard_Duty |
| `0xFF847D` | `BYTE_00ff847d` | byte | raw |  | output of Warmup_Phase1_Duration |
| `0xFF847E` | `BYTE_00ff847e` | byte | raw |  | output of Warmup_Ignition_Offset_Idle_Duration |
| `0xFF847F` | `BYTE_00ff847f` | byte | raw |  | output of Warmup_Ignition_Offset_PartLoad_Duration |
| `0xFF8480` | `BYTE_00ff8480` | byte | raw |  | output of Warmup_Ignition_Offset_PartLoad_Weight |
| `0xFF8481` | `BYTE_00ff8481` | byte | raw |  | output of Warmup_Ignition_Offset_PartLoad |
| `0xFF8482` | `BYTE_00ff8482` | byte | raw |  | output of Warmup_Enrich_RPM_Load |
| `0xFF8483` | `BYTE_00ff8483` | byte | raw |  | output of Warmup_Enrich_Idle_Load |
| `0xFF8484` | `BYTE_00ff8484` | byte | raw |  | output of Warmup_Enrich_Coolant |
| `0xFF8485` | `BYTE_00ff8485` | byte | raw |  | output of Warmup_Enrich_Idle_Coolant |
| `0xFF8486` | `BYTE_00ff8486` | byte | raw |  | output of Warmup_Enrich_RPM_Load_Phase1 |
| `0xFF8487` | `BYTE_00ff8487` | byte | raw |  | output of Warmup_Enrich_Coolant_Phase1 |
| `0xFF8489` | Idle_Periodic_Ignition_Offset | byte | x × 0.75 − 22.5 | ° | input of ICV_IdlePulse_Ignition_Duty |
| `0xFF848E` | Engine_Throttle_Angle | byte | x × 0.391 | ° | input of ICV_AC_Correction_Throttle; input of MAF_AlphaN_Load; input of MAF_Correction; input of MAF_Limp_Mode; input of Throttle_Correction_AFR |
| `0xFF8499` | Throttle_Angle_Idle | byte | x × 0.898544 | ° | output of Throttle_Angle_Idle |
| `0xFF849A` | Throttle_Angle_WOT | byte | x × 0.898544 | ° | output of Throttle_Angle_WOT |
| `0xFF84A6` | Cranking_Timer | byte | x × 2 | ms | input of Start_Crank_Fuel_Time_Factor |
| `0xFF84A7` | `BYTE_00ff84a7` | byte | raw |  | output of Start_Crank_Fuel_Coolant |
| `0xFF84A8` | `BYTE_00ff84a8` | byte | raw |  | output of Start_Crank_Fuel_RPM_Factor |
| `0xFF84A9` | `BYTE_00ff84a9` | byte | raw |  | output of Start_Crank_Fuel_Time_Factor |
| `0xFF84AA` | Manifold_Drying_Delay | byte | x × 0.15625 | ms | output of Manifold_Drying_Delay |
| `0xFF84B0` | Injection_Correction | byte | x − 128 | ms | output of Injection_Idle; output of Injection_Idle_No_ICV; output of Injection_Normal; output of Injection_WOT |
| `0xFF84B1` | Injector_Latency | byte | raw | ms | output of Injector_Latency |
| `0xFF84B2` | Injection_Target | byte | x − 128 | ms | output of Injection_Timing_Base; output of Injection_Timing_Idle_Coolant |
| `0xFF84BC` | Injection_Cold_Enrich | byte | x − 128 | ms | output of Injection_Timing_Coolant |
| `0xFF84C0` | `BYTE_00ff84c0` | byte | raw |  | output of Start_AfterStart_Enrich_Coolant |
| `0xFF84C1` | Start_AfterStart_Decay_Rate_Map | byte | raw |  | output of Start_AfterStart_Decay_Rate |
| `0xFF84CA` | Injector_Crank_Period | word | raw | ms | output of Injector_Crank_Period |
| `0xFF84DA` | Injector_Crank_Virtual | word | raw |  | input of Injector_Crank_Period |
| `0xFF84DC` | Decel_Cut_Resume_RPM_Coolant | byte | raw |  | output of Decel_Cut_Resume_RPM_Coolant |
| `0xFF84DD` | Decel_Cut_Resume_RPM_Delta | byte | raw |  | output of Decel_Cut_Resume_RPM_Delta |
| `0xFF84DE` | Decel_Cut_Load_Threshold | byte | raw |  | output of Decel_Cut_Load_Threshold |
| `0xFF84DF` | `BYTE_00ff84df` | byte | raw |  | output of Deceleration_Delay |
| `0xFF84E0` | Decel_Reinstate_Fuel_Factor_Dyn | byte | raw |  | output of Decel_Reinstate_Fuel_Factor_Dyn |
| `0xFF84E1` | Decel_Reinstate_Fuel_Factor | byte | raw |  | output of Decel_Reinstate_Fuel_Factor |
| `0xFF84E2` | Decel_Reinstate_Ignition_Retard | byte | raw |  | output of Decel_Reinstate_Ignition_Retard |
| `0xFF84E3` | Fuel_Vmax_Limiter_Load_Threshold | byte | raw |  | output of Fuel_Vmax_Limiter_Load_Threshold |
| `0xFF84E4` | Fuel_Vmax_Limiter_Injection_Factor | byte | raw |  | output of Fuel_Vmax_Limiter_Injection_Factor |
| `0xFF84E7` | Decel_Reinstate_Step_Counter | byte | raw |  | input of Decel_Reinstate_Fuel_Factor; input of Decel_Reinstate_Fuel_Factor_Dyn |
| `0xFF84F9` | Lambda_Base_PGain | byte | raw |  | output of Lambda_PGain |
| `0xFF84FA` | Lambda_Base_IGain | byte | raw |  | output of Lambda_IGain |
| `0xFF84FB` | Lambda_Base_DGain | byte | raw |  | output of Lambda_DGain |
| `0xFF8503` | Lambda_Load_Thresh | byte | x × 0.715 | kg/h | output of Lambda_OL_Load_Threshold |
| `0xFF8517` | Lambda_Crossing_Delay | byte | x × 10 | ms | output of Lambda_Crossing_Delay |
| `0xFF8520` | Lambda_Load_Thresh2 | byte | x × 0.715 | kg/h | output of Lambda_Load_Threshold |
| `0xFF8537` | EVAP_Purge_Duty_Max | byte | raw |  | output of EVAP_Purge_Duty_Max |
| `0xFF853D` | EVAP_Load_Thresh | byte | x × 0.715 | kg/h | output of EVAP_Load_Threshold |
| `0xFF856A` | Thermostat_HotStart_Cooldown_Time | byte | raw |  | input of Thermostat_HotStart_IPreload |
| `0xFF856C` | Thermostat_Temp_Error | byte | raw |  | input of Thermostat_PTerm_TempError |
| `0xFF856D` | Thermostat_HotStart_IPreload | byte | raw |  | output of Thermostat_HotStart_IPreload |
| `0xFF856E` | Thermostat_PTerm_Raw | byte | raw |  | output of Thermostat_PTerm_TempError |
| `0xFF8572` | Throttle_Angle_Max | byte | x × 0.898544 | ° | output of Throttle_Angle_Max |
| `0xFF8579` | Engine_DISA_ON_Load | byte | x × 0.715 | kg/h | output of DISA_Enable |
| `0xFF857A` | Engine_DISA_OFF_Load | byte | x × 0.715 | kg/h | output of DISA_Disable |
| `0xFF8582` | `BYTE_00ff8582` | byte | raw |  | output of Ignition_Efficiency |
| `0xFF8583` | Torque_Ignition_Retard_Efficiency | byte | raw |  | output of Torque_Ignition_Retard_Efficiency |
| `0xFF8584` | Torque_FuelCut_Min_Steps | byte | raw |  | output of Torque_FuelCut_Min_Steps |
| `0xFF8585` | Torque_Loss_Coolant | byte | raw |  | output of Torque_Loss_Coolant |
| `0xFF8586` | Engine_Torque | byte | x × 2 | Nm | output of Torque |
| `0xFF8587` | Torque_Ignition_Optimum | byte | raw |  | output of Torque_Ignition_Optimum |
| `0xFF8588` | Torque_Ignition_Min_Limit | byte | raw |  | output of Torque_Ignition_Min_Limit |
| `0xFF8589` | Torque_Ignition_Min_FuelCut | byte | raw |  | output of Torque_Ignition_Min_FuelCut |
| `0xFF858A` | Torque_Loss_Friction | byte | raw |  | output of Torque_Loss_Friction |
| `0xFF858B` | Torque_Loss_AC_Compressor | byte | raw |  | output of Torque_Loss_AC_Compressor |
| `0xFF858C` | ICV_Duty_ASC | byte | x × 16 |  | output of ICV_Duty_ASC |
| `0xFF858D` | Torque_Coolant_Factor_Unused | byte | raw |  | output of Torque_Coolant_Factor_Unused |
| `0xFF859F` | Torque_Ratio_Request | byte | raw |  | input of Torque_Ignition_Retard_Efficiency |
| `0xFF85A1` | `BYTE_00ff85a1` | byte | raw |  | input of Ignition_Efficiency |
| `0xFF85BC` | `BYTE_00ff85bc` | byte | raw |  | input of CatTemp_Model_Exotherm_IgnEff; input of ExhTemp_Model_IgnEff_Increase |
| `0xFF85CE` | ASC_Torque_Reduction | byte | raw | Nm | input of ICV_Duty_ASC |
| `0xFF85CF` | Torque_Loss_AC_CAN_RPM_Factor | byte | raw |  | output of Torque_Loss_AC_CAN_RPM_Factor |
| `0xFF85DE` | Vehicle_Torque_Correction_AC | byte | raw | Nm | input of ICV_Correction_AC |
| `0xFF85DF` | ICV_Correction_AC | byte | raw |  | output of ICV_Correction_AC |
| `0xFF85E0` | ICV_Correction_No_AC | byte | raw |  | output of ICV_Correction_No_AC |
| `0xFF85E1` | ICV_AC_Correction_Throttle | byte | raw |  | output of ICV_AC_Correction_Throttle |
| `0xFF85E5` | Lambda1_Heating | byte | x × 0.390625 | % | output of Lambda1_Heating |
| `0xFF85E6` | Lambda2_Heating | byte | x × 0.390625 | % | output of Lambda2_Heating |
| `0xFF8603` | Min_Closed_Loop_Load | byte | x × 0.715 | kg/h | output of Min_Closed_Loop_Load |
| `0xFF8604` | `BYTE_00ff8604` | byte | raw |  | output of Lambda2_Diag_Load_Max |
| `0xFF860E` | `BYTE_00ff860e` | byte | raw |  | output of Lambda2_Trim_Voltage_Target |
| `0xFF860F` | `BYTE_00ff860f` | byte | raw |  | output of Lambda2_Trim_Gain |
| `0xFF8614` | `BYTE_00ff8614` | byte | raw |  | output of Lambda2_Trim_Step |
| `0xFF8615` | Lambda_Trans_Delay_Throttle | byte | raw |  | output of Lambda_Trans_Delay_Throttle |
| `0xFF862A` | `BYTE_00ff862a` | byte | raw |  | output of Catalyst_Monitor_Ratio_Threshold |
| `0xFF8640` | `BYTE_00ff8640` | byte | raw |  | input of Catalyst_Monitor_Cell_Adapt_Init |
| `0xFF8641` | `BYTE_00ff8641` | byte | raw |  | input of Catalyst_Monitor_Cell_Adapt_Init |
| `0xFF8642` | `BYTE_00ff8642` | byte | raw |  | output of Catalyst_Monitor_Cell_Adapt_Init |
| `0xFF8654` | Altitude_Adaptation_Factor | word | raw |  | input of SAI_Diag_Max_AirMass_Altitude |
| `0xFF8656` | Engine_Throttle_Percentage2 | byte | x × 0.391 | % | input of Throttle_Response_Time; output of Throttle_Correction_AFR |
| `0xFF8657` | Engine_Throttle_Response_Time | byte | raw | ms | output of Throttle_Response_Time |
| `0xFF8658` | Engine_AFR2 | byte | x × 0.2 | kg/h | input of Throttle_Correction_AFR |
| `0xFF8754` | Misfire_CatTemp_Class_Unused | word | raw |  | output of Misfire_CatTemp_Class_Unused |
| `0xFF8758` | `BYTE_00ff8758` | byte | raw |  | output of Misfire_Detection_RPM_Delta_Max |
| `0xFF876C` | `BYTE_00ff876c` | byte | raw |  | output of Misfire_Threshold_Coolant_Offset |
| `0xFF876D` | `BYTE_00ff876d` | byte | raw |  | output of Misfire_Detection_Load_Min |
| `0xFF876E` | `BYTE_00ff876e` | byte | raw |  | output of Misfire_Roughness_Threshold |
| `0xFF876F` | `BYTE_00ff876f` | byte | raw |  | output of Misfire_Roughness_Threshold_EGS |
| `0xFF8770` | `BYTE_00ff8770` | byte | raw |  | output of Misfire_Roughness_Mean_Limit |
| `0xFF8771` | `BYTE_00ff8771` | byte | raw |  | output of Misfire_Threshold_Unadapted_Offset |
| `0xFF8772` | `BYTE_00ff8772` | byte | raw |  | output of Misfire_Threshold_Reduction_Factor |
| `0xFF8773` | `BYTE_00ff8773` | byte | raw |  | output of Misfire_CatDamage_Weight |
| `0xFF87D8` | `BYTE_00ff87d8` | byte | raw |  | output of ExhTemp_Model_Enrich_Decrease |
| `0xFF87D9` | `BYTE_00ff87d9` | byte | raw |  | output of ExhTemp_Model_IgnEff_Increase |
| `0xFF87DA` | `BYTE_00ff87da` | byte | raw |  | output of ExhTemp_Model_Overrun |
| `0xFF87DB` | `BYTE_00ff87db` | byte | raw |  | output of ExhTemp_Model_Speed_Cooling |
| `0xFF87DC` | `BYTE_00ff87dc` | byte | raw |  | output of ExhTemp_Model_Rate |
| `0xFF87DD` | `BYTE_00ff87dd` | byte | raw |  | output of CatTemp_Model_Rate |
| `0xFF87E6` | ExhTemp_Model_Enrich_Mean | byte | raw |  | input of CatTemp_Model_Exotherm_Enrich; input of ExhTemp_Model_Enrich_Decrease |
| `0xFF87F2` | CatTemp_Model | word | raw |  | input of Misfire_CatTemp_Class_Unused |
| `0xFF87F8` | `BYTE_00ff87f8` | byte | raw |  | output of ExhTemp_Model_Base |
| `0xFF87F9` | `BYTE_00ff87f9` | byte | raw |  | output of CatTemp_Model_Exotherm_IgnEff |
| `0xFF87FA` | `BYTE_00ff87fa` | byte | raw |  | output of CatTemp_Model_Exotherm_Enrich |
| `0xFF87FB` | ExhTemp_Model_Load_Mean | byte | raw |  | input of CatTemp_Model_Rate; input of ExhTemp_Model_Base; input of ExhTemp_Model_Rate |
| `0xFF87FE` | `BYTE_00ff87fe` | byte | raw |  | output of Lambda1 |
| `0xFF87FF` | `BYTE_00ff87ff` | byte | raw |  | output of Lambda2 |
| `0xFF8804` | Vehicle_AC_Fan_Level | byte | x × 6.67 | % | input of EFAN_Correction_AC |
| `0xFF880E` | Engine_EFAN_Duty | byte | x × 0.390625 | % | input of ICV_EFAN_Duty |
| `0xFF8812` | Engine_EFAN_Duty_AC | byte | x × 0.390625 | % | output of EFAN_Correction_AC |
| `0xFF8813` | Engine_EFAN_Duty_Temp | byte | x × 0.390625 | % | output of EFAN_Correction_Temp |
| `0xFF8814` | Engine_EFAN_Duty_Speed | byte | x × 0.390625 | % | output of EFAN_Correction_Speed |
| `0xFF883E` | `BYTE_00ff883e` | byte | raw |  | output of Injection_Transient_Load_Film |
| `0xFF883F` | `BYTE_00ff883f` | byte | raw |  | output of Injection_Transient_Decel_FastFraction |
| `0xFF8840` | `BYTE_00ff8840` | byte | raw |  | output of Injection_Transient_Accel_FastFraction |
| `0xFF8841` | `BYTE_00ff8841` | byte | raw |  | output of Injection_Transient_Decay_Neg |
| `0xFF8842` | `BYTE_00ff8842` | byte | raw |  | output of Injection_Transient_Decay_Pos |
| `0xFF8843` | `BYTE_00ff8843` | byte | raw |  | output of Injection_Transient_Accel_Gain |
| `0xFF8844` | `BYTE_00ff8844` | byte | raw |  | output of Injection_Transient_Decel_Gain |
| `0xFF8845` | `BYTE_00ff8845` | byte | raw |  | output of Injection_Async_RPM_Factor |
| `0xFF8846` | `BYTE_00ff8846` | byte | raw |  | output of Injection_Async_Coolant_Factor |
| `0xFF88B2` | Engine_PeakAirflow_WOT | byte | raw |  | output of PeakAirflow_WOT |
| `0xFF88EE` | RPM_AntiJerk_Ratio | byte | raw |  | output of RPM_AntiJerk_Speed |
| `0xFF88EF` | RPM_AntiJerk_Gain | byte | raw |  | output of RPM_AntiJerk_RPM |
| `0xFF88F2` | RPM_AntiJerk_RPM | byte | x × 9.6 | RPM | input of RPM_AntiJerk_RPM |
| `0xFF891E` | SAI_Pump_Max_RunTime | word | raw |  | output of SAI_Pump_Max_RunTime |
| `0xFF8920` | SAI_Valve_Open_Time | word | raw |  | output of SAI_Valve_Open_Time |
| `0xFF8924` | SAI_Pump_Min_RunTime | word | raw |  | output of SAI_Pump_Min_RunTime |
| `0xFF892C` | SAI_Enrich_Start_Time | word | raw |  | output of SAI_Enrich_Start_Time |
| `0xFF892E` | SAI_Enrich_End_Time | word | raw |  | output of SAI_Enrich_End_Time |
| `0xFF8930` | SAI_Enrich_Max | byte | raw |  | output of SAI_Enrich_Max |
| `0xFF8931` | SAI_Enrich_Ramp_Up | byte | raw |  | output of SAI_Enrich_Ramp_Up |
| `0xFF8932` | SAI_Enrich_Ramp_Down | byte | raw |  | output of SAI_Enrich_Ramp_Down |
| `0xFF894C` | `BYTE_00ff894c` | byte | raw |  | output of Desired_Injection |
| `0xFF8956` | SAI_Diag_Max_AirMass | word | raw |  | output of SAI_Diag_Max_AirMass_Altitude |
