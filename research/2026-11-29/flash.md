# BMS46 (MC68336/CPU32) flash write path, DS2 dispatch, security & baud — static analysis

Target: `reversed.bin` (= `01119700F000P2AG`, populated boot sector).
Ghidra 11.3.1 headless project `/tmp/bms46-work/agent_flash`, lang `68000:BE:32:MC68020`,
RAM block `0xFF8000+0x3000`, REGS `0xFFF000+0x1000` (volatile). 730 functions.
All addresses are ROM = file offset (full-dump convention).

Confidence legend: **[V]** verified in disassembly/raw bytes; **[I]** inferred.

---

## 0. Executive summary

- **Flash is external, AMD/Fujitsu command-set (JEDEC), 16-bit word mode.** Erase and
  program are done by tiny primitives **copied into RAM at `0xFF8010`** and executed there.
  Program = 3-cycle `AA/55/A0`+data with DQ7/DQ5 polling; sector erase = 6-cycle
  `AA/55/80/AA/55/30`. **[V]**
- **DS2 boot command dispatch table at `0x36B6`** (7 records `[cmd:u8][flag:u8][handler:u32]`):
  `00`=IDENT, `90`=SEED/KEY, `06`=READ, **`07`=PROGRAM/WRITE**, `0A`=coding-CRC, `0D`=sys-addr,
  `91`=BAUD. **[V]**
- **Security access `0x90 "BMW" <nonce>`** is a real seed/key: the 42-byte IDENT block is the
  seed; the ECU computes a 32-bit expected key from the nonce + that block and compares the
  host's reply. 3 wrong keys lock it. **[V] mechanism; exact folding [V but intricate]**
- **Baud table `0x3F20`** (6 rates 9600…125000 + SCI divisors) is selected by DS2 `0x91`;
  the new SCCR0 divisor is staged and applied after the ack. **[V]**
- The `0x8000`/`0x8002`/`0xFFFC`/`0x3FFFC` markers are programming-progress / validity flags
  that make the boot stay in boot when a flash was interrupted. **[V code path]**

---

## 1. DS2 command dispatchers

### 1.1 Boot dispatcher — table at `0x36B6`

Raw bytes `0x36B6`: `00 01 00001CE2 | 90 00 00001E2A | 06 01 000021E0 | 07 01 000022E8 |
0A 01 00001E3A | 0D 01 00001F56 | 91 01 00001E62`, terminated where the range table at
`0x36E0` begins. Decoded **[V]**:

| DS2 cmd | flag | handler | role |
|---|---|---|---|
| `0x00` | 00 | `0x1CE2` | IDENT — builds 42-byte identity reply (part no `0x3FCD4`, UPROG/erase/block params `0x373E…`, mfg date `0x3FD20`, `0x3FCB8`, `0x3FD45`) |
| `0x90` | 00 | `0x1E2A`→`0x2D04` | SEED/KEY security access |
| `0x06` | 01 | `0x21E0` | MEMORY READ (`ROM_LESEN`/`RAM_LESEN`) |
| **`0x07`** | 01 | `0x22E8` | **PROGRAM / ERASE / WRITE dispatcher** |
| `0x0A` | 01 | `0x1E3A` | coding checksum (`STATUS_CODIER_CHECKSUMME`) |
| `0x0D` | 01 | `0x1F56` | system addresses (`SYSTEM_ADRESSEN_LESEN`) |
| `0x91` | 01 | `0x1E62` | BAUD-RATE change |

`flag` byte: `0x00` for IDENT and SEED/KEY, `0x01` for the rest. **[I]** likely "allowed
before unlock" vs "needs the programming state". Read/write/baud all read the request through
`_DAT_00ff83a2` (pointer to the received frame) and write the reply through `_v_BYTE_00ff83a6`
(`+2`=status byte, `+3…`=payload, byte `0xFF83AA`=reply payload length).

Frame mapping (confirmed against the `12 09 06 00 00 00 00 64` read example): the frame
pointer `_DAT_00ff83a2` indexes `+0`=`0x12` addr, `+1`=LEN, `+2`=CMD, `+3`=segment/sub-mode,
`+4..+6`=24-bit address, `+7`=length. **[V]**

Reception/validation: `FUN_00000BE4` checks `addr==0x12`, length field, and the trailing XOR
(`bVar1 ^= each byte`, must be 0), with retry/echo handling; it stores the frame via
`FUN_00000FD8(buf, replybuf)`. `FUN_00000F8A`→`FUN_00001B52` then runs the state machine and
dispatches via the table above (reached through an indirect jump Ghidra didn't resolve; the
table at `0x36B6` is the ground truth). **[V]**

### 1.2 Application dispatcher
When a valid program is present the boot hands off to the app (`FUN_00003656`, PC `0x10004`).
The running app serves the `STATUS_*`/`STEUERN_*`/fault jobs (separate DS2 stack in
`0x10000+`). The erase/program commands above are **boot-resident**; programming therefore
runs in boot mode, not in the running engine app.

---

## 2. Flash controller programming (erase + program)

### 2.1 Driver structure — primitives relocated to RAM

`FUN_00001910(mode, dest, src, len, &status)` is the flash-driver entry. **[V]**
- `mode==2` → `FUN_00001AB0(2)` then `FUN_0000197C` (program loop).
- `mode==9` → `FUN_00001956` → `FUN_00001AB0(9)` then `(*DAT_00FF883C)()` (erase).
- else → `FUN_00001972` (writes `0xFFFF` error).

`FUN_00001AB0(mode)` **copies the primitive into RAM** and sets the call pointer **[V]**:
```
mode 2: _DAT_00FF8838 = &DAT_00FF8010;  src = FUN_000017D4   (program primitive)
mode 9: DAT_00FF883C  = &DAT_00FF8010;  src = FUN_00001872   (erase  primitive)
DAT_00FF8836 = 0x9E
FUN_000034CA(&DAT_00FF8010, src, 0x9E)   // byte-copy 158 bytes into RAM at 0xFF8010
```
`FUN_000034CA` is a plain byte copy. The flash routine runs **from RAM** because the flash
array can't be read while a program/erase is in progress. **[V]**

### 2.2 Program primitive `FUN_000017D4` (runs at `0xFF8010`), per 16-bit word — raw disasm **[V]**
```
ori   #0x700,SR                      ; mask interrupts (IPL7)
ori.w #0x6000,(0xFFFA4E)             ; assert programming-enable bits (Vpp/WE gate) [I]
move.w #0xAA,(0xAAAA)                ; JEDEC unlock 1
move.w #0x55,(0x5554)                ; JEDEC unlock 2
move.w #0xA0,(0xAAAA)                ; PROGRAM command
move.w Dn,(A2)                       ; write data word to target address
loop: move.b #0x55/#0xAA,(0xFFFA27)  ; service watchdog (SWSR)
      DQ7 ((*A2 ^ data) & 0x80 == 0) -> done
      DQ5 (*A2 & 0x20) set -> timeout; re-check DQ7; else error, write #0xF0 (reset)
andi.w #0x9FFF,(0xFFFA4E)            ; de-assert programming-enable
```
`FUN_0000197C` is the block-program loop that feeds words (with odd address/length fixups),
calls the RAM primitive, and **verifies by read-back** (`if (*psVar6 != data) error`). Any
failure returns a non-zero status and the byte offset reached. **[V]**

### 2.3 Erase primitive `FUN_00001872` (runs at `0xFF8010`) — raw disasm **[V]**
```
ori   #0x700,SR
ori.w #0x6000,(0xFFFA4E)             ; Vpp/WE on
move.w #0xAA,(0xAAAA)                ; unlock 1
move.w #0x55,(0x5554)                ; unlock 2
move.w #0x80,(0xAAAA)                ; ERASE setup
move.w #0xAA,(0xAAAA)                ; unlock 1
move.w #0x55,(0x5554)                ; unlock 2
move.w #0x30,(A2)                    ; SECTOR-ERASE confirm at sector base address A2
loop: service watchdog; DQ7 poll; DQ5 timeout -> err 2, write #0xF0 (reset)
andi.w #0x9FFF,(0xFFFA4E)            ; Vpp/WE off
```
This is the textbook AMD `Am29F200`-class sector-erase command set. **Granularity = sector**,
confirm byte written to the sector base. **[V]**

### 2.4 Which sectors / sequence — `FUN_00002A70` (full re-flash finalizer) **[V]**
Erase addresses passed as `mode 9`: `0x4000`, `0x6000` (NV 8K+8K), `0x10000`, `0x20000`,
`0x30000` (program 3×64K); loop variable walks `iVar1 += 0x10000`. These match the memory-map
sector boundaries (16K boot / 8K / 8K / 32K cal / 3×64K program). The boot (`0x0000`) sector
is never erased by this path. Interleaved `mode 2` programs copy header/descriptor blocks
(`*(_DAT_00FF8500+…)`), then the payload, then writes the **validity trailers last**:
```
local=0x55FFFFFF; FUN_00001910(2, 0x3FFFC, &local, 2, …)   ; program trailer  "program valid"
local=0x0055FFFF; FUN_00001910(2, 0xFFFC,  &local, 2, …)   ; cal trailer      "calibration valid"
```
Writing the trailer **last** is what makes an interrupted flash detectable (trailer absent →
region invalid → boot stays in boot). **[V]**

### 2.5 The `0x07` sub-mode switch — `FUN_000022E8` **[V]**
Switches on `frame[+3]` (segment/mode), each validated by the range table at `0x36E0`
(10-byte records `[id][pad][start:u32][end:u32]`; ids `0,1,2,3,4,5,6,0x0E,0x0F`): **[V raw]**
- `id 0` → generic (used by read); `id 4` → RAM `0xFF8000–0xFF9DFF`; `id 2`/`6` → whole ROM
  `0–0x3FFFF`; `id 0x0E` → pseudo-range `0x424150–0x424151` ("BAP" signature, not flash);
  `id 0x0F` → `0–0xFFFFFF`.
- case `2`: program data (wraps `0xFFFA4E|=0x6000`; may also program the `0xFFFC` trailer).
- case `6`: calibration/`0x8000` path — validates idents/Kennung, can enter the big
  erase+reprogram (`FUN_00002974` builds the backup descriptor, `FUN_00002A70` erases+programs).
- case `0x0E`: programming-**status query** — walks HW-ref `0x3FE6`, program-ref `0x3FCB0`,
  trailers `0x3FFFC`/`0xFFFC`, cal ident `0x8010`, and returns a state code `0x01,0x07..0x0F`
  describing how far the image is valid. **[V]**
- case `0x0F`: program a block anywhere in `0x800F..0x3FFFF` (guarded). **[V]**
Guard: the switch only runs when `(v_Engine_Knock3 & 0x10)==0` (i.e. **not** in application
mode = boot/programming mode). All replies go through `FUN_000028D8` (status `0xA0` ok /
`0xA2` rejected / `0xB0` param). **[V]**

`FUN_000017D4`/`00001872` use `0xFFFA27` (SIM software watchdog service, `0xAA`/`0x55`
sequence) and `0xFFFA4E` (bits `0x6000`). `0xFFFA4E` is written `0x1470` at reset and
OR'd with `0x6000` only around erase/program — **[I]** it drives the flash WE/Vpp control
(this family needs no external Vpp per `UPROG=0x0000`, so `0x6000` is more likely a write-enable
/ chip-select-unlock gate than a programming voltage).

---

## 3. Security access (seed/key) — `FUN_00002D04`

Reached from the dispatcher for DS2 `0x90`. The request is `12 08 90 42 4D 57 <nonce> <xor>`
(the ASCII `"BMW"` is in the **host's** request, not stored in the ECU — only one `42 4D 57`
exists in the image, inside map data at `0x9074`, coincidental). **[V]**

State is held in `v_Engine_Knock4` (`&0x70` = phase, `&0x0F` = wrong-key counter, max 3) and
`v_Engine_Knock3` (`bit0` = programming-unlocked, `bit4`/`0x10` = application mode).

**Seed phase** (phase `0x40`/`0x10`): verifies `frame[+3..+5]=='B','M','W'` and `frame[+1]==8`,
then **[V]**:
1. `FUN_00001CE2` builds the 42-byte IDENT block into the reply (this is the **seed material**:
   part number, programming params, mfg date, `0x3FCB8`, `0x3FD45`).
2. Computes a running XOR `bVar1` over `{0x12,0x2E,0xA0}` and the 42 reply bytes.
3. Builds a 32-bit expected key `v_BYTE_00FF83B0`, byte j=0..3 at bit positions 24/16/8/0:
   ```
   idx = (nonce + j) % 0x2E
   src = (idx<3)        ? header[idx]            // {0x12,0x2E,0xA0}
       : (idx==0x2D)    ? bVar1                  // the XOR checksum
       :                  reply[idx]             // a byte of the IDENT seed block
   keybyte = (src + reply[0x29+j] + reply[0x12+j]) & 0xFF
   ```
   i.e. the key is a nonce-indexed, triple-sum fold of the 42-byte identity block. **[V, intricate]**

**Key phase** (phase `0x20`): verifies `frame[+1]==8`, reads the host's 32-bit key from
`frame[+3..+6]`, compares to `v_BYTE_00FF83B0`. **[V]**
- Match → `FUN_000030C0`: `v_Engine_Knock3=1`, `v_BYTE_00FF83B8 = (…&0xEF)|1`, `FUN_00002FB6(0x10)`
  → **programming unlocked**; reply `0xA0`.
- Mismatch → increment fail counter (cap 3), `FUN_00003094` (force application/locked state),
  `FUN_00002FE2`.

What it gates: the `(v_Engine_Knock3 & 0x10)==0` guard on the `0x07` program switch (§2.5).
Unlock clears bit4 and sets bit0, enabling erase/program. **[V]**

---

## 4. End-to-end programming session (as a host would drive it)

1. **Enter boot / programming mode.** Boot stays resident after power-up and decides boot-vs-app
   in `FUN_00003002` from the markers (§5). If program/cal trailers are valid it hands off to the
   app (`FUN_00003656`), so to program you either arrive while the image is already invalid, or
   erase first (which invalidates the trailers so a reset keeps you in boot). **[V code path / I for host procedure]**
2. **IDENT** `12 04 00` → 42-byte identity (also primes the seed block). **[V]**
3. **Seed request** `12 08 90 42 4D 57 <nonce>` → reply carries the 42-byte seed; ECU computes
   expected key internally. **[V]**
4. **Key reply** `12 08 <cmd> <k3> <k2> <k1> <k0>` (32-bit, LEN 8) → unlock (`0x30C0`). 3 bad
   keys lock. **[V]**
5. **Erase** via `0x07` with the sub-mode that drives `FUN_00002A70` — AMD sector erase
   `AA/55/80/AA/55/30` per sector (`0x4000,0x6000,0x10000,0x20000,0x30000`). This clears the
   `0x3FFFC`/`0xFFFC` trailers. **[V mechanism]**
6. **Transfer blocks** with `0x07`, `frame[+3]`=segment, `frame[+4..+6]`=24-bit dest,
   `frame[+7]`=len (≤ `0xFF`, from `MAX_BLOCK_LAENGE @0x373D`). Each word is programmed
   `AA/55/A0`+data and **read-back-verified**; the block reply echoes status + reached offset.
   Address bounds enforced by the `0x36E0` range table. **[V]**
7. **Finalise** by programming trailers last: `0x55FFFFFF → 0x3FFFC` (program valid),
   `0x0055FFFF → 0xFFFC` (cal valid), plus CRC words (`0x37560` program, `0x0FFFA` cal — host
   must precompute, CRC-16/ARC). **[V]**
8. **Reset.** Next boot sees valid trailers + matching idents/Kennung (`FUN_00003002/34FA`) and
   hands off to the new application. **[V]**

---

## 5. The `0x8000`/`0x8002`/`0xFFFC`/`0x3FFFC` marker states — `FUN_00003002` **[V]**
```
if (*0x3FFFC == 0x55FFAA00 && *0x10000 == 0xFFFFFFFF)      // prog trailer set but reset vector blank
      -> Knock3 = 1;            // stay in BOOT (inconsistent/interrupted program image)
else if (*0xFFFC == 0x0055FFAA || *0x8000 != 0xAA55FFFF)   // cal valid, or 0x8000 not the half-marker
      -> Knock3 = (Knock3 & 0xFE) | 0x10;   // go to APPLICATION
else  -> Knock3 = 1; FUN_00001910(2, 0x8002, &0xAA55FFFF, 2, …);  // write 0xAA55 at 0x8002, stay BOOT
```
Interpretation **[V path / I meaning]**:
- `0x8000` holds a two-stage programming marker. `0xAA55AA55` (observed in the wild) = fully
  programmed; `AA55FFFF` = first half written, **second half (`0x8002`) not yet** → programming
  was interrupted. When boot sees `0x8000==AA55FFFF` **and** cal invalid, it completes the
  marker by programming `AA55` into `0x8002` and deliberately stays in boot so the tool can
  finish. `FFFFFFFF` = erased.
- `0xFFFC` = `0x0055FFAA` → calibration present/valid (checked by `0x3002`/`0x34FA`).
- `0x3FFFC` = `0x55FFAA00` → program present/valid.
- These trailers are the "done" flags written **last** in §2.4/§4.7, so their absence is the
  interrupted-flash signal that pins the ECU in boot.

---

## 6. Baud table `0x3F20` and DS2 `0x91` **[V, raw bytes + handler]**

Raw `0x3F20` (identical in every boot-populated dump checked — reversed.bin, O2AG, P2AG, P2FG, Q28G):
```
0x3F20  00 25 80  = 0x002580   9600       0x3F36  00 34  (52)
0x3F23  00 4B 00  = 0x004B00   19200      0x3F38  00 1A  (26)
0x3F26  00 96 00  = 0x009600   38400      0x3F3A  00 0D  (13)
0x3F29  00 C3 50  = 0x00C350   50000      0x3F3C  00 0A  (10)
0x3F2C  01 86 A0  = 0x0186A0   100000     0x3F3E  00 05  ( 5)
0x3F2F  01 E8 48  = 0x01E848   125000     0x3F40  00 04  ( 4)
0x3F32  FF FF FF FF   (filler)
0x3F42  00 00 3F 46  boot-CRC end ptr      0x3F46 3B15 boot CRC
```
SCI baud = fsys/(32×SCBR); 9600 @ SCBR=52 ⇒ fsys ≈ 16 MHz. **[V]**

**Handler `FUN_00001E62` (cmd `0x91`)** **[V]**:
- Scans `0x3F20` in 3-byte steps (`sVar2 < 0x13`, 6 entries) matching `frame[+3..+5]` (the
  24-bit rate).
- On match, requires `frame[+6] != 0 && < 0x1A` (a secondary parameter stored to `0xFF838A`),
  then stages the SCI divisor: `DAT_00FF839C = *(0x3F36 + idx)`, sets `DAT_00FF839B = 1`
  (apply-pending flag), reply status `0xA0`. No match / bad param → `0xB0`.

**Apply/ack** `FUN_0000177E` → `FUN_000017B4` **[V]**: when `0xFF839B==1` it writes the staged
`0xFF839C` into **SCCR0 `0xFFFC08`** (`move.w (0xFF839C),(0xFFFC08)` at `0x17C0`); default path
(`0xFF839B==0`) programs SCCR1 `0xFFFC0A=0x624`. So the ack (`0xA0`) is sent at the **old**
baud, then the next TX-idle switches SCCR0 to the new rate — the host must likewise switch
after receiving the ack. QSM/SCI registers: `0xFFFC08`=SCCR0 (baud), `0xFFFC0A`=SCCR1,
`0xFFFC0C`=SCSR, `0xFFFC0E`=SCDR; reset init sets SCCR0=`0x34` (9600). **[V]**

---

## 7. Key RAM/register addresses (for follow-up)

| Addr | Meaning |
|---|---|
| `0xFF83A2` (ptr) | received DS2 frame |
| `0xFF83A6` (ptr) | reply buffer: `+2`=status, `+3…`=payload |
| `0xFF83AA` | reply payload length |
| `0xFF8010` | RAM-resident flash primitive (0x9E bytes) |
| `0xFF8838` / `0xFF883C` | program-primitive / erase-primitive call pointers |
| `0xFF839B` / `0xFF839C` | baud apply-flag / staged SCI divisor |
| `0xFF83B0` | 32-bit computed expected key |
| `v_Engine_Knock3` (`0xFF…`) | boot state: bit0=programming-unlocked, bit4=app mode |
| `v_Engine_Knock4` | seed/key phase (`&0x70`) + fail counter (`&0x0F`) |
| `0xFF8820` | last-operation status byte |
| `0xFFFA27` | SIM software watchdog service (SWSR) |
| `0xFFFA4E` | flash WE/Vpp enable gate (bits `0x6000`) |
| `0xFFFC08/0A/0C/0E` | QSM SCI SCCR0/SCCR1/SCSR/SCDR |

## 8. What is NOT proven
- The exact host-side **key algorithm** is only as good as the reverse of the fold in §3; it
  should be bench-checked against a real seed/key exchange.
- `0xFFFA4E` bit `0x6000` semantics (WE vs Vpp vs chip-select) — inferred.
- The precise `frame[+3]` sub-mode the BMW flasher uses for erase vs each program segment under
  cmd `0x07` is reconstructed from the switch, not from a captured session.
- No hardware was available; everything is static analysis of `reversed.bin` (F000 P2AG).
