# HBM Packaging Process Flow

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- Micro-bump stacking has survived another generation. SK hynix began mass production of an 8-high, 32GB HBM4E on 27 December 2026 with Advanced MR-MUF, a 1c DRAM die and a 12 nm base die.[^S282] At Hot Chips it ruled out hybrid bonding for HBM4E and left HBM5 as the earliest slot.[^S336]
- Demand has moved toward shorter stacks. SK hynix says customers now want more cubes with fewer layers, and an 8-high stack wastes fewer good die at a given bonding yield.[^S282] The arithmetic below shows why.
- Stack height is limited by the logic wafer beside the memory. The ceiling rose from 720 µm to 775 µm at HBM4, and reports on the limit under discussion for 20-high stacks range from 825–900 µm to 900–1,000 µm.[^S336][^S576] Any increase extends the life of micro-bumps.
- The base die has become a logic product: Samsung uses a 4 nm process at HBM4, SK hynix 12 nm at HBM4E, and Micron a foundry logic process at HBM4E.[^S271][^S282][^S573] NVIDIA's NVHBM moves the memory controller into that die.[^S298]
- Yield has improved faster than expected. Press reports put Samsung's HBM4 yield near 80% in August, up from below 60% in February, and SK hynix's in the same range.[^S567] Neither company has published a definition or a figure.
- Package choices are widening beyond silicon-interposer CoWoS. JEDEC published SPHBM4 for organic substrates in July, and Intel says it has validated HBM from all three memory makers on EMIB-T.[^S283][^S598]

HBM packaging is where advanced DRAM stops being a wafer product and becomes a platform dependency. The DRAM die must be fabricated, tested, thinned, connected vertically with TSVs, stacked with micron-scale alignment, bonded to a base die, encapsulated, tested as a cube, attached beside a GPU or ASIC, cooled and qualified under customer workloads. HBM4 raises every requirement with a 2,048-bit interface and more than 2 TB/s per stack.[^S048][^S572]

```mermaid
flowchart TB
    FE["DRAM wafer fabrication<br/>TSV formed in the wafer fab"] --> Probe["Wafer sort / known-good-die screen"]
    Probe --> Bump["Frontside micro-bump formation"]
    Bump --> Thin["Carrier bond, wafer thinning<br/>TSV reveal, backside pads"]
    Thin --> Dice["Singulation"]
    Dice --> Stack["Die stacking on base-die wafer<br/>TC-NCF or mass reflow"]
    BaseW["Base-die wafer<br/>logic process, tested"] --> Stack
    Stack --> Fill["Gap fill and wafer-level mold"]
    Fill --> KGSD["Known-good stacked die test"]
    KGSD --> Interposer["Interposer, bridge or organic substrate attach"]
    Interposer --> Package["Package test, burn-in, system qualification"]
```

This file cross-links to [03-hbm-deep-dive/01-hbm-fundamentals.md](../03-hbm-deep-dive/01-hbm-fundamentals.md) for architecture, [03-hbm-deep-dive/02-hbm-generations.md](../03-hbm-deep-dive/02-hbm-generations.md) for HBM1–HBM5 specifications, [07-semicap-ecosystem/02-substrate-interposer-osat.md](../07-semicap-ecosystem/02-substrate-interposer-osat.md) for CoWoS, EMIB and substrate bottlenecks, [07-semicap-ecosystem/03-testing-equipment.md](../07-semicap-ecosystem/03-testing-equipment.md) for known-good-die and package test, and [09-research-frontier/02-hybrid-bonding-advanced-packaging.md](../09-research-frontier/02-hybrid-bonding-advanced-packaging.md) for the hybrid-bonding roadmap.

## Packaging Economics

HBM package economics are nonlinear. A conventional DRAM die can be sold if it passes product test. An HBM die must pass wafer sort, survive thinning and backside processing, align inside a stack, bond through many interfaces, meet thermal and mechanical constraints, and pass cube-level and package-level tests. One bad die, one weak TSV chain or one underfill void can destroy an otherwise valuable stack. HBM supply is therefore limited by known-good die, stack assembly, test and customer qualification as well as by wafer starts.[^S059][^S211][^S212]

```mermaid
flowchart LR
    Die["Per-die yield"] --> StackYield["Stack yield"]
    TSV["TSV yield"] --> StackYield
    Bond["Bond interface yield"] --> StackYield
    Fill["Underfill / stress yield"] --> StackYield
    StackYield --> PackageYield["Interposer + substrate package yield"]
    PackageYield --> Revenue["Customer-qualified HBM revenue"]
```

### Yield Arithmetic

A simple model shows how stack height drives cost. Assume every layer contributes the same combined yield, covering hidden die defects, thinning, bonding and gap fill, and that any failed layer scraps the cube. Stack yield is then the per-layer yield raised to the number of layers. The figures below are illustrative arithmetic, not vendor data.

| Combined yield per layer | 8-high | 12-high | 16-high | 20-high |
|---|---|---|---|---|
| 99.5% | 96.1% | 94.2% | 92.3% | 90.5% |
| 99.0% | 92.3% | 88.6% | 85.1% | 81.8% |
| 98.0% | 85.1% | 78.5% | 72.4% | 66.8% |
| 97.0% | 78.4% | 69.4% | 61.4% | 54.4% |

Three readings follow. First, an 80% yield on a 12-high cube implies about 98.2% per layer. The same process would give about 86% at 8-high, 74% at 16-high and 69% at 20-high. Second, at 98% per layer, 96GB built as three 8-high 32GB cubes consumes about 28 good die, and the same 96GB built as two 12-high 48GB cubes consumes about 31. The 8-high option uses roughly 8% fewer DRAM die and delivers three cubes of bandwidth in place of two, at the cost of one more base die and more interposer area. Third, SK hynix's stated condition for hybrid bonding, a yield of 90–98%, is demanding if it applies to a finished cube: a 90% yield at 20-high needs about 99.5% per layer.[^S578]

HBM also consumes more wafers per bit before stacking. Micron expects the trade ratio against standard DRAM to rise from about 3:1 at HBM3E to nearly 4:1 at HBM4E and more than 5:1 at HBM5.[^S271]

## Wafer Sort And Known-Good-Die

The HBM flow begins before the wafer leaves front-end manufacturing. Wafer sort screens DRAM die for functional arrays, speed, leakage, repair maps, power, TSV-related structures, and stack eligibility. The test program must be stricter than commodity DRAM because the die is about to be embedded in a multi-die stack. A die that is acceptable as a lower-bin standalone DRAM component may be unacceptable for a premium HBM stack if it threatens stack-level bandwidth, power, thermal, or retention margins.

```mermaid
flowchart TB
    W["Finished DRAM wafer"] --> Param["Parametric test<br/>leakage, repair, speed, current"]
    Param --> TSVMon["TSV / microbump monitor structures"]
    TSVMon --> Thermal["Power and thermal screen"]
    Thermal --> Map["Die map and stack binning"]
    Map --> KGD["Known-good-die candidate"]
    Map --> Downgrade["Down-bin or scrap"]
```

Test sits at several points in the flow, and each insertion protects the value added by the next step.

| Insertion | What it screens | Value lost if the part fails here |
|---|---|---|
| Core-die wafer sort | Array function, retention, repair, TSV monitors, speed | One DRAM die |
| Base-die wafer sort | Logic, PHY, built-in self-test | One logic die |
| Post-bond inspection | Voids, bridges, misalignment | The partial stack |
| Known-good stacked die (cube) test | Bandwidth, power, TSV repair, high-temperature retention | The full cube |
| Package test | Interposer routing, cube-to-logic links | Several cubes plus the accelerator die |
| System qualification | Sustained thermal and workload behavior | Accelerator module and launch schedule |

SK hynix describes cube test at wafer level as the step that keeps defective stacks from consuming interposer area.[^S572] Samsung's papers show where test content is growing: its HBM4 design has a fully programmable built-in self-test, and its ISSCC 2027 HBM4E adds an I/O eye monitor and voltage-droop detection for on-wafer signal and power integrity test.[^S561][^S563] The economic goal is to limit both false passes, which put weak die into expensive stacks, and false fails, which discard scarce HBM-capable silicon. Advantest and Teradyne exposure therefore covers wafer probe, high-speed memory test and burn-in as well as finished parts.[^S211][^S212]

HBM also forces data traceability. A cube failure must be traceable to die location, wafer lot, TSV module, bonding event, mold-material lot, interposer lot and test condition. Without it, yield learning slows and customers lose confidence.

## TSV Formation And Backside Processing

The TSV is the vertical electrical path through the DRAM die.[^S049] In HBM it is normally formed in the wafer fab, after the transistors and before most of the metal, and exposed from the back after thinning. SK hynix lists more than 20,000 TSVs and 16,148 base micro-bumps on its HBM4.[^S572]

```mermaid
flowchart TB
    Via["TSV etch / via formation"] --> Liner["Dielectric liner and barrier"]
    Liner --> Fill["Copper or conductive fill"]
    Fill --> Anneal["Stress relief / anneal"]
    Anneal --> CMP["CMP and frontside planarization"]
    CMP --> Carrier["Temporary carrier bond"]
    Carrier --> Thin["Backgrind / thinning"]
    Thin --> Reveal["TSV reveal and backside dielectric"]
    Reveal --> RDL["Backside redistribution / pad formation"]
```

TSV processing creates mechanical and electrical failure modes. Copper and silicon expand at different rates, so a via creates local stress, device shifts and keep-out zones. Thinning makes wafers fragile and prone to warpage: SK hynix thins 16-high HBM4 core die to below 50 µm.[^S336] Applied Materials introduced a deposition system in June 2026 that places stress-balancing films around TSVs to keep such thin die flat.[^S589] A 2025 design paper found that TSV placement also affects heat paths and layout planning.[^S052]

This module connects front-end and packaging toolsets: etch, deposition, copper plating, CMP, temporary bonding and debonding, cleans, inspection and carrier handling from suppliers such as Applied Materials, Lam, Tokyo Electron, KLA and Entegris.[^S199][^S201][^S202][^S203][^S216]

## Stacking And Bonding Methods

Three joining methods matter for HBM.

| Method | How it works | Strengths | Limits | Position at end-2026 |
|---|---|---|---|---|
| TC-NCF | Non-conductive film is laminated on the die; each die is bonded with heat and pressure | Less sensitive to warpage of thin die | Lower productivity, because each die is bonded separately; higher thermal resistance | Samsung's production route; press reports credit process fixes for its HBM4 yield gain.[^S567][^S572] |
| MR-MUF | Dies are placed, joined in one mass reflow, then gaps are filled with liquid mold compound | High productivity, low thermal resistance | Sensitive to die warpage; narrow gaps are hard to fill | SK hynix's route through HBM4E.[^S282][^S336][^S572] |
| Hybrid copper bonding | Oxide surfaces bond at room temperature; copper pads join during anneal above 200 °C | No bump gap, pitch below 18 µm, lower thermal resistance | Particle and flatness control, throughput, repeated through 16–20 layers | Samples and qualification; not in volume HBM.[^S336][^S572] |

The TC-NCF and MR-MUF rows follow SK hynix's own Hot Chips slide, so they are one supplier's view of a rival process.[^S572][^S965] The company has argued since at least 2024 that MR-MUF is more efficient and removes heat better than laying film between the layers, and its Advanced version adds warpage control, the weak point of the original process.[^S963] Samsung agrees on warpage, where it expects film to help as die get thinner, but contests the heat argument: it says a thinner film, with a 7 µm gap between die in 12-high HBM3E, and larger bumps placed where heat has to escape improve thermal behavior.[^S964] ServeTheHome's text on the talk gives the comparison the other way round, but the slide printed on the same page matches this table.[^S572]

```mermaid
flowchart LR
    subgraph NOW["Production, end-2026"]
        A["TC-NCF<br/>Samsung"]
        B["Advanced MR-MUF<br/>SK hynix"]
    end
    subgraph NEXT["Bridge"]
        C["Fluxless TCB<br/>pads below 20 µm"]
        D["Wide bonders for larger die"]
    end
    subgraph LATER["HBM5 and custom stacks"]
        E["Hybrid copper bonding<br/>die-to-wafer"]
        F["Wafer-on-wafer stacks<br/>vHBM, zHBM"]
    end
    A --> C
    B --> C
    C --> E
    D --> E
    E --> F
```

Fluxless thermocompression is the bridge between micro-bumps and hybrid bonding. It removes the flux residue that is hard to clean from narrow gaps. Besi says its TC Next tool targets bond-pad pitches of 10–20 µm, against a market standard in the 20s, and has seven customers. A leading memory maker ordered both TC Next and hybrid bonders in the third quarter for two separate product roadmaps.[^S575] SK hynix's bump pitch is 30 µm with MR-MUF today.[^S336] Hanmi is reported to be benefiting from a wide thermocompression bonder for larger HBM die, an alternative to taller stacks.[^S576]

### When Hybrid Bonding Enters

The date has slipped twice, from HBM4 to HBM4E and now, for SK hynix, to HBM5. The reasons are practical. The 775 µm height limit removed the need to eliminate bumps at 16-high. Customers are not asking for taller stacks, and an industry executive told ZDNet Korea that discussions of 16-high remain limited.[^S576] Severe memory shortages also favor proven processes, a point Besi's management made in October.[^S575]

The technical case remains. SK hynix's figures show that at 20-high, hybrid bonding would allow core die up to 24% thicker than MR-MUF, and cut thermal resistance by about 35% against TC-NCF and about 25% against MR-MUF.[^S572] The two comparisons are easy to confuse. The labels on the company's chart, 19% at 8-high and 25% at 12-high, match its plotted values for hybrid bonding against TC-NCF (0.89 against 1.10, and 1.18 against 1.58), so the 35% label at 20-high belongs to TC-NCF as well.[^S572] Tom's Hardware reported it as a comparison with MR-MUF.[^S336] The 16-high and 20-high points are projections. SK hynix has validated a 12-high hybrid-bonded stack and ordered its first production-intent tool set, a system of about KRW 20 billion from Applied Materials and Besi.[^S577] Samsung claims a thermal-resistance reduction of more than 20% against thermocompression bonding.[^S335] The industry's current expectation is 16-high HBM4E at the earliest or 20-high HBM5, and Counterpoint expects full-scale use around 2029–2030.[^S336][^S578]

China is taking a different route. Huawei will present a 64-channel custom HBM at ISSCC 2027 built with five-layer wafer-on-wafer hybrid bonding and on-stack memory controllers.[^S561] The program does not name the DRAM supplier. CXMT's HBM3E samples are reported to yield only 20–30%.[^S287]

## Stack Height, Gap Fill And Thermal Path

The cube shares a cold plate with the accelerator, so it cannot stand taller than the logic die, which is about 775 µm thick at full wafer thickness.[^S336] Every added layer therefore has to come from thinner die and narrower gaps. SK hynix halved the gap between die when moving from 12-high to 16-high HBM4, and calls gap fill together with warpage control on sub-50 µm die its main manufacturing challenge.[^S336] A 16-high, 48GB HBM4 was in customer qualification in August, while 12-high was in production.[^S336]

The limit also bounds die thickness. Press coverage put the 16-high core die at around 50 µm, but sixteen of those would stand 800 µm tall before counting the base die or any gap.[^S336] At 775 µm the average cannot exceed 48 µm. SK hynix's slide gives the change from a 720 µm 12-high stack to a 775 µm 16-high one as 0.9 times the die thickness and half the gap.[^S572] With an assumed 60 µm base die, those ratios imply about 39 µm per die and a 6 µm gap. That is this database's estimate; the company has not published either figure.

```mermaid
flowchart LR
    Stack["Bonded HBM stack"] --> Flow["Underfill / molded underfill flow"]
    Flow --> Cure["Cure and stress relaxation"]
    Cure --> Void["Void and delamination inspection"]
    Void --> Thermal["Thermal-interface path design"]
    Thermal --> Reliability["Thermal cycling / humidity / burn-in"]
```

SK hynix's HBM4 package papers at VLSI and IEDM 2026 report void-free 12-high stacks and sound micro-bumps after reliability testing. They also show a new risk: stress on the logic die's low-k layers rose to 2.5 times the silicon-interposer level when the package used an advanced substrate with higher thermal expansion.[^S442][^S562] As packages move from silicon to organic or bridge-based substrates, HBM reliability has to be requalified with the package.

Heat is generated in the DRAM arrays, the TSVs and I/O, the base die and the neighboring accelerator. The hottest point is the die-to-die interface region of the base die. SK hynix's iHBM places cooling elements there and Samsung's Heat Path Block routes heat out through separate pillars; both are designed for HBM5, with mass production not expected before 2028.[^S061][^S062][^S336] SK hynix says the design cannot be added to generations that are already defined, because it has to be co-designed with the customer's processor.[^S336] Thermal data are covered in [09-research-frontier/03-power-thermal-challenges.md](../09-research-frontier/03-power-thermal-challenges.md).

Materials suppliers sit inside this yield path. Air Liquide's 2026 South Korea investment was tied to gases for SK hynix's new packaging and test facility in Cheongju, and a shortage of mold compound, film or gas can delay HBM even when DRAM wafers are available.[^S216][^S222]

## Base Die, Interposer, And Package Integration

The base die translates the stacked DRAM into the external HBM interface and manages signals, power, test, repair, and sometimes customer-specific logic. Process choice differs by vendor.

| Vendor | HBM4 base die | HBM4E base die | Direction |
|---|---|---|---|
| Samsung | 4 nm logic from its own foundry.[^S573] | 4 nm, with a 4 nm custom-HBM PHY at ISSCC 2027.[^S561][^S062] | 2 nm for HBM5; memory controllers, SRAM repair and processing elements on the base die.[^S062][^S573] |
| SK hynix | Foundry logic process.[^S572] | 12 nm, chosen for proven production stability.[^S282] | Custom HBM with key customers.[^S282] |
| Micron | In-house CMOS.[^S059] | Advanced foundry logic.[^S271] | NVHBM with NVIDIA, and a first custom HBM5 program with an unnamed customer.[^S271] |

NVIDIA's NVHBM, announced in August 2026, places its own memory controller in the HBM base die and offers it to partners through NVLink Fusion. NVIDIA claims up to 30% more bandwidth, 15% less HBM power and up to 25% of accelerator area freed compared with standard HBM4E. No third party has verified the figures.[^S298] For packaging, custom base die mean that one DRAM stack design has to be qualified against several logic die, which multiplies test programs and inventory types.

```mermaid
flowchart TB
    HBM["Qualified HBM cube"] --> Route{"Package route"}
    Logic["GPU / ASIC / TPU logic die"] --> Route
    Route --> COW["CoWoS<br/>silicon or bridge interposer"]
    Route --> EMIB["EMIB-T<br/>bridge with TSV in substrate"]
    Route --> ORG["SPHBM4<br/>organic substrate, serialized I/O"]
    COW --> Lid["Heat spreader / cold plate interface"]
    EMIB --> Lid
    ORG --> Lid
    Lid --> System["Board and system qualification"]
```

The interposer or bridge is the package-level fabric between logic and memory. CoWoS remains the reference for high-end AI processors, and TSMC says wafer-level packaging can still scale to 14 reticles, with panel-level packaging as a complement.[^S050][^S057] Two alternatives gained substance in the second half of 2026:

- **EMIB-T.** The May 2026 report that SK hynix was testing Intel's bridge packaging has been followed by broader validation.[^S054] In December Intel said it had validated HBM from all three major memory manufacturers for packages of about nine reticles, named Microsoft as a customer, and said initial production had begun.[^S598]
- **SPHBM4.** JEDEC's JESD330-4 keeps the HBM4 DRAM die but uses a new base die that carries 512 data signals with 4:1 serialization, so the cube can sit on an organic substrate with a longer channel.[^S283]

## Inspection, Failure Analysis And Qualification

HBM inspection and test are distributed across the flow. Wafer sort screens die. TSV monitors catch vertical defects. Post-bond inspection looks for microbump opens, bridges, voids, and alignment errors. Stack test verifies bandwidth, power, repair, and thermal behavior. Package test verifies the interposer/substrate assembly. System qualification validates the HBM stack inside the accelerator platform. HBM is now assembled before the rest of the package in many flows, which exposes the cubes to more process steps and more stress than when memory was attached last.[^S572]

Defects are three-dimensional and often hidden under die, mold or substrates. A 2026 study of CoWoS X-ray inspection treats it as a design problem of its own.[^S206] Applied Materials introduced electron-beam metrology and defect-review tools for advanced packaging in June 2026, noting that bump-level defects have fallen below optical resolution and that one defect can scrap a whole HBM stack.[^S589]

```mermaid
flowchart TB
    Early["Early defect found<br/>wafer sort or TSV monitor"] --> Cheap["Low relative loss<br/>single die or wafer location"]
    Mid["Mid-flow defect found<br/>post-stack test"] --> Costly["Loss of stack value<br/>multiple DRAM die + assembly time"]
    Late["Late defect found<br/>after interposer/package attach"] --> Severe["Loss of logic/package capacity<br/>customer schedule risk"]
    Cheap --> Lesson["Yield-learning database"]
    Costly --> Lesson
    Severe --> Lesson
```

There is little tolerance for late discovery. Reworking a defective cube after interposer attach is possible only in narrow cases, and the cost and schedule impact are severe. A cube failure may originate in a DRAM defect, a TSV liner crack, thinning damage, a bridge between bumps, an underfill void, a base-die PHY issue or the thermal interface, so failure analysis combines cross-sectioning, X-ray, acoustic microscopy, thermal imaging and die-map correlation.

Customer qualification is strict because HBM is launch-critical. Accelerator programs qualify a stack and package combination for a board, cooling solution, firmware and workload envelope.[^S058][^S059] A vendor may announce volume production, but the shipment that matters is the one qualified for a named platform. SK hynix's wording for its December HBM4E launch is explicit on this point: early mass production supplies production-grade units for qualification.[^S282]

New lines do not reproduce mature yield at once. They need stack-height-specific recipes, bond-force and temperature windows, cure profiles, inspection thresholds and customer-specific vehicles. SK hynix's P&T7 packaging plant in Cheongju has a cleanroom target of end-2027 and its Indiana site of the second half of 2028. Micron expects HBM packaging output in Singapore from early 2027.[^S065][^S272][^S273]

## KPI Watchlist

- **Stack mix:** the split between 8-high, 12-high and 16-high HBM4E in customer orders, and any final memory configuration for Rubin Ultra, which is not public.
- **Height standard:** the published HBM5 thickness limit. A figure of 900 µm or more would delay hybrid bonding again.
- **Bonding:** the first named product with hybrid-bonded HBM, and whether tool orders move from qualification to capacity.
- **Yield:** per-layer yield inferred from cube yield, cube-test fallout, and underfill void rate. Treat single press figures with caution.
- **Base die:** 4 nm and 12 nm base-die performance at the same pin speed, and foundry capacity for custom versions.
- **Package route:** CoWoS allocation, EMIB-T volume at Microsoft and others, and the first SPHBM4 product.
- **Export policy:** the Export Controls Modernization Act, passed by Congress in December but not yet confirmed as law, covers TC bonders, hybrid bonders and TSV etch and deposition tools for China.[^S289]

A supplier can have the best DRAM die and still lose share if it cannot stack, cool, test and package those die at the customer's launch cadence.

## Sources

[^S048]: High Bandwidth Memory overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/High_Bandwidth_Memory
[^S049]: Through-silicon via overview, Wikipedia, crawled 2025-05, no stable page publish date listed, https://en.wikipedia.org/wiki/Through-silicon_via
[^S050]: 2.5D integrated circuit overview, Wikipedia, crawled 2026-03, no stable page publish date listed, https://en.wikipedia.org/wiki/2.5D_integrated_circuit
[^S052]: Through Silicon Via Aware Design Planning for Thermally Efficient 3-D Integrated Circuits, arXiv, published 2025-07-19, https://arxiv.org/abs/2508.13160
[^S054]: Intel, SK hynix shares surge following reports of chip packaging partnership, Tom's Hardware, published 2026-05-11, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-shares-surge-to-all-time-high-on-reports-of-intel-emib-partnership
[^S057]: TSMC says panel packaging won't replace CoWoS anytime soon for the largest future AI processors, Tom's Hardware, published 2026-06-16, https://www.tomshardware.com/tech-industry/semiconductors/tsmc-says-panel-packaging-wont-replace-cowos-anytime-soon-for-the-largest-future-ai-processors-wafer-level-tech-can-scale-to-58-massive-dies-in-one-package
[^S058]: NVIDIA Blackwell Platform Arrives to Power a New Era of Computing, NVIDIA Newsroom, published 2024-03-18, https://nvidianews.nvidia.com/news/nvidia-blackwell-platform-arrives-to-power-a-new-era-of-computing
[^S059]: Micron enters high-volume production of HBM4 for Nvidia Vera Rubin, Tom's Hardware, published 2026-03-16, https://www.tomshardware.com/pc-components/dram/micron-enters-high-volume-production-of-hbm4-for-nvidia-vera-rubin
[^S061]: SK hynix unveils iHBM thermal architecture for future HBM5 accelerators, Tom's Hardware, published 2026-05-26, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-unveils-ihbm-thermal-architecture-that-cools-ai-memory-at-the-source-integrated-cooling-elements-inside-hbm-interface-cut-thermal-resistance-by-30-percent-target-next-gen-hbm5-accelerators-and-dense-ai-data-centers
[^S062]: Samsung shows first HBM5 mockup with Heat Path Block cooling, Tom's Hardware, published 2026-06-03, https://www.tomshardware.com/tech-industry/semiconductors/samsung-shows-first-hbm5-mockup-at-computex-with-heat-path-block-cooling
[^S065]: SK hynix announces nearly $13 billion AI packaging facility, PC Gamer, published 2026-01-13, https://www.pcgamer.com/hardware/memory/in-a-bid-to-meet-the-memory-supply-crisis-head-on-sk-hynix-announces-it-will-invest-nearly-usd13-billion-into-fresh-ai-packaging-facility/
[^S199]: Product Library, Applied Materials, accessed 2026-07-06, no stable page publish date listed, https://www.appliedmaterials.com/us/en/product-library.html
[^S201]: Products, Lam Research, accessed 2026-07-06, no stable page publish date listed, https://www.lamresearch.com/products/
[^S202]: Products and Services, Tokyo Electron, accessed 2026-07-06, no stable page publish date listed, https://www.tel.com/product/
[^S203]: Products, KLA, accessed 2026-07-06, no stable page publish date listed, https://www.kla.com/products
[^S206]: Design Guidelines for In-line X-ray Inspection in Advanced Packaging Technology: A CoWoS Case Study, arXiv, published 2026-06-24, https://arxiv.org/abs/2606.26430
[^S211]: Chip Testing Stock Sees More Red, Yet Wall Street Has High Profit Hopes, Investor's Business Daily, published 2026-06-09, https://www.investors.com/research/chip-robotics-company-semiconductor-memory-testing-ter/
[^S212]: Teradyne's stock soars after this absolute blowout forecast that was fueled by AI, MarketWatch, published 2026-02-03, https://www.marketwatch.com/story/teradynes-stock-soars-after-this-absolute-blowout-forecast-that-was-fueled-by-ai-2dfc3d8a
[^S216]: Product Catalog, Entegris, accessed 2026-07-06, no stable page publish date listed, https://www.entegris.com/en/home/products.html
[^S222]: Air Liquide Invests $233 Million in South Korea to Back SK Hynix's AI Chips Production, Wall Street Journal, published 2026-06, exact day not captured in accessed search result, https://www.wsj.com/tech/air-liquide-invests-233-million-in-south-korea-to-back-sk-hynixs-ai-chips-production-92fde1f1
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S272]: Micron Technology Form 10-Q for the quarter ended December 3, 2026, U.S. SEC, dated 2026-12-17, https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000044/mu-20261203.htm
[^S273]: SK hynix draft registration statement (Form DRS/A), U.S. SEC, submitted 2026-06-11, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526266801/filename1.htm
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S283]: New JEDEC SPHBM4 Standard Enables HBM4-Class Bandwidth on Organic Substrates, JEDEC via Business Wire/Yahoo Finance, published 2026-07-13, https://finance.yahoo.com/technology/ai/articles/jedec-sphbm4-standard-enables-hbm4-150000348.html
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S289]: The Export Controls Modernization Act Passes Congress, Baker McKenzie, published 2026-12-24, https://sanctionsnews.bakermckenzie.com/the-export-controls-modernization-act-passes-congress-tighter-ai-chip-controls-chip-security-requirements-and-more/
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S442]: 2026 IEDM Technical Program (version 3, abstracts for the 12-16 December 2026 conference), IEEE IEDM, published 2026-11, exact day not listed, https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf
[^S561]: ISSCC 2027 Advance Program, IEEE Solid-State Circuits Society, published 2026-12-21, https://submissions.mirasmart.com/ISSCC2027/PDF/ISSCC2027AdvanceProgram.pdf
[^S562]: 2026 IEEE/JSAP Symposium on VLSI Technology and Circuits Technical Program, VLSI Symposium, published 2026-05, exact day not listed, https://archive.vlsisymposium.org/26web/wp-content/uploads/2026/05/VLSI26_Program_Finalv2.pdf
[^S563]: ISSCC 2026 Advance Program, IEEE Solid-State Circuits Society, published 2026-02-12, https://submissions.mirasmart.com/ISSCC2026/PDF/ISSCC2026AdvanceProgram.pdf
[^S567]: Samsung's HBM4 Yield Reportedly Hits 80% as HBM Race Heats Up, TrendForce News, published 2026-08-10, https://www.trendforce.com/news/2026/08/10/news-samsungs-hbm4-yield-reportedly-hits-80-as-race-to-supply-vera-rubin-heats-up-sk-hynix-labor-talks-add-a-twist/
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
[^S572]: SK hynix HBM Packaging at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/sk-hynix-hbm-packaging-at-hot-chips-2026/
[^S573]: Samsung Evolving HBM Base Die at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/samsung-evolving-hbm-base-die-at-hot-chips-2026/
[^S575]: BE Semiconductor Industries Q3 2026 Earnings Call Transcript, StockAnalysis, published 2026-10-22, https://stockanalysis.com/quote/ams/BESI/transcripts/655426-q3-2026/
[^S576]: Samsung, SK hynix Reportedly Reconsider Hybrid Bonding Timeline; 16-High HBM4E May Be Earliest Adoption, TrendForce News, published 2026-07-07, https://www.trendforce.com/news/2026/07/07/news-samsung-sk-hynix-reportedly-reconsider-hybrid-bonding-timeline-16-high-hbm4e-may-be-earliest-adoption/
[^S577]: SK hynix Reportedly Completes 12-High Hybrid Bonding HBM Validation, Raises Yields for Mass Production, TrendForce News, published 2026-04-29, https://www.trendforce.com/news/2026/04/29/news-sk-hynix-reportedly-completes-12-high-hybrid-bonding-hbm-validation-works-to-raise-yields-for-mass-production/
[^S578]: SK hynix holds firm on 90% yield threshold for hybrid bonding despite HBM stacking race, The Herald Business, published 2026-09-20, https://biz.heraldcorp.com/article/10878775
[^S589]: Applied Materials Introduces New Systems to Accelerate DRAM and Advanced Packaging for AI Chips, Applied Materials via Yahoo Finance, published 2026-06-25, https://finance.yahoo.com/technology/ai/articles/applied-materials-introduces-systems-accelerate-130000832.html
[^S335]: The current state of Hybrid Bonding in 2026, Tom's Hardware, published 2026-09-02, https://www.tomshardware.com/tech-industry/semiconductors/hybrid-bonding-roadmap-examined
[^S598]: Intel VP Lee Seok-hee says HBM validation completed with all three memory makers, challenges TSMC, MoneyToday, published 2026-12-04, https://www.mt.co.kr/en/tech/2026/12/04/2026120413044230357
[^S963]: SK hynix Begins Volume Production of the World's First 12-Layer HBM3E, SK hynix Newsroom, published 2024-09-26, https://news.skhynix.com/en/sk-hynix-begins-volume-production-of-the-world-first-12-layer-hbm3e/
[^S964]: Samsung Develops Industry-First 36GB HBM3E 12H DRAM, Samsung Newsroom, published 2024-02-27, https://news.samsung.com/global/samsung-develops-industry-first-36gb-hbm3e-12h-dram
[^S965]: SK Hynix Unpacks Advanced Packaging Technologies, Including Intel EMIB, For Its Next-Gen HBM Memory, Wccftech, published 2026-08-23, https://wccftech.com/sk-hynix-advanced-packaging-technologies-intel-emib-next-gen-hbm-memory/
