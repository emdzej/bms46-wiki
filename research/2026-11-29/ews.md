# BMS46 EWS-delete — static settlement of the FUN_0001B7D6 open question

Binary: `/tmp/bms46-src/BMS46-Wiki-main/full/01119700F000Q28G.bin` (natural order,
262144 B). Ghidra 11.3.1, `68000:BE:32:MC68020`. RAM labels: `ff8682`=ews_flags2,
`ff8683`=ews_flags3, `ff868a`=ews_isn_calc (decoded ISN), `ff86a4`=ews_isn_ref
(rolling reference), `ff86ba`=ews_isn_released, `ff86b4`=ews_startmode,
`ff8b20`=telegram buffer. All ROM offsets are full-dump (natural) offsets.

Method note: the gate bytes were verified directly in the binary; the EWS
telegram decoder (FUN_00028E08 region) was hand-decoded from raw bytes because
the headless Jython postscript wouldn't load in this Ghidra build. All opcode
decodes below were cross-checked against the raw bytes quoted.

---

## TASK 1 — Full inventory of EWS state access

### Readers/writers of `ff8682` (21 distinct instruction refs to the absolute address)

| Addr | Op | Meaning |
|---|---|---|
| 0x1A74A | `btst #7,(ff8682).l` → beq 0x1A74E | **arming gate, ignition bank A** (FUN_0001A6E8) |
| 0x1A7CC | `btst #7` → beq 0x1A7D0 | **arming gate, ignition bank B** (FUN_0001A76C) |
| 0x1B770 | `btst #7` → beq 0x1B774 | **arming gate, injection ch1** (inside FUN_0001B6C8) |
| 0x24CE8 | `btst #7` → beq | FUN_024830: ORs a status bit — **DS2 live-data/status builder, not arming** |
| 0x2918E | `btst #3,(ff8682)` | EWS telegram handler (state) |
| 0x29198 | `btst #4` | telegram handler |
| 0x29270 | `btst #3` | telegram handler |
| 0x29320 | `andi.b #0xF7` | **clear bit3** |
| 0x293AC | `andi.b #0xEF` | **clear bit4** |
| 0x29448 | `andi.b #0xEF` | **clear bit4** |
| 0x29652 | `ori.b #0x40` | **set bit6 = "telegram decoded"** |
| 0x29664 | `andi.b #0x7F` | **clear bit7 (release) — mismatch/no-decode path** |
| 0x2966E | `btst #7` | re-test inside decoder |
| 0x29678 | `btst #6` | "telegram decoded?" |
| 0x29690 | `ori.b #0x80` | **set bit7 = RELEASE — ISN-match path** |
| 0x29854 | `btst #7` | FUN_00029840 (telegram/DTC state) |
| 0x2DC78 | `andi.b #0xFE` | clear bit0 |

Plus **A4-relative** reads inside FUN_0001B7D6 (A4 = ff8682), invisible to an
absolute-address scan: `btst #7,(A4)` at 0x1B7F6, 0x1B808, 0x1B83C, 0x1B84C.

**Bit map of ff8682:** bit7 = EWS released (the immobiliser flag); bit6 = telegram
decoded; bits 0/3/4 = telegram/handshake state. **Only bit7 gates injection &
ignition.** No separate "EWS-fault kills spark" bit, no timer that re-clears bit7
on a schedule. bit7 is cleared only at 0x29664, and only on the
decoded-but-mismatch path inside the decoder; it is never cleared once set unless
the decoder runs again and fails. At power-up RAM = 0, so bit7 starts clear.

### `ff868a` (decoded ISN) / `ff86a4` (reference ISN)
- `ff868a`: written at 0x29642 (`move.l ff868a,ff86a8`, stash) and read at 0x2967E
  (`move.l ff868a,D0`) for the compare. Reconstructed by the decoder from the
  telegram. (ews_isn_calc also RW in FUN_00029C6A / FUN_0002DA24 — ISN seeding.)
- `ff86a4`: compared at 0x29684 (`cmp.l ff86a4,D0`); copied to `ff86ba` at 0x2969E;
  advanced each key cycle by FUN_00029C6A (rolling code) and seeded for a virgin
  DME ({0,1,2}) by FUN_0002DA24 / FUN_0002D990. Consistent with the wiki.

### Faults / counters / other kill paths
DTCs set via `FUN_000254CE(idx,…)`; EWS entries 0x28 (iface DME–EWS) and 0x2C
(tamper) are logged from the decoder (0x29636 and nearby) and FUN_000298A8. These
are **DTC-only**; they do not themselves gate fuel/spark. FUN_024830 reads bit7
purely to report EWS status over DS2. No fuel-pump-relay / starter / idle
interlock keyed to a *second* EWS flag was found: injection and ignition arming is
the single mechanism, and it reduces entirely to `ff8682 & 0x80`.

---

## TASK 2 — FUN_0001B7D6 and FUN_0001B6C8

### FUN_0001B6C8 — injection channel-1 setup (periodic)
Loads channel-1 TPU parameters, then:
```
0x1B770  btst #7,(ff8682).l
0x1B774  beq  0x1B792            ; <- EWS gate (the documented 671c patch)
0x1B776  jsr FUN_0001863A(1,3)   ; ARM injector ch1
0x1B77E  jsr FUN_000185A8(1)
```
Callers of FUN_0001B6C8: **0x193D6, 0x1B82C (FUN_0001B7D6), 0x1BD04** — i.e. it is
not called only from the dispatcher. 0x193D6 and 0x1BD04 are
init/mode-transition routines that call it unconditionally; the **periodic**
service comes through FUN_0001B7D6.

### FUN_0001B7D6 — injection dispatcher (periodic, called from 0x10C5C)
Prologue loads `A3=FUN_00018674`, `A4=ff8682`, `A5=ff8276`. It schedules two
injection channels. For channel 1 (bytes verified):
```
0x1B7EC btst #0,(ff8a40).l ; beq 0x1B808      ; run-permission gate (KEEP)
0x1B7F6 btst #7,(A4)                            ; EWS
0x1B7FA beq  0x1B808            (670c)          ; <-- inverted gate #1
0x1B7FC pea 1; jsr (A3)=FUN_18674(1); tst D0
0x1B806 beq  0x1B82C                            ; FUN_18674==0 -> ARM (FUN_1B6C8)
0x1B808 btst #7,(A4)
0x1B80C bne  0x1B832            (6624)          ; <-- bit7 re-test (skip locked blk)
0x1B80E jsr FUN_18674(1); tst
0x1B816 beq 0x1B832
0x1B81A btst #7,(ff980d); beq 0x1B82C
0x1B824 jsr FUN_0001BC48        ; <-- injection-OFF / cut path
0x1B82C jsr FUN_0001B6C8        ; channel-1 setup+arm
0x1B832 ... (channel 0: 0x1B83C btst#7, 0x1B840 beq(670a), 0x1B850 bne(6622),
             0x1B866 jsr FUN_1BC48, 0x1B86E jsr FUN_0001A7EE  = ch0 inject)
```

**What the inverted gate means.** FUN_0001B7D6 has two control regimes:
- **Released** (bit7 = 1): 0x1B7FA falls through → arm via FUN_1B6C8 when
  FUN_18674 reports the correct phase; 0x1B80C `bne` is **taken**, so the "locked"
  block (which contains the FUN_1BC48 cut-call) is **never executed**.
- **Locked** (bit7 = 0): 0x1B7FA branches to 0x1B808; the locked block runs,
  servicing injection on the *opposite* FUN_18674 phase and routing through
  **FUN_0001BC48** (injector-disable/limp) when `ff980d & 0x80` is set.

FUN_00018674(ch) is a cycle-phase/readiness probe; the released and locked blocks
arm on **opposite** results of it (released arms on `==0`, locked on `!=0`). So the
two regimes are not "on vs off" — they are **phase-inverted schedulers**.

### Effect when bit7 stays clear but only 0x1A74E / 0x1A7D0 / 0x1B774 are NOPed
- Ignition (A/B): FUN_0001A6E8 / FUN_0001A76C are invoked from the engine-sync
  scheduler (call sites gated by `ff833b`, not EWS) with the EWS test **internal**.
  NOPing 0x1A74E / 0x1A7D0 fully opens ignition. **Ignition = solved by 2 patches.**
- Injection: with bit7 = 0, FUN_0001B7D6 is permanently in the **locked** regime.
  FUN_0001B6C8 *is* still reached from the locked block (via 0x1B82C), so the NOP
  at 0x1B774 does take effect **on one phase only** — the other phase is skipped
  (0x1B806/0x1B816 `beq`), and the `ff980d & 0x80` branch can divert to
  **FUN_0001BC48 (cut)**. Net result: injectors armed on the wrong/half phases and
  periodically cut. That is precisely the documented **cranks-but-won't-fire /
  starts-then-cuts / one-bank-dead** family. **Injection is NOT solved by the 3
  patches.**

---

## TASK 3 — Alternative "force release at source"

### The source (decoder) logic, hand-decoded at 0x29642–0x296A8
```
29642 move.l (ff868a),(ff86a8)       ; stash decoded ISN
2964C ori.b  #0x40,(ff8682)          ; set bit6 (telegram decoded)
29654 btst   #4,(ff8683) ; beq 2966A
2965A andi.b #0x7F,(ff8682)          ; CLEAR bit7                  [bytes 0239 007F ...]
29668 bra    296A8
2966A btst   #7,(ff8682) ; bne 296A8 ; already released -> done
29674 btst   #6,(ff8682) ; beq 296A8 ; telegram decoded? else done
2967E move.l (ff868a),D0             ; decoded ISN
29684 cmp.l  (ff86a4),D0             ; vs reference ISN
2968A bne    296A8                   ; MISMATCH -> no release       [bytes 66 1C]
2968C ori.b  #0x80,(ff8682)          ; SET bit7 = RELEASE
29694 btst   #5,(ff8683) ; bne 296A8
2969E move.l (ff86a4),(ff86ba)       ; remember synced ISN
```

**Is a source patch cleaner?** Conceptually yes — forcing bit7 to read as 1
reproduces the *stock, factory-tested* "released" control flow through every
consumer (both ign gates, FUN_1B6C8 internal gate, and all four FUN_1B7D6 test
points) with no risk of phase inversion. **But there is a decisive catch for the
stated use case (standalone / no EWS box):** bit7 is written **only** inside the
telegram decoder, and the decoder only reaches 0x2968C after a telegram has been
*decoded and matched*. With no EWS module, no telegram arrives, bit6 is never set,
the decoder bails before the compare, and **bit7 is never written at all** — it
simply stays 0 from power-up. There is **no unconditional writer of ff8682** in the
image (it is only ever bit-manipulated; it relies on the RAM-clear for its initial
0), so there is no single in-place site to co-opt for an unconditional set.

Consequences:
- **If an EWS module is present but unsynced** (mismatch, DTC 0x2C): the cleanest
  fix is to neutralise the mismatch branch so any decoded telegram releases:
  - `0x2968A: 66 1C → 4E 71` (nop the `bne`, verified original `66 1C`).
  - Fall-through then always runs `ori.b #0x80,(ff8682)` → genuine bit7 set →
    stock released flow everywhere, DTC 0x2C suppressed as a bonus. **This is the
    cleanest patch *when a telegram is present*, 1 byte-pair.**
- **For a true no-EWS standalone bench this source patch does nothing** (decoder
  never reaches it). You then have no choice but to patch the **consumers**.

(For completeness, flipping the clear at `0x29660 0239 007F → 0039 0080` makes the
decoder *set* bit7 on its decoded-but-mismatch path, but it is still telegram-gated
and so also useless without an EWS box.)

### Recommended patch — consumer side, full FUN_0001B7D6 neutralisation
Because the target use case is standalone, the robust in-place approach makes every
arming consumer behave as released. Seven byte-pairs (all verified against the
binary; **byte-identical across all seven F000 dumps** O2AG/P2AG/P2FG/Q22I/Q28G/
Q2AG/Q2CG — the program does not shift between F000 SW versions; EF00 is a
different layout and is NOT covered):

| # | Offset | Stock | Patched | Role |
|---|---|---|---|---|
| 1 | 0x1A74E | `67 0E` | `4E 71` | ignition bank A internal gate |
| 2 | 0x1A7D0 | `67 0E` | `4E 71` | ignition bank B internal gate |
| 3 | 0x1B774 | `67 1C` | `4E 71` | injection ch1 internal gate (FUN_1B6C8) |
| 4 | 0x1B7FA | `67 0C` | `4E 71` | FUN_1B7D6 ch1 inverted gate → released dispatch |
| 5 | 0x1B80C | `66 24` | `60 24` | FUN_1B7D6 ch1 bit7 re-test: `bne`→`bra` (skip locked/cut block) |
| 6 | 0x1B840 | `67 0A` | `4E 71` | FUN_1B7D6 ch0 inverted gate → released dispatch |
| 7 | 0x1B850 | `66 22` | `60 22` | FUN_1B7D6 ch0 bit7 re-test: `bne`→`bra` (skip locked/cut block) |

Patches 5 & 7 change only the opcode byte (`66`→`60`), preserving the displacement,
so the branch target is unchanged — they force the "skip locked block" path that a
released ECU takes, eliminating the FUN_0001BC48 cut interaction. The run-permission
gate (`ff8a40 & 1`) at 0x1B7EC / 0x1B832 is untouched, so normal run/crank gating is
preserved. Patches 1–4 + 6 reproduce "released"; 5 + 7 complete the faithful
replication and specifically remove the starts-then-cuts risk.

Minimal fallback: if bench testing shows 1–4 + 6 already run cleanly (i.e. the
`ff980d & 0x80` branch never fires in practice), patches 5 & 7 can be dropped — but
they are cheap insurance and recommended.

All patches are inside the program CRC range 0x10000–0x3755F → run
`bms46_checksum.py --fix` after patching. Residual DTCs 0x28/0x2C remain (cosmetic).

---

## TASK 4 — Verdict

**The three documented patches (0x1A74E, 0x1A7D0, 0x1B774) are NOT sufficient.**
They fully fix *ignition*, but they do **not** fix *injection*: with the EWS bit
clear, the periodic injection dispatcher FUN_0001B7D6 stays in its "locked"
(phase-inverted + cut-capable) regime, and FUN_0001B6C8's now-open internal gate is
only exercised on half the phases. The inverted gates in FUN_0001B7D6 **must** also
be addressed.

**Confidence:** high (static dataflow) that 3 patches are insufficient for
injection and that opening FUN_0001B7D6's dispatch is required; medium on the exact
drivability symptom (depends on FUN_00018674's phase semantics and what `ff980d &
0x80` represents, neither fully resolved statically — likely a decel/overrun cut,
which would be benign, but unconfirmed).

**Residual risks:**
- FUN_00018674 phase meaning and the ff980d bit7 branch are not 100% pinned; if
  ff980d bit7 is a benign decel-cut, patches 5/7 are belt-and-suspenders; if it is
  a fault condition, they are necessary.
- 0x193D6 / 0x1BD04 call FUN_1B6C8 in non-periodic modes; harmless with the gate
  NOPed but means ch1 can also arm during those transitions (expected).
- Patch set is validated only for the **F000** family; EF00 differs and needs its
  own analysis.

**Bench-test plan (swap/standalone ECU, backup first):**
1. Flash **patches 1–4 + 6 only**, CRC-fix. Crank. Expected: starts. Watch for
   start-then-cut or a dead bank → if seen, that confirms the locked-dispatch/cut
   interaction.
2. Add **patches 5 + 7**, CRC-fix, re-flash. Crank + idle 5 min + several
   rev/decel cycles (exercise the overrun/decel path that touches ff980d). Expected:
   clean idle, no cut on decel, both banks firing (check live injector PW / fuel
   trims per bank, or exhaust temp per bank).
3. If an EWS module *is* available, also trial the single source patch 0x2968A
   `66 1C→4E 71` alone as the minimal, DTC-clean alternative and compare.
4. Confirm DS2 DTCs: 0x28/0x2C expected to persist (cosmetic) unless the
   FUN_000254CE calls are additionally neutralised.
5. Verify no-start when run-permission is pulled (sanity: ff8a40 gate intact).
