# DRAM Process Flow

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- Production DRAM at the end of 2026 is still a planar 6F² cell, but lithography strategies differ by vendor. SK hynix says its 1c node uses EUV on five or more layers.[^S570] Micron introduced EUV only at 1γ, which now supplies more than two-thirds of its DRAM bits, and it plans to use more EUV at 1δ in the second half of 2027.[^S271][^S587]
- The next structural change is making cells and peripheral circuits on separate wafers. The Elec reports that Samsung's D0A design bonds a D1b cell wafer to a D1d periphery wafer, targets transfer to mass-production lines in the second half of 2027, and is intended for HBM5.[^S565] Micron schedules wafer bonding for 1ε, after 1δ.[^S299]
- Vertical-transistor DRAM has reached 16Gb and 32Gb test chips at Samsung, SK hynix and CXMT.[^S561][^S563][^S568] No vendor had confirmed volume production by the evidence cut-off, and Micron says it will not build a 4F² cell.[^S299]
- The periphery is now a performance module in its own right. High-k/metal-gate transistors are standard, and vendors and tool suppliers are preparing source/drain epitaxy, replacement gates and FinFETs for DRAM.[^S442][^S586][^S589]
- HBM absorbs a growing share of the same wafers: TrendForce puts it at about 23% of DRAM wafer input in 2026 and about 30% in 2027, while Micron expects the wafer trade ratio to rise from about 3:1 for HBM3E to more than 5:1 for HBM5.[^S297][^S271]
- SEMI expects DRAM equipment spending of $46.1 billion in 2026, up 65%, and a further 43.2% rise in 2027.[^S280] Tool spending leads qualified output by several quarters, so it should not be read as 2026 supply.

DRAM manufacturing is a front-end process-integration problem built around one small analog storage device: the one-transistor, one-capacitor cell. The circuit diagram is simple and the fab flow is not. A production DRAM die must pattern dense wordlines and bitlines, build an access transistor with tight leakage control, form a high-capacitance storage node in a very small area, connect the array to sense amplifiers, and repeat those structures across a die large enough to carry its peripheral circuits. Stored charge leaks away, so every row must be refreshed.[^S233][^S234] DRAM economics are set by how well the fab executes lithography, high-aspect-ratio etch, conformal deposition, CMP, cleans, inspection, parametric test and repair around that cell.

```mermaid
flowchart TB
    W0["Prime 300 mm wafer<br/>incoming clean, oxidation prep"] --> ISO["Isolation and active area<br/>tilted active islands, STI, wells"]
    ISO --> WL["Buried wordline<br/>trench, thin gate oxide, metal fill, recess, cap"]
    WL --> PERI["Peripheral transistors<br/>high-k/metal gate, junctions"]
    PERI --> BL["Bitline module<br/>bitline contact, line, low-k spacer"]
    BL --> SNC["Storage-node contact<br/>landing pad to access transistor"]
    SNC --> CAP["Capacitor module<br/>mold, high-aspect-ratio etch, electrodes, high-k ALD"]
    CAP --> BEOL["BEOL metal and passivation<br/>TSV added for HBM die"]
    BEOL --> Sort["Wafer sort<br/>parametric test, redundancy, repair map"]
    Sort --> BackEnd["Assembly / package / burn-in<br/>DDR, LPDDR, or HBM die disposition"]
```

The order matters for reading vendor announcements. In the mainstream 6F² flow the wordline is buried in silicon first, the bitline is built above it, and the capacitor is built above the bitline. The peripheral transistors are already in place when the capacitors are formed, so they must survive the memory anneals: imec puts these at 550–600 °C for several hours.[^S586] That thermal constraint is one of the main reasons vendors want to move the periphery to its own wafer.

The device-level definition of DRAM cells is in [01-overview/01-memory-storage-fundamentals.md](../01-overview/01-memory-storage-fundamentals.md), the tool-vendor map is in [07-semicap-ecosystem/01-wafer-fab-equipment-vendors.md](../07-semicap-ecosystem/01-wafer-fab-equipment-vendors.md), and the post-1c roadmap is in [09-research-frontier/04-dram-scaling-4f2-3d-dram.md](../09-research-frontier/04-dram-scaling-4f2-3d-dram.md). This file covers the fab sequence: what has to happen to a wafer before it becomes a DDR5 die, an LPDDR die, or a known-good HBM stack candidate.

## Flow Economics

DRAM keeps a commodity cost-per-bit discipline even when the process is technically advanced. A logic SoC can spend die area on caches and accelerators if the selling price supports it. In commodity DRAM every extra process step, mask, defect mode or yield loss has to be paid back through bits shipped, so capacitor scaling, array efficiency, redundancy and test time matter as much as node names. Labels such as 1a, 1b and 1c are vendor node families within the "10 nm class," not gate-length measurements.[^S041]

Nodes with similar labels are also built differently. The table separates what vendors have stated from what the trade press reports.

| Vendor | Leading node in production, end-2026 | EUV use | Next step |
|---|---|---|---|
| SK hynix | 1c: DDR5, LPDDR6 and the 32Gb core die in HBM4E.[^S034][^S282] | Five or more layers on 1c, according to the company.[^S570] | 4F² vertical gate, reported for the 10b node; 16Gb wafer-bonded test chip at ISSCC 2027.[^S561][^S566] |
| Samsung | 1c: used in HBM4 with a 4 nm base die.[^S573] | EUV user, 1c layer count not disclosed. High-NA EUV planned for DRAM volume production by 2028.[^S588] | D1d for LPDDR and wafer-bonded D0A for HBM5, both aimed at line transfer in 2H27; 4F² D0AV targeted for 2028 (reported).[^S565] |
| Micron | 1γ: more than two-thirds of DRAM bits.[^S271] | First EUV node. A 2025 press report counted one EUV layer in 1γ DDR5 samples.[^S570][^S587] | 1δ ramps in 2H27 with a mid-20s percent density gain; wafer bonding at 1ε.[^S299] |
| CXMT | G5, announced in mass production in September 2026.[^S568] | None; it has no access to EUV tools.[^S287] | 4F² server DDR5 RDIMM targeted for end-2026, not confirmed as shipping.[^S568] |

Older nodes keep their value. Micron began 1α production in Manassas in 2026 for long-lifecycle customers, and its later agreement with Apple covers LPDDR5X built on 1α there from 2028.[^S035][^S271] "DRAM process flow" is therefore a family of qualified routes with different lithography, design rules, products and packaging endpoints.

A vendor first locks the integration recipe for leakage, capacitance, retention and access time, then transfers it to a high-volume line. Finished die are sorted into conventional DDR/LPDDR product, HBM-eligible die with tighter known-good-die requirements, engineering material, or scrap. The same wafer start can produce very different revenue depending on that binning.

## Wafer Start And Isolation

The flow starts with prime silicon wafers, incoming inspection, cleaning, and well and isolation preparation. Early defects are expensive because they are carried through the rest of the route. Particles, buried crystal defects or contamination in the first cleaning sequence can appear later as leakage tails or weak retention cells. DRAM arrays expose very large populations of nominally identical cells to the same environment, so the purity of chemicals, gases and CMP consumables shows up directly in yield.[^S216][^S222][^S223]

Isolation defines where active devices can form. Shallow trench isolation, well implants, threshold-adjust implants, and anneals establish the transistor landscape before the storage capacitor is built. Too much junction leakage, gate-induced drain leakage, or wordline coupling reduces retention margin. Too much series resistance damages access time. Too much process variation widens the distribution that refresh and ECC must cover. These device parameters feed directly into array timing and product binning.

```mermaid
flowchart LR
    A["Incoming wafer"] --> B["Pre-clean<br/>remove organic/metal/particle contamination"]
    B --> C["Isolation lithography<br/>active area definition"]
    C --> D["STI etch and fill<br/>separate neighboring cells"]
    D --> E["Well and channel implants<br/>set access-device leakage and Vt"]
    E --> F["Activation anneal<br/>repair implant damage, activate dopants"]
    F --> G["Pre-gate clean<br/>prepare transistor interface"]
```

## Wordline And Access Transistor

The access transistor and wordline turn the prepared silicon into a selectable array. When the wordline is activated, the storage capacitor shares charge with the bitline and the sense amplifier resolves the cell state. Reading disturbs the stored charge, so the row is restored after sensing; device leakage, capacitance, sense-amplifier offset and refresh timing therefore cannot be separated from the process flow.[^S233][^S234]

In current 6F² DRAM the gate is buried. The fab etches a trench across the active islands, grows or deposits a thin gate oxide on the trench walls, fills the trench with metal, recesses it below the silicon surface and caps it with dielectric. The channel wraps around the trench bottom, which gives a long channel in a small footprint. Samsung's VLSI 2026 paper on its 11 nm-class (1c) cell transistor describes this buried channel array transistor with a gate oxide below 45 Å and a gate that combines two work functions to suppress leakage. The same paper says cell capacitance has fallen sharply at this node, and reports refresh performance measured at 120 °C on 12-high HBM.[^S562]

```mermaid
flowchart TB
    Trench["Wordline trench etch<br/>across active islands and STI"] --> GateOx["Gate oxide<br/>thin, uniform on trench walls"]
    GateOx --> Fill["Gate metal fill<br/>TiN/W today, Mo evaluated"]
    Fill --> Recess["Metal recess and second work-function layer<br/>lower gate-induced drain leakage"]
    Recess --> CapN["Dielectric cap and planarization"]
    CapN --> SD["Source/drain and contact openings"]
    SD --> WLCheck["Electrical monitors<br/>Vt, leakage, line resistance"]
```

Wordline metal is becoming a scaling limit because resistance rises quickly as the trench narrows, and barrier layers take up space that could carry current. NAND has already moved part of its wordlines to molybdenum. DRAM is at an earlier stage. Lam said in May 2025 that its molybdenum deposition tool was in volume production for 3D NAND and in research and development for DRAM.[^S579] The Elec reports that Samsung had planned to replace titanium nitride with molybdenum in its first vertical-channel DRAM, then kept the wordline material under evaluation because molybdenum is corrosive and its solid precursor needs changes to gas delivery and process control.[^S566] Ruthenium appears in contact research for oxide-semiconductor transistors intended for 3D DRAM.[^S442]

Lithography strategy is a direct cost and yield variable. ASML expects its memory system sales to grow by about 75% in 2026 and attributes the increase to capacity expansion and to EUV adoption on advanced DRAM nodes.[^S574] SK hynix's 2026 EUV order was publicly tied to HBM and advanced DRAM capacity through December 2027.[^S196][^S197] No vendor exposes every DRAM layer with EUV. Each chooses a mix of immersion DUV multi-patterning and EUV according to mask count, overlay, stochastic defect risk, cycle time and tool availability. Micron used DUV multi-patterning through 1β.[^S299] It says 1γ, which combines EUV with a new high-k/metal-gate CMOS, delivers more than 30% more bits per wafer than 1β and more than 20% lower power.[^S587]

A marginal gate stack can pass early parametric tests and still produce retention outliers after burn-in, so fab teams feed transistor distributions into redundancy and repair decisions at wafer sort.

## Bitline And Storage-Node Contacts

The bitline is formed after the wordline and before the capacitor. It is a balanced analog node connected to sense amplifiers, and its parasitic capacitance directly reduces the signal available when a cell is read. The process therefore combines a low-resistance line with low-k or air-gap spacers that separate it from the storage-node contacts beside it. The storage-node contact and landing pad then connect the access transistor to the capacitor that will be built above. Overlay error in these steps produces shorts between contacts and bitlines, or high-resistance contacts that slow the cell.

```mermaid
flowchart LR
    Cell["Access transistor array"] --> Contact["Bitline contact<br/>overlay and resistance control"]
    Contact --> Bitline["Bitline and low-k spacer<br/>low resistance, low capacitance"]
    Bitline --> SNC["Storage-node contact and landing pad"]
    SNC --> CapN["Capacitor array above bitline"]
    Bitline --> SA["Sense amplifier<br/>small-signal resolution and restore"]
    SA --> Decode["Row/column decode<br/>bank and subarray selection"]
    Decode --> IO["I/O, redundancy, ECC support"]
```

## Storage Capacitor Module

The capacitor is the signature DRAM process block. As cell area shrinks, the capacitor must still hold enough charge for a sense amplifier to distinguish a stored one from noise, leakage and coupling. The industry moved from planar capacitors to tall stacked structures for this reason, and conformal ALD high-k films and high-aspect-ratio etch became central to the flow.[^S233][^S235][^S236] Vendor recipes are proprietary, but the logic is stable: etch a dense array of deep holes in a mold, line them with a bottom electrode, remove the mold while support layers keep the electrodes upright, coat the surfaces with a high-k dielectric, and finish with a common plate. At the most advanced nodes the electrode is moving toward a high-aspect-ratio pillar,[^S586] because a hollow cylinder leaves too little room for films on both sides.

```mermaid
flowchart TB
    HM["Mold and hardmask stack<br/>defines capacitor array pitch"] --> Litho["Capacitor lithography<br/>array patterning, overlay to landing pad"]
    Litho --> HAR["High-aspect-ratio etch<br/>open storage-node holes"]
    HAR --> Btm["Bottom electrode deposition<br/>conformal TiN or pillar fill"]
    Btm --> Release["Mold removal with support layers<br/>avoid pillar bending"]
    Release --> HK["High-k dielectric ALD<br/>capacitance with leakage control"]
    HK --> Top["Top electrode / plate deposition"]
    Top --> CapTest["Inline monitors<br/>capacitance, leakage, shorts"]
```

The capacitor also explains the industry's roadmap split. Micron's technology chief Scott DeBoer argues that capacitor pitch sets DRAM density, so a smaller transistor footprint under the same capacitor brings little benefit.[^S299] Samsung, SK hynix and CXMT disagree and are developing 4F² cells.

Lam (etch, deposition, clean), Applied Materials (ALD, CVD, CMP, implant, metrology), Tokyo Electron (deposition, etch, clean, coater/developer), KLA (inspection and metrology) and materials suppliers such as Entegris are most exposed to this module.[^S199][^S201][^S202][^S203][^S216]

The capacitor module creates several failure modes that are economically different from transistor defects. A bottom-electrode open kills a cell. A dielectric pinhole can create leakage that may only appear under bias and temperature. A neighboring-capacitor bridge can create correlated fails in a local array region. A marginal post-etch clean can cause residue-driven leakage tails. A CMP issue can leave height variation that later degrades contact or metal integration. Because DRAM arrays are massively redundant, isolated defects can be repaired; broad distribution shifts cannot. Inline metrology and electrical monitors therefore matter as much as final test.

## Peripheral Transistors And The HKMG Transition

The periphery holds the row decoders, sense amplifiers, control logic, power management and I/O. Imec groups these devices into regular logic, analog sense amplifiers that need tight matching, and row decoders that need a thick gate oxide to withstand roughly 3 V. Vendors want one low-cost platform that serves all three.[^S586]

Until 2018 these transistors mostly used polysilicon gates on SiO₂ or SiON. Imec says almost every device with DRAM now contains planar high-k/metal-gate peripheral transistors.[^S586] The change was driven by interface speed and voltage scaling: Micron credits a new HKMG generation for part of the gain at 1γ, and its roadmap runs through three HKMG generations before moving to 3D CMOS.[^S299][^S587] SK hynix's invited plenary-day talk at IEDM 2026 made the same argument, saying that AI memory competitiveness is increasingly set by peripheral transistors and calling for memory-specific HKMG, replacement-metal-gate and FinFET processes.[^S442] Applied Materials introduced an epitaxy system for DRAM fabs in June 2026 that grows doped silicon-germanium and silicon-phosphorus source/drain regions, a step previously associated with leading-edge logic.[^S589]

The obstacle is heat. A gate stack or junction optimized for logic degrades during the long capacitor and array anneals, so DRAM vendors have accepted slower peripheral devices than a foundry would offer. HBM base dies avoid the problem by moving to a logic process, and applying the same idea to the DRAM die leads to wafer bonding.

## BEOL, Passivation, And Wafer Sort

The back-end stack routes local and global signals, distributes power, connects pads and protects the die. DRAM metal stacks are optimized for array regularity and cost, with far fewer layers than leading-edge logic. Contact resistance, via opens, metal shorts, electromigration, passivation stress and moisture ingress remain yield and reliability risks. Topography from the capacitor module can propagate into metal patterning if CMP does not control it. HBM core dies add through-silicon vias and power distribution structures, which enlarge the die.

Wafer sort is where the fab converts process output into commercial inventory. Test programs measure continuity, leakage, refresh behavior, speed bins, repairability, current consumption, and interface function. Redundant rows and columns allow many local defects to be mapped out. Repair fuses or nonvolatile repair data then convert a defective raw array into a saleable die if spare resources are sufficient. A wafer can produce a mix of premium HBM-eligible die, standard DDR/LPDDR die, down-bin parts, and failed die. Average selling price depends on that distribution, not just gross die count.

```mermaid
flowchart TB
    Metal["Local/global metal"] --> Pass["Passivation and pad opening"]
    Pass --> Probe["Wafer probe<br/>DC, AC, retention, repair analysis"]
    Probe --> Repair["Redundancy allocation<br/>row/column repair, fuse map"]
    Repair --> Bin["Product binning<br/>speed, power, temperature, endpoint"]
    Bin --> DDR["DDR/LPDDR package flow"]
    Bin --> HBM["HBM KGD candidate<br/>advanced package handoff"]
    Bin --> Scrap["Fail / engineering analysis"]
```

HBM-bound die face stricter limits because one weak die can spoil a stack. Known-good-die discipline begins at wafer sort, and it feeds back into the fab as tighter parametric screens, more aggressive use of repair maps, and closer correlation between wafer sort, stack test and customer qualification.[^S211][^S212] TrendForce, citing ETNews, reported that Samsung's 1c DRAM yield passed 80% early in 2026, which helped its HBM4 yield climb from below 60% in February to about 80% by August.[^S567] Those are press figures; vendors do not publish yield definitions.

Refresh and disturbance behavior are process-sensitive. Micron's DDR5 data sheet requires all rows to be refreshed every 32 ms up to 85 °C and every 16 ms from 85 °C to 95 °C, so a leakier cell or a hotter package costs bandwidth and power.[^S596] Scaling also adds disturbance modes. A 2025 paper measured column-based read disturbance in DDR4 and HBM2 chips from the three major manufacturers and found that the effect worsens as nodes shrink.[^S237] A Georgia Tech paper at IEDM 2026 modeled RowHammer and column disturbance in future 3D DRAM and predicted thresholds of about 57,000 and 120,000 activations, both within a conventional 64 ms refresh window.[^S442] These results do not forecast product failures, but they make disturbance testing part of process qualification.

## From 1c To Wafer-Bonded DRAM

Three changes are now visible beyond the current flow, and they do not have to arrive together. The first is wafer bonding with the existing 6F² cell. The second is a 4F² cell with a vertical access transistor. The third is stacking cell layers within the die.

```mermaid
flowchart LR
    A["Single wafer 6F²<br/>1c, 1γ, 1δ, D1d"] --> B["Bonded 6F²<br/>Samsung D0A, Micron 1ε"]
    A --> C["Bonded 4F² vertical transistor<br/>Samsung VCT, SK hynix VG, CXMT VSG"]
    B --> D["3D DRAM<br/>stacked horizontal cells, periphery on second wafer"]
    C --> D
```

| Route | Process modules added | Modules relieved | Public evidence |
|---|---|---|---|
| Bonded 6F² | Array and CMOS wafers, wafer-to-wafer bonding, thinning, inter-wafer vias | Periphery no longer sees the capacitor anneal; cell wafer has higher array efficiency | Samsung D0A reported for HBM5, line transfer 2H27; Micron 1ε in development.[^S565][^S569] |
| Bonded 4F² | All of the above, plus vertical pillar channels, buried bitlines, bitline shielding, back gates | Lateral shrink is relaxed for a given density | Samsung 16Gb at ISSCC 2026; SK hynix 16Gb and CXMT 32Gb at ISSCC 2027.[^S561][^S563][^S568] |
| Stacked 3D DRAM | Multilayer epitaxy, lateral recess etch, gate-all-around cells, horizontal capacitors, staircase pads | Lithographic pitch is relaxed as layers increase | Samsung 16-tier demonstration at VLSI and IEDM 2026.[^S442][^S562] |

The bonding methods differ. Samsung and CXMT join wafers with hybrid copper bonding, while SK hynix's ISSCC 2027 chip uses fusion bonding with deep silicon vias.[^S561][^S563] Samsung's 2026 paper places cells above the periphery, and SK hynix places the periphery above the cells.[^S561][^S563] Tom's Hardware reports that Samsung claims more than 20% more dies per wafer from bonding at the same design rules.[^S568] The cost is a second wafer, a bonding step whose defects are hard to repair, and a process that must hold alignment across distorted wafers. SK hynix does not run its own 300 mm logic line for such peripheral wafers and was reported in April to be weighing internal investment against outsourcing.[^S566]

## Ramp, Yield Learning, And Capacity Conversion

The ramp is a loop. Inline inspection catches systematic defects, electrical test finds leakage, capacitance, timing and repair distributions, failure analysis localizes the module, and process and design teams adjust recipes, layout rules and redundancy. The loop is slowest when a new node, new product interface, new fab shell and new package route all change at once.

```mermaid
flowchart LR
    Inline["Inline defect and metrology"] --> SortData["Wafer-sort distributions"]
    SortData --> FA["Failure analysis<br/>physical + electrical localization"]
    FA --> ModuleTune["Module tuning<br/>litho, etch, deposition, CMP, clean"]
    ModuleTune --> Qual["Qualification lots<br/>reliability, burn-in, customer test"]
    Qual --> Release["HVM release / bin split"]
    Release --> Inline
```

This loop explains why capacity announcements need care. SK hynix's large EUV order is a real signal for advanced DRAM and HBM capacity, but scanners must be installed, qualified and matched to the rest of the toolset.[^S197] SEMI's December 2026 forecast puts DRAM equipment at $46.1 billion in 2026, up 65%, rising to $78.8 billion in 2028.[^S280][^S281] Micron moved the first tools into its Idaho fab in the quarter ended 3 December 2026 and expects first wafer output in mid-2027, with meaningful volume several quarters later.[^S271] ASML's new overlay metrology tool, shipped in the third quarter of 2026, is specified for the 1d DRAM node, which shows how far ahead of volume the tooling is placed.[^S574]

Any DRAM fab story has four separate dates: shell or cleanroom completion, tool move-in, process qualification, and customer-qualified output. A node can be "in production" while premium bins remain constrained, and an HBM-oriented 1c or 1γ route produces fewer bits per wafer because HBM die are larger and carry TSVs.

## KPI Watchlist

- **Lithography:** EUV layer counts at 1c, 1γ and 1δ; High-NA EUV insertion in DRAM, which Samsung plans by 2028.[^S588]
- **Capacitor:** module yield, high-k precursor supply, ALD productivity, leakage distributions and post-etch defectivity.
- **Periphery:** HKMG generation, source/drain epitaxy adoption and any announcement of a dedicated peripheral wafer line.
- **Bonding:** whether D0A transfers to a production line in the second half of 2027, and whether CXMT's 4F² RDIMM reaches independent testing.[^S565][^S568]
- **Yield split:** wafer-sort repair rates and the split between HBM-eligible, standard, down-bin and failed die. A die that is saleable as standalone memory may still fail an HBM screen.
- **Mix:** whether capacity additions are DDR, LPDDR or HBM-specific. Generic DRAM capacity language hides the route that actually clears the customer bottleneck.

## Sources

[^S034]: SK hynix introduces LPDDR6, Tom's Hardware, published 2026-03-28, https://www.tomshardware.com/pc-components/dram/sk-hynix-introduces-turbocharged-lpddr6-33-percent-faster-and-20-percent-more-power-efficient-than-lpddr5x-16gb-chips-deliver-10-7-gbps-uses-10nm-node
[^S035]: Micron's Virginia fab begins producing America's most advanced DRAM memory, Tom's Hardware, published 2026-06-07, https://www.tomshardware.com/tech-industry/micron-begins-producing-americas-most-advanced-dram-at-its-virginia-fab
[^S041]: 10 nm process overview, Wikipedia, crawled 2026-02, no stable page publish date listed, https://en.wikipedia.org/wiki/10_nm_process
[^S196]: EUV lithography systems, ASML, accessed 2026-07-06, no stable page publish date listed, https://www.asml.com/en/products/euv-lithography-systems
[^S197]: SK hynix places record $8 billion order for ASML EUV lithography machines, Tom's Hardware, published 2026-03-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-places-record-8-billion-order-for-asml-euv-lithography-machines
[^S199]: Product Library, Applied Materials, accessed 2026-07-06, no stable page publish date listed, https://www.appliedmaterials.com/us/en/product-library.html
[^S201]: Products, Lam Research, accessed 2026-07-06, no stable page publish date listed, https://www.lamresearch.com/products/
[^S202]: Products and Services, Tokyo Electron, accessed 2026-07-06, no stable page publish date listed, https://www.tel.com/product/
[^S203]: Products, KLA, accessed 2026-07-06, no stable page publish date listed, https://www.kla.com/products
[^S211]: Chip Testing Stock Sees More Red, Yet Wall Street Has High Profit Hopes, Investor's Business Daily, published 2026-06-09, https://www.investors.com/research/chip-robotics-company-semiconductor-memory-testing-ter/
[^S212]: Teradyne's stock soars after this absolute blowout forecast that was fueled by AI, MarketWatch, published 2026-02-03, https://www.marketwatch.com/story/teradynes-stock-soars-after-this-absolute-blowout-forecast-that-was-fueled-by-ai-2dfc3d8a
[^S216]: Product Catalog, Entegris, accessed 2026-07-06, no stable page publish date listed, https://www.entegris.com/en/home/products.html
[^S222]: Air Liquide Invests $233 Million in South Korea to Back SK Hynix's AI Chips Production, Wall Street Journal, published 2026-06, exact day not captured in accessed search result, https://www.wsj.com/tech/air-liquide-invests-233-million-in-south-korea-to-back-sk-hynixs-ai-chips-production-92fde1f1
[^S223]: Air Liquide opens Taiwan factory as helium shortage tightens around chip makers, Tom's Hardware, published 2026-04, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/semiconductors/air-liquide-opens-taiwan-factory-as-helium-shortage-tightens-around-chip-makers
[^S233]: Dynamic random-access memory overview, Wikipedia, crawled 2026-06, no stable page publish date listed, https://en.wikipedia.org/wiki/Dynamic_random-access_memory
[^S234]: Memory refresh overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/Memory_refresh
[^S235]: Atomic layer deposition overview, Wikipedia, crawled 2026-04, no stable page publish date listed, https://en.wikipedia.org/wiki/Atomic_layer_deposition
[^S236]: Deep reactive-ion etching overview, Wikipedia, crawled 2025-10, no stable page publish date listed, https://en.wikipedia.org/wiki/Deep_reactive-ion_etching
[^S237]: ColumnDisturb: Understanding Column-based Read Disturbance in Real DRAM Chips and Implications for Future Systems, arXiv, published 2025-10-16, https://arxiv.org/abs/2510.14750
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S280]: SEMI Forecasts 35.1% Growth in Global Chip Equipment Market This Year, DRAM Tools Up 65%, The Elec, published 2026-12-16, https://www.thelec.net/news/articleView.html?idxno=16486
[^S281]: SEMI raises semiconductor equipment forecast to $279bn, IN Electronics & Design, published 2026-12-10, https://www.inelectronics.co.uk/semi-raises-semiconductor-equipment-forecast-to-279bn/
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S299]: Micron's Technology Webinar Routes DRAM Scaling to 3D, Futurum Group, published 2026-10-26, https://futurumgroup.com/insights/micron-accelerates-3d-dram-from-a-fifth-consecutive-node-of-process-leadership/
[^S442]: 2026 IEDM Technical Program (version 3, abstracts for the 12-16 December 2026 conference), IEEE IEDM, published 2026-11, exact day not listed, https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf
[^S561]: ISSCC 2027 Advance Program, IEEE Solid-State Circuits Society, published 2026-12-21, https://submissions.mirasmart.com/ISSCC2027/PDF/ISSCC2027AdvanceProgram.pdf
[^S562]: 2026 IEEE/JSAP Symposium on VLSI Technology and Circuits Technical Program, VLSI Symposium, published 2026-05, exact day not listed, https://archive.vlsisymposium.org/26web/wp-content/uploads/2026/05/VLSI26_Program_Finalv2.pdf
[^S563]: ISSCC 2026 Advance Program, IEEE Solid-State Circuits Society, published 2026-02-12, https://submissions.mirasmart.com/ISSCC2026/PDF/ISSCC2026AdvanceProgram.pdf
[^S565]: Samsung Electronics Finalizes Three-Track Development Strategy for Next-Generation DRAM, The Elec, published 2026-11-17, https://www.thelec.net/news/articleView.html?idxno=15696
[^S566]: Samsung Reportedly Produces Sub-10nm 10a DRAM Working Die Using 4F Square, VCT, Targets 2028 Production, TrendForce News, published 2026-04-24, https://www.trendforce.com/news/2026/04/24/news-samsung-reportedly-produces-sub-10nm-10a-dram-working-die-using-4f-square-and-vct-targets-2028-production/
[^S567]: Samsung's HBM4 Yield Reportedly Hits 80% as HBM Race Heats Up, TrendForce News, published 2026-08-10, https://www.trendforce.com/news/2026/08/10/news-samsungs-hbm4-yield-reportedly-hits-80-as-race-to-supply-vera-rubin-heats-up-sk-hynix-labor-talks-add-a-twist/
[^S568]: CXMT president says company's first 4F² DRAM will be a server DDR5 RDIMM due by year-end, Tom's Hardware, published 2026-10-13, https://www.tomshardware.com/pc-components/dram/cxmt-president-says-companys-first-4f2-dram-will-be-a-server-ddr5-rdimm-due-by-year-end-vertical-transistors-cut-each-memory-cells-footprint-by-a-third-on-paper-but-no-speeds-or-capacities-yet
[^S569]: Micron plans to use wafer bonding and High-NA EUV for next-gen DRAM, Tom's Hardware, published 2026-10-26, https://www.tomshardware.com/pc-components/dram/micron-plans-to-use-wafer-bonding-and-high-na-euv-for-next-gen-dram-company-also-developing-vertical-high-bandwidth-memory-and-vertical-edge-inference-memory-integrated-directly-on-top-of-processors
[^S570]: SK hynix 1c DRAM EUV layer count, with SK hynix correction of 14 August (in Chinese), TechNews, published 2025-08-12, https://technews.tw/2025/08/12/euv-sk-hynix-1c-dram/
[^S573]: Samsung Evolving HBM Base Die at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/samsung-evolving-hbm-base-die-at-hot-chips-2026/
[^S574]: ASML Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-14, https://www.fool.com/earnings/call-transcripts/2026/10/14/asml-asml-q3-2026-earnings-call-transcript/
[^S579]: Lam Research announces ALTUS Halo molybdenum ALD tool (in Japanese), TECH+ (Mynavi), published 2025-05-15, https://news.mynavi.jp/techplus/article/20250515-3320303/
[^S586]: A technology platform for thermally stable DRAM peripheral transistors, imec, accessed 2026-12-29, no stable page publish date listed, https://www.imec-int.com/en/articles/technology-platform-thermally-stable-dram-peripheral-transistors
[^S587]: 1γ (1-gamma) DDR5 DRAM Technology Brief, Micron Technology (hosted by WPG Americas), published 2025-02, exact day not listed, https://wpgacorp.com/wp-content/uploads/2025/04/1-gamma-technology-brief-1.pdf
[^S588]: Samsung Electronics and ASML Expand Strategic Collaboration for Next-Generation Semiconductor Manufacturing, Samsung Global Newsroom, published 2026-09-08, https://news.samsung.com/global/samsung-electronics-and-asml-expand-strategic-collaboration-for-next-generation-semiconductor-manufacturing
[^S589]: Applied Materials Introduces New Systems to Accelerate DRAM and Advanced Packaging for AI Chips, Applied Materials via Yahoo Finance, published 2026-06-25, https://finance.yahoo.com/technology/ai/articles/applied-materials-introduces-systems-accelerate-130000832.html
[^S596]: 16Gb DDR5 SDRAM Die Revision D data sheet addendum, Micron Technology (hosted by DigiKey), accessed 2026-12-29, no stable page publish date listed, https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7969/16gb-ddr5-sdram-dierevd.pdf
