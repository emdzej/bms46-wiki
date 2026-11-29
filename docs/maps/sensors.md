# Sensor linearisation
### Coolant_Temp

| | |
|---|---|
| Type | Word 2D, 13 × 1 |
| Struct (ROM) | `0x150F2` |
| Struct (32 KB partial) | — (program area, not in partial dumps) |
| Input | **Engine_Coolant_Temp_Raw** [V] · x × 8.4e-05 — axis @ `0x150FC` |
| Output | **Engine_Coolant_Temp_Word** [°C] · x × 0.00293 − 48 |
| Data | `0x15116` |
| Used by | `FUN_1786E`, `FUN_17A10` |

### Radiator_Temp

| | |
|---|---|
| Type | Word 2D, 11 × 1 |
| Struct (ROM) | `0x15130` |
| Struct (32 KB partial) | — (program area, not in partial dumps) |
| Input | **Engine_Radiator_Temp_Raw** [V] · x × 8.4e-05 — axis @ `0x1513A` |
| Output | **Engine_Radiator_Temp_Target** [°C] · x × 0.00293 − 48 |
| Data | `0x15150` |
| Used by | `FUN_17AE2`, `FUN_17B88` |

### Engine_IAT

| | |
|---|---|
| Type | Word 2D, 10 × 1 |
| Struct (ROM) | `0x15166` |
| Struct (32 KB partial) | — (program area, not in partial dumps) |
| Input | **Engine_IAT_Raw** [V] · x × 8.4e-05 — axis @ `0x15170` |
| Output | **Engine_IAT_Word** [°C] · x × 0.00293 − 48 |
| Data | `0x15184` |
| Used by | `FUN_17BB0`, `FUN_17C6A` |
