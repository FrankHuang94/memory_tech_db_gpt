# Memory Storage Fundamentals

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- Each memory class trades area, speed and persistence differently, so bits are not interchangeable. HBM4 delivers 2 TB/s per stack in the JEDEC standard; the first HBF specification offers up to 512GB per stack at roughly 0.4–3.0 TB/s; an enterprise PCIe 6.0 SSD reads at 28 GB/s.[^S002][^S284][^S004]
- The hierarchy has gained tiers. LPDDR5X on SOCAMM2 modules now serves AI host CPUs, SRAM-only inference processors sit above HBM in bandwidth, and high-bandwidth flash has a published specification but no confirmed volume product.[^S323][^S339][^S284]
- Wafer consumption separates HBM from other DRAM. Micron puts the trade ratio at about three to one for HBM3E, near four to one for HBM4E and above five to one for HBM5.[^S271]
- DRAM makers disagree on the next cell. Micron has rejected the 4F² layout and is extending 6F² toward wafer bonding and 3D DRAM, while Samsung, SK hynix and CXMT are developing 4F² vertical-transistor cells.[^S331][^S337]
- NAND scaling now relies on bonding two wafers. Kioxia, YMTC and Samsung build the array and the CMOS logic separately, and Micron plans wafer-on-wafer bonding for its next node.[^S333][^S332][^S271]
- Cost per bit is a cycle variable. A 30TB TLC enterprise SSD cost 18.6 times a 30TB hard drive in August 2026, against 7.0 times a year earlier on one vendor's index.[^S315]

This file defines the physical and architectural vocabulary used by the rest of the database. It concentrates on the commercial consequences of each storage mechanism: die area, refresh burden, endurance, bandwidth density, packaging content, and where a technology can or cannot relieve a system bottleneck.

## Executive Map

Modern semiconductor memory is a hierarchy of increasingly cheap, slow, and persistent media. At the top, SRAM is built from cross-coupled inverters and wins on access time but loses on cell area. Commodity DRAM stores charge in a capacitor and wins on density among byte-addressable volatile memory, but pays refresh and sensing penalties. NAND flash stores charge or threshold-state shifts in strings of transistors and wins on cost per bit, but exposes block erase, limited endurance, and controller-managed latency. NOR flash keeps random-read semantics for code storage, while emerging memories such as MRAM, ReRAM, PCM, and ferroelectric variants try to buy non-volatility without NAND's block-management burden. Since 2024 AI servers have demanded HBM-class bandwidth, DDR-class capacity and SSD-class storage at the same time, so suppliers must decide which products receive scarce wafers and packaging slots.[^S002][^S003][^S004][^S009]

```mermaid
flowchart TB
    R["Registers<br/>sub-ns, tiny capacity"] --> L1["SRAM L1/L2/L3 cache<br/>~1-20 ns class"]
    L1 --> HBM["On-package HBM<br/>2 TB/s and above per stack"]
    HBM --> DDR["DDR5, SOCAMM2 LPDDR5X, CXL DRAM<br/>tens to low hundreds ns"]
    DDR --> HBF["High-bandwidth flash<br/>specification 2026, not in volume"]
    HBF --> SSD["NAND SSD<br/>us-ms service tail"]
    SSD --> HDD["Nearline HDD / cold object store<br/>ms-sec"]
```

## Cell-Level Taxonomy

### SRAM

Static RAM stores a bit as the stable state of a latch, usually represented as a six-transistor cell in mainstream CMOS cache arrays. The key economic fact is that the bit is retained as long as power is applied, without a refresh cycle, but the six-device cell consumes far more silicon area than a one-transistor DRAM cell. That is why SRAM appears as CPU register files, L1/L2/L3 cache, tag arrays, FIFOs, and embedded buffers, not as terabyte-scale server memory. The "static" label should not be confused with persistence: SRAM is volatile and normally loses state when supply rails collapse.[^S017]

SRAM is the latency anchor of the hierarchy. When a workload misses SRAM and goes to DRAM, CXL memory or NAND, throughput is set by data movement and no longer by arithmetic. AI accelerator vendors therefore spend die area on large SRAM scratchpads while also buying HBM stacks. The extreme case is NVIDIA's Groq 3 LPU, which holds 512MB of SRAM per die at 150 TB/s. Its 256-processor rack reaches 40 PB/s but only 128GB in total, less than half the 288GB of HBM4 attached to one Rubin GPU.[^S339] The comparison states the trade plainly: SRAM buys bandwidth at a capacity cost that only some inference phases can accept.

```mermaid
flowchart LR
    BL["Bitline"] --- Q["Cross-coupled inverter node Q"]
    Q <--> QB["Cross-coupled inverter node Qbar"]
    QB --- BLB["Bitline bar"]
    WL["Wordline"] --> AX1["Access transistor"]
    WL --> AX2["Access transistor"]
    AX1 --- Q
    AX2 --- QB
    VDD["VDD"] --> Q
    VSS["Ground"] --> QB
```

### DRAM

Dynamic RAM stores a bit as charge on a capacitor controlled by an access transistor: the canonical 1T1C cell. Reads are destructive in the practical circuit sense because the act of sharing charge between the storage node and the bitline perturbs the cell; the sense amplifier restores the state after resolving it. DRAM therefore couples density to analog circuit discipline: capacitor capacitance, leakage, sense margin, refresh scheduling, row activation limits, and disturbance mitigation all become part of product value.[^S016]

```mermaid
flowchart LR
    WL["Wordline"] --> T["Access transistor"]
    BL["Bitline"] --- T
    T --> C["Storage capacitor"]
    C --> GND["Plate / reference"]
    SA["Sense amplifier"] --- BL
```

DDR and LPDDR families wrap that cell array in increasingly wide, power-managed, banked interfaces. DDR5, released by JEDEC in July 2020, introduced two subchannels per DIMM and on-module power management; its data rates began at 4.0 GT/s and JEDEC now puts its ceiling at 9.2 GT/s.[^S016][^S316] LPDDR6, published as JESD209-6 in July 2025, covers 10,667 to 14,400 MT/s and gives each die two sub-channels of 12 data lines, a 24-bit interface in place of LPDDR5X's 16 bits.[^S001][^S317] DDR6 was previewed in November 2026 with a 12.8 GT/s starting rate and a 96-bit bus, without a publication date.[^S316] The [module-family chapter](../05-other-emerging-memory/05-lpddr-gddr-ddr-module-families.md) compares these products in detail.

DRAM is therefore several markets that share a cell. HBM sells bandwidth per package and per watt; DDR sells capacity through DIMMs; LPDDR sells low power and compact form factors; CXL modules sell pooled capacity. Converting a wafer from DDR to HBM also reduces the bits it yields, because HBM dies are larger, carry TSVs, and pass through stacking and longer qualification. Micron expects the ratio to widen from about 3:1 for HBM3E to near 4:1 for HBM4E and more than 5:1 for HBM5.[^S271] The conversion tightened commodity DRAM supply and helped double some retail and spot prices within a month in late 2025.[^S009] The effect has limits: by late December 2026 DDR5 16Gb spot prices had fallen 16% in three weeks as buyers stepped back.[^S292]

The cell itself is approaching a structural change. Today's 6F² layout is limited by capacitor pitch, transistor leakage and wiring resistance. Samsung has shown a 16Gb prototype that combines 4F² cells with wafer-to-wafer bonding, SK hynix is developing a vertical-gate version, and CXMT said in October 2026 that it planned a 4F² server module by year-end.[^S337] Micron evaluated 4F² for more than 20 years and has left it off its roadmap, arguing that capacitor pitch sets density whichever transistor sits beneath it. It plans wafer bonding at its 1ε node and 3D DRAM later.[^S331]

### NAND Flash

NAND flash stores data by shifting the threshold voltage of a floating-gate or charge-trap cell and arranging cells in serial strings. The serial structure minimizes cell area and maximizes density, but it turns raw media into a managed storage substrate rather than byte-addressable memory. Reads are page-oriented, writes are programmed into pages, erases occur at block granularity, and every serious product depends on an SSD controller or embedded flash translation layer for wear leveling, bad-block management, garbage collection, read-retry handling, and error correction.

```mermaid
flowchart TB
    CG["Control gate"] --> OX1["Blocking oxide"]
    OX1 --> FG["Floating gate or charge-trap layer"]
    FG --> OX2["Tunnel oxide"]
    OX2 --> CH["Silicon channel"]
    CH --> SRC["Source"]
    CH --> DRN["Drain"]
```

The planar-to-3D transition shifted the scaling vector from lithographic shrink to vertical layer count and string engineering. Publicly reported Kioxia planning in 2026 makes the historical pivot visible: Kioxia notified customers that legacy 2D NAND and early BiCS3 products would be discontinued, with last-time-buy orders by September 30, 2026 and final shipments scheduled for December 31, 2028.[^S006] Current 3D NAND competition is expressed in layer count, bonding architecture, die density, interface speed and enterprise SSD qualification. Kioxia began sampling its 332-layer tenth-generation device in July 2026, with 59% higher bit density and a 4.8 Gb/s interface, using CMOS circuitry made on a separate wafer and bonded to the array.[^S333] SK hynix has shown a 375-layer product and Micron plans one above 400 layers.[^S284][^S271] On the product side, Micron's 9650 SSD, announced in July 2025, combines G9 276-layer 3D TLC NAND with a PCIe 6.0 x4 host interface and is rated at up to 28,000 MB/s sequential reads and 5.5 million random read IOPS.[^S004]

NAND supplies the hierarchy's capacity, but its price has been unstable. VDURA's index, which comes from a vendor of hybrid flash-and-disk systems, put a 30TB TLC enterprise SSD at $22,600 in August 2026 against $3,460 in Q3 2025. The multiple over a 30TB hard drive had eased to 18.6 times from a peak of 23.2 in Q1 2026, mainly because hard drives also became more expensive.[^S315] The same index was revised sharply during the year: its January 2026 report showed a 16.4 times multiple, and an April update raised the Q1 price to about $17,500.[^S007][^S008] By December the lower end of the market had turned, with the spot price of a 512Gb TLC wafer down from about $22 to $9.24.[^S292]

### NOR Flash

NOR flash also stores charge in transistor threshold states, but its array topology supports fast random reads and execute-in-place behavior. That makes NOR structurally valuable for boot ROM, firmware storage, automotive code, industrial controllers, and embedded microcontrollers, even though it loses the density and cost-per-bit race to NAND. It belongs in embedded, automotive and industrial demand models, not in data-center capacity models.[^S018]

### Emerging Non-Volatile Memories

Emerging memory is best understood as a set of attempts to occupy the gap between DRAM's byte-addressability and NAND's persistence economics. MRAM stores information in magnetic tunnel junctions; ReRAM uses resistance change, often via conductive filament formation or rupture; PCM changes the phase of chalcogenide material; ferroelectric memories use switchable polarization; and FRAM variants exploit ferroelectric polarization in capacitor-like structures. The technical promise is persistent, low-latency memory with better endurance than NAND and simpler system semantics than block storage. The commercial problem is that each technology must beat an incumbent on more than one dimension at once: cell size, endurance, retention, write energy, selector integration, CMOS compatibility, test cost, and ecosystem support.

Recent research illustrates the direction but also the gap to broad replacement. A July 2024 arXiv paper on STT-RAM-based hierarchical in-memory computing explored STT-RAM in both processing-in-memory and processing-in-cache roles, explicitly discussing the tradeoff between non-volatility, leakage reduction, density, write latency, and energy overheads.[^S014] A December 2025 ferroelectric NAND perspective argued that charge-trap 3D NAND faces reliability, power, and vertical scaling limits, and proposed hybrid ferroelectric-charge-trapping architectures as a path toward low-voltage operation and layer scaling beyond 1,000 layers.[^S013] A 2025 paper on microsecond-latency memory for key-value stores frames the same commercial gap from the software side: media with microsecond latency could offload DRAM-resident indices and caches only if the application and storage engine can absorb the latency increase without destroying throughput.[^S015]

## Memory Hierarchy With Practical Order-of-Magnitude Metrics

The table gives orders of magnitude for architecture and investment work. Actual bandwidth, latency and cost depend on workload, channel count, controller, package, procurement date and contract. Cost direction in particular reflects late 2026 and moves with the cycle.

| Tier | Primary technology | Typical architectural role | Latency order | Bandwidth order | Cost / GB direction |
|---|---|---|---:|---:|---|
| Registers | Flip-flops / SRAM-like circuits | Current instruction operands | sub-ns | core-local | effectively highest |
| L1-L3 cache | SRAM | Reuse buffer for hot data | ~1-20 ns class | per-core to shared-cache scale | very high |
| On-package HBM | Stacked DRAM with TSVs and base die | Accelerator bandwidth pool | tens to low hundreds ns system-visible | 2 TB/s per stack in the HBM4 standard; above 2.8 TB/s in products[^S002] | high, 2027 contracts repriced upward[^S297] |
| SOCAMM2 LPDDR5X | LPDDR on a removable module | AI host CPU memory | tens to low hundreds ns | 0.9–1.2 TB/s per Vera CPU[^S323] | medium, supply constrained |
| DDR5 RDIMM / MRDIMM | 1T1C DRAM arrays | Server main memory | tens to low hundreds ns | up to 1.0 / 1.6 TB/s per 16-channel socket[^S319] | medium; contract gains slowing[^S274] |
| CXL / pooled memory | DRAM behind coherent fabric | Expandable or pooled memory tier | higher than local DDR | fabric and module limited | medium to high |
| High-bandwidth flash | Stacked NAND on a wide interface | Read-heavy model and context data | microseconds | ~0.4–3.0 TB/s per stack in the specification[^S284] | no market price yet |
| Embedded and emerging NVM | MRAM/ReRAM/PCM/ferroelectric | Embedded persistence, research tiers | ns-us range | product specific | uncertain |
| NAND SSD | 3D NAND plus controller | Block storage, KV-cache spill, checkpoints | us-ms tail | GB/s to tens GB/s per drive | low versus DRAM; contract prices turning down for 2027[^S293] |
| HDD / cold tier | Magnetic recording | Bulk and cold storage | ms-sec | hundreds MB/s per drive | lowest |

Publicly reported examples anchor the orders of magnitude. A memory-hierarchy reference using a 2020s system example lists L1 data-cache latency around 1 ns, L2 around 3.5 ns, L3 around 11.75 ns, DDR5 main memory around 82.5 ns, an NVMe SSD example around 0.2 ms, and an enterprise HDD example around 4.16 ms.[^S017] At the high end of current SSD products, Micron's July 2025 9650 announcement points to 28 GB/s sequential reads for a PCIe 6.0 x4 SSD, while Silicon Motion's May 2026 SM2524XT controller announcement shows mainstream controller ambitions reaching up to 14 GB/s reads with a four-channel, PCIe 5.0 x4 DRAMless design.[^S004][^S010] HBM4 sits at the other end: a 2,048-bit interface at the JEDEC rate of 8 Gb/s per pin gives 2 TB/s per stack, and SK hynix's first HBM4 ran at 10 GT/s.[^S002][^S003] The next step is already in production. SK hynix began mass production of an 8-high, 32GB HBM4E at more than 16 Gb/s per pin in December 2026, which implies above 4 TB/s if the interface width is unchanged.[^S282]

## Floating Gate Versus Charge Trap

The most important NAND device distinction for later process files is not SLC versus TLC, but where charge is stored. A floating-gate cell stores electrons on a conductive polysilicon island isolated by dielectrics. A charge-trap cell stores charge in localized traps, commonly associated with silicon-nitride layers in public descriptions of 3D NAND. Floating gate gives a historically proven device model; charge trap became attractive for vertical NAND because it avoids some scaling difficulties of fully isolated conductive floating gates in tall 3D strings.[^S018] Floating gate has not disappeared: SK hynix's Dalian fab, acquired from Intel, still produces 192-layer floating-gate NAND and is moving to 240 layers.[^S287]

```mermaid
flowchart LR
    subgraph FG["Floating-gate cell"]
        FG1["Control gate"] --> FG2["Blocking oxide"]
        FG2 --> FG3["Conductive floating gate"]
        FG3 --> FG4["Tunnel oxide"]
        FG4 --> FG5["Channel"]
    end
    subgraph CT["Charge-trap cell"]
        CT1["Control gate"] --> CT2["Blocking oxide"]
        CT2 --> CT3["Trap layer"]
        CT3 --> CT4["Tunnel oxide"]
        CT4 --> CT5["Vertical channel"]
    end
```

The distinction affects equipment demand. Tall 3D NAND requires extremely deep, high-aspect-ratio etch through alternating stack films, high-quality deposition, channel formation, staircase contacts, string select structures, and increasingly wafer-bonding or CMOS-under-array/direct-bonded process modules. Controller sophistication also rises as cells store more bits. A 2024 arXiv paper on adaptive erase operation noted that NAND erase operations apply high voltage for long enough to affect endurance and tail latency, then proposed dynamically tuning erase latency based on observed fail bits; its evaluation used 160 real 3D NAND flash chips and reported 43% SSD lifetime improvement over a conventional erase scheme.[^S012] A 2026 arXiv paper on MCFlash examined commercial 3D NAND chips across floating-gate and charge-trap variants and reported error-free bulk bitwise operations on fresh blocks plus bit-error rates below 0.015% after 10,000 program/erase cycles in its tested method.[^S011]

## Volatility, Endurance, and Controller Burden

SRAM and DRAM are volatile, but SRAM has no refresh loop and DRAM does. NAND, NOR, MRAM, ReRAM, PCM, and FRAM are non-volatile in ordinary product framing, but their retention windows, endurance limits, and write disturbance mechanisms differ sharply. NAND's block nature forces a controller to hide media complexity. DRAM's refresh nature forces the memory controller and DRAM die to manage retention, row activation, and disturbance. SRAM's area cost forces architects to decide what data deserves the fastest local reuse. HBM's packaging cost forces accelerator vendors to decide how much bandwidth is worth dedicating to a package substrate and supply agreement.

Endurance figures need test conditions to be comparable. SLC NAND, enterprise TLC, consumer QLC, embedded NOR, STT-MRAM, and ReRAM cannot be ranked by a single endurance number without specifying process node, error-correction target, temperature, retention requirement, workload write amplification, and controller policy. This database therefore cites endurance numbers only where the source gives the conditions, and preserves conflicts as ranges.

## Why This Fundamentals Layer Matters For Semicap

Each memory class translates into a different equipment and materials stack. DRAM scaling pushes capacitor formation, high-k dielectrics, EUV/DUV patterning choices, bitline/contact resistance, and array peripheral scaling. NAND scaling pushes deposition and etch intensity as layer counts rise. HBM adds TSV formation, wafer thinning, microbump attach with molded underfill or non-conductive film, temporary bonding, inspection and known-good-die test; hybrid bonding is expected no earlier than HBM4E's tallest stacks or HBM5.[^S336][^S335] NOR and embedded NVM connect to mature-node capacity, automotive qualification, and specialty embedded processes. Emerging memories create optionality for deposition targets, magnetic materials, selectors, chalcogenides, ferroelectrics, and back-end-of-line integration.

The hierarchy also guards against a common modeling error, which is to treat all bits as interchangeable. A terabyte of NAND cannot relieve an HBM shortage, because the NAND bit arrives through a controller, an ECC pipeline and a host protocol with microsecond-to-millisecond latency, while the HBM bit arrives through a wide DRAM interface on the accelerator package. A DDR5 DIMM adds capacity but cannot reproduce the 2 TB/s per stack of HBM4.[^S002] Supplier capex should therefore be modeled by product path as well as by wafer starts: a NAND fab helps SSD availability, an HBM packaging line helps accelerator attach, and a DDR node migration helps server DIMM density.

Prices show the same separation. In December 2026 contract prices for server DRAM were still rising while NAND contract forecasts had turned negative and spot prices for both were falling.[^S274][^S293][^S292] Three quantities need separate tracking: wafer capacity, advanced-packaging capacity, and customer-qualified output. The last is often the tightest, because an accelerator customer needs a validated stack, a workable thermal design, a tested interface and a supply commitment that matches its launch window. Micron's 2027 HBM, for example, was sold out with price and volume fixed before the year began.[^S271]

Between 2016 and 2020 most of the investor discussion could be reduced to a DRAM cycle and a NAND cycle driven by smartphones and servers. In 2026 HBM, server DRAM, client DRAM, enterprise SSD and consumer NAND have moved at different speeds and at times in different directions, and the rest of this database is organized around those separations.

## Sources

[^S001]: JEDEC publishes first LPDDR6 standard, Tom's Hardware, published 2025-07-10, https://www.tomshardware.com/pc-components/dram/jedec-publishes-first-lpddr6-standard-new-interface-promises-double-the-effective-bandwidth-of-current-gen
[^S002]: Micron takes the HBM lead with fastest ever HBM4 memory with a 2.8TB/s bandwidth, TechRadar, published 2025-10-02, https://www.techradar.com/pro/micron-takes-the-hbm-lead-with-fastest-ever-hbm4-memory-with-a-2-8tb-s-bandwidth-putting-it-ahead-of-samsung-and-sk-hynix
[^S003]: SK hynix completes development of next-gen HBM4, Tom's Hardware, published 2025-09-12, https://www.tomshardware.com/pc-components/dram/sk-hynix-completes-development-of-hbm4-2-048-bit-interface-and-10-gt-s-speeds-promised
[^S004]: Micron's industry-first PCIe 6.0 SSD promises sequential reads up to 28,000 MB/s, Tom's Hardware, published 2025-07-30, https://www.tomshardware.com/pc-components/ssds/microns-industry-first-pci-6-0-ssd-promises-sequential-reads-up-to-28-000-mb-s-245-tb-ssd-also-coming-for-those-who-need-capacity-more-than-cutting-edge-speed
[^S006]: Kioxia discontinues 2D NAND products, Tom's Hardware, published 2026-03-31, https://www.tomshardware.com/pc-components/ssds/kioxia-discontinues-2d-nand-products-last-shipments-to-be-made-in-2028-1980s-planar-nand-memory-reaches-end-of-life
[^S007]: SSDs now cost 16x more than HDDs due to AI supply chain crisis, Tom's Hardware, published 2026-01-22, https://www.tomshardware.com/pc-components/storage/ssds-now-cost-16x-more-than-hdds-due-to-ai-supply-chain-crisis
[^S008]: Vdura hikes its enterprise SSD pricing, Tom's Hardware, published 2026-04-10, https://www.tomshardware.com/pc-components/ssds/vdura-sharply-revises-its-enterprise-ssd-pricing-figures
[^S009]: The RAM pricing crisis has only just started, Tom's Hardware, published 2025-12-01, https://www.tomshardware.com/pc-components/dram/the-ram-pricing-crisis-has-only-just-started-team-group-gm-warns-says-problem-will-get-worse-in-2026-as-dram-and-nand-prices-double-in-one-month
[^S010]: New Silicon Motion SM2524XT chip brings 14 GB/s to mainstream SSDs, Tom's Hardware, published 2026-05-29, https://www.tomshardware.com/pc-components/ssds/new-silicon-motion-sm2524xt-chip-brings-14-gb-s-to-mainstream-ssds-6nm-dramless-controller-boasts-heavy-ai-pc-optimization-and-slashes-kv-cache-latency
[^S011]: MCFlash: Bulk Bitwise Processing in 3D NAND with Dynamic Sensing and Multi-level Encoding, arXiv, published 2026-05-06, https://arxiv.org/abs/2605.05119
[^S012]: AERO: Adaptive Erase Operation for Improving Lifetime and Performance of Modern NAND Flash-Based SSDs, arXiv, published 2024-04-16, https://arxiv.org/abs/2404.10355
[^S013]: Vertical NAND in a Ferroelectric-driven Paradigm Shift, arXiv, published 2025-12-17, https://arxiv.org/abs/2512.15988
[^S014]: STT-RAM-based Hierarchical In-Memory Computing, arXiv, published 2024-07-29, https://arxiv.org/abs/2407.19637
[^S015]: Analysis and Evaluation of Using Microsecond-Latency Memory for In-Memory Indices and Caches in SSD-Based Key-Value Stores, arXiv, published 2025-10-14, https://arxiv.org/abs/2510.12280
[^S016]: DDR5 SDRAM overview, Wikipedia, crawled 2026-06, no stable page publish date listed, https://en.wikipedia.org/wiki/DDR5_SDRAM
[^S017]: Memory hierarchy overview, Wikipedia, crawled 2026-04, no stable page publish date listed, https://en.wikipedia.org/wiki/Memory_hierarchy
[^S018]: Flash memory overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/Flash_memory
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S315]: Enterprise SSD Prices Run at 6.5x Last Year: VDURA Pegs a 30TB TLC Drive at $22,600, StorageReview, published 2026-08-18, https://www.storagereview.com/news/enterprise-ssd-prices-run-at-6-5x-last-year-vdura-pegs-a-30tb-tlc-drive-at-22600
[^S316]: JEDEC Previews Next-Generation DDR6 DRAM, JEDEC, published 2026-11-18, https://www.jedec.org/news/pressreleases/jedec%C2%AE-previews-next-generation-ddr6-dram-higher-performance-greater-capacity
[^S317]: JEDEC Releases New LPDDR6 Standard to Enhance Mobile and AI Memory Performance, JEDEC, published 2025-07-09, https://www.jedec.org/news/pressreleases/jedec%C2%AE-releases-new-lpddr6-standard-enhance-mobile-and-ai-memory-performance
[^S319]: Scaling Memory Bandwidth on AMD EPYC 9006 Server CPUs (white paper), AMD, dated 2026-11-09 (PDF creation date), https://www.amd.com/content/dam/amd/en/documents/epyc-technical-docs/white-papers/scaling-memory-bandwidth-on-amd-epyc-9006-server-cpus.pdf
[^S323]: The NVIDIA Vera CPU and NVIDIA Vera Rubin (Vera Performance Tuning Guide), NVIDIA, last updated 2026-11-13, https://docs.nvidia.com/dccpu/vera-perf-tuning-guide/vera-cpu-and-superchip.html
[^S331]: Micron Reportedly Rules Out 4F² DRAM Scaling, Backs 6F² and 3D DRAM in Next-Gen Memory Roadmap, TrendForce News, published 2026-10-22, https://www.trendforce.com/news/2026/10/22/news-micron-reportedly-rules-out-4f%C2%B2-dram-scaling-backs-6f%C2%B2-and-3d-dram-in-next-gen-memory-roadmap/
[^S332]: SK hynix Reportedly Joins Samsung in Licensing YMTC's Xtacking Technology as NAND Race Heats Up, TrendForce News, published 2026-11-25, https://www.trendforce.com/news/2026/11/25/news-sk-hynix-reportedly-joins-samsung-in-licensing-ymtcs-xtacking-technology-as-nand-race-heats-up
[^S333]: Kioxia Commences Sample Shipments of 10th-Generation BiCS FLASH Devices, Kioxia, published 2026-07-03, https://www.kioxia.com/en-jp/about/news/2026/20260703-1.html
[^S335]: The current state of Hybrid Bonding in 2026, Tom's Hardware, published 2026-09-02, https://www.tomshardware.com/tech-industry/semiconductors/hybrid-bonding-roadmap-examined
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
[^S337]: CXMT Accelerates 4F² DRAM Push, Eyes Year-End Server DDR5 RDIMM Launch, TrendForce News, published 2026-10-12, https://www.trendforce.com/news/2026/10/12/news-cxmt-accelerates-4f%C2%B2-dram-push-eyes-year-end-server-ddr5-rdimm-launch/
[^S339]: How Nvidia's $20 billion Groq 3 LPU deal reshapes the Nvidia Vera Rubin Platform, Tom's Hardware, published 2026-03-19, https://www.tomshardware.com/tech-industry/semiconductors/nvidias-20-billion-groq-deal-produces-its-first-chip
