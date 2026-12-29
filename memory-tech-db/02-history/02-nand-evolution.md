# NAND Evolution: Planar To 3D, SLC To PLC, And Layer-Count Scaling

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- NAND scaled by lithography until the mid-2010s and by layer count since. Volume products have gone from 24 layers in 2013 to 321 layers at SK hynix, and Samsung's V10, with about 430 layers, reportedly entered initial production in the second half of 2026.[^S018][^S269][^S334]
- Wafer bonding is now the common architecture. YMTC says it began volume production in 2019; Kioxia and Sandisk followed with BiCS8; Samsung uses it in V10; Micron plans it for G11 in the second half of 2027.[^S332][^S333][^S271]
- YMTC's early lead turned into licensing income. Samsung and, according to Nikkei, SK hynix have signed cross-licenses covering parts of its Xtacking technology.[^S332][^S287]
- The layer race is slowing in cost terms. SK hynix cut its "400-layer class" product to 375 layers, and Samsung's V10 capacity is estimated at only 5,000–10,000 wafers per month.[^S332][^S284][^S334]
- Planar NAND is in its final phase: Kioxia's last-time-buy window closed on 30 September 2026 and final shipments are due by the end of 2028.[^S006]
- Flash is moving up the hierarchy. The first HBF specification, published in August 2026, defines stacks of up to 512GB at about 0.4–3.0 TB/s.[^S284]

NAND evolved around density, block management, controllers and vertical manufacturing, where DRAM evolved around byte-addressable interfaces. The planar floating-gate arrays of the late 1980s have become vertically stacked, controller-managed, error-corrected storage. In 2025–2026 AI data centers became the main source of growth, through enterprise SSDs, high-capacity QLC drives and PCIe 6.0 devices.[^S004][^S005][^S006][^S276]

```mermaid
timeline
    title NAND Evolution Milestones
    1987 : Toshiba presents NAND flash at IEDM
    2007 : Toshiba announces 3D NAND concept
    2013 : Samsung commercializes 24-layer V-NAND
    2017 : 64-layer BiCS3 generation at Toshiba
    2019 : YMTC begins volume production of bonded-wafer Xtacking NAND
    2020 : 128-layer class and above broadens
    2023 : YMTC ships 232-layer QLC
    2024 : Samsung starts 286-layer V9
    2025 : Micron 276-layer G9 SSDs, SK hynix 321-layer QLC, BiCS9 samples
    1H 2026 : 321-layer QLC client SSDs ship
    2H 2026 : BiCS10 332-layer sampling, Samsung V10 initial production, first HBF specification
    2027 : 375-layer SK hynix SSDs and Micron G11 above 400 layers planned
    2028 : Final Kioxia 2D NAND shipments
```

## Planar NAND And The Floating-Gate Era

Planar NAND placed floating-gate cells side by side on the wafer surface. It scaled through lithography, tighter cell pitch, improved tunnel oxide, better program/erase algorithms, and increasingly sophisticated ECC in the controller. The result was extraordinary cost-per-bit decline, but by the 1x nm planar era the geometry was boxed in: adjacent-cell interference rose, electron counts per state fell, endurance margins narrowed, and the cost of further lateral shrink became less attractive than adding vertical layers.

Kioxia's 2026 end-of-life notice makes the planar era unusually concrete. Tom's Hardware reported on March 31, 2026 that Kioxia would discontinue 2D NAND and 3rd-generation BiCS 3D NAND products, including 32 nm SLC that had been in production since 2009, 24 nm MLC since 2010, 15 nm MLC/TLC since 2014, and 64-layer BiCS3 from around 2017.[^S006] The same report said last-time-buy orders were accepted until September 30, 2026 and final shipments would continue through December 31, 2028.[^S006] The order window has now closed. Final shipments will end a planar product line that the report traces to Toshiba around 1987.[^S006]

Planar NAND's remaining value is long-tail qualification. Automotive, industrial, embedded, removable, and legacy consumer designs can keep old flash alive long after leading-edge SSD vendors move on. But the economics become difficult when AI and enterprise SSD demand are pulling wafer and engineering resources toward high-layer 3D NAND. Customers in those markets must qualify replacements, buy lifetime stock, or move to smaller suppliers before 2028.[^S006]

## Why 3D NAND Won

3D NAND shifted the scaling axis from lateral shrink to vertical stacking. Public flash-memory summaries record Toshiba announcing 3D NAND in 2007 and Samsung commercializing a 24-layer V-NAND device in 2013.[^S018] Vertical NAND stacks memory cells vertically and commonly uses charge-trap storage, where charge is held in a silicon-nitride trap layer rather than a fully isolated conductive floating gate.[^S018] The key advantage is that cell density can rise through layer count without forcing every lateral feature to shrink at the same pace.

```mermaid
flowchart TB
    Planar["Planar NAND<br/>lateral shrink"] --> Limits["Interference, retention, endurance,<br/>lithography cost limits"]
    Limits --> Vertical["3D NAND<br/>vertical layer stacking"]
    Vertical --> Layers["More layers per die"]
    Vertical --> CTF["Charge-trap cell options"]
    Vertical --> Bonding["Array-CMOS bonding and CBA"]
    Layers --> Density["Lower cost per bit and higher die capacity"]
    Bonding --> Perf["Higher I/O, better power, improved latency"]
```

The manufacturing bottleneck changed with the architecture. Planar NAND depended heavily on lithographic shrink and cell-to-cell isolation. 3D NAND depends on deposition of many alternating layers, high-aspect-ratio channel-hole etch, staircase contacts, string architecture, channel fill, array uniformity, metrology, and sometimes bonding the CMOS peripheral logic to the memory array. This is why the semicap intensity of NAND shifted toward deposition and etch as the layer race accelerated.

The 3D transition also changed failure analysis. In planar NAND, the industry worried heavily about lateral neighbor interference and tiny floating-gate charge populations. In vertical NAND, the problem set includes string current distribution, vertical channel uniformity, trap distribution, layer-to-layer variation, wordline resistance, staircase-contact yield, and bonding alignment where array-CMOS integration is used. A poor etch profile can damage many vertical cells at once; a bonding or peripheral-CMOS issue can compromise an otherwise dense array. Layer count is therefore a process-control metric as well as a density metric.

3D NAND also changed the meaning of a "generation." A vendor can improve density by adding layers, by increasing bits per cell, by increasing planes and parallelism, by improving I/O interface speed, by separating array and CMOS fabrication, or by improving controllers and ECC. Kioxia/Sandisk BiCS9 illustrates the point. Tom's Hardware reported on July 27, 2025 that BiCS9 uses CMOS Directly Bonded to Array, can mix mature cell structures such as 112-layer BiCS5 or 218-layer BiCS8 with a modern I/O interface, and can reach Toggle DDR 6.0 speeds of 3.6 Gb/s with 4.8 Gb/s peak speeds under controlled testing.[^S005] The same report cited 61% better write performance, 12% better read speed, and 36%/27% write/read power-efficiency improvements versus earlier 512Gb TLC designs.[^S005]

## SLC To PLC: Density Versus Margin

NAND increased bit density by storing more bits in each cell as well as by adding layers. The naming ladder is SLC, MLC, TLC, QLC, and PLC: one, two, three, four, and five bits per cell, respectively.[^S045] The physics tradeoff is simple and unforgiving. Each extra bit doubles the number of voltage states that must be distinguished. SLC needs two states; MLC needs four; TLC needs eight; QLC needs sixteen; PLC would need thirty-two. More states narrow the voltage margin, making program precision, read-retry algorithms, retention management, and ECC harder.

| Cell type | Bits per cell | Voltage states | Typical strategic role | Core tradeoff |
|---|---:|---:|---|---|
| SLC | 1 | 2 | Low latency, high endurance, cache, specialty SSDs | Highest cost per bit |
| MLC | 2 | 4 | Older enterprise/client SSDs | Better density, lower margin than SLC |
| TLC | 3 | 8 | Mainstream client and enterprise SSD base | Balanced density, endurance, and cost |
| QLC | 4 | 16 | Capacity SSDs, read-heavy datacenter storage | Lower write endurance and narrower margin |
| PLC | 5 | 32 | Development-stage density path | Very tight margins, controller burden |

The tradeoff makes higher-bit cells workload-specific. QLC can be excellent for read-heavy, high-capacity storage if the controller has enough spare area, wear leveling, ECC, caching, and thermal management. SLC can be valuable for low-latency or high-endurance niches even if it is expensive per bit. Kioxia's 2025 AI-SSD work points in that direction: Tom's Hardware reported on June 7, 2025 that Kioxia planned an SSD using SLC XL-Flash, targeting more than 10 million 512-byte IOPS and 3-5 microsecond read latency, versus 40-100 microseconds cited for conventional 3D NAND SSDs.[^S044]

PLC has not reached volume. In June 2025 Kioxia signaled a 2 Tb, 332-layer BiCS10 die and larger SSDs without PLC, under a dual-axis strategy that pairs layer scaling with CMOS directly Bonded to Array (CBA) performance improvements.[^S043] The first BiCS10 samples, shipped in July 2026, were 1 Tb TLC parts for enterprise SSDs, which confirms that layers and bonding came ahead of a fifth bit per cell.[^S333]

The SLC-to-PLC ladder also explains why SSD product labels can mislead. A "QLC SSD" can use SLC caching for burst writes; an enterprise TLC SSD can reserve significant spare area; and a controller can trade usable capacity for endurance, write amplification, or latency stability. The same QLC die can be acceptable in a read-heavy hyperscale drive and frustrating in a write-heavy workstation drive. The cell sets the margin; the controller and workload decide whether it is enough.

## Layer Count Growth And Vendor Strategies

Layer count is the headline metric because it is easy to compare. Suppliers also differ in die capacity, bits per cell, I/O speed, planes, bonding approach, endurance target and controller architecture, and they count layers differently, so the table separates volume products from announced ones.

| Supplier | Leading volume node, late 2026 | Next node | Architecture |
|---|---|---|---|
| Samsung | V9, 286 layers[^S287] | V10, about 430 layers; initial production reported in 2H26 at an estimated 5,000–10,000 wafers per month[^S334] | V10 is the first Samsung node with wafer-to-wafer hybrid bonding[^S334] |
| SK hynix / Solidigm | 321 layers, above half of domestic NAND capacity in 4Q26[^S269] | V10, 375 layers; enterprise SSD production planned for early 2027[^S284] | Periphery under cell[^S332] |
| Kioxia / Sandisk | BiCS8, 218 layers[^S005] | BiCS10, 332 layers; samples since July 2026[^S333] | CMOS bonded to array since BiCS8[^S333] |
| Micron | G9, 276 layers, above half of NAND bits[^S271] | G11, above 400 layers, ramp in 2H27[^S271] | Wafer-on-wafer bonding from G11[^S271] |
| YMTC | Mostly 160 and 232 layers[^S287] | Xtacking 4.0, 294 gates with 267 active, shipping in 1Tb TLC and 2Tb QLC[^S287] | Xtacking bonded wafers since 2019[^S332] |

Micron's G9 generation shows the high-performance side of the layer race. Tom's Hardware reported on July 30, 2025 that Micron's 9650 SSD used 9th-generation 276-layer 3D TLC NAND with a 3.6 GT/s interface, a PCIe 6.0 x4 host interface, up to 28,000 MB/s sequential reads, up to 14,000 MB/s sequential writes, and up to 5.5 million random-read IOPS.[^S004] The same report said Micron's 6600 ION capacity SSD used 276-layer G9 3D QLC NAND, with 30.72 TB, 61.44 TB, and 122.88 TB capacities initially and a 245 TB version scheduled for the first half of 2026.[^S004] The generation has since become Micron's mainstream: it accounted for over half of NAND bit shipments and nearly two thirds of data-center NAND bits in the quarter ended December 3, 2026. Its successor, G11, is planned to exceed 400 layers and roughly double G9's bit density.[^S271]

SK hynix's 321-layer V9Q generation shows the density side. Tom's Hardware reported on August 25, 2025 that SK hynix had begun mass production of 321-layer, 2 Tb 3D QLC NAND devices with a 3,200 MT/s I/O interface and six planes.[^S042] Compared with older V7Q devices from 2023, the report cited 56% higher write performance, 18% higher read performance, and 23% better write-operation efficiency.[^S042] The same article said SK hynix planned to use the devices first in client SSDs, while enterprise-grade SSDs, including a 244 TB design, would use 32DP packaging with 32 2 Tb devices in a package.[^S042] Supply of 321-layer QLC client SSDs began in April 2026.[^S148] SK hynix expects 321-layer products to exceed half of its domestic NAND capacity in 4Q26. It unveiled a 375-layer tenth generation at FMS in August 2026, claiming 2.5 times the performance per watt of its predecessor.[^S269][^S284]

Samsung went further in layers and in process change. V10 stacks about 430 layers in three passes and bonds the cell array to a separately made CMOS wafer, because stacking more than 400 layers above finished circuits puts damaging stress on them. Samsung claims about 58% higher storage density than V9.[^S332][^S334] Korean press reported initial production in the second half of 2026 but also difficult yields and costs, which may confine V10 to premium products at first.[^S334] Samsung has not published a shipping-volume figure, so V10 should be modeled as an early ramp.

Kioxia and Sandisk run two lines in parallel. BiCS9 pairs mature cell structures with new CMOS for performance at low investment.[^S005][^S333] BiCS10 raises layers to 332, a 59% gain in bit density over BiCS8, with a 4.8 Gb/s interface and write and read power efficiency better by 18% and 30%. Kioxia started sampling it on 3 July 2026 from Fab2 at Kitakami.[^S333] With NAND contract prices expected to fall from early 2027, the timing of the BiCS10 ramp matters: a density gain of that size lowers cost per bit but also adds supply to a softening market.[^S293]

YMTC has moved from substitution case to technology source. TechInsights reported in October 2023 that it was shipping 232-layer 3D QLC NAND at 19.8 Gbit/mm², despite restricted access to U.S. chipmaking equipment.[^S046] Its Xtacking 4.0 die has 294 gates, 267 of them active word lines, although most shipments are still 160- and 232-layer parts.[^S287] It ranked third in NAND bit shipments in 3Q26, with bits up 49.8% year on year.[^S302] Samsung licensed its bonding patents in February 2025, and Nikkei reported in November 2026 that SK hynix had also reached a cross-license, because it is difficult to design around YMTC's patents when bonding array and CMOS wafers.[^S287][^S332]

The diagram orders the main generations by layer count, with their status at the end of 2026.

```mermaid
flowchart LR
    L24["24L V-NAND<br/>Samsung 2013"] --> L64["64L class<br/>2017"]
    L64 --> L176["176L class<br/>around 2020 to 2021"]
    L176 --> L232["218L to 238L class<br/>Kioxia, YMTC, SK hynix"]
    L232 --> L276["276L Micron G9<br/>286L Samsung V9"]
    L276 --> L321["321L SK hynix V9<br/>volume 2025 to 2026"]
    L321 --> L332["332L Kioxia BiCS10<br/>sampling July 2026"]
    L332 --> L375["375L SK hynix V10<br/>planned early 2027"]
    L375 --> L430["About 430L Samsung V10<br/>initial output 2H26"]
    L430 --> G11["Above 400L Micron G11<br/>planned 2H27"]
```

## Controllers, ECC, And The SSD Product Boundary

NAND die evolution cannot be separated from SSD controllers. Raw NAND is page-programmed, block-erased, error-prone media. Flash translation layers remap logical block addresses to physical pages, wear-level blocks, manage garbage collection, correct errors, track bad blocks, and schedule read-retry operations. The fundamentals chapter already notes that a 2024 arXiv AERO paper used 160 real 3D NAND chips and reported a 43% SSD lifetime improvement by adapting erase latency based on observed fail bits.[^S012] NAND scaling moves more of this burden into controller policy.

```mermaid
flowchart TB
    Host["Host write"] --> FTL["Flash translation layer"]
    FTL --> Cache["SLC cache / write buffer"]
    Cache --> Program["Page program"]
    Program --> ECC["ECC and read-retry metadata"]
    ECC --> GC["Garbage collection"]
    GC --> Erase["Block erase"]
    Erase --> Wear["Wear leveling and bad-block pool"]
    Wear --> FTL
```

As bits per cell and layers rise, more of the product's value sits above the die. Micron's 9650 combines 276-layer TLC with an in-house controller, firmware, thermal design and PCIe 6.0 integration for AI server data paths.[^S004] A high-capacity QLC drive earns its premium only if the controller keeps write amplification, endurance and tail latency inside the customer's tolerance.

Enterprise buyers pay for qualified capacity, predictable latency, endurance, power, serviceability, and firmware behavior. Consumer buyers pay for capacity and benchmark performance until shortage pricing changes the elasticity. Embedded buyers pay for lifecycle assurance. The same NAND generation therefore earns different returns across client SSDs, enterprise SSDs, UFS packages and specialty storage. YMTC illustrates the gap: third in bits but fifth in revenue in 3Q26, partly because controller technology has kept it from scaling enterprise SSDs.[^S302]

The product boundary is also moving because host interfaces keep rising. PCIe 5.0 SSDs made 14 GB/s-class sequential performance common at the high end; Micron's 2025 PCIe 6.0 9650 announcement pushed the enterprise performance envelope to 28 GB/s reads.[^S004] Once host bandwidth rises that far, the controller must supply parallelism across many NAND channels and dies while keeping power and thermals inside the form factor. NAND die I/O speed, plane count, controller ASIC design, retimers, switches, and cooling all enter the same product equation.

## Manufacturing Intensity And Semicap Demand

3D NAND is one of the clearest examples of memory density translating into equipment intensity. Each generation requires building taller stacks, maintaining layer uniformity, etching deeper vertical channels, and inspecting defects through structures that are no longer simple 2D patterns. The staircase contact module alone can be a major yield and process-control challenge because every layer needs electrical access. Bonded-array strategies add another integration layer: the array wafer and CMOS wafer can be optimized separately, but bonding alignment and post-bond yield become critical. SK hynix's decision to settle at 375 layers for a node once called 400-layer class shows how quickly process difficulty now offsets the density gain.[^S332][^S284]

For semicap vendors, the NAND roadmap therefore drives demand in deposition, etch, cleaning, metrology, inspection, bonding, test, and advanced packaging. High-aspect-ratio etch is especially strategic because a single vertical hole can traverse hundreds of film pairs. As layer counts rise from 176 to 321 and beyond 400, the value of etch precision, selectivity, profile control, and chamber productivity rises with it.[^S004][^S005][^S042][^S043] NAND downturns therefore hurt equipment orders sharply, and layer transitions revive them. SEMI expects NAND equipment sales of $16.6 billion in 2026, up 56.3%, and a further 20.2% increase in 2027, even though TrendForce expects NAND contract prices to be falling by then.[^S280][^S293]

The manufacturing view also explains why Kioxia's BiCS9 bridge strategy is economically rational. A transitional generation that reuses mature 112-layer or 218-layer structures with newer CBA and I/O can improve performance and cost without taking the full yield risk of an immediate maximum-layer jump.[^S005] The most profitable stack is often the one that yields, bonds, tests and qualifies fastest, even when it is not the tallest.

## From Storage To Near-Memory Flash

AI systems are also pulling flash closer to compute, along two separate paths. The first extends the SSD. Kioxia's August 2025 high-bandwidth flash module prototype, reported with 5 TB capacity and 64 GB/s bandwidth over PCIe 6.0, shows the direction: NAND packaged with local controllers and high-speed links can serve streaming datasets nearer to accelerators, even though its latency remains far above HBM or DRAM.[^S047] The module drew under 40 W, and a 16-module set could in theory reach 80 TB and more than 1 TB/s.[^S047]

The second path stacks NAND dies like HBM. SK hynix and Sandisk published the first High Bandwidth Flash (HBF) specification through the Open Compute Project on 4 August 2026. It covers 8-high and 16-high stacks of up to 512GB, three bandwidth grades from about 0.4 to 3.0 TB/s and a UCIe interface, with Google and Tenstorrent in the consortium.[^S284] The two approaches share a name in press coverage but differ in interface and packaging. No volume HBF product had been confirmed by late December 2026.

NAND read latency remains microsecond-class and writes and erases remain slow and asymmetric, so flash cannot replace HBM. It suits read-heavy data such as model weights, retrieval indexes and stored key-value caches. That demand already shows in enterprise SSDs, where key-value cache and vector-database workloads drove 3Q26 growth.[^S276]

## Investment Takeaways

NAND evolution has three overlapping arcs. The first is architectural: planar floating-gate NAND gave way to vertical 3D NAND, which is now giving way to bonded array-on-CMOS wafers.[^S006][^S332] The second is density: SLC to MLC to TLC to QLC and eventually PLC exploration increase capacity per cell while narrowing voltage margin and raising controller burden.[^S045] The third is system-level: products move from raw flash and simple SSDs toward PCIe 6.0 drives, 245 TB-class QLC SSDs, SLC low-latency devices and high-bandwidth flash.[^S004][^S044][^S284]

For equipment, DRAM evolution pulls lithography, capacitor and packaging tools, while NAND evolution pulls deposition, high-aspect-ratio etch, wafer bonding, metrology and test. The wafer-bonding step is now the common element: it is in production at YMTC and Kioxia, in early production at Samsung, and scheduled at Micron. For investors the tension at the end of 2026 is between a technology roadmap that calls for heavy spending and a price outlook that has turned. TrendForce expects 2027 NAND bit supply to grow 25–30% while contract prices enter a broad decline from the second quarter.[^S293]

## Sources

[^S004]: Micron's industry-first PCIe 6.0 SSD promises sequential reads up to 28,000 MB/s, Tom's Hardware, published 2025-07-30, https://www.tomshardware.com/pc-components/ssds/microns-industry-first-pci-6-0-ssd-promises-sequential-reads-up-to-28-000-mb-s-245-tb-ssd-also-coming-for-those-who-need-capacity-more-than-cutting-edge-speed
[^S005]: Kioxia and SanDisk start shipping BiCS9 3D NAND samples, Tom's Hardware, published 2025-07-27, https://www.tomshardware.com/pc-components/storage/kioxia-and-sandisk-start-shipping-bics9-3d-nand-samples-hybrid-design-combining-112-layer-bics5-with-modern-cba-and-ddr6-0-interface-for-higher-performance-and-cost-efficiency
[^S006]: Kioxia discontinues 2D NAND products, Tom's Hardware, published 2026-03-31, https://www.tomshardware.com/pc-components/ssds/kioxia-discontinues-2d-nand-products-last-shipments-to-be-made-in-2028-1980s-planar-nand-memory-reaches-end-of-life
[^S012]: AERO: Adaptive Erase Operation for Improving Lifetime and Performance of Modern NAND Flash-Based SSDs, arXiv, published 2024-04-16, https://arxiv.org/abs/2404.10355
[^S018]: Flash memory overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/Flash_memory
[^S042]: SK hynix announces mass production of its 2Tb 3D QLC NAND, Tom's Hardware, published 2025-08-25, https://www.tomshardware.com/pc-components/ssds/sk-hynix-announces-mass-production-of-its-2tb-3d-qlc-nand-cheaper-high-capacity-consumer-drives-and-244tb-enterprise-ssds-incoming
[^S043]: Kioxia confirms its next-gen 332-layer NAND chip is only 2Tb, TechRadar, published 2025-06-14, https://www.techradar.com/pro/kioxia-confirms-its-next-gen-332-layer-nand-chip-is-only-2tb-but-hints-at-more-large-capacity-ssd-without-the-need-for-plc
[^S044]: Kioxia preps XL-Flash SSD that's 3x faster than any SSD available, Tom's Hardware, published 2025-06-07, https://www.tomshardware.com/pc-components/ssds/kioxia-works-with-nvidia-to-prep-xl-flash-ssd-thats-3x-faster-than-any-ssd-available-10-million-iops-drive-has-peer-to-peer-gpu-connectivity-for-ai-servers
[^S045]: Multi-level cell overview, Wikipedia, crawled 2026-04, no stable page publish date listed, https://en.wikipedia.org/wiki/Multi-level_cell
[^S046]: Yangtze Memory Technologies overview, Wikipedia, crawled 2026-03, no stable page publish date listed, https://en.wikipedia.org/wiki/Yangtze_Memory_Technologies
[^S047]: Kioxia's new 5TB, 64 GB/s flash module puts NAND toward the memory bus for AI GPUs, Tom's Hardware, published 2025-08-23, https://www.tomshardware.com/pc-components/gpus/kioxias-new-5tb-64-gb-s-flash-module-puts-nand-toward-the-memory-bus-for-ai-gpus-hbf-prototype-adopts-familiar-ssd-form-factor
[^S148]: SK hynix Begins Supply of 321-layer QLC NAND cSSD, SK hynix Newsroom, published 2026-04-08, https://news.skhynix.com/begin-supply-321-layer-qlc-nand-cssd/
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S276]: Global Top Five NAND Flash Suppliers' Combined Revenue Rose by 25.2% QoQ in 3Q26, TrendForce, published 2026-12-02, https://www.trendforce.com/presscenter/news/20261202-13336.html
[^S280]: SEMI Forecasts 35.1% Growth in Global Chip Equipment Market This Year, DRAM Tools Up 65%, The Elec, published 2026-12-16, https://www.thelec.net/news/articleView.html?idxno=16486
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S302]: World NAND revenue of the top five listed suppliers rose 25.2% q/q (reproduces Counterpoint bit-shipment and LTA data), Custer Contexo Group, published 2026-12-03, https://custerconsulting.com/world-nand-flash-memory-revenue-of-the-top-five-listed-suppliers-rose-25-2-q-q-to-more-than-us-86-25-billion-in-the-third-quarter-of-2026-with-kioxia-up-40/
[^S332]: SK hynix Reportedly Joins Samsung in Licensing YMTC's Xtacking Technology as NAND Race Heats Up, TrendForce News, published 2026-11-25, https://www.trendforce.com/news/2026/11/25/news-sk-hynix-reportedly-joins-samsung-in-licensing-ymtcs-xtacking-technology-as-nand-race-heats-up
[^S333]: Kioxia Commences Sample Shipments of 10th-Generation BiCS FLASH Devices, Kioxia, published 2026-07-03, https://www.kioxia.com/en-jp/about/news/2026/20260703-1.html
[^S334]: Samsung's 430-Layer NAND Could Reach AI Devices First, TechRepublic, published 2026-12-02, https://www.techrepublic.com/article/news-samsung-v10-nand-on-device-ai-apac-south-korea/
