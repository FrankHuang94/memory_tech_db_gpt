# DRAM Evolution: SDRAM to DDR5, LPDDR, HBM, and Node Naming

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- For three decades DRAM bandwidth has come from the interface while the one-transistor, one-capacitor cell stayed the same. DDR data rates rose from 200 MT/s in 2000 to a DDR5 ceiling of 9.2 GT/s, and HBM4 reaches 2 TB/s per stack through a 2,048-bit bus.[^S027][^S316][^S002]
- Standards lead volume by years. DDR5 was published in July 2020, and DDR6 existed only as a JEDEC preview at the end of 2026.[^S016][^S316]
- The leading nodes in late 2026 are 1c at Samsung and SK hynix and 1γ at Micron. 1γ supplies more than two thirds of Micron's DRAM bits, and 1δ is due in the second half of 2027.[^S153][^S282][^S271]
- HBM4 reached volume in 2026, and SK hynix began mass production of an 8-high, 32GB HBM4E on 27 December 2026. The 8-high format is a reversal of the usual trend toward taller stacks.[^S282]
- The industry has split on what follows 6F². Samsung, SK hynix and CXMT are developing 4F² vertical transistors, while Micron plans wafer bonding at 1ε and then 3D DRAM.[^S331][^S337]
- China is now part of the leading-edge product history. CXMT's LPDDR6 was shipping in a Xiaomi phone by September 2026, while Samsung plans its mobile LPDDR6 for late 2027.[^S326]

DRAM has evolved mainly through interface standards laid over increasingly difficult capacitor, transistor and array scaling. The storage cell remains one access transistor and one capacitor, with destructive reads restored by sense amplifiers. From SDRAM to DDR5, vendors raised external bandwidth by clocking data more efficiently, widening internal parallelism, lowering I/O voltage, multiplying banks and subchannels, and improving module signal integrity. Mobile DRAM branched into LPDDR, graphics DRAM into GDDR, and AI accelerators turned stacked DRAM into HBM.[^S016][^S027][^S030][^S034]

```mermaid
timeline
    title DRAM Interface Evolution
    1992 : Samsung introduces commercial SDRAM
    1998 : First commercial DDR SDRAM and GDDR SGRAM
    2000 : JEDEC finalizes the DDR specification
    2003 : DDR2 standard published
    2007 : DDR3 enters the market
    2012 : DDR4 standard published
    2013 : HBM standardized and first HBM chip made
    2014 : DDR4 reaches servers and PCs
    2015 : First GPU with HBM ships
    2019 : LPDDR5 standard published
    2020 : DDR5 standard published, first DDR5 DRAM launched
    2024 : GDDR7 standard published
    2025 : HBM4 and LPDDR6 standards published
    2026 : HBM4 volume ramp, first LPDDR6 phone, DDR6 preview, first HBM4E production
```

## SDRAM And The Pre-DDR Baseline

Synchronous DRAM aligned memory transfers with a system clock rather than relying on asynchronous control timing. That shift made DRAM more predictable for chipsets and memory controllers, and it created the platform on which DDR could double transfers without doubling the base clock. Samsung's corporate history records commercial SDRAM introduction in 1992 and later DDR SDRAM and GDDR SGRAM in 1998, making the 1990s the transition decade from asynchronous commodity DRAM to clocked, interface-defined product families.[^S037]

The basic economic move was that a DRAM vendor could no longer compete only on die cost per bit. It also had to supply an interface that CPU, chipset, motherboard, module, validation, and operating-system ecosystems could adopt. A superior interface without broad controller support remains a niche product, while a JEDEC interface with several suppliers and validated platforms becomes a volume market.

SDRAM's limits were visible once CPU clock rates and graphics workloads outpaced single-data-rate transfer. The answer was a better external transfer scheme on the same storage cell. DDR transferred data on both the rising and falling edges of the clock, doubling effective data rate at a given clock frequency. That is the core abstraction that links DDR, DDR2, DDR3, DDR4, DDR5, LPDDR variants, and GDDR variants, even though their electrical, package, power, and command protocols diverged heavily over time.[^S027]

## DDR1 Through DDR3: Bandwidth By Interface Discipline

DDR SDRAM emerged commercially in 1998, with the JEDEC DDR specification finalized in June 2000 as JESD79.[^S027] DDR's main contribution was dual-edge signaling and a standardized module ecosystem. The first-generation DDR era took the industry from PC133 SDRAM to DDR-200, DDR-266, DDR-333, and DDR-400 style modules, lifting peak bandwidth while staying within a conventional DIMM-and-chipset adoption path.[^S027]

DDR2, first published by JEDEC in September 2003, moved the prefetch architecture to 4n and reduced nominal voltage from DDR's roughly 2.5/2.6 V class to 1.8 V, while standard data rates ranged from DDR2-400 to DDR2-1066 in public summary tables.[^S028] The tradeoff was latency. Early DDR2 could look unimpressive against mature DDR in real workloads because absolute access latency did not fall just because transfer rate rose. This pattern repeated across later generations: headline bandwidth rises first, then controller scheduling, module design, and application behavior determine whether the system sees the gain.

DDR3 reached the market in 2007 and lowered nominal voltage again, commonly to 1.5 V and later 1.35 V low-voltage variants, while extending mainstream transfer rates beyond DDR2.[^S029] DDR3 also overlapped with the rise of integrated memory controllers in CPUs, which changed where DRAM timing intelligence lived. The memory controller became more tightly coupled to the processor, and platform qualification mattered more. DIMMs were no longer just commodity modules; they were validated elements in server, workstation, notebook, and consumer PC roadmaps.

The 2000s DDR path therefore changed DRAM competition in three ways. First, interface speed became a product-cycle lever distinct from process shrink. Second, power per transferred bit mattered more as notebooks, servers, and later mobile devices became central demand pools. Third, standards timing became strategic. A vendor with early working silicon could shape customer qualification, but a vendor shipping too far ahead of platform readiness could tie up inventory in a product the market could not yet absorb.

This standards lag is a recurring feature of DRAM adoption. A supplier can demonstrate a faster device before CPU memory controllers, BIOS firmware, server platforms, module makers, and OEM qualification plans are ready. Conversely, once platform support lands, lagging DRAM supply can hold back system shipments. DRAM history therefore has two clocks: the device-development clock inside the memory vendor and the platform-adoption clock across CPUs, chipsets, modules, and OEM systems. Investment analysis needs both.

## DDR4: Bank Parallelism, Lower Voltage, And Server Density

JEDEC announced DDR4 standard publication in September 2012, and DDR4 entered broad market use from 2014 onward.[^S029][^S030] DDR4 lowered nominal voltage to 1.2 V and expanded standardized data rates from DDR4-1600 through DDR4-3200 in the public JEDEC bins summarized by the DDR4 reference page.[^S030] The generation improved bandwidth and power efficiency, but its most investable significance was server density. DDR4 arrived as cloud infrastructure, virtualization, analytics, and in-memory databases were making main-memory capacity a data-center purchasing decision.

```mermaid
flowchart LR
    DDR["DDR<br/>dual-edge transfer"] --> DDR2["DDR2<br/>4n prefetch, lower voltage"]
    DDR2 --> DDR3["DDR3<br/>lower voltage, higher rates"]
    DDR3 --> DDR4["DDR4<br/>server density, 1.2 V class"]
    DDR4 --> DDR5["DDR5<br/>subchannels, PMIC, higher capacity"]
```

DDR4's mature period also exposed the legacy tail problem. Automotive, industrial, defense, and medical customers use platforms with long qualification cycles. They cannot instantly migrate to DDR5 because a new DRAM generation appears. By 2026, this created scarcity in older DRAM types because leading suppliers had shifted capacity toward DDR5, LPDDR5X/LPDDR6, and HBM. Tom's Hardware reported in June 2026 that Micron had begun producing 1-alpha DRAM at its Manassas, Virginia fab to expand DDR4-compatible output for automotive, defense, industrial, and medical customers; the same report said automotive DRAM prices were projected to rise 70-100% in 2026 and supply could severely diminish by 2028.[^S035]

The scarcity proved lucrative for the suppliers that stayed. Nanya's revenue rose 59.9% quarter on quarter to $4.18 billion in 3Q26 on mature products, and by late 2026 consumer DRAM relied heavily on Taiwanese suppliers because the largest vendors kept cutting output.[^S274][^S310] The Manassas fab has since gained a second role: under a December 2026 agreement with Apple it is to produce LPDDR5X on the same 1α node from 2028.[^S271]

## DDR5: Subchannels, PMICs, Capacity, And Signal Integrity

JEDEC released the DDR5 standard on July 14, 2020, with initial bins from 4.0 GT/s. The ceiling has been raised since, and JEDEC now cites 9.2 GT/s, or 73.6 GB/s per 64-bit module.[^S016][^S316] DDR5 reduced nominal voltage to 1.1 V, moved more power management onto the module through PMICs, split the DIMM into two independent 32-bit subchannels, and expanded practical module-capacity ambitions compared with DDR4.[^S016]

The first production DDR5 DRAM chip was launched by SK hynix on October 6, 2020, after earlier SK hynix DDR5 development announcements in 2018 and 2019.[^S016] The standard arrived well before broad platform volume. Early DDR5 modules carried high prices, limited availability, and platform immaturity. The generation did not become the default PC/server memory overnight. It had to wait for CPU memory-controller support, motherboard routing, BIOS maturity, module supply, and cost crossover.

By 2024–2026 DDR5 shared its wafers with HBM and high-speed LPDDR, so AI demand tightened the DDR5 market even while total DRAM bit capacity was rising. Conventional DRAM contract prices rose 93–98% in 1Q26 alone.[^S021][^S312] The late-2026 server platforms mark the standard's mature phase: AMD's EPYC 9006 runs ordinary RDIMMs at 8,000 MT/s and multiplexed MRDIMMs at 12,800 MT/s, the rate at which DDR6 is planned to start.[^S319][^S316]

DDR5 also changes who captures value around the module. On-module PMICs, serial presence detect extensions, clocking devices, register clock drivers, and stronger signal-integrity requirements make the module ecosystem more complex than a raw DRAM die table suggests.[^S016] A server memory transition therefore draws on validation sockets, PCB design, power-management components and test time as well as wafers.

## LPDDR: Mobile Power Becomes Datacenter-Relevant

LPDDR began as the mobile branch of DRAM, optimizing for low voltage, power states, package integration, and battery life. Over time, the boundary between mobile DRAM and server DRAM blurred. LPDDR packages entered notebooks, AI PCs, edge devices, and tightly integrated compute modules because bandwidth per watt became valuable outside smartphones.

LPDDR5 was standardized in 2019, and LPDDR5X extended the family in 2021, with public LPDDR references recording Samsung's 16 Gb 14 nm LPDDR5X announcement at 8,533 MT/s in November 2021.[^S039] LPDDR6 then became the 2025-2026 inflection. JEDEC published JESD209-6 in July 2025, with two sub-channels of 12 data lines per die and data rates from 10,667 to 14,400 MT/s.[^S317][^S001] SK hynix announced its first LPDDR6 in March 2026 on the 1c process, at more than 10.7 Gbps, 33% faster and 20% more power-efficient than LPDDR5X.[^S034] CXMT's version reached the market in Xiaomi's 18 Fold in September 2026, ahead of Samsung's mobile parts.[^S326]

LPDDR is now also a server memory. NVIDIA's Vera CPU uses LPDDR5X on removable SOCAMM2 modules, which SK hynix has mass-produced since April 2026, and TrendForce expects AI servers to overtake smartphones as the largest LPDRAM market between 2028 and 2030.[^S322][^S324] Samsung expects server modules to lead the LPDDR6 transition from 2027 because high prices are delaying its adoption in phones.[^S326] The [module-family chapter](../05-other-emerging-memory/05-lpddr-gddr-ddr-module-families.md) covers these products in detail.

## GDDR And The Graphics Side Branch

Graphics DDR evolved for GPUs that needed high bandwidth without the cost and package complexity of HBM. Samsung commercially introduced GDDR SGRAM in 1998, GDDR6 mass production followed in 2018, and public GDDR6 summaries record Samsung's January 2018 production of 16 Gb chips with up to 18 Gbit/s per pin on a 10 nm-class process.[^S037][^S040] GDDR6 and GDDR6X later served graphics cards and some accelerators where board-level bandwidth was sufficient and an advanced package could not be justified. JEDEC published GDDR7 in March 2024, moving to three-level PAM3 signaling and up to 192 GB/s per device.[^S327] By late 2026 suppliers were winding down GDDR6 while GDDR7 output stayed limited by competition for advanced capacity.[^S310]

GDDR shows that the industry creates specialized interfaces whenever a workload can pay for them. DDR optimizes standardized socketed capacity. LPDDR optimizes power and integration. GDDR optimizes graphics bandwidth at board scale. HBM optimizes package bandwidth and energy efficiency at the highest accelerator tier. All are DRAM, but none is perfectly substitutable for another.

## HBM And The Return Of Packaging As Product Definition

HBM made DRAM evolution three-dimensional. Instead of only raising DIMM speeds or lowering voltage, HBM stacks DRAM dies, connects them with TSVs, and places the stack beside logic on an advanced package. JEDEC adopted HBM in October 2013, the year SK hynix made the first chip, and AMD's Fiji GPU brought it to market in 2015. HBM2 followed in 2016, HBM3 in January 2022 and the HBM4 standard in April 2025, with HBM2E and HBM3E as speed extensions in between.[^S048][^S037]

In September 2025, SK hynix announced completion of HBM4 development, with public reporting citing a 2,048-bit interface, 10 GT/s speeds, a 12-high stack, use of its 1b-nm process, and Advanced MR-MUF packaging.[^S003] Micron's HBM4, sampled in 2025 and in volume production from early 2026, exceeds 2.8 TB/s at pin speeds above 11 Gbps and uses 1β DRAM. Some 2025 coverage tied it to 1γ, but that node arrives with HBM4E.[^S159][^S158][^S002][^S271] In 2026, Samsung HBM4 coverage described mass production and shipping using sixth-generation 10 nm-class DRAM and a 4 nm logic base die, with reported speeds of 11.7 Gbps and up to 3.3 TB/s per stack.[^S038]

HBM4E closed the year. SK hynix started mass production of an 8-high, 32GB version on 27 December 2026, using 32Gb 1c dies, a 12nm base die and more than 16 Gbps per pin, after sampling a 12-high, 48GB version in June. It explained the shorter stack by customers' preference for more cubes with fewer layers.[^S282] Micron is sampling HBM4E on 1γ with a foundry logic base die.[^S271] Supply is also being shared more evenly: SK hynix's share of HBM revenue fell from 56% to 44% in the year to 3Q26, while Samsung's rose from 23% to 35%.[^S277]

HBM turned DRAM from a module commodity into a co-packaged accelerator component, with its own margin, qualification path and capital needs. It also consumes more wafer area per bit with each generation, from about three times standard DRAM at HBM3E to more than five times at HBM5 on Micron's estimate.[^S271]

```mermaid
flowchart TB
    DRAM["Advanced DRAM wafer"] --> KGDie["Known-good die sort"]
    KGDie --> TSV["TSV-enabled stack path"]
    TSV --> Base["Base die / logic interface"]
    Base --> Assy["Stack assembly and thermal material"]
    Assy --> Qual["Accelerator platform qualification"]
    Qual --> Revenue["Premium HBM revenue pool"]
```

## Node Naming By Vendor

DRAM node names are not equivalent to foundry logic node names. Public technical summaries describe "10 nm-class" DRAM as referring broadly to DRAM feature ranges rather than a direct foundry-node analogue; 1x, 1y, and 1z were commonly used for first, second, and third 10 nm-class generations, followed by Samsung D1a/D1b style naming and Micron 1-alpha/1-beta style naming.[^S041] Labels such as 1b, 1c and 1γ are therefore not directly comparable across suppliers, because density, EUV use, capacitor integration, yield and product mix differ.

| Vendor | Sequence in public use | Position in late 2026 | Announced or reported next steps |
|---|---|---|---|
| Samsung | 1z, 1a, 1b, 1c | 1c DRAM with a 4nm base die in HBM4[^S153][^S152] | 4F² cell with bonded periphery, not expected before 2028[^S337] |
| SK hynix | 1a, 1b, 1c | 1b in HBM4; 1c in HBM4E, LPDDR6 and SOCAMM2[^S003][^S282][^S034][^S322] | Vertical-gate 4F², then 3D DRAM[^S337][^S036] |
| Micron | 1α, 1β, 1γ | 1γ above two thirds of bits; 1β in HBM4; 1α reused for long-lifecycle parts[^S271][^S158][^S035] | 1δ in 2H27, wafer bonding at 1ε, 3D DRAM after 1ζ[^S331] |
| CXMT | G4, G5 (company platform names) | G5 with 11.95nm active-area half-pitch, made without EUV[^S287] | 4F² DDR5 server module targeted for end-2026, launch unconfirmed[^S337] |

The same node label does not define a product. SK hynix announced HBM4 on 1b and LPDDR6 on 1c within six months of each other, and Micron runs 1α for automotive and industrial DDR4 while 1γ serves its newest parts.[^S003][^S034][^S035] The naming will become less useful still once cell architecture diverges. Samsung has presented a 16Gb device combining 4F² cells with wafer-to-wafer bonding, whereas Micron, after more than 20 years of evaluation, says density is set by capacitor pitch and that 4F² adds manufacturing complexity and cost.[^S337][^S331]

## Roadmap Through The Late 2020s

DDR6 is the next DDR step. JEDEC's November 2026 preview gives a 12.8 GT/s starting rate, a 96-bit data bus, dies of up to 128Gb and a 74mm module, with no publication date.[^S316] SK hynix's 2025 roadmap placed DDR6 in 2029–2030, MRDIMM Gen2 and CXL expanders between 2026 and 2028, LPDDR6-PIM in 2028 and 3D DRAM around 2030; Samsung said in December 2026 that it expects the move to DDR6 and LPDDR7 by 2030.[^S036][^S326] MRDIMM Gen2 has arrived on schedule. The HBM cadence of roughly 1.5 to 2 years per generation in the same roadmap has held or run ahead.[^S036][^S319][^S282]

The roadmap implies three concurrent transitions. First, commodity server memory moves through DDR5 enhancements, MRDIMMs, CXL expansion, and eventually DDR6. Second, low-power memory migrates from LPDDR5X to LPDDR6 and possibly processing-in-memory variants. Third, accelerator memory moves through HBM4, HBM4E, HBM5, and custom base-die options. These paths share DRAM process technology but not the same commercial constraints.

These paths are unlikely to converge before 2030. CXL makes DDR capacity more composable but does not replace HBM bandwidth, LPDDR6 cannot match a stack's bandwidth, and DDR6 must wait for CPU platforms and new sockets. Forecasts should treat them as parallel products competing for the same wafers.[^S036]

For supply modeling the useful questions are which CPU platforms support DDR6, what module form factors qualify, how much output remains on DDR5 for installed platforms, how much capacity is reserved for HBM, and whether CXL modules absorb DRAM bits that would otherwise become local DIMMs. The answers will vary by hyperscaler, OEM, and accelerator architecture.

## Investment Takeaways

DRAM should be modeled as interface segmentation, node migration and packaging content together. DDR5 monetizes server and client capacity. LPDDR monetizes bandwidth per watt. GDDR monetizes board-level graphics bandwidth. HBM monetizes package-level accelerator bandwidth. Legacy DDR3 and DDR4 monetize long-tail qualification when newer products cannibalize supplier attention.

From 1998 to 2026 DDR doubled data transfers, DDR2 and DDR3 reduced voltage and increased transfer rates, DDR4 scaled server capacity, DDR5 added subchannels and module power changes, LPDDR moved from phones into broader AI-adjacent roles, and HBM made advanced packaging central to DRAM economics.[^S027][^S028][^S030][^S016][^S001][^S003] The next turning point concerns the cell. If 4F² or wafer bonding reaches volume between 2027 and 2029, it will be the first change to the DRAM array since the 6F² layout became standard, and equipment demand will shift toward bonding and vertical-transistor processing.[^S331][^S337] NAND went through that change a decade earlier. DRAM scaling is constrained by refresh, capacitors, and high-speed interfaces; NAND scaling is constrained by vertical layer integration, endurance, controllers, and block-management economics.

## Sources

[^S001]: JEDEC publishes first LPDDR6 standard, Tom's Hardware, published 2025-07-10, https://www.tomshardware.com/pc-components/dram/jedec-publishes-first-lpddr6-standard-new-interface-promises-double-the-effective-bandwidth-of-current-gen
[^S002]: Micron takes the HBM lead with fastest ever HBM4 memory with a 2.8TB/s bandwidth, TechRadar, published 2025-10-02, https://www.techradar.com/pro/micron-takes-the-hbm-lead-with-fastest-ever-hbm4-memory-with-a-2-8tb-s-bandwidth-putting-it-ahead-of-samsung-and-sk-hynix
[^S003]: SK hynix completes development of next-gen HBM4, Tom's Hardware, published 2025-09-12, https://www.tomshardware.com/pc-components/dram/sk-hynix-completes-development-of-hbm4-2-048-bit-interface-and-10-gt-s-speeds-promised
[^S016]: DDR5 SDRAM overview, Wikipedia, crawled 2026-06, no stable page publish date listed, https://en.wikipedia.org/wiki/DDR5_SDRAM
[^S021]: RAM is ruining everything, The Verge, published 2025-12-09, https://www.theverge.com/report/839506/ram-shortage-price-increases-pc-gaming-smartphones
[^S027]: DDR SDRAM overview, Wikipedia, crawled 2026-06, no stable page publish date listed, https://en.wikipedia.org/wiki/DDR_SDRAM
[^S028]: DDR2 SDRAM overview, Wikipedia, crawled 2026-06, no stable page publish date listed, https://en.wikipedia.org/wiki/DDR2_SDRAM
[^S029]: DDR3 SDRAM overview, Wikipedia, crawled 2026-06, no stable page publish date listed, https://en.wikipedia.org/wiki/DDR3_SDRAM
[^S030]: DDR4 SDRAM overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/DDR4_SDRAM
[^S034]: SK hynix introduces LPDDR6, Tom's Hardware, published 2026-03-28, https://www.tomshardware.com/pc-components/dram/sk-hynix-introduces-turbocharged-lpddr6-33-percent-faster-and-20-percent-more-power-efficient-than-lpddr5x-16gb-chips-deliver-10-7-gbps-uses-10nm-node
[^S035]: Micron's Virginia fab begins producing America's most advanced DRAM memory, Tom's Hardware, published 2026-06-07, https://www.tomshardware.com/tech-industry/micron-begins-producing-americas-most-advanced-dram-at-its-virginia-fab
[^S036]: SK hynix reveals DRAM development roadmap through 2031, Tom's Hardware, published 2025-11-01, https://www.tomshardware.com/pc-components/dram/sk-hynix-reveals-dram-development-roadmap-through-2031-ddr6-gddr8-lpddr6-and-3d-dram-incoming
[^S037]: Samsung Electronics overview, Wikipedia, crawled 2026-06, no stable page publish date listed, https://en.wikipedia.org/wiki/Samsung_Electronics
[^S038]: Samsung says it took the leap with HBM4, TechRadar, published 2026-02-13, https://www.techradar.com/pro/samsung-says-it-took-the-leap-with-hbm4-as-it-starts-shipping-faster-ai-memory-built-on-advanced-process-nodes
[^S039]: LPDDR overview, Wikipedia, crawled 2026-01, no stable page publish date listed, https://en.wikipedia.org/wiki/LPDDR
[^S040]: GDDR6 SDRAM overview, Wikipedia, crawled 2026-02, no stable page publish date listed, https://en.wikipedia.org/wiki/GDDR6_SDRAM
[^S041]: 10 nm process overview, Wikipedia, crawled 2026-02, no stable page publish date listed, https://en.wikipedia.org/wiki/10_nm_process
[^S048]: High Bandwidth Memory overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/High_Bandwidth_Memory
[^S152]: Samsung Electronics begins mass production and shipment of HBM4, Samsung Newsroom Korea, published 2026-02-12, https://news.samsung.com/kr/%EC%82%BC%EC%84%B1%EC%A0%84%EC%9E%90-%EC%84%B8%EA%B3%84-%EC%B5%9C%EC%B4%88-%EC%97%85%EA%B3%84-%EC%B5%9C%EA%B3%A0-%EC%84%B1%EB%8A%A5%EC%9D%98-hbm4-%EC%96%91%EC%82%B0-%EC%B6%9C%ED%95%98
[^S153]: Samsung HBM4 product page, Samsung Semiconductor Global, Accessed 2026-07-06, no stable page publish date listed, https://semiconductor.samsung.com/dram/hbm/hbm4/
[^S158]: Micron Technology, Inc. Reports Record Results for the Third Quarter of Fiscal 2026, Micron Investor Relations, published 2026-06-24, https://investors.micron.com/news-releases/news-release-details/micron-technology-inc-reports-record-results-third-quarter
[^S159]: Micron in High-Volume Production of HBM4 Designed for NVIDIA Vera Rubin, PCIe Gen6 SSD and SOCAMM2, Micron Investor Relations, published 2026-03-16, https://investors.micron.com/news-releases/news-release-details/micron-high-volume-production-hbm4-designed-nvidia-vera-rubin
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S277]: Gap between SK, Samsung in HBM market share narrows to single digits (Counterpoint data), The Korea Times, published 2026-12-13, https://www.koreatimes.co.kr/business/tech-science/20261213/gap-between-sk-samsung-in-hbm-market-share-narrows-to-single-digits
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S310]: AI Server Demand Sustains Memory Contract Price Increases in 4Q26, While Consumer-Side Pressure Persists, TrendForce, published 2026-09-30, https://www.trendforce.com/presscenter/news/20260930-13258.html
[^S312]: Rapid Contract Price Surge Drives 1Q26 DRAM Industry Up 81% QoQ, TrendForce, published 2026-06-01, https://www.trendforce.com/presscenter/news/20260601-13070.html
[^S316]: JEDEC Previews Next-Generation DDR6 DRAM, JEDEC, published 2026-11-18, https://www.jedec.org/news/pressreleases/jedec%C2%AE-previews-next-generation-ddr6-dram-higher-performance-greater-capacity
[^S317]: JEDEC Releases New LPDDR6 Standard to Enhance Mobile and AI Memory Performance, JEDEC, published 2025-07-09, https://www.jedec.org/news/pressreleases/jedec%C2%AE-releases-new-lpddr6-standard-enhance-mobile-and-ai-memory-performance
[^S319]: Scaling Memory Bandwidth on AMD EPYC 9006 Server CPUs (white paper), AMD, dated 2026-11-09 (PDF creation date), https://www.amd.com/content/dam/amd/en/documents/epyc-technical-docs/white-papers/scaling-memory-bandwidth-on-amd-epyc-9006-server-cpus.pdf
[^S322]: SK hynix Begins Mass Production of 192GB SOCAMM2, SK hynix via PR Newswire APAC, published 2026-04-20, https://en.prnasia.com/releases/global/sk-hynix-begins-mass-production-of-192gb-socamm2-setting-a-new-standard-for-ai-server-memory-performance--529653.shtml
[^S324]: NVIDIA Cuts Vera CPU Memory Configuration, Highlighting Persistent LPDRAM Supply Constraints, TrendForce, published 2026-06-10, https://www.trendforce.com/presscenter/news/20260610-13090.html
[^S326]: Samsung Expects AI Servers to Lead LPDDR6 Adoption in 2027 as High Costs Slow Mobile Transition, TrendForce News, published 2026-12-17, https://www.trendforce.com/news/2026/12/17/news-samsung-expects-ai-servers-to-lead-lpddr6-adoption-in-2027-as-high-costs-slow-mobile-transition
[^S327]: JEDEC Publishes GDDR7 Graphics Memory Standard, JEDEC, published 2024-03-05, https://www.jedec.org/news/pressreleases/jedec-publishes-gddr7-graphics-memory-standard
[^S331]: Micron Reportedly Rules Out 4F² DRAM Scaling, Backs 6F² and 3D DRAM in Next-Gen Memory Roadmap, TrendForce News, published 2026-10-22, https://www.trendforce.com/news/2026/10/22/news-micron-reportedly-rules-out-4f%C2%B2-dram-scaling-backs-6f%C2%B2-and-3d-dram-in-next-gen-memory-roadmap/
[^S337]: CXMT Accelerates 4F² DRAM Push, Eyes Year-End Server DDR5 RDIMM Launch, TrendForce News, published 2026-10-12, https://www.trendforce.com/news/2026/10/12/news-cxmt-accelerates-4f%C2%B2-dram-push-eyes-year-end-server-ddr5-rdimm-launch/
