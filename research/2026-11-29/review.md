# BMS46 Q28G: review of medium/low map names, corrections, and 0x98BC

Own Ghidra project: `/tmp/bms46-work/agent_review/proj` (raw, 68000:BE:32:MC68020, 27 vector seeds from 0x0/0x10000, RAM/REGS blocks, labels from bms46-wiki/data). Decompiles and xrefs: `/tmp/bms46-work/agent_review/out/` (all.c, dec2.c, xr*.txt, scan98.json, targets.txt).

## Results
- **56 medium/low maps**: 48 confirmed, 8 renamed, 0 downgraded. The 4 low-confidence maps (8B60, 9AA2, 9D60, 9E0C) stay low.
- **12 corrections**: all 12 confirmed. 8FF0 gets a caveat.
- **0x98BC: not dead.** It holds the init vector for the catalyst monitor's adaptation table. Proposed name `Catalyst_Monitor_Cell_Adapt_Init`, high confidence.

## Main finding: v_BYTE_00ff8478 is an ignition offset, not an "ICV air index"
FUN_00017314 computes `ign = 8489 + 8478 + 8419 - 60 - 84f0 - 840c`, with 30 = neutral for both 8478 and 8489. So the group_3 maps that write 8478 set a warm-up (cat-heating) **ignition retard**. ICV maps 89DA/88A0 only add air to compensate. Group_4 had already read it this way. Renames:

| Map | Old | New |
|---|---|---|
| 8D3A | Warmup_ICV_Idle_Duration | Warmup_Ignition_Offset_Idle_Duration |
| 8D54 | Warmup_ICV_PartLoad_Duration | Warmup_Ignition_Offset_PartLoad_Duration |
| 8D6E | Warmup_ICV_Idle_Offset | Warmup_Ignition_Offset_Idle (17 = about -9.75 deg at 18-40 C) |
| 8D88 | Warmup_ICV_Idle_Base | Warmup_Ignition_Offset_Idle_Base |
| 8D98 | Warmup_ICV_PartLoad_Offset | Warmup_Ignition_Offset_PartLoad (live: feeds ignition, not only the all-zero 88A0) |
| 8DB6 | Warmup_ICV_PartLoad_Base | Warmup_Ignition_Offset_PartLoad_Base (unreachable, c_8CD7 = 0) |
| 8E68 | Warmup_ICV_PartLoad_Weight | Warmup_Ignition_Offset_PartLoad_Weight |
| 8EA6 | Idle_Periodic_Pulse_Level | Idle_Periodic_Ignition_Offset |

By analogy only: MS41/MS42 also retard ignition after a cold start to heat the catalyst, and raise idle air to compensate. That matches the 8478 → 89DA chain.

## Evidence refinements (verdict still "confirm")
- **9C4E**: data 10..62 decodes to -15..+24 deg, not -15..+4.5.
- **A432**: the unknown condition `ff8359 == 0xFF` is now identified. It is the sign of the RPM gradient (FUN_0001a44a), so the add-on applies only while RPM is falling.
- **9FF4**: the flags 96a4&0x100000 / 96a8&1 are the MAF-fault flags. They also select MAF_Limp_Mode in FUN_0001cfe8, so this map is the retard limit used under a substitute load/IAT value.
- **9048 / correction 8FF0**: the alpha-N model is computed correctly, but its output ff8385/ff8386 is not read anywhere in application code. The only other accesses are boot-area RAM reuse at 0x105a/0x1112. So the model output looks unused in Q28G.
- **ff8374 / v_engine_tps_voltage_byte**: confirmed to be the MAF air-mass flow byte, (_8372 + 8) >> 4. Proposed name `MAF_AirFlow_Byte`.
- **Side note (high-confidence Bartek names, outside this review's scope)**: `ICV_Correction_AC` and `ICV_Correction_No_AC` are both used only while A/C is on. They are selected by c_85D4 bit3, the same bit that enables CAN A/C torque in 9ACE. So "No_AC" is likely a misnomer.

## 0x98BC
- **The one code reference**: `FUN_0002aca2 @0x2acb2: movea.l #0x98d0,A1`. 0x98D0 is the struct's data area. The routine copies the 9 bytes (all 0x9D = -99/256) into ff9824[9], and into ff982e[9] as sign-extended words shifted left by 4.
- **When it runs**: only if c_97C2 == 0, which it is in Q28G. It is called from the power-up init list (0x107a8) and from the fault-memory/adaptation clear routine (FUN_00026d3e).
- **What uses the table**: ff982e[cell] is the per-cell learned offset in catalyst monitor FUN_0002b45a (cells from map 0x9896, DTC 0x41). FUN_000251ce saves ff9824 to ff9790, and FUN_00033eaa/33f10 read it out for diagnostics.
- **Why earlier scans missed it**: they searched only for the struct start address. The header (in ff8641/ff8640, out ff8642, axes 1..3) is never used as a lookup.
- **Every other search came back empty**:
  - The bytes 0x98BC and 0x000098BC appear nowhere in the ROM.
  - An `(xxx).W` operand of 0x98BC would point at RAM 0xFF98BC, so it cannot reach this struct.
  - No PC-relative references to it.
  - Every other map is reached through `pea (abs).l`. The single lookup call with a register argument (0x1c658) is for map 0x9422.
  - The bytes 0x98D0 appear only once, at 0x2acb6.
  - ff8640..42 have no code references.
