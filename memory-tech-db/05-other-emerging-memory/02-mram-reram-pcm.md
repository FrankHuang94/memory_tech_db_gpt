# MRAM, ReRAM, And PCM: Emerging Non-Volatile Memory Status

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- **Embedded use has settled into three camps.** Infineon chose RRAM for its 28 nm automotive microcontrollers, STMicroelectronics uses phase-change memory down to 18 nm, and TSMC, Samsung and GlobalFoundries offer embedded MRAM. No candidate threatens standalone NAND on cost.[^S442][^S446][^S447]
- **Automotive qualification has been reached in both MRAM and RRAM.** Samsung reports 8 nm Auto Grade 1 eMRAM with a 0.017 µm² bitcell. Infineon reports RRAM with more than 1,000 hours of retention at 175°C and 250,000 code changes.[^S442][^S446]
- **MRAM is moving toward cache.** At IEDM 2026 TSMC disclosed a 16 nm macro with a 0.0187 µm² bitcell and a 128 Mb test chip with writes below 10 ns, aimed at last-level cache at the 5 nm node.[^S442]
- **Weebit's ReRAM is close to first production but not there.** Three customers have taped out and two are testing working silicon for 2027 production. Licensees include Texas Instruments, onsemi, DB HiTek and SkyWater.[^S445]
- **Everspin's demand is strong and its legal costs are heavy.** 3Q26 revenue reached a record $20.6 million, up 47%, partly because NOR flash is short. A $12.5 million US export-control penalty falls in the fourth quarter.[^S443][^S444]

MRAM, ReRAM, and PCM are the non-volatile candidates that reappear whenever embedded flash, SRAM leakage, NOR boot density, analog compute, or harsh-environment persistence becomes the system bottleneck. They are not interchangeable "universal memory" candidates. MRAM is strongest where endurance and write speed matter. ReRAM is strongest where a simple back-end-of-line (BEOL) cell can replace embedded flash cheaply. PCM has a real embedded business at one large supplier, and a separate research role in analog in-memory compute.[^S112][^S116][^S447][^S123]

```mermaid
flowchart LR
    Need["System need"] --> Speed["Fast persistent writes"]
    Need --> Embedded["Embedded NVM at 28 nm and below"]
    Need --> Analog["Analog weight storage / CIM"]
    Speed --> MRAM["MRAM<br/>MTJ magnetic state"]
    Embedded --> MRAM
    Embedded --> ReRAM["ReRAM<br/>oxide filament state"]
    Embedded --> PCM["PCM<br/>amorphous/crystalline state"]
    Analog --> PCM
    Analog --> ReRAM
    MRAM --> Use1["Space, industrial, automotive MCU<br/>last-level cache research"]
    ReRAM --> Use2["Automotive MCU, power management<br/>edge AI code and data"]
    PCM --> Use3["ST Stellar and STM32V8 MCUs<br/>analog compute research"]
```

## Technology Snapshot

MRAM stores a bit in a magnetic tunnel junction (MTJ). In Toggle MRAM the bit is switched by magnetic fields; in STT-MRAM a spin-polarized write current transfers angular momentum into the free magnetic layer. The cell is non-volatile, byte-addressable, high-endurance, and fast enough to behave like persistent SRAM in many embedded systems. Everspin's catalog spans both types, with densities from 128 Kb to 1 Gb, interfaces including SPI, xSPI, DDR3 and DDR4, and speeds such as 35–45 ns for asynchronous parts.[^S112]

ReRAM stores a bit by changing the resistance of a dielectric or oxide layer. Weebit describes a thin oxide layer between two electrodes. A forming step creates a conductive filament, a positive voltage sets the cell to low resistance, and a negative voltage breaks the filament.[^S118] That makes ReRAM a materials and variability problem more than a capacitor-scaling problem. Oxide-based "OxRAM" is gaining over metal-filament "CBRAM," because its materials are common in CMOS fabs and hold data better at high temperature.[^S446]

PCM stores data by switching a chalcogenide between high-resistance amorphous and low-resistance crystalline states. Conductance can be programmed across analog-like levels, which is why PCM recurs in in-memory-compute research. Programming is thermally driven, so energy, drift, endurance, and heat confinement dominate the device roadmap.[^S121] A 2026 review framed the long-term goal as moving switching energy below today's tens of femtojoules per bit through sub-10 nm active volumes, while warning that contacts, interfaces, and parasitics remain practical limits.[^S121]

Ferroelectric memory is the fourth candidate. Commercial FeRAM uses PZT and is stuck near 130 nm. Hafnium zirconium oxide (HZO) removes that barrier, and CEA-Leti has demonstrated 22 nm FeRAM with it.[^S446]

## Where The Foundries And IDMs Stand

| Supplier | Technology and node | Status at December 2026 |
|---|---|---|
| Infineon (with TSMC) | RRAM, 28 nm automotive MCU | Used for program and data memory in automotive MCU products[^S442][^S446] |
| STMicroelectronics | PCM, 18 nm FD-SOI | Used in Stellar automotive MCUs; STM32V8 with 4 MB announced for 1Q26 availability[^S447] |
| Samsung Foundry | eMRAM, 8 nm FinFET | Platform qualified to Auto Grade 1; second generation presented at IEDM 2026[^S442] |
| TSMC | eMRAM at 16 nm; RRAM | Universal MRAM test chips reported; 16 nm process also used for Everspin's next product[^S442][^S443] |
| GlobalFoundries | eMRAM on 22FDX (AutoPro150); RRAM | eMRAM in volume production; eMRAM2.0 planned without a public date[^S448] |
| UMC | RRAM and MRAM | Offers both; markets RRAM for code storage and PMICs[^S446] |
| SkyWater, DB HiTek | Weebit ReRAM, 130 nm | Qualified and available as licensed IP[^S116][^S117] |

The driver is common to all. Embedded flash stops scaling economically at about 28 nm, and FinFET microcontrollers have no NOR option.[^S446] Infineon says it chose RRAM for low process complexity, cost, immunity to magnetic disturbance, and fab compatibility.[^S442] Its technologist adds that MRAM is under study there as an SRAM replacement.[^S446] Everspin's CEO sees a similar split, with customers picking RRAM for commercial products and MRAM where performance and reliability matter.[^S446]

PCM's position is narrower. Infineon told Semiconductor Engineering in July that it sees no activity to bring PCM to FinFET nodes, and Synopsys said customer demand was too weak to justify a memory compiler. That leaves ST as the main commercial sponsor on planar and FD-SOI processes.[^S446] ST claims its PCM halves the memory footprint of MRAM or RRAM, with 10,000 write cycles for code, 100,000 for data, and 20-year retention.[^S447]

## MRAM: Commercial Niche, Not DRAM Replacement

Everspin is the clearest public read on standalone MRAM. Third-quarter 2026 revenue was $20.6 million, up 47% year on year, with product sales of $16.9 million and a 51.4% gross margin. Guidance for the fourth quarter is $21.5–22.5 million.[^S443] Demand came from industrial automation, RAID storage, medical, and energy management. Management also said distributors are asking for MRAM to replace NOR flash, because fabs are converting NOR capacity to DRAM.[^S443] The DRAM shortage is therefore pulling some volume into MRAM through a side door.

The constraints are also visible. Litigation cost $6.0 million in the quarter, and the case was due before an administrative law judge at year-end.[^S443] On 15 December the US Bureau of Industry and Security approved a settlement of about $12.5 million over 42 distributor shipments to Russia and to two Chinese Entity List companies between 2021 and 2023. Everspin had provisioned only $2.7 million and held $43 million of cash at the end of September.[^S444]

The roadmap depends on two manufacturing projects. Everspin is installing MRAM capability at Microchip's fab in Gresham, Oregon, with first qualified Toggle silicon by 2H27 and STT products by 1H28. In parallel it plans a 256 Mb xSPI prototype on TSMC's 16 nm FinFET process in 1H27, the first of its UNISYST code-and-data family, with 1 Gb to 8 Gb parts to follow. It has also demonstrated MRAM behind a CXL controller as a persistent write buffer and chairs a JEDEC task group on LPDDR persistent memory. An LPDDR6-interface MRAM would sample by the end of 2028, with early revenue in 2029, so it does not affect near-term numbers.[^S443]

Mil-aero remains the strategic anchor. In April 2026 Everspin announced a $40.0 million agreement over two and a half years with a US prime contractor for Toggle process capability and engineering services.[^S113] Avalanche Technology targets the same buyers. Its IEDM 2026 paper describes a monolithic 2 Gb STT-MRAM, stackable to 16 Gb, with no observed heavy-ion latch-up, functional interrupts, or upsets across the tested range.[^S442] The design win is usually to remove a battery, log every event without wearing out flash, or retain state under radiation or heat.

Embedded MRAM is the larger opportunity. Samsung's 8LPU platform offers Auto Grade 1 eMRAM at about 20 Mb/mm², aimed at AI microcontrollers and automotive zone controllers.[^S442] GlobalFoundries quotes up to 500,000 cycles, reads below 10 ns, and operation to 150°C for AutoPro150.[^S448] Meta Reality Labs put 4 MB of eMRAM beside 10 MB of SRAM in a three-layer image sensor for AI wearables, a sign that system companies now treat it as an ordinary design option.[^S442] TSMC's sub-10 ns writes target on-chip last-level cache, where SRAM density has stopped improving at the rate of logic.[^S442][^S446]

The technical ceiling is write current. STT-MRAM must drive enough current to switch the MTJ reliably, and the tradeoffs between write current, retention, endurance, and disturb become harsher as the cell shrinks. Spin-orbit-torque (SOT) MRAM separates the read and write paths, usually at an area or integration penalty. IEDM 2026 papers from Chinese institutes reported a 16 Kb field-free SOT array with 1 ns device switching, and a four-die stacked 8 Mb SOT compute-in-memory system.[^S442] An earlier 28 nm SOT macro reported 243.6 TOPS/W for an event-driven workload.[^S120] Voltage-controlled (VCMA) MRAM is a second branch. A Fudan University and Inston macro reported 0.55 ns switching and 30 fJ per bit writes with endurance above 10^12 cycles, used as an in-memory attention engine.[^S442] Much of this next-generation work comes from Chinese institutes and start-ups. Everspin's sales chief knew of no commercial SOT product in July, and Semiconductor Engineering describes it as likely years away.[^S446]

For semicap investors, MRAM is a magnetic-materials control problem inside a BEOL module: MTJ deposition, tunnel-barrier uniformity, anneal, and defect control. Lam notes that patterning the magnetic stack often requires ion-beam etch instead of conventional plasma etch, within tight thermal budgets.[^S446] That process complexity limits how quickly MRAM can become a commodity bit technology.

## ReRAM: Embedded Flash Escape Hatch

ReRAM's strongest case is embedded non-volatile memory where embedded flash becomes awkward, not SSD replacement. Infineon is the scale reference. Its 28 nm RRAM reads in 15.2 ns, operates from -40°C to 160°C, and covers the mission profiles of its embedded flash.[^S446][^S442] That evidence matters because automotive code storage is among the hardest qualification targets.

Weebit Nano is the listed pure play and licenses the technology to others.

| Weebit milestone | Status |
|---|---|
| SkyWater S130 | Qualified to JEDEC and AEC-Q100; 256 Kb macro, below 20 ns read, 100K cycles, 10 years at 125°C[^S116] |
| DB HiTek 130 nm BCD | Qualified; 64 Kb to 1 Mb, below 25 ns read, 10K cycles extendable to 100K, two extra masks[^S117] |
| onsemi | Functional test chips made in onsemi's US fab; qualification started in 3Q26[^S445] |
| Texas Instruments | Licensed December 2025 for advanced embedded nodes; technology transfer on track[^S119][^S445] |
| Product customers | Three tape-outs, two validating silicon; first production targeted for 2027[^S445] |

Fiscal 2026 revenue rose 246% to about US$10.7 million, and the company held about US$115.5 million at the end of September.[^S445] Revenue is still license and engineering fees. Royalties, which management hopes will start in 2027, are the test of the model. The first design in silicon is a battery-intelligence chip for edge devices from the US start-up Overlord Labs, built at DB HiTek.[^S445] Weebit also signed two customers to explore ReRAM in-memory compute, and says significant R&D remains before a commercial product.[^S445]

A power-management IC or automotive mixed-signal controller does not need gigabytes. It needs a small non-volatile array that avoids an eFlash process derivative and survives thermal stress. ReRAM sits above the logic devices, so the foundry does not have to modify front-end transistors. Weebit puts the adder at two masks against about ten for embedded flash.[^S445]

The bear case is variability and qualification time. Filamentary memories must control forming voltage, set/reset distributions, retention drift, disturb, and array yield. Write speed is a further limit, and Everspin's CEO, a competitor, describes RRAM writes as close to flash or slower.[^S446] A megabit macro tolerates redundancy and calibration more easily than a multi-gigabit die. ReRAM is most investable as process IP, not as a challenger to NAND on cost per bit.

Research is trying to raise that ceiling. UMC and National Yang Ming Chiao Tung University reported a gain-cell RRAM on a 16 nm FinFET platform that reads in 24 ns at 1 V. Tsinghua University projected 828 Mb/mm² for a 32-tier 3D RRAM, but the figure comes from simulation calibrated on fabricated devices, not from a working array of that size.[^S442]

## PCM: One Commercial Sponsor And A Research Role

PCM's history is complicated by the end of Optane/3D XPoint, covered in [04-3d-xpoint-optane-postmortem.md](04-3d-xpoint-optane-postmortem.md). The embedded story is separate and continues. ST ships PCM in its Stellar automotive microcontrollers and moved it to a general-purpose product with the 18 nm STM32V8. ST says the memory was a main reason SpaceX selected the part for Starlink hardware.[^S447] This is code storage of a few megabytes, not a DIMM.

Research keeps returning to PCM because a cell's conductance can act as an analog weight. IBM-affiliated work provides the reference point: a 64-core mixed-signal chip in 14 nm CMOS with backend PCM reported up to 63.1 TOPS at 9.76 TOPS/W for 8-bit matrix-vector multiplication.[^S123] At IEDM 2026, Politecnico di Milano and ST reported a 28 nm FD-SOI array with a bipolar selector. It cut conductance variability 3.6x and halved cell area against the conventional 1T1R array, with near-software accuracy on ResNet and ALBERT models.[^S442]

Other papers are candid about limits. A November 2025 study argued that PCM main memory still suffers from high write energy and endurance stress, motivating encoding that reduces bit flips.[^S124] A September 2025 paper studied PCM down to 5 K for in-memory computing, quantum support, and deep-space electronics, another specialized regime.[^S122]

PCM also has a semicap link. Chalcogenide deposition, heater and contact geometry, selector devices, encapsulation, and thermal isolation all matter. A good device can still fail as a product if drift breaks multi-level states or if thermal confinement conflicts with reliability.

## Ferroelectric And Selector-Only Memory

HZO work now reaches beyond embedded FeRAM. SK hynix presented chip-level operation of a 176-layer ferroelectric NAND at IEDM 2026, projecting a 32% reduction in read energy per bit from a lower pass voltage.[^S442] Micron's earlier 32 Gb ferroelectric NVDRAM has not been commercialized.[^S446] Selector-only memory, a cross-point cell that stores data in the selector itself, was shown with a window above 1.4 V and endurance above 5 x 10^10 cycles.[^S442] These are research results without product dates.

## Comparative Positioning

| Attribute | MRAM | ReRAM | PCM |
|---|---|---|---|
| Storage mechanism | Magnetic tunnel junction state | Oxide filament resistance | Phase of chalcogenide material |
| Commercial center | Discrete parts; foundry eMRAM | Automotive MCU; licensed foundry IP | ST microcontrollers |
| Best near-term fit | Harsh-environment persistence, logging, FinFET MCU, cache research | eFlash replacement, trims, boot, mixed-signal | Dense MCU code storage; analog weights |
| Main limiter | Write current, magnetic-stack cost, field-immunity concerns | Variability, slow writes, qualification | Write energy, drift, no FinFET roadmap |
| Semicap exposure | MTJ deposition, ion-beam etch, metrology | BEOL oxide module, few extra masks | Chalcogenide deposition, heaters, selectors |

None of these technologies changes the DRAM, NAND, or HBM supply-demand cycle. Scale makes the point: Everspin's record quarter compares with $192.6 billion of DRAM industry revenue in the same period.[^S443][^S274]

## Integration Economics And Qualification

The adoption gate is rarely the single-cell benchmark. It is the package of process risk, PDK maturity, test collateral, qualification data, and customer willingness to redesign a subsystem. Weebit frames its ReRAM as cost-effective and easy to integrate into a CMOS fab, with embedded IP available and standalone chips under development.[^S115] The commercial question is whether a foundry can ship it as a supported option with timing models, reliability corners, ECC guidance, and production test flows.

Test infrastructure is maturing for MRAM. Siemens added qualified built-in self-test, trim, and repair for GlobalFoundries' eMRAM in December 2026, with silicon validation and active customer deployments.[^S448] That kind of support separates a library option from a custom module.

The two technologies make opposite arguments. MRAM brings exotic magnetic materials into the back end, so the system must value endurance, write speed, or domestic manufacturing more than bit cost. ReRAM wants to be routine for the foundry, with a small number of extra masks and compatibility with analog flows, so it competes with eFlash process complexity.[^S116][^S117] PCM used as an analog matrix engine can justify more device complexity, because it replaces data movement and multiply energy, not only storage cells.[^S123]

## Software And System Consequences

MRAM can often sit behind a normal memory-mapped or serial interface, which is why it can replace battery-backed SRAM or NOR with limited software change. ReRAM macros may alter boot-ROM, firmware-update, and trim flows, but they stay inside conventional SoC design. Neither needs a block erase before writing, which shortens over-the-air updates.[^S446] PCM or ReRAM used for analog compute is more disruptive, because the application must tolerate conductance noise, drift, limited precision, and recalibration.

That distinction explains why product traction and research excitement diverge. A buyer purchases a qualified macro, a persistent-memory component, or a compute accelerator with a believable software path, not a device type.

## Failure Modes To Track

MRAM's failure modes are write margin, thermal stability, read disturb, dielectric breakdown, and process variation. A roadmap that claims SRAM-like speed, flash-like density, and negligible write energy should disclose retention, temperature, endurance, and disturb assumptions. TSMC's framing is instructive: it offers one high-retention "FLASH-plus" setting and one high-endurance "RAM-like" setting, not both at once.[^S442]

ReRAM's failure modes are distributional: forming voltage, current spread, stuck bits, retention drift, and cycle-to-cycle variability. Public product pages therefore emphasize kilobit-to-megabit macros, temperature, and foundry process, not terabit density.[^S116][^S117]

PCM's failure modes are thermal and analog. For binary storage, write energy and endurance bind. For analog compute, drift and conductance noise become model-accuracy limits, which is why active-volume reduction and heat confinement matter.[^S121]

## Watchpoints For 2027-2028

1. **First royalties.** Weebit's product customers reaching volume production in 2027 would validate the licensing model.
2. **Everspin execution.** The 16 nm xSPI prototype in 1H27, Gresham silicon in 2H27, and a close to the litigation and export matters.
3. **Automotive volume.** Infineon RRAM and Samsung or GlobalFoundries eMRAM in shipping vehicles, as opposed to qualified platforms.
4. **MRAM last-level cache.** A named processor design using TSMC or Samsung MRAM as cache would be the first use outside specialized sockets.
5. **NOR supply.** Continued conversion of NOR capacity to DRAM would push more boot and code sockets toward MRAM and ReRAM.

Emerging NVM succeeds when it removes a system cost, such as battery-backed SRAM, embedded-flash process complexity, or an off-chip boot device. It fails when it asks buyers to replace a cheap, mature, high-volume tier without a whole-system reason.

## Sources

[^S112]: Everspin MRAM products and persistent solutions, published Copyright 2026, no stable page publish date listed, https://www.everspin.com/products
[^S113]: Everspin executes $40M agreement for Mil-Aero MRAM applications, published 2026-04-30, https://www.everspin.com/news/everspin-executes-40m-agreement-mil-aero-mram-applications
[^S115]: Weebit ReRAM technology overview, published Copyright 2026, no stable page publish date listed, https://www.weebit-nano.com/technology/overview/
[^S116]: Weebit ReRAM NVM in SkyWater 130nm CMOS, published Copyright 2026, no stable page publish date listed, https://www.weebit-nano.com/products/embedded-reram-ip/weebit-reram-nvm-in-skywater-130nm-cmos/
[^S117]: Weebit ReRAM NVM in DB HiTek 130nm BCD, published Copyright 2026, no stable page publish date listed, https://www.weebit-nano.com/products/embedded-reram-ip/wbt-dbh-db130lva-reram-rram/
[^S118]: Weebit ReRAM bitcell technology overview, published Copyright 2026, no stable page publish date listed, https://www.weebit-nano.com/technology/reram-bitcell/
[^S119]: Texas Instruments licenses embedded ReRAM from Weebit Nano, TechRadar, published 2026-01-16, https://www.techradar.com/pro/reram-is-the-replacement-for-nand-flash-usd170-billion-us-tech-company-backs-tiny-startup-in-race-to-find-the-holy-grail-of-universal-memory
[^S120]: An Event-Driven Spiking Compute-In-Memory Macro based on SOT-MRAM, arXiv, published 2025-11-05, https://arxiv.org/abs/2511.03203
[^S121]: Energy and Scaling Limits of Phase-Change Memory, arXiv, published 2026-05-27, https://arxiv.org/abs/2605.28336
[^S122]: Cryogenic In-Memory Computing with Phase-Change Memory, arXiv, published 2025-09-26, https://arxiv.org/abs/2509.22511
[^S123]: A 64-core mixed-signal in-memory compute chip based on phase-change memory for deep neural network inference, arXiv, published 2022-12-06, https://arxiv.org/abs/2212.02872
[^S124]: WIRE: Write Energy Reduction via Encoding in Phase Change Main Memories, arXiv, published 2025-11-07, https://arxiv.org/abs/2511.04928
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S442]: 2026 IEDM Technical Program (version 3, abstracts for the 12-16 December 2026 conference), IEEE IEDM, published 2026-11, exact day not listed, https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf
[^S443]: Everspin (MRAM) Q3 2026 Earnings Call Transcript, The Motley Fool via Yahoo Finance, published 2026-10-29, https://finance.yahoo.com/markets/stocks/articles/everspin-mram-q3-2026-earnings-154454269.html
[^S444]: Everspin to pay $12.5 million to settle US export violations over MRAM shipments to Russia and China, MRAM-Info, published 2026-12-19, https://www.mram-info.com/everspin-pay-125-million-settle-us-export-violations-over-mram-shipments-russia-and-china
[^S445]: Weebit Nano reports a strong quarter as two customers test ReRAM silicon ahead of 2027 production, RRAM-Info, published 2026-10-23, https://www.rram-info.com/weebit-nano-reports-strong-quarter-two-customers-test-reram-silicon-ahead-2027-production
[^S446]: New Nonvolatile Memory Winners Emerge, Semiconductor Engineering, published 2026-07-16, https://semiengineering.com/new-nonvolatile-memory-winners-emerge/
[^S447]: STM32V8, the first 18-nm Cortex-M85 with PCM, The ST Blog, STMicroelectronics, published 2025-11-18, https://blog.st.com/stm32v8/
[^S448]: Siemens and GlobalFoundries advance production testing for embedded MRAM, IN Electronics & Design, published 2026-12-21, https://www.inelectronics.co.uk/siemens-and-globalfoundries-advance-production-testing-for-embedded-mram/
