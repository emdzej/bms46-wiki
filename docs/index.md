---
layout: home
hero:
  name: BMS46 Wiki
  text: The M43TU engine ECU, documented
  tagline: Memory map, map catalogue, checksums, pinout, DS2 protocol and TunerPro XDFs for the BMW BMS46 DME (E46 316i / 318i and friends).
  actions:
    - theme: brand
      text: Binary layout
      link: /layout/memory-map
    - theme: alt
      text: Map catalogue
      link: /maps/
    - theme: alt
      text: Download XDF
      link: /tuning/xdf
features:
  - title: Memory map
    details: Boot, NV, calibration and program regions of the 256 KB flash, field by field, each tagged verified or inferred.
    link: /layout/memory-map
  - title: 239 maps
    details: Every map struct with its ROM and 32 KB-partial address, axes, output and physical scaling.
    link: /maps/
  - title: Checksums
    details: CRC-16/ARC descriptor scheme recovered from the boot code, plus a verify/fix tool.
    link: /layout/checksums
  - title: Pinout
    details: All five connector modules with signal names and the MC68336 peripheral behind each pin.
    link: /pinout
  - title: Read it with nfsx
    details: Dump a BMS46 over K-line from the command line, or in the browser at nfsx.bimmerz.app.
    link: /tools/nfsx
  - title: TunerPro XDF
    details: Definitions for full and partial dumps of the 01119700F000 and EF00 families. Also loads in tunex.
    link: /tuning/xdf
---

::: warning Work in progress
All 239 maps are named, but many names are inferences from the decompiled program. Everything here is tagged **[verified]** or **[inferred]**; treat inferred items as hypotheses. Flashing a modified calibration is at your own risk.
:::

## Built on the work of

- **[Bartek0x00/BMS46-Wiki](https://github.com/Bartek0x00/BMS46-Wiki)**: the original BMS46 reverse-engineering effort. The map and variable definitions, the pinout, the struct formats and the lookup-routine analysis all come from that project (MIT).
- **[XeTK/BMW-BMS46-Flasher](https://github.com/XeTK/BMW-BMS46-Flasher)**: the DS2 ROM reader that showed how to dump a BMS46 over K-line, ported into [nfsx](/tools/nfsx).

See [Credits](/credits) for the full list.
