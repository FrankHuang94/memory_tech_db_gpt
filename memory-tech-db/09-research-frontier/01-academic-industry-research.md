# Academic And Industry Research Frontier

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- DRAM architecture is now a public contest at the main conferences. Samsung demonstrated a 16-tier vertically stacked DRAM at VLSI 2026 and followed with design rules at IEDM 2026, while SK hynix showed a capacitor-less 4F² cell with 170 seconds of retention at 85 °C.[^S442][^S562]
- ISSCC 2027 (14–18 February) will put Chinese and Korean memory papers side by side. Samsung's 17 Gb/s HBM4E is followed by a Huawei custom HBM, and a CXMT vertical-gate DDR5 is followed by one from SK hynix.[^S561][^S564]
- Wafer bonding is the common thread. It appears in DRAM, NAND, HBM and logic-on-memory papers from Samsung, SK hynix, CXMT, Huawei, imec and others across 2026 and 2027 programs.[^S442][^S561][^S562]
- NAND research has shifted from layer count toward channel current, retention and energy: crystallized channels, molybdenum gates, five-bit cells and ferroelectric NAND were the main IEDM 2026 topics.[^S442]
- China supplied eight of the 28 memory papers accepted for ISSCC 2027 and 45.3% of all accepted papers; South Korea led the memory category with 12.[^S564]
- Conference results remain options on products. None of the 3D DRAM, capacitor-less DRAM or ferroelectric NAND work has an announced production date.

The most relevant memory research now sits across devices, circuits, packages and systems: 3D DRAM integration, HBM thermals, CXL tiering, NAND in-memory processing, emerging memories, EDA for chiplet packages, and software runtimes for nonuniform memory. This file tracks where early signals appear and how to read them.

```mermaid
flowchart TB
    Device["Device/process research<br/>IEDM, IMW, IMEC, KAIST"] --> Circuit["Circuit and macro research<br/>ISSCC, VLSI, vendor papers"]
    Circuit --> Package["3D/package research<br/>hybrid bonding, HBM, CoWoS"]
    Package --> System["System/software research<br/>CXL, PIM, inference, databases"]
    System --> Product["Vendor roadmaps<br/>HBM, 3D NAND, CXL, AI SSDs"]
    Product --> Device
```

Research should be read as an option funnel. A device paper proves a mechanism. A circuit paper proves an array, macro or interface in silicon. A package paper proves assembly or thermal feasibility. A system paper proves workload value. A vendor roadmap proves intent, and a customer qualification proves commercial reality. Memory markets often overreact to the first stage and underestimate the qualification path.

## Conference Map

The main venues have different strengths. IEDM covers devices and process integration.[^S240] ISSCC accepts only designs measured in silicon, so its corporate papers often describe technology within a few years of products.[^S564] The VLSI Symposium combines both. The IEEE International Memory Workshop (IMW) is specialized in memory devices and reliability. Hot Chips shows shipping or near-shipping architectures.

```mermaid
flowchart LR
    IEDM["IEDM<br/>devices, process, reliability"] --> Memory["Memory roadmap signals"]
    ISSCC["ISSCC<br/>circuits, macros, interfaces"] --> Memory
    IMW["IMW<br/>memory-specialized forum"] --> Memory
    VLSI["VLSI / Hot Chips<br/>architecture and integration"] --> Memory
    Vendor["Samsung/SK hynix/Micron/Kioxia/imec forums"] --> Memory
```

### IEDM 2026 (12–16 December, San Francisco)

Every entry below comes from the official technical program.[^S442]

| Paper | Organization | Result | Reading |
|---|---|---|---|
| 11-1 | SK hynix | Capacitor-less 4F² vertical-gate floating-body cell; 170 s retention at 85 °C, 8,000 s at 25 °C; flow compatible with its 1T1C vertical-gate process | Device level. No array size, sense margin or endurance in the abstract. |
| 11-2 | Samsung | Design strategies for vertically stacked DRAM, supported by a fabricated 16-tier device; bitline shielding, four retention modes, periphery-on-cell bonding | The most complete public description of 3D DRAM integration problems. |
| 11-3 | imec | HBM built from array-only die plus one CMOS die, using sub-2 µm hybrid bonding; simulated 20-high stack shows 1.42x bit density and 3.66x energy efficiency | Test vehicle plus simulation. Points to the end state of wafer-bonded DRAM. |
| 11-4 | University of Tokyo | 48-die orthogonal stack without TSVs; 84 GB, 3.1 TB/s, 1.10 pJ/b | Assembly concept at a 130 µm bump pitch. |
| 11-6 | SK hynix | Crystallized channel in 176-layer NAND; three times the cell current, scalable past 500 word lines | Likely input to nodes after 375 layers. |
| 11-7 | Samsung | Ninth-generation 2Tb QLC with TLC-like endurance and retention, molybdenum gate | Close to product. |
| 11-8 | Solidigm | Floating-gate PLC scaled from 192 to 240 layers, 30.9 Gb/mm² | Pairs with an ISSCC 2027 chip paper. |
| 2-1 | SK hynix | 176-layer ferroelectric NAND at chip level; 32% lower energy per bit projected | Research stage. |
| 14-1 | SK hynix, Georgia Tech, UC San Diego | System study of 3D DRAM in 16-high HBM | Vendor is evaluating oxide-channel and ferroelectric options for stacked memory. |
| 14-4 | Peking University | Thermal co-design raises allowable HBM capacity from 121 GB to 818 GB in simulation | Simulation only. |
| 35-1 | Georgia Tech | RowHammer threshold near 57,000 and column-disturb threshold near 120,000 predicted for 3D DRAM | Reliability warning for stacked cells. |
| 39-5 | SK hynix | HBM4 12-high package and an integrated cooling element with 20–30% lower junction temperature in simulation | Links the iHBM concept to measured package work. |

### VLSI 2026 (14–18 June, Honolulu)

The technical program lists Samsung's first experimental 16-tier stacked DRAM with gate-all-around transistors, horizontal capacitors and a bonded periphery wafer.[^S562] SK hynix reported retention and sensing data for its 4F² vertical-gate DRAM with bitline shielding and a shared back gate. Samsung also described the 11 nm-class cell transistor used in its HBM4 die and a 900-layer-class NAND made by bonding two cell wafers. Sandisk covered sub-block operation for NAND beyond 1,000 layers. SAIMEMORY, Intel, Powerchip and AP Memory showed a nine-layer fusion-bonded DRAM stack with about 3 µm of silicon per layer and transfer energy below 0.7 pJ/bit.[^S562] That last paper is the technical basis for an alternative to HBM built outside the three main suppliers.

### ISSCC 2026 And ISSCC 2027

| Topic | ISSCC 2026 (February) | ISSCC 2027 (14–18 February) |
|---|---|---|
| HBM | Samsung 36GB HBM4, 3.3 TB/s (15.6) | Samsung 48GB HBM4E, 17 Gb/s per pin (22.5); Huawei 64-channel, 4,096-DQ custom HBM with on-stack controllers and five-layer wafer bonding (22.6); Samsung 4 nm PHY for custom HBM (22.7) |
| Vertical-cell DRAM | Samsung 4F² with cells on periphery, hybrid copper bonding (15.10) | CXMT 32Gb DDR5 at 9.2 Gb/s with surrounding-gate cells and hybrid copper bonding (22.8); SK hynix 16Gb DDR5 with vertical gate, fusion bonding and deep silicon vias (22.9) |
| LPDDR and GDDR | SK hynix 1c 14.4 Gb/s LPDDR6 (15.7); Samsung 12.8 Gb/s LPDDR6 with per-row activation counting (15.8); SK hynix 48 Gb/s GDDR7 (15.9) | Samsung 16GB LPDDR5X processing-in-memory, 614 GB/s (15.2); CXMT 17.6 Gb/s LPDDR6 interface (39.1) |
| NAND | Sandisk and Kioxia 2Tb QLC, 37.6 Gb/mm² (15.1) | SK hynix 375-layer 1Tb TLC (30.1); Kioxia 128Gb SLC with 4.4M IOPS/W (30.2); Samsung 5XX-layer 1.5Tb TLC, 42 Gb/mm² (30.3); Solidigm 240-layer 2.5Tb PLC (30.4) |

Paper titles and numbers are from the official programs.[^S561][^S563] The 17 Gb/s and 9.2 Gb/s figures are conference results and should not be read as product ratings. The Huawei paper does not disclose capacity, per-pin speed or the source of the DRAM wafers. In total, ISSCC 2027 accepted 274 of 1,029 submissions.[^S564]

### Hot Chips 2026 (August)

Micron, Samsung and SK hynix all presented HBM or memory talks at Hot Chips. SK hynix set out packaging limits and placed hybrid bonding at HBM5 or later.[^S336][^S572] Samsung described a three-phase path: a smaller die-to-die interface on an advanced logic base die, then processing elements in the base die, then zHBM stacked directly on the processor.[^S573] Separately, imec reported in May a 3D charge-coupled-device memory with an oxide-semiconductor channel, positioned as a buffer tier between DRAM and NAND.[^S247]

## 3D DRAM And Vertical Capacitor Alternatives

3D DRAM is the most important long-range DRAM branch because planar scaling is constrained by capacitor area, leakage, sense margin and cost. SK hynix's 2025 roadmap placed it around 2030.[^S036] Micron lists two 3D DRAM generations without dates, and The Elec reports that Samsung plans 3D DRAM after three 4F² generations.[^S566][^S569] The roadmap is covered in [04-dram-scaling-4f2-3d-dram.md](04-dram-scaling-4f2-3d-dram.md).

The evidence has moved from materials to devices. In 2025 imec and Ghent University grew a 120-layer silicon/silicon-germanium stack on a 300 mm wafer, a prerequisite for stacked cells.[^S241] In 2026 Samsung reported experimental results from a 16-tier structure and began publishing the problems that follow: coupling between facing bitlines, floating-body leakage and overlay between the cell and periphery wafers.[^S442][^S562]

```mermaid
flowchart TB
    Cap["Planar 1T1C pressure"] --> Vert["Vertical DRAM concepts"]
    Vert --> Epi["Epitaxial multilayers<br/>Si/SiGe, stress control"]
    Vert --> Mono["Monolithic 3D DRAM<br/>vertical device integration"]
    Vert --> CCD["3D CCD-like buffer memory<br/>block access, CXL ideas"]
    Epi --> Gate["Manufacturability gate"]
    Mono --> Gate
    CCD --> Gate
```

The systems literature is already exploring what happens if stacked DRAM becomes designable rather than fixed. DreamRAM, a December 2025 modeling paper, created a configurable tool for custom 3D die-stacked DRAM and identified designs with 66% higher bandwidth, 100% higher capacity, or 45% lower power/energy per bit versus its baseline under matched constraints.[^S242] Stratum, an October 2025 system-hardware co-design paper, proposed monolithic 3D-stackable DRAM for MoE serving and reported up to 8.29x decoding-throughput improvement and 7.66x energy-efficiency improvement versus GPU baselines in the paper's evaluation.[^S243] These are modeling results, but they show that stacked DRAM would change memory architecture as well as cell density.

## HBM, Thermal, And Package Co-Design

HBM research has shifted from peak bandwidth to usable bandwidth under thermal, power and package limits. Samsung's HBM5 mockup and SK hynix's iHBM concept both make heat extraction part of the product definition.[^S061][^S062] Imec's December 2025 study of HBM stacked directly on a GPU lowered peak GPU temperature from 141.7 °C to 70.8 °C in simulation, but only with double-sided cooling, stack merging and a halved GPU clock.[^S595] Samsung's IEDM 2026 reliability paper linked single-transistor aging to frequency loss in 12-high HBM and reproduced measured lifetime tests with about 95% accuracy.[^S442]

Work on TSVs, floorplanning and inspection points the same way. A 2025 paper found that TSV placement affects thermal behavior.[^S052] A structural and thermal placement method for 2.5D packages reported lower stress and wirelength than temperature-only optimization.[^S056] A 2026 CoWoS study treats X-ray inspection as a design constraint.[^S206] HBM yield and performance now depend on EDA, inspection, thermal modeling and package layout together.

## NAND, PIM, And Memory-Centric Inference

3D NAND research is increasingly pulled by AI inference. NVLLM, an April 2026 paper, proposed a 3D NAND-centric architecture for edge on-device LLM inference, using wafer-to-wafer stacking to integrate multi-plane 3D NAND with compute pipelines, ECC units, and buffers; the paper reported 16.7x to 37.9x speedup over A800-based out-of-core inference and up to 4.7x speedup over SSD-like designs in its evaluation.[^S101] MCFlash, a May 2026 paper, demonstrated bulk bitwise operations inside commercial 3D NAND chips using dynamic sensing and multi-level encoding, reporting error-free operation over more than one billion operations on fresh blocks and low bit-error rates after 10,000 P/E cycles.[^S011]

```mermaid
flowchart LR
    NAND["3D NAND density"] --> PIM["Flash PIM / near-flash compute"]
    PIM --> Edge["Edge inference<br/>model weights in NAND"]
    PIM --> Server["Server inference<br/>warm data tiers"]
    PIM --> HBF["HBF / memory-adjacent flash"]
    Edge --> SW["Compiler/runtime problem"]
    Server --> SW
    HBF --> SW
```

Vendors are now taking part. Samsung's LPDDR5X processing-in-memory device appears at ISSCC 2027, and IBM and Micron co-author a compute macro built on hybrid-bonded 3D NAND in the same program.[^S561] The constraint is programmability: mapping, ECC, wear, thermal limits, read disturb and software integration must all be solved. The first High Bandwidth Flash specification, published in August 2026, gives this work a possible product interface.[^S284]

## CXL, Tiered Memory, And Software Reality

CXL research shows that latency and bandwidth are properties of the whole system. A March 2025 paper on CXL-enabled tiered memory found that performance heterogeneity can undermine processor designs optimized for more uniform memory latency and reported that disparity in memory-tier parallelism can reduce DDR bandwidth by up to 81% under heavy load; its proposed MIKU policy dynamically throttles CXL request rates to preserve DDR throughput.[^S245] A June 2026 ITME paper proposed inference tiered memory expansion with disaggregated CXL-hybrid memories and reported up to 35.7% throughput improvement by using workload predictability to manage data movement across memory and storage tiers.[^S246]

An IEDM 2026 paper on data-center memory tiers reported that a hardware-managed flat memory mode sustained 97.3% of native DDR5 performance at 24–39% lower memory cost for the same capacity.[^S442] CXL can expand capacity, but it does not turn remote memory into local DDR or HBM. KV caches, model weights, vector stores and retrieval indices have different locality, so products will be judged on effective throughput, tail latency, software transparency and fleet utilization.

## Research-To-Product Scorecard

A useful scoring model has five gates. The first is physical evidence: simulation, device cell, small array, macro, full chip, package or system. The second is process compatibility with 300 mm manufacturing, thermal limits and existing materials. The third is workload scope. The fourth is customer integration across processors, firmware, compilers and operating systems. The fifth is supply-chain fit with existing DRAM, NAND and HBM vendors.

```mermaid
flowchart LR
    Paper["Research paper"] --> Evidence["Evidence level<br/>simulation to system prototype"]
    Evidence --> Process["Process compatibility<br/>300 mm, BEOL, package, materials"]
    Process --> Workload["Workload scope<br/>kernel, application, fleet"]
    Workload --> Integration["Software/customer integration"]
    Integration --> Supply["Supply-chain fit"]
    Supply --> Product["Product probability"]
```

| Topic | Evidence reached by December 2026 | Next gate |
|---|---|---|
| 4F² vertical-transistor DRAM | 16Gb and 32Gb chips from three vendors.[^S561][^S563] | Yield and cost against 6F²; first qualified module |
| Stacked 3D DRAM | 16-tier integrated structure.[^S562] | Full array with periphery at 32 or more tiers |
| Capacitor-less DRAM | Single-cell retention data.[^S442] | Array read margin, endurance, disturb |
| Hybrid-bonded HBM | Validated 12-high stacks and customer samples.[^S577] | Cube yield above 90% and a named product |
| 3D NAND above 1,000 layers | 900-layer-class cell-to-cell bond.[^S562] | Cost per bit against multi-deck single wafer |
| Ferroelectric NAND | 176-layer chip-level operation.[^S442] | Endurance and TLC-class windows |
| Memory on logic (vHBM, zHBM) | Vendor concepts and simulation.[^S569][^S573][^S595] | Thermal proof with a real accelerator |

The scorecard prevents false equivalence. DreamRAM and Stratum expose architecture tradeoffs for stacked DRAM, but they are not a vendor qualifying a wafer process.[^S242][^S243] NVLLM maps inference onto NAND-adjacent compute, but it must still clear software, endurance and controller gates.[^S101] Most of this work creates a new tier, buffer or accelerator and does not replace DRAM, NAND or HBM directly, so its market size and timing differ.

## Vendor And Lab Tracking

Vendor authorship is one of the strongest signals, because a paper with Samsung, SK hynix, Micron, Kioxia or CXMT on it has access to real wafers. The 2026 programs add three observations. SK hynix and Samsung now publish integrated structures where they used to publish cells. CXMT has moved from device papers to a 32Gb product-class chip, and it co-authored an IEDM 2026 paper on stacked oxide-semiconductor transistors with the Beijing Superstring Academy.[^S442][^S561] Micron presents its roadmap through investor and technology webinars more than through DRAM device papers.[^S299]

```mermaid
flowchart TB
    Univ["University lab<br/>KAIST, Stanford, CMU, others"] --> Proto["Prototype / paper"]
    Imec["IMEC / consortium lab"] --> Proto
    Vendor["Memory vendor<br/>Samsung, SK hynix, Micron, Kioxia"] --> Proto
    Tool["Tool/material vendor<br/>Applied, Lam, TEL, KLA, Entegris"] --> Proto
    Proto --> Vehicle["300 mm vehicle / package vehicle"]
    Vehicle --> Customer["Customer workload and qualification"]
```

IMEC is especially useful to track because it often sits between pure academic work and commercial manufacturing. Its 120-layer Si/SiGe stack, 3D CCD memory and array-only HBM die all use 300 mm wafers and production-type modules.[^S241][^S247][^S442] KAIST is worth tracking for memory-package thermals and HBM roadmaps, especially because HBM5 thermal projections are already influencing Samsung and SK hynix public messaging.[^S062] Georgia Tech co-authored several IEDM 2026 papers on stacked memory and oxide transistors with SK hynix or Samsung.[^S442]

Tool vendors matter for the same reason. Applied Materials' EPIC Center, which opened in October 2026 with Micron as a founding partner, places process development near SK hynix, Micron, TSMC, Advantest, Arizona State, RPI and Stanford.[^S198][^S299] Besi will run its hybrid-bonding and thermocompression programs there for a U.S. customer.[^S575] Micron runs its High-NA EUV work for DRAM at Albany NanoTech, and Samsung expanded its High-NA partnership with ASML in September.[^S569][^S588]

Negative evidence is also useful. If a device concept appears for several years without growing from cell to array, or a processing-in-memory proposal never addresses software, that is information about its probability.

## Research Watchlist

- **ISSCC 2027, 14–18 February:** measured power and yield statements in the CXMT and SK hynix vertical-gate papers, and the DRAM source of Huawei's HBM.
- **3D DRAM:** array measurements above 16 tiers, retention with periphery bonded, and any production window from Micron or Samsung.
- **HBM thermals:** papers that use package measurements with accelerator power maps.
- **NAND:** cell-to-cell bonding cost data and the first PLC product qualification.
- **CXL:** tail latency and interference with local DDR, in addition to average speedup.
- **Authorship:** whether device-cell papers are followed by arrays, macros and customer-visible prototypes.

## Sources

[^S011]: MCFlash: Bulk Bitwise Processing in 3D NAND with Dynamic Sensing and Multi-level Encoding, arXiv, published 2026-05-06, https://arxiv.org/abs/2605.05119
[^S036]: SK hynix reveals DRAM development roadmap through 2031, Tom's Hardware, published 2025-11-01, https://www.tomshardware.com/pc-components/dram/sk-hynix-reveals-dram-development-roadmap-through-2031-ddr6-gddr8-lpddr6-and-3d-dram-incoming
[^S052]: Through Silicon Via Aware Design Planning for Thermally Efficient 3-D Integrated Circuits, arXiv, published 2025-07-19, https://arxiv.org/abs/2508.13160
[^S061]: SK hynix unveils iHBM thermal architecture for future HBM5 accelerators, Tom's Hardware, published 2026-05-26, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-unveils-ihbm-thermal-architecture-that-cools-ai-memory-at-the-source-integrated-cooling-elements-inside-hbm-interface-cut-thermal-resistance-by-30-percent-target-next-gen-hbm5-accelerators-and-dense-ai-data-centers
[^S062]: Samsung shows first HBM5 mockup with Heat Path Block cooling, Tom's Hardware, published 2026-06-03, https://www.tomshardware.com/tech-industry/semiconductors/samsung-shows-first-hbm5-mockup-at-computex-with-heat-path-block-cooling
[^S198]: Applied Materials Announces Second Quarter 2026 Results, Applied Materials, published 2026-05-14, https://ir.appliedmaterials.com/news-releases/news-release-details/applied-materials-announces-second-quarter-2026-results
[^S206]: Design Guidelines for In-line X-ray Inspection in Advanced Packaging Technology: A CoWoS Case Study, arXiv, published 2026-06-24, https://arxiv.org/abs/2606.26430
[^S056]: STAMP-2.5D: Structural and Thermal Aware Methodology for Placement in 2.5D Integration, arXiv, published 2025-04-29, https://arxiv.org/abs/2504.21140
[^S240]: International Electron Devices Meeting overview, Wikipedia, crawled 2026-04, no stable page publish date listed, https://en.wikipedia.org/wiki/International_Electron_Devices_Meeting
[^S241]: Next-generation 3D DRAM approaches reality as scientists achieve 120-layer stack using advanced deposition techniques, Tom's Hardware, published 2025-09, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/next-generation-3d-dram-approaches-reality-as-scientists-achieve-120-layer-stack-using-advanced-deposition-techniques
[^S242]: DreamRAM: A Fine-Grained Configurable Design Space Modeling Tool for Custom 3D Die-Stacked DRAM, arXiv, published 2025-12-13, https://arxiv.org/abs/2512.12106
[^S243]: Stratum: System-Hardware Co-Design with Tiered Monolithic 3D-Stackable DRAM for Efficient MoE Serving, arXiv, published 2025-10-06, https://arxiv.org/abs/2510.05245
[^S101]: NVLLM: A 3D NAND-Centric Architecture Enabling Edge on-Device LLM Inference, arXiv, published 2026-04-28, https://arxiv.org/abs/2604.25699
[^S245]: Architectural and System Implications of CXL-enabled Tiered Memory, arXiv, published 2025-03-22, https://arxiv.org/abs/2503.17864
[^S246]: ITME: Inference Tiered Memory Expansion with Disaggregated CXL-Hybrid Memories, arXiv, published 2026-06-10, https://arxiv.org/abs/2606.12556
[^S247]: New 3D memory architecture revives old camera technology to smash through AI memory wall, TechRadar, published 2026-05-14, https://www.techradar.com/pro/new-3d-memory-architecture-revives-old-camera-technology-to-smash-through-ai-memory-wall-nand-dram-hybrid-promises-to-make-memory-cheaper-faster-and-with-unlimited-endurance
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
[^S299]: Micron's Technology Webinar Routes DRAM Scaling to 3D, Futurum Group, published 2026-10-26, https://futurumgroup.com/insights/micron-accelerates-3d-dram-from-a-fifth-consecutive-node-of-process-leadership/
[^S442]: 2026 IEDM Technical Program (version 3, abstracts for the 12-16 December 2026 conference), IEEE IEDM, published 2026-11, exact day not listed, https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf
[^S561]: ISSCC 2027 Advance Program, IEEE Solid-State Circuits Society, published 2026-12-21, https://submissions.mirasmart.com/ISSCC2027/PDF/ISSCC2027AdvanceProgram.pdf
[^S562]: 2026 IEEE/JSAP Symposium on VLSI Technology and Circuits Technical Program, VLSI Symposium, published 2026-05, exact day not listed, https://archive.vlsisymposium.org/26web/wp-content/uploads/2026/05/VLSI26_Program_Finalv2.pdf
[^S563]: ISSCC 2026 Advance Program, IEEE Solid-State Circuits Society, published 2026-02-12, https://submissions.mirasmart.com/ISSCC2026/PDF/ISSCC2026AdvanceProgram.pdf
[^S564]: Huawei, CXMT Challenge Samsung and SK hynix at ISSCC, The Elec, published 2026-11-25, https://www.thelec.net/news/articleView.html?idxno=15909
[^S566]: Samsung Reportedly Produces Sub-10nm 10a DRAM Working Die Using 4F Square, VCT, Targets 2028 Production, TrendForce News, published 2026-04-24, https://www.trendforce.com/news/2026/04/24/news-samsung-reportedly-produces-sub-10nm-10a-dram-working-die-using-4f-square-and-vct-targets-2028-production/
[^S569]: Micron plans to use wafer bonding and High-NA EUV for next-gen DRAM, Tom's Hardware, published 2026-10-26, https://www.tomshardware.com/pc-components/dram/micron-plans-to-use-wafer-bonding-and-high-na-euv-for-next-gen-dram-company-also-developing-vertical-high-bandwidth-memory-and-vertical-edge-inference-memory-integrated-directly-on-top-of-processors
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
[^S572]: SK hynix HBM Packaging at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/sk-hynix-hbm-packaging-at-hot-chips-2026/
[^S573]: Samsung Evolving HBM Base Die at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/samsung-evolving-hbm-base-die-at-hot-chips-2026/
[^S575]: BE Semiconductor Industries Q3 2026 Earnings Call Transcript, StockAnalysis, published 2026-10-22, https://stockanalysis.com/quote/ams/BESI/transcripts/655426-q3-2026/
[^S577]: SK hynix Reportedly Completes 12-High Hybrid Bonding HBM Validation, Raises Yields for Mass Production, TrendForce News, published 2026-04-29, https://www.trendforce.com/news/2026/04/29/news-sk-hynix-reportedly-completes-12-high-hybrid-bonding-hbm-validation-works-to-raise-yields-for-mass-production/
[^S588]: Samsung Electronics and ASML Expand Strategic Collaboration for Next-Generation Semiconductor Manufacturing, Samsung Global Newsroom, published 2026-09-08, https://news.samsung.com/global/samsung-electronics-and-asml-expand-strategic-collaboration-for-next-generation-semiconductor-manufacturing
[^S595]: Imec mitigates thermal bottleneck in 3D HBM-on-GPU architectures using a system-technology co-optimization approach, imec, published 2025-12-08, https://www.imec-int.com/en/press/imec-mitigates-thermal-bottleneck-3d-hbm-gpu-architectures-using-system-technology-co
