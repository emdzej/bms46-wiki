# EWS delete / immobilizer

::: danger EXPERIMENTAL — not verified on hardware
The code analysis below is solid, but the byte patch has **not been tested
on a running BMS46**. A wrong flash can leave the ECU unable to start or
brick it. Only attempt this on a **bench / swap ECU you can afford to
lose**, keep an untouched backup, and validate before putting it in a car.
This patch modifies the **program** region, so it needs a full-flash write
path — it is not a calibration-only change.
:::

The BMS46 is immobilized by **EWS3** (Elektronische Wegfahrsperre): at
key-on the EWS control module and the DME exchange a rolling-code
**ISN** (Individual Serial Number) over a dedicated K-line. If it
doesn't match, the DME refuses to arm injection and ignition.

"EWS delete" makes the DME run regardless of that exchange — needed when
an M43 is run on a bench or swapped into something without the matching
EWS box.

## How EWS works in the firmware

All addresses are ROM (full-dump) offsets in `01119700F000Q28G`;
`ff8xxx` are RAM. **[verified]** from the decompiled program unless noted.

### The arming gate

Injection and ignition are scheduled by four channel-setup routines
(`FUN_0001A6E8`, `FUN_0001A76C` — ignition banks; `FUN_0001B6C8`,
`FUN_0001B7D6` — injection). Each arms its TPU output **only** when:

```c
if ((ff8a40 & 1) != 0      /* engine-run permission */
 && (ff8682 & 0x80) != 0)  /* EWS released          */
    arm_channel();         /* FUN_0001863A(ch, 3)   */
```

- `ff8a40 & 1` — normal run/crank permission.
- **`ff8682 & 0x80` — the EWS "released" bit.** This is the single flag
  that the immobilizer comes down to. When it's clear, no fuel and no
  spark.

### How the release bit is set

`FUN_00028E08` decodes the EWS telegram captured on the K-line
(`ff8b20`), reconstructs the received ISN into `ff868a`, and compares it
to the reference ISN `ff86a4`. When they match (and a telegram was
decoded, `ff8682 & 0x40`):

```c
ff8682 |= 0x80;      /* released */
ff86ba  = ff86a4;    /* remember the synced ISN */
```

The reference ISN is a rolling code: each key cycle `FUN_00029C6A`
advances it with `ref = (0x3F64^0x0D0B)·0x100 + ff86ba·0xBBABCFEF + …`,
seeded from a boot constant at `0x3F64`. A **virgin** DME (stored ISN =
`{0,1,2}`) seeds the reference directly from that constant
(`FUN_0002DA24`). The stored ISN lives in the protected block around
`ff95f0` / `ff86a4` and is persisted via `FUN_0002F9D0`.

### Faults

| DTC index | DS2 code | Text | Set when |
|---|---|---|---|
| `0x28` | `0x8C` | Schnittstelle DME–EWS | telegram missing / undecodable (`FUN_00028E08`, `FUN_000298A8`) |
| `0x2C` | `0x90` | Manipulationsschutz EWS | ISN mismatch / tamper (`FUN_00028E08`, `FUN_000298A8`) |

See [Fault codes](/communication/ds2#live-data-snapshot-0b-03) for the index→DS2 mapping.

### Why "just don't plug in the EWS" doesn't work

With no EWS module present, no telegram arrives, so `FUN_00028E08`
never sets `ff8682 & 0x40` and never sets the release bit. The gate
stays closed → the engine cranks but won't fire. That's the immobilizer
doing its job, and it's why a delete has to change the firmware.

## The patch

The delete removes the **EWS half** of the arming gate, leaving the
engine-run permission (`ff8a40 & 1`) intact. In each gate the sequence is:

```
btst #0,(ff8a40).l     ; run permission
beq  skip
btst #7,(ff8682).l     ; EWS released  ← the immobilizer test
beq  skip              ← NOP this out
<arm channel>
skip:
```

Replacing the `beq` **after the `ff8682` test** with a `nop`
(`0x4E71`) makes the channel arm whenever run-permission is set,
regardless of EWS. The `ff8a40` test is untouched, so normal run gating
still applies.

| ROM offset | Instruction | Stock | Patched | Gate |
|---|---|---|---|---|
| `0x1A74E` | `beq` after `btst #7,(ff8682)` | `67 0E` | `4E 71` | Ignition bank A (`FUN_0001A6E8`) |
| `0x1A7D0` | `beq` after `btst #7,(ff8682)` | `67 0E` | `4E 71` | Ignition bank B (`FUN_0001A76C`) |
| `0x1B774` | `beq` after `btst #7,(ff8682)` | `67 1C` | `4E 71` | Injection (`FUN_0001B6C8`) |

::: warning Two more gate sites
`FUN_0001B7D6` guards the injection path with the **inverted** form
`if ((ff8a40 & 1) == 0 || (ff8682 & 0x80) == 0) …`, at `0x1B7FA`
(`67 0C`) and `0x1B840` (`67 0A`). Because `FUN_0001B7D6` also calls
`FUN_0001B6C8`, the three patches above may be sufficient, or these two
may need patching too — **this is exactly what has to be confirmed on a
bench.** Watch for: engine fires but cuts out, or one bank dead.
:::

After patching the program, the **program CRC** must be recomputed
(the patched bytes are inside the CRC range `0x10000–0x3755F`):

```bash
python3 bms46_checksum.py patched.bin --fix
```

### Residual DTCs

This patch makes the engine **run**; it does not silence the EWS
monitor. The DME will still log `0x28` / `0x2C` because it never sees a
valid telegram. That's cosmetic for a standalone engine, but if you want
them gone you'd also have to neutralise the `FUN_000254CE(0x28,…)` /
`FUN_000254CE(0x2C,…)` calls — not included here.

## XDF

The generated [full XDF](/tuning/xdf) carries this as an **`XDFPATCH`**
named `[PATCH] EWS delete (EXPERIMENTAL)`, so TunerPro shows it as
applied / virgin and can revert it (it stores the stock `basedata`). It
is **not** in the partial/calibration XDF — the bytes are in the program
region.

## Safer alternatives

- **Align / sync the EWS** to the DME with a diagnostic tool so the
  stored ISN matches — no firmware change, keeps the immobilizer.
- **EWS emulator**: a small box that replies with the expected telegram.
  Keeps the firmware stock and the DTCs clear.
- Delete only on a dedicated bench/standalone ECU, as above.
