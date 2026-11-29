# Unidentified maps

Maps whose purpose isn't known yet. They are listed with their inputs and output so
you can reason about them; most unidentified outputs are also unidentified RAM variables.
### Unknown_081FE

| | |
|---|---|
| Type | Byte 2D, 13 × 1 |
| Struct (ROM) | `0x081FE` |
| Struct (32 KB partial) | `0x01EE` |
| Input | `BYTE_00ff856c` *(unidentified, raw)* — axis @ `0x08208` |
| Output | `BYTE_00ff856e` *(unidentified, raw)* |
| Data | `0x08215` |
| Used by | `FUN_1E934` |

### Unknown_0823C

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x0823C` |
| Struct (32 KB partial) | `0x022C` |
| Input | `BYTE_00ff856a` *(unidentified, raw)* — axis @ `0x08246` |
| Output | `BYTE_00ff856d` *(unidentified, raw)* |
| Data | `0x0824E` |
| Used by | `FUN_1ECB8` |

### Unknown_082E4

It's based on Engine_RPM and Throttle_Angle and then the offset from either `Torque_Offset_AC` or `Torque_Offset_No_AC` map is added, but is it Torque?...

| | |
|---|---|
| Type | Byte 3D, 3 × 4 |
| Struct (ROM) | `0x082E4` |
| Struct (32 KB partial) | `0x02D4` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x082F2` |
| Columns (Z) | **Engine_Throttle_Angle** [°] · x × 0.391 — axis @ `0x082F5` |
| Output | `BYTE_00ff85e1` *(unidentified, raw)* |
| Data | `0x082F9` |
| Used by | `FUN_1636A` |

### Unknown_08322

Calculates some sort of theoritical Torque output (without any real-life losses) based on Engine_RPM and Engine_Load

| | |
|---|---|
| Type | Byte 3D, 4 × 2 |
| Struct (ROM) | `0x08322` |
| Struct (32 KB partial) | `0x0312` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08330` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x08334` |
| Output | `BYTE_00ff8758` *(unidentified, raw)* |
| Data | `0x08336` |
| Used by | `FUN_2189E` |

### Unknown_08344

Maybe Torque compensation based on Coolant_Temp?

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08344` |
| Struct (32 KB partial) | `0x0334` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x0834E` |
| Output | `BYTE_00ff876c` *(unidentified, raw)* |
| Data | `0x08354` |
| Used by | `FUN_2189E` |

### Unknown_0835A

Related to `008344` map

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x0835A` |
| Struct (32 KB partial) | `0x034A` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08364` |
| Output | `BYTE_00ff876d` *(unidentified, raw)* |
| Data | `0x08368` |
| Used by | `FUN_2189E` |

### Unknown_0836C

Added to `008344` map, maybe this is Torque compensation based on Temp when Cooling Fan is available?

| | |
|---|---|
| Type | Byte 3D, 8 × 8 |
| Struct (ROM) | `0x0836C` |
| Struct (32 KB partial) | `0x035C` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0837A` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x08382` |
| Output | `BYTE_00ff876e` *(unidentified, raw)* |
| Data | `0x0838A` |
| Used by | `FUN_2189E` |

### Unknown_083CA

Added to `008344` map, maybe this is Torque compensation based on Temp when Cooling Fan is not available?

| | |
|---|---|
| Type | Byte 3D, 8 × 8 |
| Struct (ROM) | `0x083CA` |
| Struct (32 KB partial) | `0x03BA` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x083D8` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x083E0` |
| Output | `BYTE_00ff876f` *(unidentified, raw)* |
| Data | `0x083E8` |
| Used by | `FUN_2189E` |

### Unknown_08428

| | |
|---|---|
| Type | Byte 3D, 8 × 8 |
| Struct (ROM) | `0x08428` |
| Struct (32 KB partial) | `0x0418` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08436` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x0843E` |
| Output | `BYTE_00ff8770` *(unidentified, raw)* |
| Data | `0x08446` |
| Used by | `FUN_2189E` |

### Unknown_08486

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x08486` |
| Struct (32 KB partial) | `0x0476` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08490` |
| Output | `BYTE_00ff8771` *(unidentified, raw)* |
| Data | `0x08494` |
| Used by | `FUN_2189E` |

### Unknown_08498

| | |
|---|---|
| Type | Byte 3D, 4 × 4 |
| Struct (ROM) | `0x08498` |
| Struct (32 KB partial) | `0x0488` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x084A6` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x084AA` |
| Output | `BYTE_00ff8772` *(unidentified, raw)* |
| Data | `0x084AE` |
| Used by | `FUN_2189E` |

### Unknown_084C8

| | |
|---|---|
| Type | Byte 3D, 4 × 4 |
| Struct (ROM) | `0x084C8` |
| Struct (32 KB partial) | `0x04B8` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x084D6` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x084DA` |
| Output | `BYTE_00ff8773` *(unidentified, raw)* |
| Data | `0x084DE` |
| Used by | `FUN_2189E` |

### Unknown_084F4

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x084F4` |
| Struct (32 KB partial) | `0x04E4` |
| Input | **Vehicle_Speed** [km/h] · raw — axis @ `0x084FE` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08502` |
| Used by | `FUN_2189E` |

### Unknown_08524

| | |
|---|---|
| Type | Word 2D, 6 × 1 |
| Struct (ROM) | `0x08524` |
| Struct (32 KB partial) | `0x0514` |
| Input | `WORD_00ff87f2` *(unidentified, raw)* — axis @ `0x0852E` |
| Output | `WORD_00ff8754` *(unidentified, raw)* |
| Data | `0x0853A` |
| Used by | `FUN_22616` |

### Unknown_086C0

related to Engine_Torque

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x086C0` |
| Struct (32 KB partial) | `0x06B0` |
| Input | `BYTE_00ff85bc` *(unidentified, raw)* — axis @ `0x086CA` |
| Output | `BYTE_00ff87d9` *(unidentified, raw)* |
| Data | `0x086CE` |
| Used by | `FUN_236F2` |

### Unknown_086D2

related to Engine_Torque

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x086D2` |
| Struct (32 KB partial) | `0x06C2` |
| Input | `BYTE_00ff87e6` *(unidentified, raw)* — axis @ `0x086DC` |
| Output | `BYTE_00ff87d8` *(unidentified, raw)* |
| Data | `0x086E0` |
| Used by | `FUN_236F2` |

### Unknown_086E4

related to Engine_Torque and Vehicle_Speed

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x086E4` |
| Struct (32 KB partial) | `0x06D4` |
| Input | **Vehicle_Speed** [km/h] · raw — axis @ `0x086EE` |
| Output | `BYTE_00ff87db` *(unidentified, raw)* |
| Data | `0x086F2` |
| Used by | `FUN_236F2` |

### Unknown_086F6

related to Engine_Torque

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x086F6` |
| Struct (32 KB partial) | `0x06E6` |
| Input | `BYTE_00ff87fb` *(unidentified, raw)* — axis @ `0x08700` |
| Output | `BYTE_00ff87dc` *(unidentified, raw)* |
| Data | `0x08704` |
| Used by | `FUN_236F2` |

### Unknown_08708

related to Engine_Torque

| | |
|---|---|
| Type | Byte 3D, 4 × 7 |
| Struct (ROM) | `0x08708` |
| Struct (32 KB partial) | `0x06F8` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08716` |
| Columns (Z) | `BYTE_00ff87fb` *(unidentified, raw)* — axis @ `0x0871A` |
| Output | `BYTE_00ff87f8` *(unidentified, raw)* |
| Data | `0x08721` |
| Used by | `FUN_236F2` |

### Unknown_0873E

related to Engine_Torque

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x0873E` |
| Struct (32 KB partial) | `0x072E` |
| Input | `BYTE_00ff87fb` *(unidentified, raw)* — axis @ `0x08748` |
| Output | `BYTE_00ff87dd` *(unidentified, raw)* |
| Data | `0x0874C` |
| Used by | `FUN_236F2` |

### Unknown_08750

related to Engine_Torque

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x08750` |
| Struct (32 KB partial) | `0x0740` |
| Input | `BYTE_00ff87e6` *(unidentified, raw)* — axis @ `0x0875A` |
| Output | `BYTE_00ff87fa` *(unidentified, raw)* |
| Data | `0x0875E` |
| Used by | `FUN_236F2` |

### Unknown_08762

related to Engine_Torque

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x08762` |
| Struct (32 KB partial) | `0x0752` |
| Input | `BYTE_00ff85bc` *(unidentified, raw)* — axis @ `0x0876C` |
| Output | `BYTE_00ff87f9` *(unidentified, raw)* |
| Data | `0x08770` |
| Used by | `FUN_236F2` |

### Unknown_08774

related to Engine_Torque and Engine_RPM

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x08774` |
| Struct (32 KB partial) | `0x0764` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0877E` |
| Output | `BYTE_00ff87da` *(unidentified, raw)* |
| Data | `0x08782` |
| Used by | `FUN_236F2` |

### Unknown_088A0

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x088A0` |
| Struct (32 KB partial) | `0x0890` |
| Input | `BYTE_00ff8478` *(unidentified, raw)* — axis @ `0x088AA` |
| Output | `BYTE_00ff8434` *(unidentified, raw)* |
| Data | `0x088B0` |
| Used by | `FUN_1636A` |

### Unknown_089DA

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x089DA` |
| Struct (32 KB partial) | `0x09CA` |
| Input | `BYTE_00ff8478` *(unidentified, raw)* — axis @ `0x089E4` |
| Output | `BYTE_00ff844b` *(unidentified, raw)* |
| Data | `0x089EC` |
| Used by | `FUN_1636A` |

### Unknown_08B60

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08B60` |
| Struct (32 KB partial) | `0x0B50` |
| Input | **ICV_Added_Min_Duty** · raw — axis @ `0x08B6A` |
| Output | `BYTE_00ff846d` *(unidentified, raw)* |
| Data | `0x08B70` |
| Used by | `FUN_1636A` |

### Unknown_08B76

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08B76` |
| Struct (32 KB partial) | `0x0B66` |
| Input | `BYTE_00ff8489` *(unidentified, raw)* — axis @ `0x08B80` |
| Output | `BYTE_00ff846e` *(unidentified, raw)* |
| Data | `0x08B86` |
| Used by | `FUN_1636A` |

### Unknown_08BCC

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08BCC` |
| Struct (32 KB partial) | `0x0BBC` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08BD6` |
| Output | `BYTE_00ff84a7` *(unidentified, raw)* |
| Data | `0x08BDC` |
| Used by | `FUN_1BE92` |

### Unknown_08BE2

| | |
|---|---|
| Type | Byte 2D, 2 × 1 |
| Struct (ROM) | `0x08BE2` |
| Struct (32 KB partial) | `0x0BD2` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08BEC` |
| Output | `BYTE_00ff84a8` *(unidentified, raw)* |
| Data | `0x08BEE` |
| Used by | `FUN_1BE92` |

### Unknown_08BF0

| | |
|---|---|
| Type | Byte 2D, 2 × 1 |
| Struct (ROM) | `0x08BF0` |
| Struct (32 KB partial) | `0x0BE0` |
| Input | **Cranking_Timer** [ms] · x × 2 — axis @ `0x08BFA` |
| Output | `BYTE_00ff84a9` *(unidentified, raw)* |
| Data | `0x08BFC` |
| Used by | `FUN_1BE92` |

### Unknown_08BFE

| | |
|---|---|
| Type | Byte 2D, 2 × 1 |
| Struct (ROM) | `0x08BFE` |
| Struct (32 KB partial) | `0x0BEE` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08C08` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08C0A` |
| Used by | `FUN_1BE92` |

### Unknown_08C22

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x08C22` |
| Struct (32 KB partial) | `0x0C12` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08C2C` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08C30` |
| Used by | `FUN_1BE92` |

### Unknown_08C34

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x08C34` |
| Struct (32 KB partial) | `0x0C24` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08C3E` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08C42` |
| Used by | `FUN_1C190` |

### Unknown_08C5C

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08C5C` |
| Struct (32 KB partial) | `0x0C4C` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08C66` |
| Output | `BYTE_00ff84c0` *(unidentified, raw)* |
| Data | `0x08C6C` |
| Used by | `FUN_1C190` |

### Unknown_08C72

| | |
|---|---|
| Type | Byte 3D, 4 × 4 |
| Struct (ROM) | `0x08C72` |
| Struct (32 KB partial) | `0x0C62` |
| Rows (X) | **Engine_IAT** [°C] · x × 0.75 − 48 — axis @ `0x08C80` |
| Columns (Z) | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08C84` |
| Output | `BYTE_00ff84c1` *(unidentified, raw)* |
| Data | `0x08C88` |
| Used by | `FUN_1C190` |

### Unknown_08C98

| | |
|---|---|
| Type | Byte 3D, 6 × 6 |
| Struct (ROM) | `0x08C98` |
| Struct (32 KB partial) | `0x0C88` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08CA6` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x08CAC` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08CB2` |
| Used by | `FUN_1C276` |

### Unknown_08CD8

| | |
|---|---|
| Type | Byte 2D, 2 × 1 |
| Struct (ROM) | `0x08CD8` |
| Struct (32 KB partial) | `0x0CC8` |
| Input | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x08CE2` |
| Output | `BYTE_00ff8483` *(unidentified, raw)* |
| Data | `0x08CE4` |
| Used by | `FUN_174E2` |

### Unknown_08CE6

| | |
|---|---|
| Type | Byte 2D, 5 × 1 |
| Struct (ROM) | `0x08CE6` |
| Struct (32 KB partial) | `0x0CD6` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08CF0` |
| Output | `BYTE_00ff8487` *(unidentified, raw)* |
| Data | `0x08CF5` |
| Used by | `FUN_174E2` |

### Unknown_08CFA

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08CFA` |
| Struct (32 KB partial) | `0x0CEA` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08D04` |
| Output | `BYTE_00ff8485` *(unidentified, raw)* |
| Data | `0x08D0A` |
| Used by | `FUN_174E2` |

### Unknown_08D10

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08D10` |
| Struct (32 KB partial) | `0x0D00` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08D1A` |
| Output | `BYTE_00ff8484` *(unidentified, raw)* |
| Data | `0x08D20` |
| Used by | `FUN_174E2` |

### Unknown_08D26

| | |
|---|---|
| Type | Byte 2D, 5 × 1 |
| Struct (ROM) | `0x08D26` |
| Struct (32 KB partial) | `0x0D16` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08D30` |
| Output | `BYTE_00ff847d` *(unidentified, raw)* |
| Data | `0x08D35` |
| Used by | `FUN_1BE92` |

### Unknown_08D3A

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x08D3A` |
| Struct (32 KB partial) | `0x0D2A` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08D44` |
| Output | `BYTE_00ff847e` *(unidentified, raw)* |
| Data | `0x08D4C` |
| Used by | `FUN_1BE92` |

### Unknown_08D54

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x08D54` |
| Struct (32 KB partial) | `0x0D44` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08D5E` |
| Output | `BYTE_00ff847f` *(unidentified, raw)* |
| Data | `0x08D66` |
| Used by | `FUN_1BE92` |

### Unknown_08D6E

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x08D6E` |
| Struct (32 KB partial) | `0x0D5E` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08D78` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08D80` |
| Used by | `FUN_174E2` |

### Unknown_08D88

| | |
|---|---|
| Type | Byte 2D, 3 × 1 |
| Struct (ROM) | `0x08D88` |
| Struct (32 KB partial) | `0x0D78` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08D92` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08D95` |
| Used by | `FUN_174E2` |

### Unknown_08D98

| | |
|---|---|
| Type | Byte 2D, 10 × 1 |
| Struct (ROM) | `0x08D98` |
| Struct (32 KB partial) | `0x0D88` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08DA2` |
| Output | `BYTE_00ff8481` *(unidentified, raw)* |
| Data | `0x08DAC` |
| Used by | `FUN_174E2` |

### Unknown_08DB6

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08DB6` |
| Struct (32 KB partial) | `0x0DA6` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08DC0` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08DC6` |
| Used by | `FUN_174E2` |

### Unknown_08DCC

| | |
|---|---|
| Type | Byte 3D, 7 × 7 |
| Struct (ROM) | `0x08DCC` |
| Struct (32 KB partial) | `0x0DBC` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08DDA` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x08DE1` |
| Output | `BYTE_00ff8482` *(unidentified, raw)* |
| Data | `0x08DE8` |
| Used by | `FUN_174E2` |

### Unknown_08E1A

| | |
|---|---|
| Type | Byte 3D, 7 × 7 |
| Struct (ROM) | `0x08E1A` |
| Struct (32 KB partial) | `0x0E0A` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08E28` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x08E2F` |
| Output | `BYTE_00ff8486` *(unidentified, raw)* |
| Data | `0x08E36` |
| Used by | `FUN_174E2` |

### Unknown_08E68

| | |
|---|---|
| Type | Byte 3D, 6 × 6 |
| Struct (ROM) | `0x08E68` |
| Struct (32 KB partial) | `0x0E58` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08E76` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x08E7C` |
| Output | `BYTE_00ff8480` *(unidentified, raw)* |
| Data | `0x08E82` |
| Used by | `FUN_174E2` |

### Unknown_08EA6

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08EA6` |
| Struct (32 KB partial) | `0x0E96` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08EB0` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08EB6` |
| Used by | `FUN_17732` |

### Unknown_08EBC

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08EBC` |
| Struct (32 KB partial) | `0x0EAC` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08EC6` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08ECC` |
| Used by | `FUN_1749A`, `FUN_17732` |

### Unknown_08ED2

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08ED2` |
| Struct (32 KB partial) | `0x0EC2` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x08EDC` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x08EE2` |
| Used by | `FUN_1749A`, `FUN_17732` |

### Unknown_08FB8

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x08FB8` |
| Struct (32 KB partial) | `0x0FA8` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x08FC2` |
| Output | `BYTE_00ff8396` *(unidentified, raw)* |
| Data | `0x08FC8` |
| Used by | `FUN_1D388` |

### Unknown_08FCE

| | |
|---|---|
| Type | Byte 3D, 3 × 4 |
| Struct (ROM) | `0x08FCE` |
| Struct (32 KB partial) | `0x0FBE` |
| Rows (X) | **Engine_IAT** [°C] · x × 0.75 − 48 — axis @ `0x08FDC` |
| Columns (Z) | `BYTE_00ff8378` *(unidentified, raw)* — axis @ `0x08FDF` |
| Output | `BYTE_00ff8392` *(unidentified, raw)* |
| Data | `0x08FE3` |
| Used by | `FUN_1D388` |

### Unknown_09048

| | |
|---|---|
| Type | Byte 2D, 3 × 1 |
| Struct (ROM) | `0x09048` |
| Struct (32 KB partial) | `0x1038` |
| Input | **Engine_IAT** [°C] · x × 0.75 − 48 — axis @ `0x09052` |
| Output | **Engine_Lambda2_Correction** · raw |
| Data | `0x09055` |
| Used by | `FUN_1D388` |

### Unknown_09336

| | |
|---|---|
| Type | Byte 3D, 6 × 6 |
| Struct (ROM) | `0x09336` |
| Struct (32 KB partial) | `0x1326` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09344` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x0934A` |
| Output | `BYTE_00ff8537` *(unidentified, raw)* |
| Data | `0x09350` |
| Used by | `FUN_1E26A` |

### Unknown_09568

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

### Unknown_09600

| | |
|---|---|
| Type | Byte 2D, 17 × 1 |
| Struct (ROM) | `0x09600` |
| Struct (32 KB partial) | `0x15F0` |
| Input | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x0960A` |
| Output | `BYTE_00ff883e` *(unidentified, raw)* |
| Data | `0x0961B` |
| Used by | `FUN_2414A` |

### Unknown_0962C

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x0962C` |
| Struct (32 KB partial) | `0x161C` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09636` |
| Output | `BYTE_00ff883f` *(unidentified, raw)* |
| Data | `0x0963C` |
| Used by | `FUN_247CC` |

### Unknown_09642

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x09642` |
| Struct (32 KB partial) | `0x1632` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0964C` |
| Output | `BYTE_00ff8840` *(unidentified, raw)* |
| Data | `0x09652` |
| Used by | `FUN_247CC` |

### Unknown_09658

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x09658` |
| Struct (32 KB partial) | `0x1648` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x09662` |
| Output | `BYTE_00ff8841` *(unidentified, raw)* |
| Data | `0x09668` |
| Used by | `FUN_247CC` |

### Unknown_0966E

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x0966E` |
| Struct (32 KB partial) | `0x165E` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x09678` |
| Output | `BYTE_00ff8842` *(unidentified, raw)* |
| Data | `0x0967E` |
| Used by | `FUN_247CC` |

### Unknown_09684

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

### Unknown_096D0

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

### Unknown_0971C

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x0971C` |
| Struct (32 KB partial) | `0x170C` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09726` |
| Output | `BYTE_00ff8845` *(unidentified, raw)* |
| Data | `0x0972C` |
| Used by | `FUN_247CC` |

### Unknown_09732

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x09732` |
| Struct (32 KB partial) | `0x1722` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x0973C` |
| Output | `BYTE_00ff8846` *(unidentified, raw)* |
| Data | `0x09742` |
| Used by | `FUN_247CC` |

### Unknown_0974A

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x0974A` |
| Struct (32 KB partial) | `0x173A` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x09754` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x0975A` |
| Used by | `FUN_240B2` |

### Unknown_09760

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x09760` |
| Struct (32 KB partial) | `0x1750` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x0976A` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x09770` |
| Used by | `FUN_240B2` |

### Unknown_09776

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x09776` |
| Struct (32 KB partial) | `0x1766` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x09780` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x09786` |
| Used by | `FUN_240B2` |

### Unknown_0978C

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x0978C` |
| Struct (32 KB partial) | `0x177C` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x09796` |
| Output | **Dummy_Result** [*] · raw |
| Data | `0x0979C` |
| Used by | `FUN_240B2` |

### Unknown_097DC

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x097DC` |
| Struct (32 KB partial) | `0x17CC` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x097E6` |
| Output | `BYTE_00ff8604` *(unidentified, raw)* |
| Data | `0x097EA` |
| Used by | `FUN_2AD0A` |

### Unknown_097EE

| | |
|---|---|
| Type | Byte 2D, 5 × 1 |
| Struct (ROM) | `0x097EE` |
| Struct (32 KB partial) | `0x17DE` |
| Input | **Engine_TPS_Voltage_Byte** · raw — axis @ `0x097F8` |
| Output | `BYTE_00ff8614` *(unidentified, raw)* |
| Data | `0x097FD` |
| Used by | `FUN_2B212` |

### Unknown_09802

| | |
|---|---|
| Type | Byte 3D, 4 × 4 |
| Struct (ROM) | `0x09802` |
| Struct (32 KB partial) | `0x17F2` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09810` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x09814` |
| Output | `BYTE_00ff860e` *(unidentified, raw)* |
| Data | `0x09818` |
| Used by | `FUN_2B212` |

### Unknown_09828

| | |
|---|---|
| Type | Byte 3D, 10 × 6 |
| Struct (ROM) | `0x09828` |
| Struct (32 KB partial) | `0x1818` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09836` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x09840` |
| Output | `BYTE_00ff860f` *(unidentified, raw)* |
| Data | `0x09846` |
| Used by | `FUN_2B212` |

### Unknown_09896

| | |
|---|---|
| Type | Byte 3D, 4 × 4 |
| Struct (ROM) | `0x09896` |
| Struct (32 KB partial) | `0x1886` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x098A4` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x098A8` |
| Output | `BYTE_00ff862a` *(unidentified, raw)* |
| Data | `0x098AC` |
| Used by | `FUN_2B45A` |

### Unknown_098BC

| | |
|---|---|
| Type | Byte 3D, 3 × 3 |
| Struct (ROM) | `0x098BC` |
| Struct (32 KB partial) | `0x18AC` |
| Rows (X) | `BYTE_00ff8641` *(unidentified, raw)* — axis @ `0x098CA` |
| Columns (Z) | `BYTE_00ff8640` *(unidentified, raw)* — axis @ `0x098CD` |
| Output | `BYTE_00ff8642` *(unidentified, raw)* |
| Data | `0x098D0` |

### Unknown_09950

| | |
|---|---|
| Type | Word 2D, 4 × 1 |
| Struct (ROM) | `0x09950` |
| Struct (32 KB partial) | `0x1940` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.00293 − 48 — axis @ `0x0995A` |
| Output | `WORD_00ff892c` *(unidentified, raw)* |
| Data | `0x09962` |
| Used by | `FUN_2C118` |

### Unknown_0996A

| | |
|---|---|
| Type | Word 2D, 4 × 1 |
| Struct (ROM) | `0x0996A` |
| Struct (32 KB partial) | `0x195A` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.00293 − 48 — axis @ `0x09974` |
| Output | `WORD_00ff892e` *(unidentified, raw)* |
| Data | `0x0997C` |
| Used by | `FUN_2C118` |

### Unknown_09984

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x09984` |
| Struct (32 KB partial) | `0x1974` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x0998E` |
| Output | `BYTE_00ff8930` *(unidentified, raw)* |
| Data | `0x09992` |
| Used by | `FUN_2C118` |

### Unknown_09996

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x09996` |
| Struct (32 KB partial) | `0x1986` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x099A0` |
| Output | `BYTE_00ff8931` *(unidentified, raw)* |
| Data | `0x099A4` |
| Used by | `FUN_2C118` |

### Unknown_099A8

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x099A8` |
| Struct (32 KB partial) | `0x1998` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x099B2` |
| Output | `BYTE_00ff8932` *(unidentified, raw)* |
| Data | `0x099B6` |
| Used by | `FUN_2C118` |

### Unknown_099E2

| | |
|---|---|
| Type | Word 2D, 4 × 1 |
| Struct (ROM) | `0x099E2` |
| Struct (32 KB partial) | `0x19D2` |
| Input | `WORD_00ff8654` *(unidentified, raw)* — axis @ `0x099EC` |
| Output | `WORD_00ff8956` *(unidentified, raw)* |
| Data | `0x099F4` |
| Used by | `FUN_2D936`, `FUN_2D96C` |

### Unknown_09A82

| | |
|---|---|
| Type | Byte 2D, 11 × 1 |
| Struct (ROM) | `0x09A82` |
| Struct (32 KB partial) | `0x1A72` |
| Input | `BYTE_00ff859f` *(unidentified, raw)* — axis @ `0x09A8C` |
| Output | `BYTE_00ff8583` *(unidentified, raw)* |
| Data | `0x09A97` |
| Used by | `FUN_20CC6` |

### Unknown_09AA2

roundup

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x09AA2` |
| Struct (32 KB partial) | `0x1A92` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x09AAC` |
| Output | `BYTE_00ff8584` *(unidentified, raw)* |
| Data | `0x09AB2` |
| Used by | `FUN_211D6` |

### Unknown_09AB8

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x09AB8` |
| Struct (32 KB partial) | `0x1AA8` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x09AC2` |
| Output | `BYTE_00ff8585` *(unidentified, raw)* |
| Data | `0x09AC8` |
| Used by | `FUN_211D6` |

### Unknown_09ACE

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x09ACE` |
| Struct (32 KB partial) | `0x1ABE` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09AD8` |
| Output | `BYTE_00ff85cf` *(unidentified, raw)* |
| Data | `0x09ADC` |
| Used by | `FUN_211D6` |

### Unknown_09B72

| | |
|---|---|
| Type | Byte 3D, 11 × 7 |
| Struct (ROM) | `0x09B72` |
| Struct (32 KB partial) | `0x1B62` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09B80` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x09B8B` |
| Output | `BYTE_00ff8587` *(unidentified, raw)* |
| Data | `0x09B92` |
| Used by | `FUN_211D6` |

### Unknown_09BE0

| | |
|---|---|
| Type | Byte 3D, 11 × 7 |
| Struct (ROM) | `0x09BE0` |
| Struct (32 KB partial) | `0x1BD0` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09BEE` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x09BF9` |
| Output | `BYTE_00ff8588` *(unidentified, raw)* |
| Data | `0x09C00` |
| Used by | `FUN_211D6` |

### Unknown_09C4E

| | |
|---|---|
| Type | Byte 3D, 11 × 7 |
| Struct (ROM) | `0x09C4E` |
| Struct (32 KB partial) | `0x1C3E` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09C5C` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x09C67` |
| Output | `BYTE_00ff8589` *(unidentified, raw)* |
| Data | `0x09C6E` |
| Used by | `FUN_211D6` |

### Unknown_09CBC

| | |
|---|---|
| Type | Byte 3D, 9 × 4 |
| Struct (ROM) | `0x09CBC` |
| Struct (32 KB partial) | `0x1CAC` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09CCA` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x09CD3` |
| Output | `BYTE_00ff858a` *(unidentified, raw)* |
| Data | `0x09CD7` |
| Used by | `FUN_211D6` |

### Unknown_09CFC

| | |
|---|---|
| Type | Byte 3D, 4 × 4 |
| Struct (ROM) | `0x09CFC` |
| Struct (32 KB partial) | `0x1CEC` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09D0A` |
| Columns (Z) | **Engine_IAT** [°C] · x × 0.75 − 48 — axis @ `0x09D0E` |
| Output | `BYTE_00ff858b` *(unidentified, raw)* |
| Data | `0x09D12` |
| Used by | `FUN_211D6` |

### Unknown_09D60

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x09D60` |
| Struct (32 KB partial) | `0x1D50` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x09D6A` |
| Output | `BYTE_00ff858d` *(unidentified, raw)* |
| Data | `0x09D70` |
| Used by | `FUN_211D6` |

### Unknown_09D78

| | |
|---|---|
| Type | Byte 2D, 16 × 1 |
| Struct (ROM) | `0x09D78` |
| Struct (32 KB partial) | `0x1D68` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09D82` |
| Output | `BYTE_00ff840e` *(unidentified, raw)* |
| Data | `0x09D92` |
| Used by | `FUN_15DC6` |

### Unknown_09DA2

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x09DA2` |
| Struct (32 KB partial) | `0x1D92` |
| Input | **Engine_IAT** [°C] · x × 0.75 − 48 — axis @ `0x09DAC` |
| Output | `BYTE_00ff840f` *(unidentified, raw)* |
| Data | `0x09DB0` |
| Used by | `FUN_15DC6` |

### Unknown_09DB4

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x09DB4` |
| Struct (32 KB partial) | `0x1DA4` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09DBE` |
| Output | `BYTE_00ff8411` *(unidentified, raw)* |
| Data | `0x09DC2` |
| Used by | `FUN_15DC6` |

### Unknown_09DC6

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x09DC6` |
| Struct (32 KB partial) | `0x1DB6` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09DD0` |
| Output | `BYTE_00ff8412` *(unidentified, raw)* |
| Data | `0x09DD4` |
| Used by | `FUN_15DC6` |

### Unknown_09DD8

| | |
|---|---|
| Type | Byte 2D, 5 × 1 |
| Struct (ROM) | `0x09DD8` |
| Struct (32 KB partial) | `0x1DC8` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09DE2` |
| Output | `BYTE_00ff8410` *(unidentified, raw)* |
| Data | `0x09DE7` |
| Used by | `FUN_15DC6` |

### Unknown_09E0C

roundup

| | |
|---|---|
| Type | Byte 2D, 3 × 1 |
| Struct (ROM) | `0x09E0C` |
| Struct (32 KB partial) | `0x1DFC` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09E16` |
| Output | `BYTE_00ff83b0` *(unidentified, raw)* |
| Data | `0x09E19` |
| Used by | `FUN_200D8` |

### Unknown_09F54

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x09F54` |
| Struct (32 KB partial) | `0x1F44` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09F5E` |
| Output | `BYTE_00ff83a4` *(unidentified, raw)* |
| Data | `0x09F66` |
| Used by | `FUN_200D8` |

### Unknown_09F88

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x09F88` |
| Struct (32 KB partial) | `0x1F78` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09F92` |
| Output | `BYTE_00ff83a6` *(unidentified, raw)* |
| Data | `0x09F9A` |
| Used by | `FUN_200D8` |

### Unknown_09FA2

| | |
|---|---|
| Type | Byte 2D, 10 × 1 |
| Struct (ROM) | `0x09FA2` |
| Struct (32 KB partial) | `0x1F92` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09FAC` |
| Output | `BYTE_00ff83a7` *(unidentified, raw)* |
| Data | `0x09FB6` |
| Used by | `FUN_200D8` |

### Unknown_09FC0

roundup

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x09FC0` |
| Struct (32 KB partial) | `0x1FB0` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09FCA` |
| Output | `BYTE_00ff83a8` *(unidentified, raw)* |
| Data | `0x09FD2` |
| Used by | `FUN_200D8` |

### Unknown_09FDA

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x09FDA` |
| Struct (32 KB partial) | `0x1FCA` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09FE4` |
| Output | `BYTE_00ff83a9` *(unidentified, raw)* |
| Data | `0x09FEC` |
| Used by | `FUN_200D8` |

### Unknown_09FF4

roundup

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x09FF4` |
| Struct (32 KB partial) | `0x1FE4` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x09FFE` |
| Output | `BYTE_00ff83bd` *(unidentified, raw)* |
| Data | `0x0A006` |
| Used by | `FUN_200D8` |

### Unknown_0A00E

| | |
|---|---|
| Type | Byte 2D, 16 × 1 |
| Struct (ROM) | `0x0A00E` |
| Struct (32 KB partial) | `0x1FFE` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A018` |
| Output | `BYTE_00ff83b5` *(unidentified, raw)* |
| Data | `0x0A028` |
| Used by | `FUN_200D8` |

### Unknown_0A038

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x0A038` |
| Struct (32 KB partial) | `0x2028` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A042` |
| Output | `BYTE_00ff83b2` *(unidentified, raw)* |
| Data | `0x0A04A` |
| Used by | `FUN_200D8` |

### Unknown_0A052

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x0A052` |
| Struct (32 KB partial) | `0x2042` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A05C` |
| Output | `BYTE_00ff83b3` *(unidentified, raw)* |
| Data | `0x0A064` |
| Used by | `FUN_200D8` |

### Unknown_0A06C

| | |
|---|---|
| Type | Byte 2D, 8 × 1 |
| Struct (ROM) | `0x0A06C` |
| Struct (32 KB partial) | `0x205C` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A076` |
| Output | `BYTE_00ff83b4` *(unidentified, raw)* |
| Data | `0x0A07E` |
| Used by | `FUN_200D8` |

### Unknown_0A086

| | |
|---|---|
| Type | Byte 2D, 12 × 1 |
| Struct (ROM) | `0x0A086` |
| Struct (32 KB partial) | `0x2076` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A090` |
| Output | `BYTE_00ff83b8` *(unidentified, raw)* |
| Data | `0x0A09C` |
| Used by | `FUN_200D8` |

### Unknown_0A0A8

| | |
|---|---|
| Type | Byte 2D, 12 × 1 |
| Struct (ROM) | `0x0A0A8` |
| Struct (32 KB partial) | `0x2098` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A0B2` |
| Output | `BYTE_00ff83b9` *(unidentified, raw)* |
| Data | `0x0A0BE` |
| Used by | `FUN_200D8` |

### Unknown_0A0CA

| | |
|---|---|
| Type | Byte 2D, 16 × 1 |
| Struct (ROM) | `0x0A0CA` |
| Struct (32 KB partial) | `0x20BA` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A0D4` |
| Output | `BYTE_00ff83ba` *(unidentified, raw)* |
| Data | `0x0A0E4` |
| Used by | `FUN_200D8` |

### Unknown_0A0F4

| | |
|---|---|
| Type | Byte 2D, 16 × 1 |
| Struct (ROM) | `0x0A0F4` |
| Struct (32 KB partial) | `0x20E4` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A0FE` |
| Output | `BYTE_00ff83bb` *(unidentified, raw)* |
| Data | `0x0A10E` |
| Used by | `FUN_200D8` |

### Unknown_0A11E

| | |
|---|---|
| Type | Byte 2D, 16 × 1 |
| Struct (ROM) | `0x0A11E` |
| Struct (32 KB partial) | `0x210E` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A128` |
| Output | `BYTE_00ff83bc` *(unidentified, raw)* |
| Data | `0x0A138` |
| Used by | `FUN_200D8` |

### Unknown_0A148

| | |
|---|---|
| Type | Byte 2D, 12 × 1 |
| Struct (ROM) | `0x0A148` |
| Struct (32 KB partial) | `0x2138` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A152` |
| Output | `BYTE_00ff83be` *(unidentified, raw)* |
| Data | `0x0A15E` |
| Used by | `FUN_200D8` |

### Unknown_0A16A

| | |
|---|---|
| Type | Byte 3D, 4 × 6 |
| Struct (ROM) | `0x0A16A` |
| Struct (32 KB partial) | `0x215A` |
| Rows (X) | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x0A178` |
| Columns (Z) | **Engine_IAT** [°C] · x × 0.75 − 48 — axis @ `0x0A17C` |
| Output | `BYTE_00ff83aa` *(unidentified, raw)* |
| Data | `0x0A182` |
| Used by | `FUN_200D8` |

### Unknown_0A19A

| | |
|---|---|
| Type | Byte 3D, 16 × 7 |
| Struct (ROM) | `0x0A19A` |
| Struct (32 KB partial) | `0x218A` |
| Rows (X) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A1A8` |
| Columns (Z) | **Engine_Load** [kg/h] · x × 0.715 — axis @ `0x0A1B8` |
| Output | `BYTE_00ff83ab` *(unidentified, raw)* |
| Data | `0x0A1BF` |
| Used by | `FUN_200D8` |

### Unknown_0A230

| | |
|---|---|
| Type | Byte 3D, 8 × 8 |
| Struct (ROM) | `0x0A230` |
| Struct (32 KB partial) | `0x2220` |
| Rows (X) | **Engine_Ignition_Advance_CYL1** [°] · x × 0.75 − 22.5 — axis @ `0x0A23E` |
| Columns (Z) | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A246` |
| Output | `BYTE_00ff83b6` *(unidentified, raw)* |
| Data | `0x0A24E` |
| Used by | `FUN_200D8` |

### Unknown_0A37C

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x0A37C` |
| Struct (32 KB partial) | `0x236C` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A386` |
| Output | `BYTE_00ff8408` *(unidentified, raw)* |
| Data | `0x0A38C` |
| Used by | `FUN_200D8` |

### Unknown_0A392

| | |
|---|---|
| Type | Byte 2D, 6 × 1 |
| Struct (ROM) | `0x0A392` |
| Struct (32 KB partial) | `0x2382` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A39C` |
| Output | `BYTE_00ff8409` *(unidentified, raw)* |
| Data | `0x0A3A2` |
| Used by | `FUN_200D8` |

### Unknown_0A3BA

roundup

| | |
|---|---|
| Type | Byte 2D, 16 × 1 |
| Struct (ROM) | `0x0A3BA` |
| Struct (32 KB partial) | `0x23AA` |
| Input | `BYTE_00ff84e7` *(unidentified, raw)* — axis @ `0x0A3C4` |
| Output | `BYTE_00ff84e0` *(unidentified, raw)* |
| Data | `0x0A3D4` |
| Used by | `FUN_1CC7E` |

### Unknown_0A3E4

roundup

| | |
|---|---|
| Type | Byte 2D, 16 × 1 |
| Struct (ROM) | `0x0A3E4` |
| Struct (32 KB partial) | `0x23D4` |
| Input | `BYTE_00ff84e7` *(unidentified, raw)* — axis @ `0x0A3EE` |
| Output | `BYTE_00ff84e1` *(unidentified, raw)* |
| Data | `0x0A3FE` |
| Used by | `FUN_1CC7E` |

### Unknown_0A40E

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x0A40E` |
| Struct (32 KB partial) | `0x23FE` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A418` |
| Output | `BYTE_00ff84de` *(unidentified, raw)* |
| Data | `0x0A41C` |
| Used by | `FUN_1CD5E` |

### Unknown_0A420

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x0A420` |
| Struct (32 KB partial) | `0x2410` |
| Input | **Engine_Coolant_Temp** [°C] · x × 0.75 − 48 — axis @ `0x0A42A` |
| Output | `BYTE_00ff84dc` *(unidentified, raw)* |
| Data | `0x0A42E` |
| Used by | `FUN_1CD5E` |

### Unknown_0A432

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x0A432` |
| Struct (32 KB partial) | `0x2422` |
| Input | **Engine_RPM_Delta** [RPM] · x × 40 — axis @ `0x0A43C` |
| Output | `BYTE_00ff84dd` *(unidentified, raw)* |
| Data | `0x0A440` |
| Used by | `FUN_1CD5E` |

### Unknown_0A456

| | |
|---|---|
| Type | Byte 2D, 4 × 1 |
| Struct (ROM) | `0x0A456` |
| Struct (32 KB partial) | `0x2446` |
| Input | **Engine_RPM** [RPM] · x × 40 — axis @ `0x0A460` |
| Output | `BYTE_00ff84e2` *(unidentified, raw)* |
| Data | `0x0A464` |
| Used by | `FUN_1CD5E` |

### Unknown_0A47A

| | |
|---|---|
| Type | Byte 2D, 2 × 1 |
| Struct (ROM) | `0x0A47A` |
| Struct (32 KB partial) | `0x246A` |
| Input | **Engine_TPS_Voltage_Byte** · raw — axis @ `0x0A484` |
| Output | `BYTE_00ff84e4` *(unidentified, raw)* |
| Data | `0x0A486` |
| Used by | `FUN_1CD5E` |
