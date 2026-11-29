# RPM & drivability
### RPM_AntiJerk_RPM

Transient RPM AntiJerk smoothing (Torque Reduction) based on RPM

| | |
|---|---|
| Type | Byte 2D, 16 × 1 |
| Struct (ROM) | `0x09A10` |
| Struct (32 KB partial) | `0x1A00` |
| Input | **RPM_AntiJerk_RPM** [RPM] · x × 9.6 — axis @ `0x09A1A` |
| Output | **RPM_AntiJerk_Gain** · raw |
| Data | `0x09A2A` |
| Used by | `FUN_2A5B6` |

### RPM_AntiJerk_Speed

Transient RPM AntiJerk smoothing (Torque Reduction) based on Vehicle_Speed

| | |
|---|---|
| Type | Byte 2D, 5 × 1 |
| Struct (ROM) | `0x09A3A` |
| Struct (32 KB partial) | `0x1A2A` |
| Input | **Vehicle_Speed** [km/h] · raw — axis @ `0x09A44` |
| Output | **RPM_AntiJerk_Ratio** · raw |
| Data | `0x09A49` |
| Used by | `FUN_2A5B6` |
