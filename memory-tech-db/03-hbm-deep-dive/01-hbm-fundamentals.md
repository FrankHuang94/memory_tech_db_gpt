# HBM Fundamentals: Base Die, DRAM Stacks, TSVs, And Bandwidth Per Watt

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- HBM gains bandwidth from width and proximity. HBM4's published baseline is 2,048 data signals at up to 8 Gb/s, or 2 TB/s per stack; vendor HBM4E parts run the same width at 14–16 Gb/s.[^S340][^S344][^S282]
- Stack height sets capacity and leaves bandwidth unchanged. That is why customers short of supply moved toward 8-high HBM4E in late 2026: the same DRAM dies make 50% more cubes, each with full bandwidth.[^S345]
- The base die has become a logic product. Samsung uses a 4nm process and SK hynix a 12nm process for HBM4E, and NVIDIA's NVHBM moves the memory controller into it.[^S344][^S282][^S352]
- HBM is expensive in wafers. For the same bits, Micron estimates HBM3E needs about three times the wafers of standard DRAM, HBM4E near four times and HBM5 more than five.[^S271]
- Platform specifications sit below vendor headline speeds. NVIDIA's revised Rubin figure of 19.2 TB/s across eight HBM4 stacks implies about 9.4 Gb/s per pin, while suppliers advertise 11 Gb/s or more.[^S351]

High Bandwidth Memory is a packaging-defined DRAM architecture. It shares cell technology with commodity DIMM memory and little else in how it is built or attached. A DDR5 or LPDDR device is optimized around a board-level channel, a memory controller on the host SoC, and comparatively narrow high-speed electrical links. HBM instead stacks DRAM dies vertically, connects them with through-silicon vias, lands the stack on a base die, and places the memory beside an accelerator on an interposer or advanced package. The result is a very wide, relatively short, low-swing interface that trades packaging complexity for enormous aggregate bandwidth and better energy per transferred bit.[^S048][^S049][^S050]

The architectural premise has stayed consistent from HBM1 through HBM4E. The memory stack supplies many parallel wires close to the compute die; the accelerator consumes that bandwidth for tensor math, graph traversal, sparse expert routing, vector databases, and other workloads where arithmetic units stall if memory cannot feed them. NVIDIA's March 18, 2024 Blackwell announcement framed the platform around trillion-parameter-scale AI and rack-scale systems, and the GB200 NVL72 description explicitly combined 72 Blackwell GPUs, 36 Grace CPUs, liquid cooling, NVLink, and 30 TB of fast memory.[^S058] That system context explains why HBM is priced, allocated, and designed more like a platform-enabling component than a commodity DRAM SKU.

```mermaid
flowchart TB
    subgraph Stack["HBM stack"]
        D7["Top DRAM die"]
        D6["DRAM die"]
        D5["DRAM die"]
        D4["DRAM die"]
        D3["DRAM die"]
        D2["DRAM die"]
        D1["Bottom DRAM die"]
        TSV["TSV columns and microbumps"]
        Base["Base die: command, repair, PHY, power routing<br/>custom HBM4E adds memory controller"]
        D7 --> TSV
        D6 --> TSV
        D5 --> TSV
        D4 --> TSV
        D3 --> TSV
        D2 --> TSV
        D1 --> TSV
        TSV --> Base
    end
    Base --> Interposer["Silicon interposer / bridge routing"]
    Interposer --> Logic["GPU, TPU, ASIC, or custom accelerator"]
    Logic --> Package["Organic substrate and system board"]
```

## Stack Anatomy

An HBM package contains multiple DRAM core dies, a base die, thousands of vertical connections, and a package interface that escapes the stack to the accelerator. The DRAM dies hold the memory arrays and local peripheral circuits. The base die performs command and address distribution, repair handling, physical-interface functions, power delivery routing and thermal and mechanical interface work. In HBM4-era devices it is also the customization boundary between memory supplier and accelerator customer. Micron illustrates the shift: its HBM4 pairs 1-beta core dies with an in-house base die, while HBM4E uses 1-gamma core dies and a base die from an outside logic foundry.[^S158][^S353][^S271]

The stack connects internally through TSVs, vertical conductors etched through thinned silicon. TSVs give HBM its short vertical path and high I/O density, but they also create die-area keep-out zones, stress concerns, via-fill yield risk, and thermal design constraints.[^S049][^S052] Those costs are acceptable only because the interface width is far larger than conventional graphics memory. HBM1 through HBM3E used 1,024-bit stack interfaces.[^S048][^S341] HBM4 doubled that to 2,048 bits, with JEDEC's April 2025 standard supporting up to 8 Gb/s per pin and 2 TB/s per stack.[^S340]

The die count is usually described as high, such as 8-high, 12-high, or 16-high. A 12-high stack does not merely add four dies over an 8-high stack. It tightens the mechanical window for warpage, mold flow, microbump coplanarity, wafer thinning, thermal resistance, and known-good-die economics. The whole cube also has to fit a height limit, raised from 720 µm to 775 µm for HBM4, which matches the thickness of the logic wafer beside it. SK hynix's 16-high HBM4 thins core dies to about 50 µm and halves the gap between them compared with 12-high.[^S336]

Height is a commercial choice as much as a mechanical one. Micron ships 36 GB 12-high HBM4 for NVIDIA Vera Rubin and has sampled 48 GB 16-high parts.[^S159] SK hynix's first mass-produced HBM4E is an 8-high 32 GB cube, because customers wanted more cubes from a constrained supply.[^S282] The table uses JEDEC die densities to show the trade.

| Stack | Die density | Capacity | Dies per GB, relative to 24 Gb | Bandwidth at a given pin rate |
|---|---:|---:|---:|---|
| 8-high HBM4 | 24 Gb | 24 GB | 1.00 | Set by 2,048-bit interface |
| 12-high HBM4 | 24 Gb | 36 GB | 1.00 | Same |
| 8-high HBM4E | 32 Gb | 32 GB | 0.75 | Same |
| 12-high HBM4E | 32 Gb | 48 GB | 0.75 | Same |
| 16-high HBM4E | 32 Gb | 64 GB | 0.75 | Same |

## Why Wide And Slow Beats Narrow And Fast

HBM's core power advantage comes from moving bits across many short wires instead of a smaller number of long, high-speed board traces. A conventional GDDR path pushes very high per-pin rates across package and board channels. HBM widens the bus, lowers the distance, keeps the memory close to the compute die, and reduces the energy spent charging and discharging long interconnects. The design is not automatically cheaper or easier; it is simply better matched to workloads where bandwidth and energy per bit dominate the system cost curve.

The useful mental model is a toll road with many lanes close to the destination. Commodity memory increases speed by driving individual lanes harder and by adding channels at the board or module level. HBM increases the lane count inside the package. That is why HBM can deliver terabytes per second per stack while using pin speeds that may look modest beside GDDR marketing numbers. The interface is physically large and package-bound, so the accelerator floorplan must reserve significant edge length, routing resources, power delivery, and thermal headroom for memory attach.

This is also why HBM adoption is lumpy. CPUs that need capacity and low cost still prefer DDR/CXL memory pools. Consumer GPUs often prefer GDDR because package cost and substrate yield matter more than maximum bandwidth per watt. AI accelerators, HPC GPUs, high-end networking ASICs, and certain custom inference parts choose HBM because the economic bottleneck is not the memory chip alone; it is the value of keeping expensive matrix engines busy. If an expensive accelerator loses utilization because memory bandwidth is short, the package premium can be rational.

| Attribute | DDR5 RDIMM / CXL memory | GDDR-class graphics memory | HBM-class stack |
|---|---|---|---|
| Physical placement | Board/module level | Board or package edge around GPU | In-package beside logic |
| Main optimization | Capacity, serviceability, cost per GB | Graphics bandwidth at lower package cost | Bandwidth density and energy per bit |
| Interface strategy | Multiple channels, DIMM/CXL topology | Narrower links at high per-pin rates | Very wide stack interface, short routes |
| Typical bottleneck | Latency, NUMA, CXL overhead, channel count | Board routing, power, signal integrity | Interposer/package capacity, stack yield |
| Best workload fit | CPU memory expansion, databases, virtualization | Gaming graphics, workstation graphics | AI training/inference, HPC, networking ASICs |

## Channels, Banks, And Scheduling

The physical width of HBM does not mean every workload automatically sees peak bandwidth. Inside a stack, HBM is divided into channels and banks, and those resources have timing limits just as commodity DRAM does. HBM3 organizes a 1,024-bit stack as 16 channels with two pseudo channels each, twice the channel count of HBM2, and HBM4 doubles that again to 32 channels.[^S341][^S340] The channelization is useful because accelerators can distribute independent memory requests across many internal resources, but it creates a software and hardware scheduling problem. A kernel with poor locality, bank conflicts, or unbalanced access across stacks may leave bandwidth idle even while the headline stack specification looks ample.

AI workloads expose this issue differently across phases. Dense matrix multiplication tends to stream large tensors and can approach high utilization if tiling, prefetching, and data layout are tuned. Attention, mixture-of-experts routing, embedding lookups, graph operations, and retrieval-augmented inference can create more irregular access patterns. The HBM system then depends on the accelerator's memory controllers, on-package routing, cache hierarchy, compiler tiling, and collective communication strategy. This is why accelerator vendors discuss HBM in the same breath as tensor cores, NVLink, cache, and rack-scale topology rather than as an isolated memory part.[^S058]

Refresh and retention remain real DRAM constraints. HBM still stores charge in DRAM cells, so rows must be refreshed, repaired, and protected against retention failures. As stack height rises and thermals become more challenging, retention distribution can interact with temperature gradients through the stack. A high-temperature upper die, an aggressive workload phase, or a liquid-cooling transient can change the available guardband. Vendors mitigate this through process control, redundancy, error management, thermal monitoring, binning, and customer-specific qualification. Public product announcements usually emphasize bandwidth and capacity, but buyers care about the long tail of retention, RAS, and field reliability because AI clusters run expensive jobs for long periods.

Stack-level load balancing is also a package-design question. An accelerator with six or eight HBM stacks must place controllers and physical interfaces around the logic die, then route each interface through the interposer to a corresponding stack. If a model shard, tensor-parallel partition, or inference batch maps unevenly across stacks, the effective bandwidth is governed by the hottest stack rather than the average. For that reason, HBM capacity, bandwidth, stack count, cache size, and software partitioning form one design surface. A next-generation stack that raises bandwidth by 20-40% may not improve time-to-token if the platform is limited by inter-GPU communication, host memory staging, collective synchronization, or poorly balanced expert routing. For investors the relevant measure is sustained useful bandwidth at the platform level, which can differ widely from the per-stack figure.

## Bandwidth-Per-Watt Evolution

The public HBM progression can be read as a compounding bandwidth-per-watt story. HBM1 established the stack concept. HBM2 increased speed, capacity, and channelization. HBM2E pushed mature 2.5D GPUs and accelerators. HBM3 and HBM3E turned HBM into the default memory tier for AI accelerators. HBM4 then widened the stack interface and moved the base die to logic processes, and HBM4E raised pin speed on the same width.[^S048][^S340][^S344]

The numbers show the slope. HBM1 ran at 1 GT/s per pin and about 128 GB/s per stack.[^S048] HBM2 reached 256 GB/s in 2016, HBM3 819 GB/s in 2022, and HBM3E parts exceed 1.2 TB/s.[^S343][^S341][^S161] The HBM4 standard starts at 2 TB/s, and shipping parts are specified above it: more than 2.8 TB/s from Micron and up to 3.3 TB/s from Samsung.[^S340][^S159][^S152] Samsung rates HBM4E at up to 3.6 TB/s, and a 2,048-bit interface at SK hynix's 16 Gb/s works out to about 4.1 TB/s.[^S344][^S282]

```mermaid
xychart-beta
    title "HBM Stack Bandwidth Progression"
    x-axis ["HBM1", "HBM2", "HBM3", "HBM3E", "HBM4 JEDEC", "HBM4 vendor", "HBM4E Samsung"]
    y-axis "GB/s per stack" 0 --> 4000
    bar [128, 256, 819, 1200, 2000, 3300, 3600]
```

Power is more difficult to normalize from public disclosures because vendors compare different stack heights, process nodes, voltages, interface rates, and system configurations. Still, the direction is clear. Samsung claimed 40% better power efficiency for HBM4 than HBM3E, from low-voltage TSV signaling and power-distribution changes, and a further 16% for HBM4E.[^S152][^S344] Micron claimed more than 20% better power efficiency for HBM4 than its HBM3E at the same 36 GB 12-high configuration.[^S159] SK hynix claimed more than 20% for HBM4E over HBM4.[^S282] These are vendor claims on different baselines and cannot be ranked against each other.

Efficiency gains have not reduced total power. Samsung says HBM power keeps rising because bandwidth grows faster than energy per bit falls, and gives that as the reason it moved the base die to an advanced logic process.[^S358] A platform owner therefore sees better picojoules per bit and a larger memory share of the package power budget at the same time.

## Base Die As Strategic Boundary

The base die is where control of the HBM subsystem is now contested. Earlier generations built it on a DRAM process as the interface and routing layer under a standardized stack. At HBM4 the interface doubled, the PHY became harder, and Samsung and SK hynix moved to logic processes.[^S358][^S353] A logic base die can absorb customization while the DRAM core dies stay common across customers.

The clearest example is the memory controller. It has traditionally occupied accelerator silicon. NVIDIA's NVHBM, announced in August 2026, places NVIDIA's controller in the HBM base die and claims up to 30% more bandwidth, 15% lower HBM power and up to 25% more accelerator compute area than standard HBM4E.[^S352] Samsung estimates that controllers take 5–10% of an accelerator's area.[^S358] UCIe 4.0, released in November 2026, standardizes an open on-package link, UCIe.mem, between a compute die and a memory logic die.[^S363]

That boundary has three implications. First, foundry relationships matter. A base die can be built in a logic process with different economics, design rules, and IP blocks than the DRAM dies above it. Second, co-design becomes stickier. If an accelerator company shapes a custom base die for routing, power, latency, RAS, or test hooks, HBM sourcing can become more platform-specific than commodity procurement. Third, margins can improve for whoever controls the base-die architecture. Micron expects custom HBM to be a higher-margin business.[^S271] If the platform owner defines the design and several memory vendors build it, part of that value moves to the platform owner.

The base die also complicates second sourcing. JEDEC standardization defines interoperability boundaries, but a customer-customized HBM4E base die may tie memory stacks more closely to a specific accelerator floorplan, package substrate, thermal envelope, firmware model, and qualification flow. HBM4E is the generation at which standardized and semi-custom HBM separate. Foundry choices, custom programs and pricing are covered in [06-hbm4e-custom-hbm-base-die.md](06-hbm4e-custom-hbm-base-die.md), and customer platforms in [05-hbm-customer-ecosystem.md](05-hbm-customer-ecosystem.md).

## TSV, Microbump, And Stack Yield Economics

HBM manufacturing stacks yield risks from both wafer fabrication and assembly. Each DRAM die must meet array, speed, leakage, repair, and thermal criteria. Each stack adds many die-to-die joins. Each TSV field must maintain electrical continuity and isolation. Each microbump layer must align and connect without shorts or opens. Each finished cube must pass speed, retention, thermal, and package-level tests. A stack made from many good dies can still fail because one interconnect layer, one via farm, one mold interface, or one thermal path is marginal.

This is why known-good-die discipline is central. The memory supplier cannot economically stack random dies and hope the final cube passes. Dies are binned, repaired, and tracked before stacking; assembly flows are tuned to preserve yield; and final package test screens out latent failures. The whole process creates a steep learning curve. A new DRAM node, new stack height, new base die, or new underfill/molding flow can each disturb yield. HBM supply therefore expands more slowly than wafer starts alone would suggest.

The cost shows up as a trade ratio, the number of wafers needed for HBM relative to standard DRAM for the same bits. Micron puts it at about 3:1 for HBM3E, near 4:1 for HBM4E and above 5:1 for HBM5, because each generation uses larger dies and longer front-end and packaging flows.[^S271] TrendForce estimates that HBM will take about 30% of DRAM wafer input in 2027 for roughly 13% of bits.[^S297] This is the physical link between AI accelerator demand and the price of ordinary server, PC and phone memory.

Bonding method is part of the same yield problem. SK hynix's Advanced MR-MUF places all dies, joins them in a single reflow step and fills the gaps with molded underfill.[^S003][^S336] Samsung uses thermocompression bonding with a non-conductive film.[^S347] Hybrid bonding, which removes the bumps, remains the expected route for 20-high stacks, but SK hynix said in August 2026 that it will not be ready for HBM4E.[^S336] The recipes are proprietary, and vendors compete on this thermal-mechanical know-how as much as on DRAM array scaling.

Thermals are not a side issue. HBM sits beside high-power logic on packages that may be liquid-cooled at the system level. The stack's upper dies can be thermally disadvantaged, and TSV/microbump fields alter heat flow. A TSV-aware 2025 research paper argued that dense TSV via farms may block lateral heat spreading and worsen hotspots in thinned silicon, even while vertical TSVs conduct heat along their axis.[^S052] For HBM, that means electrical bandwidth, stack height, and cooling design have to be co-optimized. Both Korean suppliers now treat the die-to-die PHY as the hotspot: Samsung routes heat out through its Heat Path Block, and SK hynix's iHBM places cooling elements at the PHY.[^S062][^S061]

## HBM And The Interposer Bottleneck

HBM does not work by itself. A stack needs a high-density route into the accelerator. Most leading AI packages use silicon interposers, advanced wafer-level packaging, or bridge-like technologies to achieve enough routing density between the accelerator and multiple HBM stacks.[^S050][^S057] The interposer/package problem is why HBM shortages are not simply memory-wafer shortages. A vendor can have DRAM wafers but still be constrained by TSV stacking, advanced packaging, substrates, test capacity, or customer qualification slots.

The number of stacks per accelerator drives the rest of the system. Four stacks might be enough for a midrange accelerator or networking ASIC. Six or eight stacks are common in high-end AI GPUs and custom accelerators. More stacks increase package area, interposer reticle pressure, power distribution complexity, thermal load, substrate escape routing, and assembly cycle time. Higher per-stack bandwidth can sometimes reduce stack count, but model capacity and batch-size requirements often push in the opposite direction: customers want more bandwidth and more capacity.

This is why HBM4's 2,048-bit interface is a double-edged improvement. It increases per-stack bandwidth, but it also consumes more logic-die edge and package routing resources. JEDEC's SPHBM4 standard, published as JESD330-4 on July 13, 2026, addresses that pressure. It keeps HBM4's DRAM layers, uses 512 data signals with 4:1 serialization, and allows mounting on organic substrates with a longer channel to the processor.[^S283] It is not a low-cost GDDR replacement, because the TSV stack remains. It gives designers a way around silicon-interposer supply when they can accept serialization.

## Reliability And Qualification

HBM qualification is platform qualification. The memory stack must satisfy JEDEC-level functional requirements, but the final customer also cares about package warpage, thermal cycling, liquid-cooling compatibility, RAS behavior, retention under accelerator thermal transients, in-field repair policy, firmware visibility, and supply continuity. A hyperscaler buying AI systems is exposed to the interaction among GPU stepping, HBM vendor, interposer technology, substrate supplier, OSAT flow, rack cooling, and cluster software. That is far more coupled than buying DDR DIMMs into a standardized server platform.

The customer qualification cycle explains why HBM market share can change slower than simple spec comparisons imply. A vendor can publish a higher stack bandwidth number, but accelerator customers still need validation boards, signal-integrity characterization, thermal-mechanical data, firmware hooks, error behavior, and volume ramp confidence. SK hynix's HBM4 is a case in point: development was completed in September 2025, and commercial shipments to major customers began in 2Q26, with full-scale volume from 3Q26.[^S347][^S269] HBM is sold into named platforms because named platforms absorb the qualification cost. The platform can also move: NVIDIA cut Rubin's published HBM4 bandwidth from 22 TB/s to 19.2 TB/s per GPU in September 2026, a level more parts can meet.[^S351]

Once several suppliers do qualify, share can move quickly. SK hynix held 56% of HBM revenue in 3Q25 when Samsung was still struggling to qualify HBM3E at NVIDIA; a year later, with all three shipping HBM4, it held 44%, Samsung 35% and Micron 21%.[^S277]

Reliability requirements are also rising because AI clusters use HBM as part of long-running training and inference infrastructure. NVIDIA's Blackwell release highlighted a RAS engine for reliability, availability, and serviceability at the GPU level.[^S058] HBM vendors have analogous pressure: memory errors, thermal degradation, or package failures can translate into cluster downtime. For large model training, silent data corruption is unacceptable; for inference services, failure rates affect fleet economics. The system therefore rewards memory vendors with credible process control, field data, and customer-specific support.

## Competitive Meaning

HBM converts memory from a commodity capacity input into a scarce accelerator subsystem. The supplier sells bandwidth density, validated stack height, thermal performance, base-die capability, packaging yield, customer co-design, and delivery assurance along with the gigabytes.

Scarcity value and profitability are separate questions. In 2026 conventional DRAM prices rose so far that HBM became the smaller profit contributor: a brokerage estimate puts it at 8.4% of SK hynix's 2026 operating profit, against 37.3% in 2025.[^S360] HBM's importance in that year lay in absorbing wafers, which tightened everything else, and in securing long contracts. TrendForce's forecast of $3.00–5.50 per gigabit for HBM4 in 2027, up from $2.05, would restore part of the direct margin.[^S297]

For semicap analysis, HBM demand pulls on a specific toolchain: advanced DRAM lithography and etch, TSV etch/fill, wafer thinning, temporary bonding/debonding, microbump or hybrid-bonding equipment, mold and underfill materials, high-density inspection, thermal metrology, package substrates, probe cards, and high-speed test. The bottleneck can move by year. In one period it is DRAM wafer allocation. In another it is CoWoS-like interposer capacity. In another it is high-end testers or known-good-die screening. The correct model is a linked supply chain with multiple serial constraints.

The rest of the HBM deep dive builds from this architecture. [02-hbm-generations.md](02-hbm-generations.md) turns the bandwidth and capacity history into a generation-by-generation table. [03-hbm-vendor-roadmaps.md](03-hbm-vendor-roadmaps.md) maps how SK hynix, Samsung, and Micron are adding fabs, TSV/packaging lines, and HBM4/HBM4E capacity. [04-hbm-key-tech-patents-ip.md](04-hbm-key-tech-patents-ip.md) follows the IP around TSV, base-die, thermal, and bonding structures. [05-hbm-customer-ecosystem.md](05-hbm-customer-ecosystem.md) covers NVIDIA, AMD, Google, and other platforms. [06-hbm4e-custom-hbm-base-die.md](06-hbm4e-custom-hbm-base-die.md) covers HBM4E, custom HBM and base-die control. HBM is the memory product in which DRAM process technology, advanced packaging, logic foundry and customer platform design meet in one bill of materials.

## Sources

[^S003]: SK hynix completes development of next-gen HBM4, Tom's Hardware, published 2025-09-12, https://www.tomshardware.com/pc-components/dram/sk-hynix-completes-development-of-hbm4-2-048-bit-interface-and-10-gt-s-speeds-promised
[^S048]: High Bandwidth Memory overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/High_Bandwidth_Memory
[^S049]: Through-silicon via overview, Wikipedia, crawled 2025-05, no stable page publish date listed, https://en.wikipedia.org/wiki/Through-silicon_via
[^S050]: 2.5D integrated circuit overview, Wikipedia, crawled 2026-03, no stable page publish date listed, https://en.wikipedia.org/wiki/2.5D_integrated_circuit
[^S052]: Through Silicon Via Aware Design Planning for Thermally Efficient 3-D Integrated Circuits, arXiv, published 2025-07-19, https://arxiv.org/abs/2508.13160
[^S057]: TSMC says panel packaging won't replace CoWoS anytime soon for the largest future AI processors, Tom's Hardware, published 2026-06-16, https://www.tomshardware.com/tech-industry/semiconductors/tsmc-says-panel-packaging-wont-replace-cowos-anytime-soon-for-the-largest-future-ai-processors-wafer-level-tech-can-scale-to-58-massive-dies-in-one-package
[^S058]: NVIDIA Blackwell Platform Arrives to Power a New Era of Computing, NVIDIA Newsroom, published 2024-03-18, https://nvidianews.nvidia.com/news/nvidia-blackwell-platform-arrives-to-power-a-new-era-of-computing
[^S061]: SK hynix unveils iHBM thermal architecture for future HBM5 accelerators, Tom's Hardware, published 2026-05-26, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-unveils-ihbm-thermal-architecture-that-cools-ai-memory-at-the-source-integrated-cooling-elements-inside-hbm-interface-cut-thermal-resistance-by-30-percent-target-next-gen-hbm5-accelerators-and-dense-ai-data-centers
[^S062]: Samsung shows first HBM5 mockup with Heat Path Block cooling, Tom's Hardware, published 2026-06-03, https://www.tomshardware.com/tech-industry/semiconductors/samsung-shows-first-hbm5-mockup-at-computex-with-heat-path-block-cooling
[^S152]: Samsung Electronics begins mass production and shipment of HBM4, Samsung Newsroom Korea, published 2026-02-12, https://news.samsung.com/kr/%EC%82%BC%EC%84%B1%EC%A0%84%EC%9E%90-%EC%84%B8%EA%B3%84-%EC%B5%9C%EC%B4%88-%EC%97%85%EA%B3%84-%EC%B5%9C%EA%B3%A0-%EC%84%B1%EB%8A%A5%EC%9D%98-hbm4-%EC%96%91%EC%82%B0-%EC%B6%9C%ED%95%98
[^S158]: Micron Technology, Inc. Reports Record Results for the Third Quarter of Fiscal 2026, Micron Investor Relations, published 2026-06-24, https://investors.micron.com/news-releases/news-release-details/micron-technology-inc-reports-record-results-third-quarter
[^S159]: Micron in High-Volume Production of HBM4 Designed for NVIDIA Vera Rubin, PCIe Gen6 SSD and SOCAMM2, Micron Investor Relations, published 2026-03-16, https://investors.micron.com/news-releases/news-release-details/micron-high-volume-production-hbm4-designed-nvidia-vera-rubin
[^S161]: HBM3E product page, Micron Technology, Accessed 2026-07-06, no stable page publish date listed, https://www.micron.com/products/memory/hbm/hbm3e
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S277]: Gap between SK, Samsung in HBM market share narrows to single digits (Counterpoint data), The Korea Times, published 2026-12-13, https://www.koreatimes.co.kr/business/tech-science/20261213/gap-between-sk-samsung-in-hbm-market-share-narrows-to-single-digits
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S283]: New JEDEC SPHBM4 Standard Enables HBM4-Class Bandwidth on Organic Substrates, JEDEC via Business Wire/Yahoo Finance, published 2026-07-13, https://finance.yahoo.com/technology/ai/articles/jedec-sphbm4-standard-enables-hbm4-150000348.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S340]: JEDEC and Industry Leaders Collaborate to Release JESD270-4 HBM4 Standard, JEDEC, published 2025-04-16, https://www.jedec.org/news/pressreleases/jedec%C2%AE-and-industry-leaders-collaborate-release-jesd270-4-hbm4-standard-advancing
[^S341]: JEDEC Publishes HBM3 Update to High Bandwidth Memory (HBM) Standard, JEDEC, published 2022-01-27, https://www.jedec.org/news/pressreleases/jedec-publishes-hbm3-update-high-bandwidth-memory-hbm-standard
[^S343]: JEDEC Updates Groundbreaking High Bandwidth Memory (HBM) Standard (JESD235A), JEDEC, published 2016-01-12, https://www.jedec.org/news/pressreleases/jedec-updates-groundbreaking-high-bandwidth-memory-hbm-standard
[^S344]: Samsung Electronics Begins Shipment of Industry-First HBM4E Samples, Samsung Global Newsroom, published 2026-05-29, https://news.samsung.com/global/samsung-electronics-begins-shipment-of-industry-first-hbm4e-samples
[^S345]: SK hynix Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-28, https://www.fool.com/earnings/call-transcripts/2026/10/28/sk-hynix-skhy-q3-2026-earnings-call-transcript/
[^S347]: SK hynix Hits HBM4E Mass Production Milestone, Betting on 8-High over 12-High as NVIDIA Demand Reportedly Shifts, TrendForce News, published 2026-12-28, https://www.trendforce.com/news/2026/12/28/news-sk-hynix-hits-hbm4e-mass-production-milestone-betting-on-8-high-over-12-high-as-nvidia-demand-reportedly-shifts/
[^S351]: NVIDIA's Memory Shake-Up: Rubin Ultra Rethinks 12-Hi HBM4E for 8-Hi HBM4, Rubin GPU Bandwidth Cut 13%, TrendForce News, published 2026-10-27, https://www.trendforce.com/news/2026/10/27/news-nvidias-memory-shake-up-rubin-ultra-rethinks-12-hi-hbm4e-for-8-hi-hbm4-rubin-gpu-bandwidth-cut-13/
[^S352]: NVIDIA NVLink Fusion Expands With NVHBM Custom High-Bandwidth Memory, NVIDIA Blog, published 2026-08-26, https://blogs.nvidia.com/blog/nvlink-fusion-nvhbm/
[^S353]: NVIDIA's NVHBM Reshapes Base Die Strategies: How Micron, Samsung Are Bringing TSMC Into the Fold, TrendForce News, published 2026-10-09, https://www.trendforce.com/news/2026/10/09/news-nvidias-nvhbm-reshapes-memory-makers-base-die-strategies-as-micron-samsung-turn-to-external-foundries/
[^S358]: Hot Chips 2026: Samsung reveals a three-phase HBM roadmap that puts logic and compute inside memory, Tom's Hardware, published 2026-09-01, https://www.tomshardware.com/tech-industry/semiconductors/hot-chips-2026-samsung-reveals-a-three-phase-hbm-roadmap-that-puts-logic-and-compute-inside-memory-zhbm-ultimately-stacks-dram-directly-on-top-of-the-processor
[^S360]: HBM Profit Share at Samsung, SK hynix Reportedly to Fall Below 10% in 2026: Will 2027 Mark a Turning Point?, TrendForce News, published 2026-12-22, https://www.trendforce.com/news/2026/12/22/news-hbm-profit-share-at-samsung-and-sk-hynix-reportedly-to-fall-below-10-in-2026-will-2027-mark-a-turning-point
[^S363]: UCIe Consortium Advances from Chiplet Connectivity to System-Level Integration with UCIe 4.0 Specification, UCIe Consortium via Business Wire/Yahoo Finance, published 2026-11-12, https://finance.yahoo.com/technology/articles/ucie-consortium-advances-chiplet-connectivity-130000549.html
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
