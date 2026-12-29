# 3D NAND Process Flow

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- Wafer bonding is becoming the standard NAND architecture. Samsung's V10 (more than 400 word lines) and SK hynix's 375-layer V10 are each company's first bonded NAND, Micron adopts wafer-on-wafer bonding at G11 in the second half of 2027, and Kioxia, Sandisk and YMTC already ship bonded designs.[^S271][^S581][^S584]
- Layer count alone no longer ranks suppliers. Samsung will present a "5XX-layer" 42 Gb/mm² TLC die at ISSCC 2027, while Solidigm reaches 31 Gb/mm² with only 240 layers by storing five bits per cell.[^S561]
- Molybdenum is replacing part of the tungsten in wordlines. Samsung has used it since its 286-layer V9, and SK hynix introduces it at 375 layers with Tokyo Electron furnace tools.[^S580]
- Cryogenic etch is now required to keep the number of decks low. Tokyo Electron estimates that a two-deck design above 400 layers needs holes at least 8 µm deep per deck.[^S585] Samsung's V10 uses three decks.[^S581]
- Production status needs separate tracking from announcements. SK hynix targeted 375-layer output by the end of 2026 for enterprise SSDs in the first half of 2027.[^S580][^S584] Press reports say Samsung V10 and Kioxia's 332-layer BiCS10 have started production, but volumes are not disclosed.[^S583]
- The investment case is less one-sided than it was in mid-2026. SEMI raised 2026 NAND equipment spending to $16.6 billion (+56.3%), while TrendForce expects NAND contract prices to start falling in the first quarter of 2027.[^S280][^S293]

3D NAND is the memory industry's most direct example of vertical scaling. Planar NAND increased density by shrinking cells laterally until interference, endurance and lithography cost became unattractive. 3D NAND stacks wordline layers, etches vertical channels through the stack, builds memory cells around those channels, and connects the strings to peripheral CMOS and package I/O.[^S018]

```mermaid
flowchart TB
    CMOS["CMOS wafer<br/>decode, page buffers, charge pumps, I/O"] --> Bond["Wafer-to-wafer bond<br/>CBA, Xtacking, BV-NAND, G11"]
    W["Array wafer start"] --> Stack["Alternating film stack<br/>oxide / nitride pairs, 2-3 decks"]
    Stack --> CH["Channel-hole lithography and cryogenic high-aspect-ratio etch"]
    CH --> Cell["Memory-cell formation<br/>blocking layer, charge trap, tunnel oxide, channel fill"]
    Cell --> WL["Wordline replacement / gate fill<br/>tungsten or molybdenum"]
    WL --> Stair["Staircase and contact formation"]
    Stair --> Bond
    Bond --> BEOL["Thinning, interconnect, passivation, wafer sort"]
    BEOL --> Package["Die stack, package, SSD qualification"]
```

This file should be read after [02-history/02-nand-evolution.md](../02-history/02-nand-evolution.md), which covers the planar-to-3D transition and SLC/MLC/TLC/QLC tradeoffs. It cross-links to [07-semicap-ecosystem/01-wafer-fab-equipment-vendors.md](../07-semicap-ecosystem/01-wafer-fab-equipment-vendors.md) for the equipment basket and [07-semicap-ecosystem/04-materials-chemicals.md](../07-semicap-ecosystem/04-materials-chemicals.md) for gases, CMP, cleans and precursors.

## Generation Map, End-2026

| Vendor and node | Layers | Array/periphery integration | Notable process points | Status at 2026-12-28 |
|---|---|---|---|---|
| Samsung V10 BV-NAND | More than 400 word lines | Cell and periphery wafers bonded | Three-stack hole merge; bit density up more than 58% on V9; I/O above 4.8 Gb/s; power down more than 25% (vendor figures).[^S581] | Production start reported in August; volume not disclosed.[^S583] |
| Samsung next | "5XX" | Wafer bonding | 1.5Tb TLC, 42 Gb/mm², 6.8 Gb/s per pin, 290 MB/s write.[^S561] | ISSCC 2027 paper |
| SK hynix V10 | 375 | First SK hynix NAND with wafer bonding.[^S584] | Partial molybdenum wordline; label cut from "400-layer class" because of etch and stack difficulty; 1Tb TLC at 4.8 Gb/s.[^S561][^S580] | Line transfer at M15 targeted for end-2026.[^S580] |
| SK hynix V9 | 321 | Periphery under cell | 2Tb QLC with six planes.[^S042] | More than half of its domestic NAND output planned for 4Q26.[^S269] |
| Kioxia / Sandisk BiCS10 | 332 | CMOS directly bonded to array (CBA) | 1Tb TLC at 4.8 Gb/s, read as three decks of 100+ layers.[^S582] | Sampling since July; mass production reported in August, against an earlier 2027 expectation.[^S582][^S583] |
| Micron G9 | 276 | CMOS under array, single wafer | More than half of NAND bits and nearly two-thirds of data-center NAND bits.[^S271] | Volume |
| Micron G11 | More than 400 | Wafer-on-wafer bonding | About twice the bit density of G9 (target).[^S271] | Ramp in 2H27 |
| YMTC Xtacking 4.0 | 294 gates, 267 active word lines | Wafer bonding since its first generations | 1Tb TLC and 2Tb QLC; most shipments are still 160 and 232 layers.[^S287] | Volume |
| Solidigm PLC | 240 | Floating gate | 2.5Tb, five bits per cell, 31 Gb/mm².[^S561] | ISSCC 2027 paper |

Until mid-2026 Kioxia's bonded approach could be set against SK hynix's focus on layer count. That contrast has closed: SK hynix, Samsung and Micron have all adopted bonding at their next nodes, and the open questions are cost, yield and timing.

## Process Economics

The 3D NAND cost curve is dominated by three linked variables: layers, yield and time in fab. More layers increase bits per wafer, but they also raise deposition time, film stress, etch difficulty, channel-fill complexity, staircase burden, inspection requirements and test time. SK hynix's reduction from a planned 400-class node to 375 layers is a public example of the tradeoff.[^S580] The Elec's source puts its following nodes at 480 and 604 layers.[^S580]

```mermaid
flowchart LR
    Layers["More layers"] --> Bits["More bits per wafer"]
    Layers --> Stress["More stress / bow / film nonuniformity"]
    Layers --> Etch["Deeper channel-hole etch"]
    Layers --> Stair["Longer staircase/contact integration"]
    Bits --> Cost["Lower theoretical bit cost"]
    Stress --> Yield["Yield loss risk"]
    Etch --> Yield
    Stair --> Cycle["Longer cycle time"]
    Yield --> Cost
    Cycle --> Cost
```

Density can also come from other directions: tighter lateral cell pitch, thinner layers, more bits per cell, and moving the periphery out of the array footprint. Kioxia's BiCS9 combines a mature 112-layer or 218-layer class array with a new CMOS wafer and interface, showing that a supplier can improve performance without adding layers.[^S174][^S005][^S582]

TLC and QLC store multiple bits by slicing threshold-voltage windows more finely, so process variation, retention loss, program and read disturb, and endurance all translate into controller overhead and qualification work. A 2018 characterization paper identified error sources specific to 3D NAND, including layer-to-layer process variation, early retention loss and retention interference.[^S238] Vertical scaling still creates vertical reliability gradients.

## Peripheral CMOS And Array Strategy

The periphery can sit beside the array, under the array on the same wafer, or on a second wafer bonded to the array.[^S018]

```mermaid
flowchart TB
    A["Architecture choice"] --> Side["Periphery beside array<br/>simpler integration, larger die footprint"]
    A --> CUA["CMOS under array<br/>periphery under memory deck"]
    A --> CBA["CMOS directly bonded to array<br/>separate CMOS + array wafers"]
    Side --> Trade["Area vs process simplicity"]
    CUA --> Trade2["Thermal/process co-optimization burden"]
    CBA --> Trade3["Bonding yield, alignment, surface prep"]
```

If CMOS and memory are built on one wafer, the thermal budget must satisfy both. The array anneals degrade the logic transistors underneath, which limits interface speed. Separate wafers remove that constraint. Samsung says bonding allowed low-temperature processing of the periphery, which let it scale the peripheral circuits and raise I/O speed.[^S581] Kioxia makes the same case for CBA.[^S174][^S005] The cost is a second wafer, bond-quality surface preparation, alignment across bowed wafers and post-bond inspection.

Bonding also creates an intellectual-property dependency. Samsung licensed YMTC's Xtacking patents in February 2025, and both Samsung and SK hynix have reportedly negotiated cross-licenses.[^S287][^S584] A draft Chinese export rule would require a license to export 3D NAND design technology that uses bonding, which could complicate those agreements.[^S584] For semicap investors, the added spending falls on bonders, CMP, cleans, bond-interface metrology and inspection.[^S199][^S202][^S203][^S216]

## Stack Deposition

The vertical memory deck starts as a repeated multilayer stack. In a replacement-gate style flow, the fab deposits alternating oxide and sacrificial nitride films; later, after channel formation, the sacrificial layers are removed and replaced with conductive wordline material. Exact stack details vary by vendor and generation, but the industrial problem is consistent: hundreds of films must be deposited with tight thickness control, stress control, defect control, and wafer-to-wafer repeatability. Every layer error can create a systematic defect population across enormous bit counts.

```mermaid
flowchart TB
    PreClean["Pre-stack clean"] --> Dep1["Repeat dielectric deposition<br/>oxide / sacrificial layer pairs"]
    Dep1 --> Stress["Stress and bow monitoring"]
    Stress --> Cap["Cap / hardmask deposition"]
    Cap --> Metrology["Film-thickness and uniformity metrology"]
    Metrology --> Release["Release to channel-hole lithography"]
```

NAND layer transitions amplify blanket-film deposition more than DRAM transitions do. Lam, Applied and TEL all supply this basket through deposition, etch, clean, CMP and metrology-adjacent modules.[^S201] ALD/CVD precursors, silanes, specialty gases, wet cleans, filtration and CMP consumables shape defectivity before the etch step begins.[^S216][^S218][^S222]

The yield risk goes beyond random particles. Film stress can bow wafers and distort lithography. Thickness nonuniformity shifts gate length by vertical position, and hardmask variation changes channel-hole dimensions. A small excursion repeated across 300-plus layers becomes a systematic electrical signature. The vertical pitch between word lines is about 40 nm in current devices, and imec warns that reducing it further increases lateral charge migration and cell-to-cell interference.[^S585] Imec and Kokusai showed a cell with a confined charge-trap layer and air gaps at a 30 nm pitch at IEDM 2026 to address both problems.[^S442]

## Deck Splitting And String Stacking

Layer count does not have to be built as one monolithic deck. Vendors form one partial string, then form one or more decks above it and connect the strings. This reduces the etch depth required in one pass but introduces an alignment and interface problem: the string segments must connect with low resistance and no latent defect at the deck boundary. Samsung describes its V10 as a three-stack structure, and Blocks and Files reads BiCS10 and SK hynix's 321-layer product as three-deck designs too.[^S581][^S582]

```mermaid
flowchart TB
    Single["Single tall deck"] --> SinglePros["Fewer deck interfaces"]
    Single --> SingleCons["Harder one-pass channel etch and stress control"]
    Multi["Multi-deck / string-stacked flow"] --> MultiPros["Lower etch depth per deck"]
    Multi --> MultiCons["Deck-to-deck alignment and interface risk"]
    SingleCons --> Decision["Vendor process choice<br/>cost, yield, cycle time"]
    MultiCons --> Decision
    SinglePros --> Decision
    MultiPros --> Decision
```

Deck strategy moves the tool bottleneck. Taller decks lean on etch capability and film-stress control. More decks add lithography, alignment, deposition and clean steps. Beyond about 500 layers, a further option is to bond array wafers to each other. Samsung showed a 900-layer-class structure at VLSI 2026 by bonding two 450-layer cell wafers, after solving warpage and overlay problems.[^S562] Sandisk presented a sub-block scheme at the same conference to limit the block-size growth that comes with 1,000-plus layers.[^S562]

A weak deck boundary can appear as layer-localized bit errors, abnormal string current, or retention behavior that depends on vertical position. The controller may map around some blocks, but a systematic boundary problem reduces effective yield and lengthens validation.

## Channel-Hole Etch And Cell Formation

Channel-hole etch is the flagship 3D NAND process module. The fab must open deep, narrow holes through the stack with controlled bow, twist, taper and bottom dimension. If the hole is too narrow, string current suffers. If it bows or twists, neighboring cells are affected. Aspect-ratio effects, mask integrity and etch lag all become harder with depth.[^S236]

```mermaid
flowchart TB
    Litho["Channel-hole lithography<br/>hardmask pattern"] --> Etch["Cryogenic high-aspect-ratio etch<br/>chilled wafer, HF-based chemistry"]
    Etch --> Ash["Hardmask strip and clean"]
    Ash --> Liner["Blocking oxide / charge-trap / tunnel oxide deposition"]
    Liner --> Poly["Channel silicon<br/>polysilicon or induced crystallization"]
    Poly --> Plug["Source/drain and string connection prep"]
    Plug --> Monitor["Inline electrical and profile monitors"]
```

Cryogenic etch is the main answer to depth. Cooling the wafer suppresses unwanted sidewall etch and keeps ions effective at the bottom of the hole. Holes up to 10 µm deep can now be opened through a 100 nm mask with profile deviation below 0.1%, according to Lam, which introduced its third-generation tool in 2024 and says about 1,000 of its cryogenic chambers are installed for 3D NAND.[^S585] Tokyo Electron introduced its first cryogenic etcher in 2023 and reports that hydrogen fluoride chemistry cuts greenhouse-gas emissions by 84% against the first cryogenic process.[^S585] Semiconductor Engineering describes the two companies as the dominant suppliers for volume production.[^S585]

The cell film sequence converts the hole into a vertical string of charge-trap cells, which store charge in an insulating layer that can wrap the channel through many wordline levels.[^S239] Films must coat deep holes without pinching off at the top or leaving voids. String current falls as strings lengthen, so the channel itself is now a target. SK hynix reported at IEDM 2026 that metal-induced crystallization of the channel in 176-layer NAND tripled cell current and could scale past 500 word lines.[^S442]

One vertical defect can affect many cells in a string. A controller can tolerate raw bit errors within ECC limits, but correlated fail patterns consume that margin and reduce endurance or retention headroom.

## Wordline Replacement And The Move To Molybdenum

After cell films and channels are in place, the fab removes the sacrificial nitride and fills the gaps with metal. This wordline module determines gate control, threshold-voltage distribution, program and erase behavior, and disturb characteristics.

```mermaid
flowchart TB
    Slot["Slit / access structure etch"] --> Remove["Sacrificial layer removal<br/>selective wet or dry process"]
    Remove --> GateDie["Gate dielectric / interface conditioning"]
    GateDie --> Metal["Wordline metal fill<br/>tungsten with barrier, or barrierless molybdenum"]
    Metal --> Iso["Isolation and recess control"]
    Iso --> Stair["Staircase etch<br/>expose each wordline level"]
    Stair --> Contacts["Staircase contact fill<br/>connect levels to decoders"]
```

Tungsten resistance rises as wordlines get thinner, and tungsten needs a barrier liner that takes thickness from every layer. Molybdenum has lower resistance at these dimensions and can be deposited without the liner.[^S580] Adoption by vendor:

| Vendor | Adoption | Tool route |
|---|---|---|
| Samsung | In production since V9 (286 layers, April 2024); more steps converted at V10.[^S580] Its V9 QLC paper at IEDM 2026 describes a fluorine-free molybdenum gate with redesigned oxide-nitride-oxide layers.[^S442] | Lam single-wafer ALD.[^S580] |
| SK hynix | First used in the 375-layer V10, replacing part of the tungsten.[^S580] | Tokyo Electron furnace, about 100 wafers per batch.[^S580] |
| Micron | In volume production on its latest NAND generation as of 2025, according to a Micron executive quoted at Lam's tool launch.[^S579] | Lam ALTUS Halo single-wafer ALD.[^S579] |
| Kioxia, YMTC | Not disclosed | — |

The difficulty is supply. Molybdenum precursors are solid at room temperature and must be heated and delivered at a stable rate. The Elec names Air Liquide, Entegris and Merck as expected suppliers to SK hynix.[^S580]

Staircase formation is equally central to yield. Each wordline layer needs an electrical contact. The process forms a stepped edge of the stack so that the interconnect can land contacts on individual levels. As layer counts increase, the staircase consumes more area and process complexity unless the vendor improves layout, etch, or deck partitioning. Mislanding contacts, incomplete etch, shorts, opens, or contact-resistance tails can all reduce die yield. Layer counts quoted by vendors also include dummy and select gates: YMTC's 294-gate die has 267 active word lines.[^S287]

## Bonding, BEOL, And Wafer Sort

In bonded flows, array and CMOS wafers are joined after each has been fabricated to the required stage. The bond needs a flat surface, low particle counts, accurate alignment and sound copper contacts.

```mermaid
flowchart TB
    CMOSW["CMOS wafer<br/>page buffers, charge pumps, I/O"] --> Prep1["CMP / clean / bond prep"]
    ArrayW["Array wafer<br/>3D NAND cell deck"] --> Prep2["CMP / clean / bond prep"]
    Prep1 --> BondW["Wafer bonding<br/>alignment, warpage and interface control"]
    Prep2 --> BondW
    BondW --> Thin["Array substrate removal, via and BEOL routing"]
    Thin --> SortW["Wafer sort<br/>bad-block map, planes, interface speed"]
    SortW --> Pack["Die package / stacked packages / SSD assembly"]
```

NAND is currently the largest-volume use of wafer-to-wafer bonding in memory, and it is the main learning base for bonded DRAM. Micron's G11 ramp in the second half of 2027 will test whether its bonding process works at volume before the company applies wafer bonding to DRAM at 1ε.[^S299]

Wafer sort for NAND differs from DRAM because the product is expected to ship with bad blocks and to rely on controller-level mapping, ECC, wear leveling, read-retry, and firmware policy. The wafer-level objective is a qualified die with enough good blocks, acceptable bad-block distribution, acceptable speed/power bins, and correct interface behavior. More planes can improve parallelism, but they also require robust per-plane validation and controller scheduling. Interface speed has moved from 3,200 MT/s on SK hynix's 321-layer QLC to 4.8 Gb/s on its 375-layer die.[^S042][^S561]

The SSD endpoint determines how strict the die must be. Client SSDs, enterprise SSDs, AI data-lake drives and HBF modules use different qualification windows. Kioxia's LC9 and CM9 pages show the system-level layer: BiCS generation, interface, capacity, random I/O, endurance and firmware all package the raw die into a product.[^S175][^S176]

## QLC, PLC And Controller Coupling

NAND process flow cannot be separated from controller design. Program/erase cycling, retention, read and program disturb, temperature and layer-dependent variation all change error distributions, and QLC and PLC leave less voltage margin to absorb them.[^S238]

```mermaid
flowchart LR
    Process["Process distribution<br/>layer, string, block, die"] --> Raw["Raw bit error behavior"]
    Raw --> ECC["ECC strength and read-retry"]
    Raw --> FW["Firmware placement / wear leveling"]
    ECC --> Product["SSD capacity, endurance, QoS"]
    FW --> Product
    Product --> Feedback["Qualification feedback to fab"]
    Feedback --> Process
```

Two IEDM 2026 papers show how process work is used to buy back that margin. Samsung reported a ninth-generation 2Tb QLC die with endurance and retention close to TLC, using fewer shallow traps, a redesigned gate stack, layer-specific cell pitches and an optimized hole etch.[^S442] Solidigm moved its floating-gate PLC from 192 to 240 layers and narrowed programmed-state width with a timed programming scheme.[^S442] Its ISSCC 2027 paper describes the same platform as aimed at hyperscale SSD deployment.[^S561] PLC remains unproven in volume products, and its write endurance limits it to read-heavy, high-capacity drives.

A longer-dated branch is ferroelectric NAND, which stores data by polarization and can use lower read-pass voltage. SK hynix demonstrated a 176-layer chip-level version at IEDM 2026 and projected 32% lower energy per bit.[^S442] Suppliers therefore pursue different strategies with the same objective: Kioxia and Sandisk stress lateral scaling and CMOS performance, Samsung stresses layers and bonding, and SK hynix pairs QLC with Solidigm's floating-gate PLC.

## KPI Watchlist

- **Bonded-node ramps:** Samsung V10 shipment volumes, SK hynix 375-layer enterprise SSD qualification in the first half of 2027, Micron G11 in the second half of 2027, and Kioxia/Sandisk BiCS10 output at Kitakami.
- **Etch:** hole depth per deck, number of decks, and Lam versus Tokyo Electron cryogenic share.
- **Molybdenum:** share of wordline steps converted, precursor supply, and single-wafer versus furnace tool wins.
- **Density after yield:** bits per wafer shipped. A theoretical Gb/mm² figure does not capture dummy layers, bad blocks or bonding loss.
- **Capital discipline:** TrendForce expects 2027 NAND bit supply to grow 25–30% with capital spending of $29.9 billion, and a broad price decline from the second quarter.[^S293] Conversions such as SK hynix's M15 line add bits without new cleanrooms. Micron's new Singapore NAND fab is not due until the second half of 2028.[^S167][^S271]
- **Policy:** the final text of China's export rule on NAND design technology and U.S. licenses for Samsung's and SK hynix's Chinese fabs.[^S584]

## Sources

[^S018]: Flash memory overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/Flash_memory
[^S042]: SK hynix announces mass production of its 2Tb 3D QLC NAND, Tom's Hardware, published 2025-08-25, https://www.tomshardware.com/pc-components/ssds/sk-hynix-announces-mass-production-of-its-2tb-3d-qlc-nand-cheaper-high-capacity-consumer-drives-and-244tb-enterprise-ssds-incoming
[^S167]: Micron starts building new 3D NAND fab in Singapore, Tom's Hardware, published 2026-01-28, https://www.tomshardware.com/pc-components/ssds/micron-starts-building-new-3d-nand-fab-in-singapore-fab-10b-promises-to-more-than-double-the-companys-local-flash-production-capacity
[^S174]: 3D Flash Memory BiCS FLASH product page, Kioxia, accessed 2026-07-06, no stable page publish date listed, https://www.kioxia.com/en-jp/business/memory/bics.html
[^S175]: LC9 Series enterprise SSD product page, Kioxia, accessed 2026-07-06, no stable page publish date listed, https://www.kioxia.com/en-jp/business/ssd/enterprise-ssd/lc9.html
[^S176]: CM9-V Series enterprise SSD product page, Kioxia, accessed 2026-07-06, no stable page publish date listed, https://www.kioxia.com/en-jp/business/ssd/enterprise-ssd/cm9-v.html
[^S005]: Kioxia and SanDisk start shipping BiCS9 3D NAND samples, Tom's Hardware, published 2025-07-27, https://www.tomshardware.com/pc-components/storage/kioxia-and-sandisk-start-shipping-bics9-3d-nand-samples-hybrid-design-combining-112-layer-bics5-with-modern-cba-and-ddr6-0-interface-for-higher-performance-and-cost-efficiency
[^S199]: Product Library, Applied Materials, accessed 2026-07-06, no stable page publish date listed, https://www.appliedmaterials.com/us/en/product-library.html
[^S201]: Products, Lam Research, accessed 2026-07-06, no stable page publish date listed, https://www.lamresearch.com/products/
[^S202]: Products and Services, Tokyo Electron, accessed 2026-07-06, no stable page publish date listed, https://www.tel.com/product/
[^S203]: Products, KLA, accessed 2026-07-06, no stable page publish date listed, https://www.kla.com/products
[^S216]: Product Catalog, Entegris, accessed 2026-07-06, no stable page publish date listed, https://www.entegris.com/en/home/products.html
[^S218]: Entegris Stock Rises After Chip-Gear Maker's Q4 Beat, Guidance, Investor's Business Daily, published 2026-02-10, https://www.investors.com/news/technology/entegris-stock-entg-q4-2025-earnings/
[^S222]: Air Liquide Invests $233 Million in South Korea to Back SK Hynix's AI Chips Production, Wall Street Journal, published 2026-06, exact day not captured in accessed search result, https://www.wsj.com/tech/air-liquide-invests-233-million-in-south-korea-to-back-sk-hynixs-ai-chips-production-92fde1f1
[^S236]: Deep reactive-ion etching overview, Wikipedia, crawled 2025-10, no stable page publish date listed, https://en.wikipedia.org/wiki/Deep_reactive-ion_etching
[^S238]: Improving 3D NAND Flash Memory Lifetime by Tolerating Early Retention Loss and Process Variation, arXiv, published 2018-07-13, https://arxiv.org/abs/1807.05140
[^S239]: Charge trap flash overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/Charge_trap_flash
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S280]: SEMI Forecasts 35.1% Growth in Global Chip Equipment Market This Year, DRAM Tools Up 65%, The Elec, published 2026-12-16, https://www.thelec.net/news/articleView.html?idxno=16486
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S299]: Micron's Technology Webinar Routes DRAM Scaling to 3D, Futurum Group, published 2026-10-26, https://futurumgroup.com/insights/micron-accelerates-3d-dram-from-a-fifth-consecutive-node-of-process-leadership/
[^S442]: 2026 IEDM Technical Program (version 3, abstracts for the 12-16 December 2026 conference), IEEE IEDM, published 2026-11, exact day not listed, https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf
[^S561]: ISSCC 2027 Advance Program, IEEE Solid-State Circuits Society, published 2026-12-21, https://submissions.mirasmart.com/ISSCC2027/PDF/ISSCC2027AdvanceProgram.pdf
[^S562]: 2026 IEEE/JSAP Symposium on VLSI Technology and Circuits Technical Program, VLSI Symposium, published 2026-05, exact day not listed, https://archive.vlsisymposium.org/26web/wp-content/uploads/2026/05/VLSI26_Program_Finalv2.pdf
[^S579]: Lam Research announces ALTUS Halo molybdenum ALD tool (in Japanese), TECH+ (Mynavi), published 2025-05-15, https://news.mynavi.jp/techplus/article/20250515-3320303/
[^S580]: SK hynix to Mass Produce 375-Layer NAND by Year-End, Introduce Molybdenum, The Elec, published 2026-06-11, https://www.thelec.net/news/articleView.html?idxno=11210
[^S581]: V10 BV-NAND: Pushing the Boundaries of AI Storage Beyond 400 Layers, Samsung Semiconductor Tech Blog, published 2026-08-31, https://semiconductor.samsung.com/news-events/tech-blog/fms-2026-3d-nand-innovation-award-v10-bv-nand-pushing-the-boundaries-of-ai-storage-beyond-400-layers/
[^S582]: Kioxia and Sandisk sample shipping 332-layer 3D NAND, Blocks and Files, published 2026-07-03, https://www.blocksandfiles.com/flash/2026/07/03/kioxia-and-sandisk-sample-shipping-332-layer-3d-nand/5266362
[^S583]: Kioxia Steps Up AI NAND Competition With South Korean Rivals, Eyes PCIe 6.0 and UFS 5.0 Mass Production, TrendForce News, published 2026-08-04, https://www.trendforce.com/news/2026/08/04/news-kioxia-steps-up-ai-nand-competition-with-south-korean-rivals-eyes-pcie-6-0-and-ufs-5-0-mass-production/
[^S584]: China's draft export rule threatens Samsung and SK hynix's reported patent licensing deals with YMTC, Tom's Hardware, published 2026-12-07, https://www.tomshardware.com/tech-industry/semiconductors/chinas-draft-export-rule-threatens-samsung-and-sk-hynixs-reported-patent-licensing-deals-with-countrys-premier-flash-fab-exporting-3d-nand-wafer-bonding-tech-would-need-beijings-approval
[^S585]: Cryogenic Etch: A Key Enabler Of 3D NAND, Semiconductor Engineering, published 2026-01-05, https://semiengineering.com/cryogenic-etch-a-key-enabler-of-3d-nand/
