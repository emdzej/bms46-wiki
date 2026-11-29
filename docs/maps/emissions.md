# Emissions (SAI, EVAP)
### EVAP_Load_Threshold

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x09374` |
| Struct (32 KB partial) | `0x1364` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0937E` |
| Output | **EVAP_Load_Thresh** [kg/h] · x × 0.715 |
| Data | `0x09384` |
| Used by | `FUN_1E26A` |

### SAI_Pump_Max_RunTime

| | |
|---|---|
| Type | Word 2D, 8 × 1 |
| Struct (ROM) | `0x098DA` |
| Struct (32 KB partial) | `0x18CA` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.00293 − 48 — axis @ `0x098E4` |
| Output | **SAI_Pump_Max_RunTime** · raw |
| Data | `0x098F4` |
| Used by | `FUN_2C118` |

### SAI_Pump_Min_RunTime

| | |
|---|---|
| Type | Word 2D, 8 × 1 |
| Struct (ROM) | `0x09904` |
| Struct (32 KB partial) | `0x18F4` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.00293 − 48 — axis @ `0x0990E` |
| Output | **SAI_Pump_Min_RunTime** · raw |
| Data | `0x0991E` |
| Used by | `FUN_2C118` |

### SAI_Valve_Open_Time

| | |
|---|---|
| Type | Word 2D, 4 × 1 |
| Struct (ROM) | `0x0992E` |
| Struct (32 KB partial) | `0x191E` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.00293 − 48 — axis @ `0x09938` |
| Output | **SAI_Valve_Open_Time** · raw |
| Data | `0x09940` |
| Used by | `FUN_2B9B6` |
