# CXL Memory Pooling: Coherent Capacity, Disaggregation, And Deployment Economics

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- **Expansion is in production; pooling is not.** Meta has deployed single-host CXL 2.0 expansion in infrastructure with millions of servers, and Azure's Mv4 with CXL entered private preview in November 2026. The one named pooling service, Alibaba Cloud's PolarDB on a CXL 2.0 switch, is still in limited release.[^S412][^S432]
- **The specification is about two generations ahead of certified hardware.** CXL 4.0 runs at 128 GT/s, yet the CXL Consortium's Integrators List on 12 December 2026 held no product at CXL 3.x or faster than 32 GT/s, and no switch of any version.[^S412]
- **DDR4 reuse is the workload that pays.** Meta puts recycled DDR4 behind CXL at 0.13x the cost per GB of local DRAM. Penguin and HPE have announced cards for the same purpose, with HPE's available from July 2027.[^S432][^S412]
- **Cheaper DRAM is now the main economic risk.** The spot price of a 32 GB DDR5 RDIMM fell about 38% from an autumn peak near $2,200 to just over $1,300 on 7 December, and TrendForce's base case has conventional DRAM contract prices falling from 1Q28, soon after second-generation controllers are due to ramp.[^S440][^S294][^S412]
- **Vendor supply is concentrating.** Marvell closed its XConn acquisition on 10 February 2026 and guides to $100 million of XConn revenue in fiscal 2028. Samsung's CXL 3.x module has slipped, and none of the three large memory makers has dated one.[^S433][^S436][^S412]

Compute Express Link is the leading open coherent interconnect for server memory expansion and pooling. It is a protocol stack over PCIe physical and electrical layers, not a memory technology, and it lets processors and devices access memory coherently through CXL.io, CXL.cache and CXL.mem.[^S105] CXL matters to memory analysis because it can turn stranded or retired DRAM into usable capacity, reduce overprovisioning, and create controller and switch revenue, even though it does not match local DRAM or HBM on latency or bandwidth.

```mermaid
flowchart TB
    CPU1["Host CPU A"] --> CXL["CXL switch or multi-host controller<br/>scarce, mostly sampling in 2026"]
    CPU2["Host CPU B"] --> CXL
    CPU1 --> Local["Direct-attached expander<br/>in production"]
    CXL --> Type3A["Type-3 memory pool<br/>DDR4 / DDR5"]
    CXL --> Type3B["Type-3 hybrid module<br/>DRAM + SSD or XL-FLASH"]
    CXL -.-> Accel["Type-2 accelerator<br/>local HBM/GDDR + coherency"]
    OS["OS / runtime page placement"] --> CPU1
    OS --> CPU2
```

## Why CXL Exists

The conventional server memory model is rigid. Each CPU socket has local memory channels, and capacity sits in DIMMs tied to that server. A workload that needs more memory forces a larger configuration, and one that needs less leaves capacity stranded. CXL attaches memory through an expansion device or shares it through a pool, so capacity can follow demand.[^S105][^S106]

Meta's Vistara program is the best-documented case. Its ISCA 2026 paper reports that 43.7% of Meta's servers are bound by memory capacity before any other resource. Memory lasts longer than the servers that hold it, so retired machines leave usable DDR4 behind.[^S432] Meta designed its own CXL 2.0 Type-3 ASIC because commercial expanders bundled new DRAM with the controller and often omitted DDR4 support.[^S432] Each production server pairs 768 GB of local DDR5-6400 with 256 GB of recycled DDR4-2400 behind CXL, for 1 TB in total, and software migrates colder pages to the slower tier.[^S104][^S432]

CXL does not make old DDR4 as fast as local DDR5. It makes old capacity useful enough that the fleet can avoid buying some new DRAM. The same logic applies beyond recycled memory, wherever workloads have cold pages, bursty footprints, or capacity needs that exceed local channels.

## Protocol And Device Model

CXL.io handles discovery, configuration, interrupts, DMA, and register I/O. CXL.cache lets devices coherently access and cache host memory. CXL.mem lets the host CPU access device-attached memory with load/store semantics.[^S105] Type-3 devices use CXL.io and CXL.mem to expose memory; Type-2 devices are accelerators with local memory that can also use CXL.cache; Type-1 devices are cache-coherent devices without local memory.[^S105]

CXL 2.0 added switching and pooling. CXL 3.0 moved to a PCIe 6.0 physical interface and added fabric capabilities, multi-level switching, peer-to-peer DMA, and memory sharing.[^S105][^S106] CXL 4.0 doubled the maximum rate from 64 to 128 GT/s to match PCIe 7.0.[^S412] Hardware is well behind. A Micron technical director told SNIA's 2026 developer conference that the specification is "further ahead of implementations than anything I've ever seen."[^S412]

| Layer | CXL 2.0 (PCIe 5.0) | CXL 3.x (PCIe 6.0) |
|---|---|---|
| Server CPUs | Intel Xeon 6, AMD EPYC 9005 on sale | AMD EPYC 9006 (CXL 3.1) generally available since November 2026; Intel Xeon 7 (CXL 3.0) due 2027 |
| Expander controllers | Marvell Structera X 2404/2504 shipping to hyperscalers | Marvell X 3406/3506 to sample 1Q27; Astera Leo 2 sampling, volume mid-2027; Montage MXC in trial production |
| Switches | Marvell (ex-XConn) Structera S 20256 in production | Structera S 30260 due to sample 3Q26, not confirmed; Panmnesia Fusion Switch pre-release |
| Modules | Micron CZ120; Samsung CMM-D 2.0 | Samsung MD310 and SK hynix second-generation CMM-DDR5 shown, no volume date |

Sources for the table: Tom's Hardware's December survey, Marvell, Montage, and The Elec.[^S412][^S434][^S436][^S438] NVIDIA's Vera CPU lists CXL 3.1, but no system with CXL memory attached had been verified by mid-December.[^S412]

"CXL support" is therefore different from "usable pooled memory." A useful deployment also needs BIOS and firmware maturity, OS support, error handling, topology discovery, security policy, page placement, and fleet telemetry. Even slot compatibility is uncertain: Penguin Solutions' CTO said at SC26 that many server slots are "not actually CXL capable" because PCIe switch chips sit between processor and slot.[^S412]

The standard also does not prescribe a pool architecture. The Octopus paper argued that switch-heavy or large multi-headed-device designs can be expensive, and proposed asymmetric topologies in which hosts connect to different subsets of cheap CXL devices. It reported connecting 3x as many hosts at 17% lower cost per host than prior policies.[^S107]

## Expansion Vs Pooling

```mermaid
flowchart LR
    E["Expansion<br/>one host, add-in card or module"] --> P["Pooling<br/>several hosts take slices"]
    P --> S["Sharing<br/>several hosts use the same data"]
    E --- E1["In production<br/>Meta; Azure private preview"]
    P --- P1["Limited release<br/>Alibaba PolarDB"]
    S --- S1["Experimental<br/>waits for CXL 3.x coherence hardware"]
```

Memory expansion is the deployed path. A Type-3 device attaches to one host and appears as an additional NUMA-like tier. Meta exposes it as a CPU-less NUMA node and lets the kernel keep hot pages in local DDR5.[^S432] Azure takes a different route: Mv4 with CXL runs on Intel Xeon 6, whose Flat Memory Mode combines local DRAM and CXL memory in hardware. It has been in private preview since 16 November, a year after a first preview that used Astera's Leo controllers. Microsoft and Intel report that SQL Server stays within about 4% of an all-DRAM configuration when half the DRAM is replaced by CXL memory, on a 10 TB warehouse test they ran themselves.[^S412]

Pooling needs a switch or a controller with several host ports, plus software that allocates slices. Alibaba runs PolarDB for MySQL over a CXL 2.0 switch at a 10 TB pool scale and calls it the first commercial CXL switch deployment, but the feature is not generally available.[^S412] The H3 appliance vendor says an unnamed Asian cloud provider also uses its product for pooling.[^S412] No Google or AWS deployment has been documented to a comparable standard in the sources reviewed.

Sharing is harder still, because each server works from its own cached copy. Researchers from UT Arlington and Intel Labs measured 3–5 microseconds per software lock with four servers on one pool, about an order of magnitude slower than local spin locks. The CXL 3.x Back-Invalidate feature should reduce that cost once hardware supports it.[^S412] Data with one writer and many readers, such as KV cache, avoids most of the penalty, which explains why vendors lead with it.

## Latency And Bandwidth Tradeoffs

Meta's paper gives the clearest production numbers. Its CXL tier delivers roughly one-tenth of local bandwidth and about 60% higher latency, measured with its optimized ASIC rather than with an earlier product.[^S432] Peak read bandwidth was 48 GB/s for CXL memory against 497 GB/s for local DDR5.[^S432] The system works because the software deliberately leaves cold pages on the slow tier, so the bandwidth gap rarely reaches the application.

CXL can also add bandwidth. Micron and Intel measured 24% more read-only bandwidth, and up to 39% more in mixed read/write, after adding eight CZ122 modules to a 12-channel Xeon 6 system.[^S412] The outcome depends on interleaving, link width, and access pattern. Workloads that stream heavily from CXL can slow down, while cold pages, large sparse working sets, and capacity-bound services benefit.

## CXL For AI Workloads

HBM remains the active accelerator tier. CXL can help with CPU-side preprocessing, large host memory, less-hot KV cache, feature stores, and embedding tables. The [HBF vs HBM vs CXL](../04-hbf-emerging-tech/03-hbf-vs-hbm-vs-cxl.md) file positions CXL as the coherent capacity layer rather than the hot tier.

KV-cache reuse is the main 2026 pitch. At the October OCP summit SK hynix showed a 256 GB CXL 3.2 module at 80 GB/s, proof-of-concept KV-cache sharing with NAVER Cloud, and a rack combining CXL DRAM with CXL hybrid memory that holds the full cache on SSD.[^S437] An SK hynix-linked paper, ITME, evaluates the same hybrid idea as a TB-scale byte-addressable tier for model weights and prefix caches.[^S246] Marvell claims 40–50% faster time to first token for its second-generation Structera X at equal context length, and Astera claims up to 62% for Leo X. Both are vendor measurements against vendor baselines.[^S434][^S435]

The CCCL paper points to a further use. It used a CXL shared memory pool with a TITAN-II switch and six Micron CZ120 cards for cross-node GPU collectives. Against RDMA over 200 Gbps InfiniBand it reported average gains of 1.34x for AllGather, 1.84x for Broadcast, 1.94x for Gather and 1.04x for Scatter, plus a 1.11x LLM training speedup at 2.75x lower hardware cost in a case study.[^S108]

CXL does not replace the GPU scale-up fabric. The chair of the consortium's marketing group described CXL as "still CPU centric" at SC26, while the GPU is the component that needs the data.[^S412] Vendors are responding by attaching memory to accelerator fabrics directly. Astera's Leo X-Series connects memory to GPUs through its Scorpio switches, and only the separate Leo 2 family is described as CXL 3.2.[^S435] Marvell says XConn's engineers will play a key role in its UALink scale-up roadmap, and NVIDIA offers its HBM controller design to partners through NVLink Fusion.[^S433][^S298] Ethernet-based scale-up efforts such as ESUN target the same GPU-to-GPU traffic. For investors, this means PCIe/CXL switch talent has a larger alternative market in accelerator fabrics, and pooling must compete with it for engineering priority.

## Near-Data Processing

Passive CXL memory can bottleneck on the link. CXL-NDP, a 2025 paper, placed bit-plane layout, dynamic quantization, and lossless compression inside the CXL device. It reported 43% higher throughput, an 87% longer maximum context, and a 46.9% smaller KV-cache footprint.[^S109]

Compression has moved from papers to product specifications. Marvell's Structera X 3406/3506 includes inline LZ4 at up to 250 GB/s, which it says yields two to three times more effective capacity depending on the workload.[^S434] SK hynix's CMM-Ax puts compute in the memory module for selected operations.[^S437] An expander that compresses, filters, or transforms data needs ASIC logic, firmware, security, and telemetry, and it must still interoperate with standard CXL.mem hosts.

## Deployment Economics

CXL economics have five levers.

1. **Capacity reuse.** Meta's normalized cost per GB for the CXL tier is 0.13x that of local DRAM, and power per GB is 0.7x.[^S432] The ratio depends on a supply of retired DIMMs. Meta reports that matching the supply and demand of reused modules is operationally complex and requires dedicated tooling and test processes.[^S432]
2. **Reduced overprovisioning.** Pooling lowers installed DRAM only when memory peaks are uncorrelated across hosts. Octopus targets this by making topologies cheaper.[^S107]
3. **Performance per dollar.** Meta reports up to 25% fewer servers for disaggregated ML inference and 29% lower average latency for a distributed cache, and it disables expanded memory for workloads that cannot tolerate the latency.[^S432][^S110]
4. **Lifecycle extension.** Reuse defers new DRAM purchases and reduces waste. Reused DIMMs must be screened, tracked, and monitored.[^S104][^S110]
5. **SKU simplification.** Uniform local-memory footprints with expanders for the long tail could simplify procurement, provided placement is predictable.

The value of the first lever moves with DRAM prices. At the autumn spot peak of about $2,200 for a 32 GB DDR5 RDIMM, 256 GB of avoided purchases was worth roughly $17,600 per server; at just over $1,300 in early December it was worth about $10,400.[^S440] These are spot-based illustrations. Large buyers pay contract prices, which have stayed high, and nearly half of procurement volume carries long-term price ceilings.[^S440][^S274]

Timing is the harder problem. Marvell's second-generation expanders sample in 1Q27, Astera's Leo 2 ramps in mid-2027, and HPE's DDR4 card arrives in July 2027.[^S412] TrendForce's base case has DRAM contract prices flat in 2H27 and falling in all categories from 1Q28.[^S294] If that holds, the strongest price incentive will fade as the hardware becomes available. Micron argues the opposite, that DRAM will be tighter in 2027–28 than in 2026.[^S271]

## Workload Taxonomy

Good CXL workloads have large footprints, tolerable latency, and uneven hot/cold distributions: distributed caches, feature stores, graph analytics, in-memory databases with cold pages, virtualization, and host-side AI preprocessing. Meta's production list covers caches, data warehousing, ML parameter servers, and build systems.[^S432]

Poor candidates have tight pointer-chasing loops, high bandwidth intensity, or latency-sensitive hot paths. A page that is cold in one phase can become hot in another, so static placement is often insufficient.

AI workloads are mixed. GPU tensor math belongs in HBM. Tokenization, feature lookup, data staging, or lower-priority KV cache may tolerate CXL, and long-context serving can benefit from near-data processing when the alternative is eviction.[^S109] NAND-backed CXL is a further tier: Kioxia's XL1, a 512 GB CXL 2.0 device built on XL-FLASH, was shown running just under 1 GB/s at 755 ns in September and is under evaluation with hyperscalers.[^S441][^S412]

## Operations And Fleet Management

CXL will be judged by operations as much as by benchmarks. Operators need DIMM health, controller firmware status, error counters, link retraining events, thermal alerts, and per-workload counters. Meta's expander corrects two symbols and tolerates the loss of an x4 DRAM chip, which matters when the modules are second-hand.[^S432] Pooled memory adds tenant isolation and blast-radius control. A pool that improves utilization but creates correlated failures will not survive hyperscale review.

Security matters because CXL memory can hold application data, model state, or customer records. CXL 2.0 includes device integrity and data encryption features, but deployment still requires platform policy and key management.[^S105] Over time CXL memory may become a schedulable resource like GPUs or SSD capacity. Allocation at that granularity depends on dynamic-capacity and access-control features that CXL 3.x devices have not yet delivered in hardware.[^S412]

## Risks And Constraints

- **Latency surprise.** CXL memory is a tier. It needs NUMA awareness, page placement, profiling, and guardrails.[^S104][^S110]
- **Bandwidth concentration.** A switch or expander becomes a bottleneck if many hosts share it. Octopus treats topology and host/device connection patterns as first-order design variables.[^S107]
- **Failure-domain expansion.** Device, firmware, switch, or isolation faults can affect several servers.
- **Software immaturity.** Transparent placement works for Meta's fleet, while pooling software remains vendor-specific.[^S412]
- **Schedule risk.** The Elec reported in July that Samsung postponed its CXL 3.1 module because compatible CPUs were late, and that Intel's Diamond Rapids had slipped to mid-2027.[^S436]
- **Price risk.** Falling DRAM prices weaken every business case that rests on avoided DRAM purchases.

## Semicap And Vendor Implications

CXL does not pull the same capex chain as HBM. It needs no TSV-stacked DRAM or interposer. It creates demand for controllers, retimers, switches, validation tools, SerDes IP, security engines, and modules. The revenue is small so far. Marvell expects XConn to reach a $50 million annualized run rate in its fiscal fourth quarter and $100 million in fiscal 2028.[^S433] Astera's record $584.9 million third quarter was led by Scorpio fabric switches, not by Leo memory controllers.[^S435] By comparison, DRAM industry revenue was $192.6 billion in 3Q26 alone.[^S274]

| Vendor | Position at December 2026 | What to watch |
|---|---|---|
| Marvell | Expanders in production plus the former XConn switches | 1Q27 samples of X 3406/3506; status of the S 30260 switch |
| Astera Labs | Leo in Azure's first CXL preview; Leo 2 sampling since September | Mid-2027 Leo 2 ramp |
| Montage | CXL 3.2 controller in trial production, used in Samsung and SK hynix modules | Volume date |
| Panmnesia | CXL 3.2 switch as pre-release silicon; exploring multi-rack pooling with AMD EPYC | First named customer |
| Samsung, SK hynix, Micron | CXL 2.0 modules in production or sampled; CXL 3.x undated | Whether HBM and server DRAM margins leave room for CXL modules |

Sources: company releases and trade reporting.[^S412][^S434][^S435][^S438][^S439]

Memory vendors have mixed incentives. CXL creates module products, but better utilization and DDR4 reuse displace some new DIMM purchases. In a tight DRAM market, the commercial pull has come from hyperscalers and controller vendors. CPU vendors treat CXL as platform competitiveness, and AMD's EPYC 9006 currently has a lead of several quarters over Intel on CXL 3.x.[^S412][^S436]

## Watchpoints For 2027

1. A named customer running pooling in general availability.
2. The first CXL 3.x device or any switch on the Integrators List.
3. General availability of Azure Mv4 with CXL, including pricing relative to all-DRAM instances.
4. DDR5 RDIMM contract prices, which set the value of every reused gigabyte.
5. Whether KV-cache tiers standardize on CXL, on Ethernet-attached flash, or on accelerator-fabric memory.

## Bottom Line

CXL is an infrastructure technology that improves memory capacity and utilization. By the end of 2026 the expansion case is proven at one hyperscaler and in preview at another, with DDR4 reuse as its clearest return. Pooling and sharing remain dependent on switches, multi-host controllers, and coherence features that are sampling or undated. CXL cannot replace HBM for hot accelerator data, and it will not help workloads that cannot tolerate higher latency. Its next test is whether second-generation hardware arrives before easing DRAM prices reduce the reason to buy it.

## Sources

[^S104]: Meta reuses old DDR4 server memory in new DDR5 servers using Vistara CXL 2.0 ASIC, Tom's Hardware, published 2026-06-30, exact day inferred from relative publication age, https://www.tomshardware.com/pc-components/dram/meta-fights-soaring-hardware-costs-by-reusing-old-ddr4-server-memory-in-new-ddr5-only-servers-custom-cxl-2-0-chip-marries-legacy-ddr4-2400-with-cutting-edge-ddr5-6400
[^S105]: Compute Express Link overview, Wikipedia, Crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/Compute_Express_Link
[^S106]: Memory Sharing with CXL: Hardware and Software Design Approaches, arXiv, published 2024-04-04, https://arxiv.org/abs/2404.03245
[^S107]: Octopus: Scalable Low-Cost CXL Memory Pooling, arXiv, published 2025-01-15, https://arxiv.org/abs/2501.09020
[^S108]: CCCL: Node-Spanning GPU Collectives with CXL Memory Pooling, arXiv, published 2026-02-25, https://arxiv.org/abs/2602.22457
[^S109]: Amplifying Effective CXL Memory Bandwidth for LLM Inference via Transparent Near-Data Processing, arXiv, published 2025-09-03, https://arxiv.org/abs/2509.03377
[^S110]: Meta will reuse DDR4 memory using CXL and avoid the RAM tax, TechRadar, published 2026-06-29, https://www.techradar.com/pro/near-zero-cost-memory-expansion-through-recycling-meta-will-reuse-terabytes-worth-of-ddr4-memory-using-cxl-tech-and-avoid-paying-the-ram-tax
[^S246]: ITME: Inference Tiered Memory Expansion with Disaggregated CXL-Hybrid Memories, arXiv, published 2026-06-10, https://arxiv.org/abs/2606.12556
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S412]: The CXL state of play in 2026, Tom's Hardware, published 2026-12-15, https://www.tomshardware.com/pc-components/dram/the-cxl-state-of-play-in-2026-ddr4-returns-to-servers-no-certified-switches-yet-and-memory-pooling-limited-to-one-confirmed-deployment
[^S432]: Vistara: Making CXL Real - Full Path from ASIC Design and OS Support to Hyperscale Deployment, Meta, ISCA 2026 industry session, published 2026-06-29, https://aisystemcodesign.github.io/papers/isca26/vistara_camera_ready.pdf
[^S433]: Marvell Completes Acquisition of XConn Technologies, Marvell Technology, published 2026-02-10, https://investor.marvell.com/news-events/press-releases/detail/1007/marvell-completes-acquisition-of-xconn-technologies
[^S434]: Marvell Unveils Second-generation Structera X CXL 3.2 Memory Expanders, Marvell Technology, published 2026-10-12, https://www.marvell.com/company/newsroom/marvell-structera-x-cxl-3-2-memory-expanders-ai-inference.html
[^S435]: Astera Labs Reports Third Quarter 2026 Financial Results, Astera Labs via GlobeNewswire/Yahoo Finance, published 2026-11-03, https://finance.yahoo.com/technology/articles/astera-labs-reports-third-quarter-210500020.html
[^S436]: Samsung Electronics Delays Mass Production of CXL 3.1 Memory Modules, The Elec, published 2026-07-07, https://www.thelec.net/news/articleView.html?idxno=11999
[^S437]: SK hynix Presents Its Next-Generation AI Infrastructure Vision at OCP Global Summit 2026, SK hynix Newsroom, published 2026-10-16, https://news.skhynix.com/en/ocp-global-summit-2026/
[^S438]: Montage Technology Announces Industry-First Trial Production of CXL 3.2 MXC Chip, Montage Technology via PR Newswire, published 2026-07-31, https://www.prnewswire.com/apac/news-releases/montage-technology-announces-industry-first-trial-production-of-cxl-3-2-mxc-chip-302838982.html
[^S439]: Panmnesia, AMD Explore CXL Memory Expansion, The Elec, published 2026-12-24, https://www.thelec.net/news/articleView.html?idxno=16729
[^S440]: Finished 32GB DDR5 RDIMM spot prices fall roughly 38%, Tom's Hardware, published 2026-12-17, https://www.tomshardware.com/pc-components/ddr5/finished-32gb-ddr5-rdimm-spot-prices-fall-roughly-38-percent-signaling-possible-downstream-relief-while-contract-pricing-remains-stubbornly-high
[^S441]: Kioxia XL1 CXL XL-FLASH NAND Device Shown, ServeTheHome, published 2026-09-19, https://www.servethehome.com/kioxia-xl1-cxl-xl-flash-nand-device-shown/
