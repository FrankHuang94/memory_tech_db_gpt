# Hybrid Bonding And Advanced Packaging

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- Hybrid bonding is in volume in NAND and logic, and still in qualification for HBM. Kioxia, Sandisk and YMTC ship bonded NAND, Samsung and SK hynix are moving to it at V10, and Micron follows in the second half of 2027.[^S271][^S584] AMD and Intel ship hybrid-bonded processors.[^S335]
- HBM adoption has been pushed out again. SK hynix ruled out hybrid bonding for HBM4E and requires a yield of 90–98% before using it, which points to HBM5.[^S336][^S578] Samsung still develops 16-high HBM4E as a possible first product.[^S576][^S335]
- DRAM itself may become a larger bonding market than HBM stacking. Samsung's D0A, Micron's 1ε, and the vertical-gate chips from SK hynix and CXMT all join a cell wafer to a periphery wafer.[^S299][^S561][^S565]
- Tool demand is rising ahead of HBM volume. Besi's hybrid-bonding orders for the first nine months of 2026 were more than double those of all of 2025, with 23 customers and cumulative demand above 215 systems.[^S575]
- The pitch leaders are foundries: TSMC's SoIC is at 6 µm and targets 4.5 µm by 2029, while Intel ships at 9 µm and targets 3 µm.[^S335]
- Packaging alternatives to CoWoS are advancing without hybrid bonding. Intel says EMIB-T is validated with HBM from all three memory makers, and TSMC's panel-based CoPoS is not expected in products before 2029–2030.[^S057][^S598]

Hybrid bonding is the point where packaging starts to resemble wafer fabrication. It prepares extremely flat dielectric and copper surfaces, aligns them at fine pitch, forms dielectric bonds at room temperature, and then creates copper-to-copper contact through heat. AI accelerators, HBM, chiplets, 3D NAND and future logic-on-memory structures all want more bandwidth, lower energy per bit and less height than solder bumps can provide.[^S248][^S249]

```mermaid
flowchart TB
    Need["AI package and memory scaling need"] --> Pitch["Finer interconnect pitch"]
    Need --> Energy["Lower energy per bit"]
    Need --> Height["Lower stack height and thermal resistance"]
    Pitch --> Hybrid["Hybrid bonding"]
    Energy --> Hybrid
    Height --> Hybrid
    Hybrid --> Vol["In volume<br/>bonded NAND, image sensors, SoIC, Foveros Direct"]
    Hybrid --> Qual["In qualification<br/>HBM5-class stacks, bonded-periphery DRAM"]
    Hybrid --> Res["Research<br/>3D DRAM, vHBM and zHBM, wafer-scale fabrics"]
```

The term covers several flows. Die-to-wafer bonding attaches known-good die onto a wafer. Wafer-to-wafer bonding joins two full wafers and gives the densest interconnect, but both wafers must match in size, layout and yield. Fusion bonding joins only the dielectrics and adds vias afterwards. This file covers the memory and semicap implications: process modules, yield gates, adoption status and pitch roadmaps.

## Process Flow

Bond surfaces must be planar, clean and chemically prepared, or voids form at the interface.[^S249] Metals such as copper can be joined through heat and pressure, but oxide, temperature uniformity, thermal-expansion mismatch and surface preparation are critical.[^S250] Hybrid bonding combines both requirements. The polished dielectric can vary by only about 0.2 nm, the copper pads must sit a few nanometers below it so that they expand into contact at 200–300 °C, and one sub-micron particle can open a void across many pads.[^S335]

```mermaid
flowchart TB
    CMP["CMP<br/>surface flatness, dishing, erosion"] --> Clean["Post-CMP and pre-bond clean<br/>particles, organics, oxides"]
    Clean --> Activate["Surface activation<br/>dielectric bond readiness"]
    Activate --> Align["Alignment<br/>wafer-to-wafer or die-to-wafer"]
    Align --> Prebond["Room-temperature pre-bond<br/>dielectric contact"]
    Prebond --> Anneal["Anneal / copper expansion<br/>Cu-Cu electrical connection"]
    Anneal --> Inspect["Void, overlay, resistance, reliability inspection"]
```

CMP must avoid copper dishing and dielectric erosion, cleans must remove particles without damaging the surface, alignment must hold across wafer bow and die distortion, and inspection must find voids before the part enters an expensive stack.

## Adoption Status By Product

| Product | Bond type | Status at end-2026 | Next marker |
|---|---|---|---|
| 3D NAND, array to CMOS | Wafer-to-wafer | Volume at Kioxia/Sandisk and YMTC; Samsung V10 and SK hynix 375-layer ramping.[^S583][^S584] | Micron G11 in 2H27.[^S271] |
| Logic on logic, cache on logic | Die-to-wafer | Volume: AMD on SoIC, Intel Clearwater Forest on Foveros Direct.[^S335] | 4.5 µm SoIC by 2029.[^S335] |
| DRAM, cell to periphery | Wafer-to-wafer | Test chips from Samsung, SK hynix (fusion bond) and CXMT.[^S561][^S563] | Samsung D0A line transfer in 2H27 (reported).[^S565] |
| HBM, die to die | Die-to-wafer | 12-high validated at SK hynix; Samsung samples.[^S577] | First named product, HBM4E 16-high or HBM5.[^S578] |
| HBM, multi-wafer stack | Wafer-on-wafer | Huawei five-layer custom HBM paper.[^S561] | Disclosure of yield and DRAM source |
| Memory on processor | Die-to-wafer or wafer-on-wafer | Micron vHBM and Samsung zHBM in development.[^S569][^S573] | Besi expects direct bonding of DRAM onto accelerators by the end of the decade.[^S575] |
| NAND, cell wafer to cell wafer | Wafer-to-wafer | Samsung 900-layer-class research.[^S562] | Decision on nodes above 500 layers |

## Why Memory Cares

Memory is a strong use case because density and bandwidth are both physical. Kioxia fabricates memory-cell and CMOS wafers separately and bonds them to improve density, performance and power efficiency.[^S174][^S005] Samsung credits the same approach for the faster and more efficient periphery in V10.[^S581] High Bandwidth Flash builds on this lineage, with 8-high and 16-high NAND stacks and a UCIe interface in its first specification.[^S099][^S284]

```mermaid
flowchart LR
    NAND["3D NAND<br/>array wafer + CMOS wafer"] --> HB["Bonding process base"]
    DRAM["Bonded DRAM<br/>cell wafer + periphery wafer"] --> HB
    HBM["HBM stacks<br/>micro-bump to sub-18 µm pads"] --> HB
    Chiplets["AI chiplets + base dies"] --> HB
    HB --> Capex["CMP, cleans, bonders, metrology, inspection"]
```

### HBM: Vendor Positions

| Vendor | Production method | Hybrid-bonding position |
|---|---|---|
| SK hynix | Advanced MR-MUF through HBM4E.[^S282] | Not ready for HBM4E; HBM5 at the earliest, for stacks of 20 or more. Validated 12-high samples. Yield of 90–98% and a three-to-five-year life are conditions.[^S336][^S577][^S578] |
| Samsung | TC-NCF.[^S567] | Claims more than 20% lower thermal resistance than thermocompression bonding.[^S335] Press reports see partial use in 16-high HBM4E as possible and broad use at HBM5.[^S576][^S578] |
| Micron | No hybrid bonding announced for HBM4 or HBM4E. | Hybrid bonding planned for vHBM and vEIM, which sit on top of the processor.[^S569] |

Three developments pushed the crossover out. The HBM4 height limit rose from 720 µm to 775 µm, and JEDEC is reported to be weighing 900–1,000 µm for 20-high HBM5.[^S576] Customers shifted toward more cubes with fewer layers, which led SK hynix to launch HBM4E at 8-high.[^S282] Severe memory shortages kept suppliers on processes with known yield.[^S575]

Stack height is not the only trigger. Besi's management argues that hybrid bonding will be adopted across a range of heights over the next two years because it improves energy, latency, bandwidth and heat, and says all three memory makers continue development.[^S575] SK hynix's own data support the thermal argument: at 20-high, thermal resistance about 35% lower than TC-NCF and about 25% lower than MR-MUF, with bond pitch below 18 µm against 30 µm today.[^S336][^S572] A supplier with an interest in bonder sales and a memory maker with an installed MR-MUF base will naturally weight these facts differently.

## Wafer-To-Wafer Versus Die-To-Wafer

Wafer-to-wafer bonding can deliver very high density and alignment if both wafers are compatible, but it multiplies yield risk. A defect on either wafer can spoil bonded area. Die-to-wafer bonding lets the manufacturer place known-good die, improving yield management, but it requires high-throughput pick/place/bond tools and precise die-level alignment. Memory use cases split along this boundary. CBA NAND can use wafer-to-wafer bonding because array and CMOS wafers can be designed as matched layers. HBM or chiplet assembly often needs known-good-die discipline because individual die are expensive and stack yield is nonlinear.

```mermaid
flowchart TB
    Choice["Bonding format"] --> W2W["Wafer-to-wafer<br/>highest density, matched wafers"]
    Choice --> D2W["Die-to-wafer<br/>KGD control, more placement complexity"]
    W2W --> Risk1["Compound wafer yield risk"]
    W2W --> Use1["CBA NAND, image sensors, wafer-scale research"]
    D2W --> Risk2["Throughput and die alignment risk"]
    D2W --> Use2["Chiplets, logic/cache stacking, HBM-adjacent flows"]
```

Bonded DRAM moves memory toward the wafer-to-wafer side. A cell wafer and a periphery wafer from the same product have identical die size, so the main yield question is whether losses on the two wafers and the bond multiply faster than the area saving. Samsung is reported to claim more than 20% more dies per wafer from bonding.[^S568] As arithmetic, that gain is lost if the second wafer and the bond together reduce yield by about 17% (1 divided by 1.2), before counting the cost of the second wafer.

Throughput is the die-to-wafer constraint. Applied Materials and Besi cite about 1,600 placements per hour on their integrated Kinex line, and Besi's own bonders are rated near 2,000 dies per hour.[^S335]

Recent research is making that tradeoff quantitative. A March 2026 wafer-to-wafer bonding paper modeled bonding as a coupled fluid-structure problem where wafer deformation and trapped air interact, and found nonlinear sensitivity of bonding-front behavior to initial gap, air viscosity, and interfacial energy.[^S251] Hybrid bonding yield can therefore fail for reasons that static alignment specifications do not show. Wafer bow, trapped air, surface energy, particles, and local topography all shape void formation.

## Pitch Roadmap

| Platform | Today | Stated or reported target |
|---|---|---|
| TSMC SoIC | 9 µm in 2023, 6 µm in 2025.[^S335] | 4.5 µm by 2029, with A14-on-A14 stacking.[^S335] |
| Intel Foveros Direct | 9 µm on Clearwater Forest.[^S335] | 3 µm in the second generation.[^S335] |
| HBM micro-bump | About 30 µm with MR-MUF.[^S336] | 10–20 µm pads with fluxless thermocompression.[^S575] |
| HBM hybrid bond | Samples | Below 18 µm.[^S336] |
| Array-only HBM concept (imec) | Test vehicle below 2 µm.[^S442] | Research |
| Best die-to-wafer result | 1 µm, CEA-Leti at ECTC 2026.[^S335] | Research |

The table shows why memory does not lead on pitch. HBM needs only a modest reduction from 30 µm, and its difficulty lies in repeating a clean bond 16 to 20 times. Bonded DRAM and array-only HBM need much finer pitch but only one or two interfaces.

## Design And EDA Implications

Hybrid bonding turns the package interface into a dense electrical layer between active wafers or dies. Designers must manage pad arrays, keep-out zones, thermal paths, power delivery, test access, repair and failure isolation. Tools need package-aware extraction, DRC/LVS across die boundaries, thermal-electrical co-simulation and yield-aware placement.[^S227][^S228][^S229]

Wafer-scale hybrid bonding research shows how far the design space can go. A March 2026 paper on wafer-scale systems with wafer-on-wafer hybrid bonding argued that bonded wafers can provide ultra-high bandwidth between reticles and studied reticle placement strategies for communication topology; it reported up to 250% throughput improvement, up to 36% latency reduction, and up to 38% lower energy per transmitted byte versus its baseline.[^S252] The work is at the research stage.

## CoWoS, CoPoS, EMIB-T And SoIC

Advanced packaging is now part of foundry competition, and most of it still uses bumps.

- **CoWoS** remains the reference for large AI processors. TSMC says wafer-level processing can scale to 14 reticles.[^S057]
- **CoPoS** replaces round interposer wafers with 310 × 310 mm panels. TSMC's first pilot line was due in June 2026. TSMC says panel processes are far less advanced than wafer processes, and Tom's Hardware judges first products more likely in 2029 or 2030.[^S057]
- **EMIB-T** adds TSVs to Intel's embedded bridge for vertical power delivery. Intel said in December that HBM from all three major suppliers is validated for packages of about nine reticles (roughly 120 × 120 mm), named Microsoft as a customer and reported initial production.[^S598] The claim comes from Intel and no customer product has been shown. Earlier Intel test vehicles had paired 18A tiles with 12 HBM4-class stacks and described up to 24 HBM5 stacks.[^S253][^S254]
- **SoIC and Foveros Direct** are the hybrid-bonded layers that sit inside these packages, so a processor can use hybrid bonding between logic die and micro-bumps to its HBM.

Memory vendors have to qualify each cube for several of these routes. SK hynix reported that stress in the logic die's low-k layers was up to 2.5 times higher on an advanced substrate than on a silicon interposer.[^S562]

## Memory Adoption Sequence

The sequence that looked likely in mid-2026 placed HBM second after NAND. The evidence now supports a different order: NAND first, then DRAM cell-to-periphery bonding and custom memory on logic, with stacked HBM die adopting it when height, bandwidth or thermal limits leave no alternative.

```mermaid
flowchart TB
    NAND["Bonded NAND<br/>in volume, all majors by 2027"] --> DRAM2["Bonded-periphery DRAM<br/>line transfer from 2H27"]
    Logic["SoIC and Foveros Direct<br/>volume logic stacking"] --> VMEM["Memory on processor<br/>vHBM, zHBM, late decade"]
    DRAM2 --> VMEM
    DRAM2 --> HBM5["HBM5 and 20-high stacks<br/>around 2029-2030"]
    TCB["Fluxless thermocompression<br/>10-20 µm pads"] --> HBM5
    HBM5 --> VMEM
```

China follows its own path. YMTC's Xtacking experience is relevant to domestic HBM and DRAM because it covers high-volume wafer bonding, and the company is developing a 4F² LPDDR5 part on that base.[^S255][^S287][^S288] CXMT uses hybrid copper bonding in its ISSCC 2027 DDR5 chip.[^S561] For companies without EUV, bonding offers density that lithography cannot.

## Equipment And Materials

| Supplier | Position | Latest evidence |
|---|---|---|
| Besi | Leading die-to-wafer hybrid bonder; TC Next for fluxless thermocompression | Third-quarter 2026 orders of €342.6 million, up 96% year on year. A leading memory maker ordered both tool types. About 50 nm placement accuracy shipping now, 25 nm in development.[^S575] |
| Applied Materials | CMP, plasma preparation and the Kinex integrated line with Besi | Supplied the first production-intent line to SK hynix, about KRW 20 billion.[^S577] New CMP platform aimed at hybrid bonding.[^S589] |
| ASMPT | Thermocompression bonders for logic and HBM; hybrid bonding with EV Group | Repeat HBM orders, but timing of new tool decisions depends on HBM4 rollouts. Exclusive joint evaluation with a key memory maker.[^S335][^S599] |
| Hanwha Semitech | Hybrid bonder in customer evaluation | Tool due at SK hynix for quality testing.[^S577] |
| SEMES | Samsung affiliate | Hybrid bonder under test at Samsung, described as less mature.[^S577] |
| Hanmi | Thermocompression bonders for HBM | Benefits from delay; wide bonder for larger die.[^S576] |

Besi expected fourth-quarter revenue to be flat within 5% because some customers aligned deliveries with capacity plans for the first half of 2027.[^S575] Orders are therefore a better signal than near-term revenue. Policy is a further variable: hybrid bonders are among the tools covered by the Export Controls Modernization Act, which Congress passed in December and which was not yet confirmed as law on 28 December.[^S289][^S290]

Beyond bonders, adoption raises demand for CMP, cleans, plasma activation, wafer handling, X-ray and acoustic inspection, and failure analysis. TEL, Applied, Lam, KLA and Entegris all sell into this basket.[^S199][^S201][^S202][^S203][^S216]

## Failure Modes And Watchlist

The main failure modes are voids, particles, overlay errors, copper dishing, dielectric erosion, incomplete copper contact, high contact resistance, delamination, wafer bow, die shift, trapped air, thermal stress, and latent reliability failure after cycling. These defects are hard because they can be buried at interfaces, invisible optically, and expensive to discover late. Advanced packages need nondestructive inspection that can see complex internal structures.[^S206]

Signals to track:

- The published HBM5 thickness limit and the bonding method in the first HBM5 samples.
- Whether SK hynix places a second, larger hybrid-bonder order after qualification of its first line.
- Transfer of Samsung D0A to a production line, and the bond type it uses.
- Micron G11 yield, as a proxy for its 1ε DRAM bonding.
- Besi's memory share of hybrid-bonding orders, and any ASMPT, Hanwha or SEMES production win.
- Pitch in shipping products. A demo pitch says little about yield.
- Patent exposure: Adeia has sued AMD over hybrid bonding, and Samsung has licensed YMTC's patents.[^S287][^S335]

Hybrid bonding is a process ecosystem and no single tool or supplier captures it. The value is spread across memory vendors with bonded-NAND experience, foundries with 3D stacking lines, surface-preparation and bonder suppliers, materials vendors with qualified chemistries, and EDA vendors that can sign off a multi-die stack. The binding constraint for memory in 2027 is yield across repeated interfaces, followed by the cost of a second wafer.

## Sources

[^S057]: TSMC says panel packaging won't replace CoWoS anytime soon for the largest future AI processors, Tom's Hardware, published 2026-06-16, https://www.tomshardware.com/tech-industry/semiconductors/tsmc-says-panel-packaging-wont-replace-cowos-anytime-soon-for-the-largest-future-ai-processors-wafer-level-tech-can-scale-to-58-massive-dies-in-one-package
[^S099]: SanDisk and SK hynix to standardize High Bandwidth Flash memory, Tom's Hardware, published 2025-08-07, https://www.tomshardware.com/tech-industry/sandisk-and-sk-hynix-join-forces-to-standardize-high-bandwidth-flash-memory-a-nand-based-alternative-to-hbm-for-ai-gpus-move-could-enable-8-16x-higher-capacity-compared-to-dram
[^S174]: 3D Flash Memory BiCS FLASH product page, Kioxia, accessed 2026-07-06, no stable page publish date listed, https://www.kioxia.com/en-jp/business/memory/bics.html
[^S005]: Kioxia and SanDisk start shipping BiCS9 3D NAND samples, Tom's Hardware, published 2025-07-27, https://www.tomshardware.com/pc-components/storage/kioxia-and-sandisk-start-shipping-bics9-3d-nand-samples-hybrid-design-combining-112-layer-bics5-with-modern-cba-and-ddr6-0-interface-for-higher-performance-and-cost-efficiency
[^S199]: Product Library, Applied Materials, accessed 2026-07-06, no stable page publish date listed, https://www.appliedmaterials.com/us/en/product-library.html
[^S201]: Products, Lam Research, accessed 2026-07-06, no stable page publish date listed, https://www.lamresearch.com/products/
[^S202]: Products and Services, Tokyo Electron, accessed 2026-07-06, no stable page publish date listed, https://www.tel.com/product/
[^S203]: Products, KLA, accessed 2026-07-06, no stable page publish date listed, https://www.kla.com/products
[^S206]: Design Guidelines for In-line X-ray Inspection in Advanced Packaging Technology: A CoWoS Case Study, arXiv, published 2026-06-24, https://arxiv.org/abs/2606.26430
[^S216]: Product Catalog, Entegris, accessed 2026-07-06, no stable page publish date listed, https://www.entegris.com/en/home/products.html
[^S227]: CLIPGen: A Chiplet Link IP Modeling and Generation Framework for 2.5D Architecture Exploration, arXiv, published 2026-05-26, https://arxiv.org/abs/2605.27757
[^S228]: 3D-ICE 4.0: Accurate and efficient thermal modeling for 2.5D/3D heterogeneous chiplet systems, arXiv, published 2025-12-05, https://arxiv.org/abs/2512.05823
[^S229]: Toward Mitigating Process-Induced Performance Degradation in 3.5D Heterogeneous Packages via Pre-Silicon Firmware Co-Optimization, arXiv, published 2026-06-24, https://arxiv.org/abs/2606.26176
[^S248]: Advanced packaging overview, Wikipedia, crawled 2026-03, no stable page publish date listed, https://en.wikipedia.org/wiki/Advanced_packaging_(semiconductors)
[^S249]: Direct bonding overview, Wikipedia, crawled 2026-04, no stable page publish date listed, https://en.wikipedia.org/wiki/Direct_bonding
[^S250]: Thermocompression bonding overview, Wikipedia, crawled 2026-03, no stable page publish date listed, https://en.wikipedia.org/wiki/Thermocompression_bonding
[^S251]: Wafer-to-Wafer Bonding: Part I - The Coupled Physics Problem and the 2D Finite Element Implementation, arXiv, published 2026-03-24, https://arxiv.org/abs/2603.22827
[^S252]: Network Design for Wafer-Scale Systems with Wafer-on-Wafer Hybrid Bonding, arXiv, published 2026-03-05, https://arxiv.org/abs/2603.05266
[^S253]: Intel shows off leading-edge tech with massive AI processor test vehicle, Tom's Hardware, published 2026-02, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/semiconductors/intel-shows-off-leading-edge-tech-with-massive-ai-processor-test-vehicle-huge-chip-features-four-logic-tiles-12-hbm4-stacks-and-8x-reticle-size
[^S254]: Intel displays tech to build extreme multi-chiplet packages 12 times the size of the largest AI processors, Tom's Hardware, published 2025-12, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/semiconductors/intel-displays-tech-to-build-extreme-multi-chiplet-packages-12-times-the-size-of-the-largest-ai-processors-beating-tsmcs-planned-biggest-floorplan-the-size-of-a-cellphone-armed-with-hbm5-14a-compute-tiles-and-18a-sram
[^S255]: YMTC and CXMT team up to accelerate Chinese domestic HBM production, Tom's Hardware, published 2025-09, exact day not captured in accessed search result, https://www.tomshardware.com/pc-components/ram/ymtc-partners-with-cxmt-for-hbm
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S288]: YMTC Files for Landmark IPO After Climbing to No. 3 in Global NAND Race, With DRAM Next, Counterpoint Research, published 2026-10-13, https://counterpointresearch.com/en/insights/ymtc-files-for-landmark-ipo-after-climbing-to-no-3-in-global-nand-race-with-dram-next
[^S289]: The Export Controls Modernization Act Passes Congress, Baker McKenzie, published 2026-12-24, https://sanctionsnews.bakermckenzie.com/the-export-controls-modernization-act-passes-congress-tighter-ai-chip-controls-chip-security-requirements-and-more/
[^S290]: Trump says he won't sign chip export control bill but will let it become law, ABC News, published 2026-12-28, https://abcnews.com/Politics/trump-sign-chip-export-control-bill-become-law/story?id=139199507
[^S299]: Micron's Technology Webinar Routes DRAM Scaling to 3D, Futurum Group, published 2026-10-26, https://futurumgroup.com/insights/micron-accelerates-3d-dram-from-a-fifth-consecutive-node-of-process-leadership/
[^S442]: 2026 IEDM Technical Program (version 3, abstracts for the 12-16 December 2026 conference), IEEE IEDM, published 2026-11, exact day not listed, https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf
[^S561]: ISSCC 2027 Advance Program, IEEE Solid-State Circuits Society, published 2026-12-21, https://submissions.mirasmart.com/ISSCC2027/PDF/ISSCC2027AdvanceProgram.pdf
[^S562]: 2026 IEEE/JSAP Symposium on VLSI Technology and Circuits Technical Program, VLSI Symposium, published 2026-05, exact day not listed, https://archive.vlsisymposium.org/26web/wp-content/uploads/2026/05/VLSI26_Program_Finalv2.pdf
[^S563]: ISSCC 2026 Advance Program, IEEE Solid-State Circuits Society, published 2026-02-12, https://submissions.mirasmart.com/ISSCC2026/PDF/ISSCC2026AdvanceProgram.pdf
[^S565]: Samsung Electronics Finalizes Three-Track Development Strategy for Next-Generation DRAM, The Elec, published 2026-11-17, https://www.thelec.net/news/articleView.html?idxno=15696
[^S567]: Samsung's HBM4 Yield Reportedly Hits 80% as HBM Race Heats Up, TrendForce News, published 2026-08-10, https://www.trendforce.com/news/2026/08/10/news-samsungs-hbm4-yield-reportedly-hits-80-as-race-to-supply-vera-rubin-heats-up-sk-hynix-labor-talks-add-a-twist/
[^S568]: CXMT president says company's first 4F² DRAM will be a server DDR5 RDIMM due by year-end, Tom's Hardware, published 2026-10-13, https://www.tomshardware.com/pc-components/dram/cxmt-president-says-companys-first-4f2-dram-will-be-a-server-ddr5-rdimm-due-by-year-end-vertical-transistors-cut-each-memory-cells-footprint-by-a-third-on-paper-but-no-speeds-or-capacities-yet
[^S569]: Micron plans to use wafer bonding and High-NA EUV for next-gen DRAM, Tom's Hardware, published 2026-10-26, https://www.tomshardware.com/pc-components/dram/micron-plans-to-use-wafer-bonding-and-high-na-euv-for-next-gen-dram-company-also-developing-vertical-high-bandwidth-memory-and-vertical-edge-inference-memory-integrated-directly-on-top-of-processors
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
[^S573]: Samsung Evolving HBM Base Die at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/samsung-evolving-hbm-base-die-at-hot-chips-2026/
[^S575]: BE Semiconductor Industries Q3 2026 Earnings Call Transcript, StockAnalysis, published 2026-10-22, https://stockanalysis.com/quote/ams/BESI/transcripts/655426-q3-2026/
[^S576]: Samsung, SK hynix Reportedly Reconsider Hybrid Bonding Timeline; 16-High HBM4E May Be Earliest Adoption, TrendForce News, published 2026-07-07, https://www.trendforce.com/news/2026/07/07/news-samsung-sk-hynix-reportedly-reconsider-hybrid-bonding-timeline-16-high-hbm4e-may-be-earliest-adoption/
[^S577]: SK hynix Reportedly Completes 12-High Hybrid Bonding HBM Validation, Raises Yields for Mass Production, TrendForce News, published 2026-04-29, https://www.trendforce.com/news/2026/04/29/news-sk-hynix-reportedly-completes-12-high-hybrid-bonding-hbm-validation-works-to-raise-yields-for-mass-production/
[^S578]: SK hynix holds firm on 90% yield threshold for hybrid bonding despite HBM stacking race, The Herald Business, published 2026-09-20, https://biz.heraldcorp.com/article/10878775
[^S581]: V10 BV-NAND: Pushing the Boundaries of AI Storage Beyond 400 Layers, Samsung Semiconductor Tech Blog, published 2026-08-31, https://semiconductor.samsung.com/news-events/tech-blog/fms-2026-3d-nand-innovation-award-v10-bv-nand-pushing-the-boundaries-of-ai-storage-beyond-400-layers/
[^S583]: Kioxia Steps Up AI NAND Competition With South Korean Rivals, Eyes PCIe 6.0 and UFS 5.0 Mass Production, TrendForce News, published 2026-08-04, https://www.trendforce.com/news/2026/08/04/news-kioxia-steps-up-ai-nand-competition-with-south-korean-rivals-eyes-pcie-6-0-and-ufs-5-0-mass-production/
[^S584]: China's draft export rule threatens Samsung and SK hynix's reported patent licensing deals with YMTC, Tom's Hardware, published 2026-12-07, https://www.tomshardware.com/tech-industry/semiconductors/chinas-draft-export-rule-threatens-samsung-and-sk-hynixs-reported-patent-licensing-deals-with-countrys-premier-flash-fab-exporting-3d-nand-wafer-bonding-tech-would-need-beijings-approval
[^S589]: Applied Materials Introduces New Systems to Accelerate DRAM and Advanced Packaging for AI Chips, Applied Materials via Yahoo Finance, published 2026-06-25, https://finance.yahoo.com/technology/ai/articles/applied-materials-introduces-systems-accelerate-130000832.html
[^S335]: The current state of Hybrid Bonding in 2026, Tom's Hardware, published 2026-09-02, https://www.tomshardware.com/tech-industry/semiconductors/hybrid-bonding-roadmap-examined
[^S598]: Intel VP Lee Seok-hee says HBM validation completed with all three memory makers, challenges TSMC, MoneyToday, published 2026-12-04, https://www.mt.co.kr/en/tech/2026/12/04/2026120413044230357
[^S599]: ASMPT Announces 2026 Interim Results, ASMPT, published 2026-07-29, https://www.asmpt.com/en/investor-relations/news-events/asmpt-announces-2026-interim-results/
[^S572]: SK hynix HBM Packaging at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/sk-hynix-hbm-packaging-at-hot-chips-2026/
