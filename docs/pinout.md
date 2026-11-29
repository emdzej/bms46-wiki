# ECU pinout

BMS46 harness connector, five modules. Pin data from
[Bartek0x00/BMS46-Wiki](https://github.com/Bartek0x00/BMS46-Wiki). **Software** names the MC68336
peripheral driving the pin where known (QSM = queued serial module, TPU = time processor unit, …).

![BMS46 connector](/img/connector.svg)

## Module 1

| Pin | Signal | Description | Type | Direction | Software |
|---|---|---|---|---|---|
| 1 | `E_U_KL15` | Terminal 15 voltage (Ignition ON) | Analog in | in |  |
| 3 | `D_DIAG-K` | K-Line 10.4kbps diagnostic | Data bus | in/out | `QSM::SCDR` |
| 4 | `M_EL` | Mass for General Electronics | Ground | N/A |  |
| 5 | `M_EV` | Mass for Injectors | Ground | N/A |  |
| 6 | `M_ES` | Mass for High Voltage | Ground | N/A |  |
| 7 | `E_U_UBD` | Reference voltage from Terminal 30 (Battery 12V) | Power | in |  |
| 8 | `E_U_UBR` | Reference voltage from Terminal 87 (Key in) | Power | in |  |
| 9 | `E_U_UBFK` | Reference voltage from Ignition Switch | Power | in |  |

## Module 2

| Pin | Signal | Description | Type | Direction | Software |
|---|---|---|---|---|---|
| 2 | `B_S_RFL` | Reverse light signal | Digital | in |  |
| 3 | `D_CAN_L` | CAN 500kbps differential low signal | Data bus | in/out | `CAN::LOW` |
| 4 | `D_CAN_H` | CAN 500kbps differential high signal | Data bus | in/out | `CAN::HIGH` |
| 5 | `W_CAN` | Wakeup CAN signal | Digital | in/out |  |
| 6 | `D_DIAG-K` | K-Line 10.4kbps diagnostic | Data bus | in/out | `QSM::SCDR` |
| 7 | `M_LHV1` | Mass for pre-CAT Lambda heater | Ground | N/A |  |
| 8 | `M_LHH1` | Mass for post-CAT Lambda heater | Ground | N/A |  |
| 10 | `A_S_RES` | Reset signal | Digital | in |  |
| 11 | `A_U_RES` | Reset voltage | Power | N/A |  |
| 14 | `E_M_LSH1` | Mass for post-CAT Lambda sensor | Ground | N/A |  |
| 16 | `E_A_LSH1` | Read from post-CAT Lambda sensor | Analog in | in | `QADC::RJURR[20]` |
| 17 | `E_M_LSV1` | Mass for pre-CAT Lambda sensor | Ground | N/A |  |
| 18 | `E_A_LSV1` | Read from pre-CAT Lambda sensor | Analog in | in | `QADC::LJURR[25]` |
| 22 | `A_T_LHH1` | Control of post-CAT Lambda heater | PWM | out | `CTM4::PWM6B` |
| 23 | `A_S_HR` | Control main relay | Digital | out |  |
| 24 | `A_T_LHV1` | Control of pre-CAT Lambda heater | PWM | out | `CTM4::PWM5B` |

## Module 3

| Pin | Signal | Description | Type | Direction | Software |
|---|---|---|---|---|---|
| 1 | `A_U_EVZ2` | Reference voltage for Injector2 | Power | N/A |  |
| 2 | `A_U_EVZ1` | Reference voltage for Injector1 | Power | N/A |  |
| 3 | `A_U_HFM-87` | Reference voltage (12V) for Hot Film Air Sensor | Power | N/A |  |
| 4 | `A_U_NWG` | Reference voltage for Camshaft Position Sensor | Power | N/A |  |
| 5 | `A_U_DISA` | Reference voltage for DISA valve | Power | N/A |  |
| 6 | `A_U_TEV` | Reference voltage for Tank Vent Valve | Power | N/A |  |
| 7 | `A_U_SLV` | Reference voltage for Secondary Air Valve | Power | N/A |  |
| 8 | `M_HFM` | Mass for Hot Film Air Sensor | Ground | N/A |  |
| 9 | `M_KFK` | Mass for Electronic Thermostat | Ground | N/A |  |
| 10 | `M_OLN` | Mass for Oil Temperature and Level Sensor | Ground | N/A |  |
| 11 | `A_S_SLP` | Trigger for Secondary Air Pump | Digital | out |  |
| 12 | `B_S_30h` | Reference voltage for Terminal 30 | Power | in |  |
| 13 | `B_S_61-1` | Reference voltage for Terminal 61 (Alternator Charging) | Power | in |  |
| 14 | `A_U_EVZ4` | Reference voltage for Injector4 | Power | N/A |  |
| 15 | `A_U_EVZ3` | Reference voltage for Injector3 | Power | N/A |  |
| 16 | `A_U_KWG` | Reference voltage for Crankshaft Position Sensor | Power | N/A |  |
| 17 | `A_U_SSP` | Reference voltage for Suction Jet Pump | Power | N/A |  |
| 18 | `E_A_KS1B` | Inverse Reading from Knock_Sensor1 | Analog in | in | `QADC::LJURR[0]` |
| 19 | `E_A_KS2B` | Inverse Reading from Knock_Sensor2 | Analog in | in | `QADC::LJURR[0]` |
| 20 | `M_DKG` | Mass for Throttle Position Sensor | Ground | N/A |  |
| 21 | `A_S_SSP` | Trigger for Suction Jet Pump | Digital | out |  |
| 23 | `M_LLFS` | Mass for Idle Speed Control Valve | Ground | N/A |  |
| 26 | `B_S_OLD` | Reference voltage for Oil Pressure Error | Power | in |  |
| 27 | `A_U_5VHFM` | Reference voltage (5V) for Hot Film Air Sensor | Power | N/A |  |
| 29 | `E_A_TANS` | Reading from Intake Air Temperature Sensor | Analog in | in | `QADC::LJURR[15]` |
| 30 | `E_A_HFM` | Reading from Mass Air Flow Sensor | Analog in | in | `QADC::LJURR[12]` |
| 31 | `E_A_KS2A` | Reading from Knock_Sensor2 | Analog in | in | `QADC::LJURR[0]` |
| 32 | `E_A_KS1A` | Reading from Knock_Sensor1 | Analog in | in | `QADC::LJURR[0]` |
| 33 | `E_A_DKG1` | Reading from Throttle Position Sensor | Analog in | in | `QADC::LJURR[18]` |
| 35 | `E_P_KWGA` | Input from Crankshaft Position Sensor | PWM | in |  |
| 36 | `M_KWG` | Mass for Crankshaft Position Sensor | Ground | N/A |  |
| 37 | `M_NWGA1` | Mass for Camshaft Position Sensor | Ground | N/A |  |
| 38 | `E_P_NWGA1` | Input from Camshaft Position Sensor | PWM | in |  |
| 39 | `B_F_OLN` | Reading from Oil Temperature and Level Sensor | Power | in |  |
| 40 | `A_T_LLFSS` | Close trigger for Idle Speed Control Valve | PWM | out |  |
| 41 | `A_T_LLFSO` | Open trigger for Idle Speed Control Valve | PWM | out |  |
| 43 | `A_S_KFK` | Control of Electronic Thermostat | PWM | out |  |
| 44 | `A_T_TEV` | Control of Tank Vent Valve | PWM | out |  |
| 45 | `A_S_DISA` | Trigger for DISA valve | Digital | out |  |
| 46 | `A_U_5DKG` | Reference voltage for Throttle Position Sensor | Power | N/A |  |
| 48 | `A_P_EVZ4` | Control for Injector4 | PWM | out |  |
| 49 | `A_P_EVZ3` | Control for Injector3 | PWM | out |  |
| 50 | `A_P_EVZ2` | Control for Injector2 | PWM | out |  |
| 51 | `A_P_EVZ1` | Control for Injector1 | PWM | out |  |
| 52 | `A_S_SLV` | Trigger for Secondary Air Valve | Digital | out |  |

## Module 4

| Pin | Signal | Description | Type | Direction | Software |
|---|---|---|---|---|---|
| 1 | `B_S_61-1` | Output of Terminal 61 voltage (Alternator Charging) to Chassis | Power | out |  |
| 2 | `B_S_30h` | Output of Terminal 30 voltage to Chassis | Power | out |  |
| 3 | `A_S_SLP` | Trigger for Secondary Air Pump from Chassis | Digital | out |  |
| 4 | `A_T_ELUE` | Trigger for Electric Fan | Digital | out |  |
| 10 | `A_S_EKP` | Trigger for Electric Fuel Pump | Digital | out |  |
| 11 | `B_S_OLD` | Output of Oil Pressure voltage to Chassis | Power | out |  |
| 17 | `A_F_TD` | Output of Engine Speed Signal | PWM | out |  |
| 19 | `B_S_RFL` | Output of Reverse Light Signal | Power | out |  |
| 21 | `B_F_OLN` | Output of Oil Temperature and Level Sensor voltage | Power | out |  |
| 22 | `E_F_DFAHR` | Single wire Vehicle Speed Signal | PWM | in |  |
| 26 | `E_U_KL15` | Voltage from Terminal15 to Chassis | Power | out |  |
| 29 | `A_S_KOREL` | Trigger AC Compressor | Digital | out |  |
| 31 | `A_S_SLV` | Trigger for Secondary Air Valve from Chassis | Digital | out |  |
| 32 | `D_TXD2` | K-Line 10.4kbps serial communication wire for Chassis | Data bus | in/out | `QSM::SCDR` |
| 33 | `D_EWS` | EWS serial communication wire | Data bus | in/out | `CTM4::DASM9` |
| 35 | `D_CAN_L` | Differential Low signal for CAN Chassis | Data bus | in/out |  |
| 36 | `D_CAN_H` | Differential High signal for CAN Chassis | Data bus | in/out |  |
| 37 | `W_CAN` | Wake signal for CAN Chassis | Digital | in |  |
| 38 | `M_TKA` | Mass for Coolant Temp Sensor | Ground | N/A |  |
| 39 | `E_A_TKA` | Input from Coolant Temp Sensor | Analog in | in |  |

## Module 5

| Pin | Signal | Description | Type | Direction | Software |
|---|---|---|---|---|---|
| 4 | `A_P_ZSZ2` | Control for Igniter2 | PWM | out |  |
| 5 | `M_ZS` | Mass for Ignitiers | Ground | N/A |  |
| 6 | `A_P_ZSZ1` | Control for Igniter1 | PWM | out |  |
| 8 | `A_P_ZSZ3` | Control for Igniter3 | PWM | out |  |
| 9 | `A_P_ZSZ4` | Control for Igniter4 | PWM | out |  |
