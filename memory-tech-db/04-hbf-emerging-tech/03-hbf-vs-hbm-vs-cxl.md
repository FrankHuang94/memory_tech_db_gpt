# HBF Vs HBM Vs CXL: Bandwidth, Capacity, Cost, Latency, And Workload Fit

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- The three technologies are at different stages. HBM4E entered mass production in December 2026, CXL expansion is in production while pooling is in limited release at one named provider, and HBF has a v0.7 specification and a first tape-out but no samples.[^S282][^S412][^S401][^S402]
- HBF's top grade (3.0 TB/s) beats the 2 TB/s JEDEC HBM4 figure, but its bottom grade (0.4 TB/s) is about a tenth of HBM4E. Comparisons that quote "HBF bandwidth" without a grade mislead.[^S284][^S048][^S282]
- CXL is a CPU-side tool. Meta measured its production CXL memory at about one-tenth the bandwidth and about 60% higher latency than local DDR5, and PCIe switches in GPU servers often block CXL on the slots.[^S412]
- HBM costs $16 per gigabyte in 2026 and $24–44 in 2027 on TrendForce's figures, against about $0.14 per gigabyte for raw TLC flash at December spot prices. That gap funds every tier below HBM.[^S297][^S292]
- A fourth option now competes with HBF and CXL for KV cache: pod-level flash such as NVIDIA's CMX, which uses standard SSDs and needs no new package.[^S413]

HBF, HBM and CXL are often grouped together because all three address the AI memory wall, but they solve different problems. HBM is package-local DRAM for data that the accelerator touches on every token. HBF is stacked NAND for large, read-mostly data near the accelerator. CXL is an interconnect that lets processors attach and share memory beyond their DIMM slots. The useful question is which data belongs in which tier.

```mermaid
flowchart TB
    App["AI / database / HPC data"] --> HotQ{"Written or read<br/>on every token?"}
    HotQ -- yes --> HBM["HBM<br/>package-local DRAM"]
    HotQ -- no --> SizeQ{"Read-mostly and needed<br/>beside the accelerator?"}
    SizeQ -- "yes, weights or indexes" --> HBF["HBF<br/>stacked NAND, samples CY2027"]
    SizeQ -- no --> KvQ{"Evicted KV cache<br/>shared across nodes?"}
    KvQ -- yes --> CMX["Pod-level flash<br/>TLC SSDs over Ethernet"]
    KvQ -- no --> CpuQ{"CPU-visible capacity<br/>or coherent pooling?"}
    CpuQ -- yes --> CXL["CXL memory<br/>DDR4 / DDR5 expansion"]
    CpuQ -- no --> SSD["QLC SSD / HDD<br/>cold data and checkpoints"]
```

## Summary Table

| Attribute | HBM | HBF | CXL memory / pooling |
|---|---|---|---|
| Medium | DRAM stacked with TSVs on a base die | 3D NAND stacked with TSVs on a base die | Usually DRAM; Kioxia is evaluating a CXL module with low-latency XL-FLASH.[^S412] |
| Physical location | On the interposer beside the processor | Package-local by specification; link-attached and card versions under study.[^S405] | Slot, add-in card or external box attached to a CPU |
| Bandwidth | About 2 TB/s per stack (JEDEC HBM4); above 4 TB/s for HBM4E.[^S048][^S282] | 0.384 / 1.536 / 3.072 TB/s per stack by grade.[^S406] | Tens of GB/s per device; Meta measured about one-tenth of local DDR5.[^S412] |
| Latency | Nanoseconds; lowest of the three | Microseconds; the specification does not state a sense time.[^S406] | About 60% above local DDR5 in Meta's fleet.[^S412] |
| Capacity | 32–48GB per HBM4E stack; up to 64GB in the HBM4 standard.[^S282][^S048] | Up to 512GB per stack.[^S284] | 256GB per server at Meta; vendors quote pools of about 100TB.[^S412] |
| Writes | Unlimited for practical purposes | 4 KiB, sequential in a block; finite endurance.[^S406] | As DRAM |
| Status, December 2026 | HBM4 in volume; HBM4E in mass production at SK hynix.[^S282] | Specification v0.7; first die in fabrication.[^S401][^S402] | CXL 2.0 expansion shipping; no certified CXL 3.x product as of 12 December.[^S412] |
| Best fit | Active weights, live KV cache, activations, training | Model weights, MoE experts, vector indexes, shared prefixes | CPU memory expansion, databases, page tiering, DDR4 reuse |
| Main bottleneck | Wafers, stack yield, packaging, heat | Silicon, software placement, endurance, customer commitment | Switch supply, slot compatibility, software for sharing |

## HBM: The Hot Tier

HBM is closest to the accelerator and delivers the most bandwidth per unit of package area. The JEDEC HBM4 standard specifies a 2,048-bit interface and about 2 TB/s per stack, while suppliers announced parts above 2.8 TB/s and up to 3.3 TB/s.[^S048][^S059][^S038] SK hynix's HBM4E, in mass production since December 2026, runs above 16 Gbps per pin, or roughly 4.1 TB/s on the same interface width.[^S282]

Two developments in 2026 narrow the case for alternatives. JEDEC published SPHBM4 in July, which keeps HBM4 DRAM dies but uses 512 data signals so that stacks can sit on organic substrates and further from the processor.[^S283] That eases one of HBM's worst constraints, interposer area. NVIDIA's NVHBM, announced in August, moves the memory controller into the HBM base die and claims to free up to 25% of processor area.[^S298] Both raise the amount of HBM a package can carry.

HBM's weakness is the cost of capacity. TrendForce forecasts HBM4 at $3.00–5.50 per gigabit in 2027, up from $2.05 in 2026.[^S297] A trillion-parameter model stored at one byte per parameter needs about 1TB, which would cost $24,000–44,000 in HBM at that range before any KV cache. Weights that sit in HBM and are read a few times per second are an expensive use of the tier.

## HBF: The Warm Accelerator-Adjacent NAND Tier

HBF now has concrete numbers. The first specification allows up to 512GB per stack in 8-high and 16-high forms, at three speed grades, over a UCIe link that is not tied to one processor vendor.[^S284] The interface is a non-coherent memory protocol without a flash translation layer, so the host software is responsible for placement and write discipline.[^S406]

The strength is capacity at the package. Four Grade 3 stacks would hold 2TB and read at 12 TB/s. The weakness is everything that involves writing. A simulator built on the specification found that writes equal to 0.3% of traffic raised p99 read latency 15 times.[^S406] A separate study that replaced the SSD tier of a KV-cache pool with HBF found end-to-end latency 2–5.5 times worse, because evicted KV cache is write-heavy and because HBF displaced near-tier memory in the package.[^S407]

The favorable evidence comes from designs that keep the full set of HBM and add HBF for data that is mostly read. SK hynix's H3 simulation reports up to 2.69 times better performance per watt with eight HBF stacks beside eight HBM3E stacks.[^S411] HAVEN reports large gains on vector reranking.[^S100] No measured silicon exists to settle the question. Sandisk plans product samples in 2027.[^S402]

## CXL: The Coherent Capacity And Pooling Layer

CXL is an interconnect standard, not a memory medium. It runs over PCIe and adds CXL.io, CXL.cache and CXL.mem protocols, so that a processor can treat attached memory as its own.[^S105] Three uses exist, in rising order of difficulty: expansion, pooling and sharing.

**Expansion is in production.** Meta's Vistara expander attaches 256GB of DDR4 recovered from retired servers to machines with 768GB of DDR5, reaching 1TB per server, and software moves less-used data to the slower tier.[^S104] Meta reports up to 25% fewer servers for disaggregated inference.[^S412] Marvell's Structera X expanders and Micron's CZ120 modules are shipping, and Microsoft's Azure Mv4 instances with CXL have been in private preview since November 2026.[^S412] High DRAM prices are the driver, because reused DDR4 avoids a new DRAM purchase.

**Pooling is scarce.** Alibaba Cloud's PolarDB is the only named pooling service, on a CXL 2.0 switch and in limited release. No switch of any CXL version appears on the consortium's list of tested products.[^S412]

**Sharing is experimental.** Coherence between servers is handled in software today. The hardware feature that would reduce that cost arrives with CXL 3.x devices, and none was certified as of 12 December 2026.[^S412] AMD's EPYC 9006 processors, available since November, support CXL 3.1, so hosts now lead devices. CXL 4.0, released in late 2025, doubles the rate to 128 GT/s on paper.[^S412]

Research shows the longer-term appeal. Octopus connected three times as many hosts at 17% lower cost per host than earlier pooling layouts, and a 2026 study of GPU collectives over a CXL pool reported speedups of 1.34 to 1.94 times over 200 Gbps InfiniBand.[^S107][^S108] SK hynix and Micron both claim gains from holding KV cache in shared CXL memory, but each result is the vendor's own setup and baseline.[^S412]

The limit for AI is position. CXL memory attaches to the CPU, while the GPU needs the data. The chair of the CXL Consortium's marketing group described CXL in November 2026 as "still CPU centric".[^S412] Research on CXL for language models also treats bandwidth as the bottleneck and proposes processing near the memory to compensate.[^S109]

## Bandwidth And Latency Hierarchy

Peak bandwidth separates package-attached memory from everything on PCIe. The chart uses specification and vendor figures per device.[^S282][^S406][^S416]

```mermaid
xychart-beta
    title "Peak read bandwidth per device (GB/s)"
    x-axis ["HBM4E stack", "HBF Grade 3", "HBF Grade 2", "HBF Grade 1", "PCIe 6.0 SSD"]
    y-axis "GB/s" 0 --> 4500
    bar [4096, 3072, 1536, 384, 28]
```

Bandwidth relative to capacity says more about use. The table divides device capacity by peak read rate to show how long one full read takes. The results are arithmetic on the cited figures and assume the largest stack at each grade.

| Device | Capacity | Peak read | Time to read it all once |
|---|---:|---:|---:|
| HBM4E, 12-high.[^S282] | 48GB | 4.1 TB/s | 0.012 s |
| HBF Grade 3, 16-high.[^S406] | 512GB | 3.07 TB/s | 0.17 s |
| HBF Grade 1, 16-high.[^S406] | 512GB | 0.38 TB/s | 1.3 s |
| Micron 6600 ION QLC SSD.[^S418] | 245.76TB | 13.7 GB/s | about 5 hours |

HBM can be read through dozens of times per second, which is what token generation needs for active weights. HBF at Grade 3 can be read through about six times per second, which suits a sparse model where only a small share of experts is active for any token. At Grade 1 it suits staging, where a model or expert is loaded into HBM before use. A high-capacity SSD is a store, not a working memory.

Latency follows a different order. DRAM in HBM and on CXL both respond in nanoseconds. NAND responds in microseconds regardless of how wide the interface is. So CXL memory has lower latency than HBF and far less bandwidth. A workload that chases pointers prefers CXL. A workload that streams prefers HBF.

## Capacity And Cost Logic

HBM has the worst cost per gigabyte and the best ability to protect accelerator utilization. It is rational when memory feeds expensive compute directly. At 2026 prices HBM4 costs about $16 per gigabyte.[^S297]

HBF cost is unknown. The sponsors' 2025 claim was 8 to 16 times HBM's capacity at comparable cost.[^S099] Taken literally, that implies roughly $1–2 per gigabyte at 2026 HBM prices. This is about ten times the December spot price of raw TLC die, which leaves room for special dies, a base die, stacking loss and margin.[^S292] The figure is an inference from a target, not a quote.

CXL's cost depends on what is attached. New DDR5 behind an expander costs more than a DIMM. Reused DDR4 costs mainly the expander and labor, which is why module makers and server vendors now sell cards that take customers' old DIMMs.[^S412]

Relative prices are moving. TrendForce expects NAND contract prices to decline from 1Q27, while conventional DRAM keeps rising, more slowly, until about the second half of 2027.[^S419][^S294] Flash-based tiers gain ground against DRAM-based tiers for as long as that divergence lasts. In an oversupplied DRAM market in 2028 the argument for CXL reuse and HBF would both weaken.

## Workload Fit

**Training and dense inference** favor HBM. The data is hot, the access is constant and gradients are written every step.

**Mixture-of-experts serving** is the best early case for HBF. Most experts are idle for any given token, their weights are never written during inference, and routing gives a short warning of which expert is needed next. The risk is placement. A simulator built on the specification found that confining experts to their own channels delivered 0.92 TB/s, against 2.95 TB/s when experts were striped across all channels.[^S406]

**Retrieval and vector search** suit HBF when the index is large and reranking dominates.[^S100] They also run on SSDs and in CXL memory at lower cost when latency targets are looser.

**Long-context and agentic inference** creates KV cache in volume. A model with 69 KiB of KV state per token needs about 71GB for a one-million-token context; one with 128 KiB needs about 131GB.[^S406] That exceeds an HBM4E stack for a single session. The live part must stay in HBM. The evicted part is written once and may be read back. Pod-level flash, local SSDs and CXL DRAM are the practical homes today, and HBF is a weak one unless software filters what gets written.[^S413][^S407]

**CPU-centric workloads** such as databases, caches and virtual machines fit CXL. Microsoft and Intel report SQL Server running within about 4% of an all-DRAM system with half its DRAM replaced by CXL memory.[^S412]

## Latency Hiding And Software Control

Each tier hides latency in a different place, and that determines who has to change software.

HBM hides it in hardware, through many channels and banks, GPU scheduling and caches. Developers tune layout and tiling but do not treat HBM as a separate device.

CXL hides it in the operating system. Pages move between DDR5 and CXL memory according to how often they are used, and applications can run unmodified. Meta's deployment works this way.[^S104] The cost is coarseness: page migration reacts too slowly for accelerator hot paths.

HBF exposes it to the runtime. The host sees a linear address space, picks which channels to stripe across, issues reads early and limits writes.[^S406] Existing applications gain nothing until frameworks add support.

Pod-level flash sits between. NVIDIA supplies the software: its Dynamo framework and NIXL library move KV blocks from the CMX tier into host or GPU memory before decode needs them.[^S413] That ready-made stack is a real advantage over HBF, for which no comparable production runtime has been announced.

## Deployment Archetypes

1. **HBM-only accelerator.** Today's high-end design for training and low-latency inference. It is expensive and supply-constrained, and it will remain the reference point.[^S058][^S095]
2. **HBM plus pod-level flash.** The first large-scale tiered design. NVIDIA's reference pod supports up to 16TB of context storage per GPU.[^S415] It needs networking, SSDs and software, and no change to the GPU.
3. **HBM plus HBF.** Plausible from 2028 for inference chips built around very large or sparse models. Custom silicon is the likelier starting point.
4. **CPU memory plus CXL expansion.** In production. It lowers server DRAM cost and does not compete with HBM.
5. **CXL pooled memory for AI clusters.** Early. It depends on CXL 3.x switches and controllers that are due to sample or ramp during 2027.[^S412]

## Decision Matrix

| Workload / data class | Best first tier | Why |
|---|---|---|
| Active layer weights, activations, gradients | HBM | Touched constantly; writes are frequent in training |
| Live KV cache for decode | HBM | Read and appended on every token |
| Evicted KV cache, reusable across sessions | Pod-level flash or local TLC SSD | Written once, read occasionally, shared between nodes |
| Shared system prompts and fixed prefixes | HBF, when available; CXL or SSD now | Read by many sessions and rarely rewritten |
| Idle expert weights in sparse models | HBF, when available; host DRAM now | Large, read-only, predictable enough to prefetch |
| Billion-scale vector reranking | HBF, when available; high-IOPS SSD now | Large, structured reads |
| Databases, caches, virtual machines | CXL expansion | Unmodified software; latency tolerance |
| Checkpoints, datasets, logs | QLC SSD or HDD | Capacity dominates |

## Interactions Rather Than Substitution

The tiers feed each other. HBF or pod-level flash can take weights and cold context out of HBM, and buyers then use the freed HBM to run larger batches or longer contexts. That raises the return on each HBM stack, so cheaper tiers below HBM have so far supported HBM demand. The risk to HBM suppliers appears if a design cuts the HBM bought per unit of inference output, which is what Sandisk's four-GPUs-for-eight simulation implies.[^S403]

CXL and HBF rarely meet in the same purchase decision. CXL sits on the server's CPU memory budget. HBF sits on the accelerator's bill of materials. Pod-level flash sits on the storage budget. A buyer comparing them is choosing which part of the organization solves the KV-cache problem.

## Vendor And Semicap Implications

**DRAM suppliers** gain most from HBM and face a small negative from CXL reuse of old DDR4. **NAND suppliers** gain volume from pod-level flash now and a possible premium product from HBF later. SK hynix and Samsung sell HBM, DRAM and SSDs, so a shift between tiers partly cancels out for them. Sandisk and Kioxia have no DRAM business, so flash-based tiers are pure upside for them. Micron has HBM, DRAM and SSDs and no public HBF commitment.[^S410]

**Controller and connectivity vendors** gain from CXL expanders and switches, where Marvell, Astera Labs, Montage and Panmnesia compete.[^S412] UCIe interface and base-die logic for HBF would add another market.

**Semicap** exposure differs by tier. HBM drives advanced DRAM tools, TSV etch and fill, thinning, bonding and test. HBF would bring TSV, bonding and stacked-die test to NAND. Pod-level flash and QLC drives pull 3D NAND etch, deposition and wafer bonding. CXL has little direct wafer-process effect.

## Practical Procurement Questions

1. Is the data written on every token? If so, it belongs in HBM.
2. Is it read-mostly and too large for HBM? Plan for HBF from 2028, and use host DRAM or SSD until then.
3. Is it evicted context worth keeping? Compare the energy and GPU time to recompute it with the cost of flash and network to store it.
4. Does the server's GPU slot path support CXL at all? Many slots sit behind PCIe switches that block it.[^S412]
5. Which HBF grade, stack height and sustained write budget is the supplier quoting? A capacity figure alone is not comparable.
6. Who owns placement software? A tier without it becomes idle capacity.

## Bottom Line

HBM remains the hot tier and is getting faster and more expensive. CXL has found its first real job in stretching server DRAM. HBF has a specification and a first die, and its natural role is holding read-mostly data beside the processor from about 2028. The gap between HBM and storage is being filled first by ordinary SSDs organized as pod-level context memory, which is covered in [04-ai-storage-kv-cache-essd.md](04-ai-storage-kv-cache-essd.md). HBF background is in [01-hbf-overview.md](01-hbf-overview.md) and [02-hbf-standardization.md](02-hbf-standardization.md).

## Sources

[^S038]: Samsung says it took the leap with HBM4, TechRadar, published 2026-02-13, https://www.techradar.com/pro/samsung-says-it-took-the-leap-with-hbm4-as-it-starts-shipping-faster-ai-memory-built-on-advanced-process-nodes
[^S048]: High Bandwidth Memory overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/High_Bandwidth_Memory
[^S058]: NVIDIA Blackwell Platform Arrives to Power a New Era of Computing, NVIDIA Newsroom, published 2024-03-18, https://nvidianews.nvidia.com/news/nvidia-blackwell-platform-arrives-to-power-a-new-era-of-computing
[^S059]: Micron enters high-volume production of HBM4 for Nvidia Vera Rubin, Tom's Hardware, published 2026-03-16, https://www.tomshardware.com/pc-components/dram/micron-enters-high-volume-production-of-hbm4-for-nvidia-vera-rubin
[^S095]: Google deploys Axion CPUs and seventh-gen Ironwood TPU, Tom's Hardware, published 2025-11-06, https://www.tomshardware.com/tech-industry/artificial-intelligence/google-deploys-new-axion-cpus-and-seventh-gen-ironwood-tpu-training-and-inferencing-pods-beat-nvidia-gb300-and-shape-ai-hypercomputer-model
[^S099]: SanDisk and SK hynix to standardize High Bandwidth Flash memory, Tom's Hardware, published 2025-08-07, https://www.tomshardware.com/tech-industry/sandisk-and-sk-hynix-join-forces-to-standardize-high-bandwidth-flash-memory-a-nand-based-alternative-to-hbm-for-ai-gpus-move-could-enable-8-16x-higher-capacity-compared-to-dram
[^S100]: HAVEN: High-Bandwidth Flash Augmented Vector Engine for Large-Scale Approximate Nearest-Neighbor Search Acceleration, arXiv, published 2026-03-01, https://arxiv.org/abs/2603.01175
[^S104]: Meta reuses old DDR4 server memory in new DDR5 servers using Vistara CXL 2.0 ASIC, Tom's Hardware, published 2026-06-30, exact day inferred from relative publication age, https://www.tomshardware.com/pc-components/dram/meta-fights-soaring-hardware-costs-by-reusing-old-ddr4-server-memory-in-new-ddr5-only-servers-custom-cxl-2-0-chip-marries-legacy-ddr4-2400-with-cutting-edge-ddr5-6400
[^S105]: Compute Express Link overview, Wikipedia, Crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/Compute_Express_Link
[^S107]: Octopus: Scalable Low-Cost CXL Memory Pooling, arXiv, published 2025-01-15, https://arxiv.org/abs/2501.09020
[^S108]: CCCL: Node-Spanning GPU Collectives with CXL Memory Pooling, arXiv, published 2026-02-25, https://arxiv.org/abs/2602.22457
[^S109]: Amplifying Effective CXL Memory Bandwidth for LLM Inference via Transparent Near-Data Processing, arXiv, published 2025-09-03, https://arxiv.org/abs/2509.03377
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S283]: New JEDEC SPHBM4 Standard Enables HBM4-Class Bandwidth on Organic Substrates, JEDEC via Business Wire/Yahoo Finance, published 2026-07-13, https://finance.yahoo.com/technology/ai/articles/jedec-sphbm4-standard-enables-hbm4-150000348.html
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S401]: High Bandwidth Flash workstream page, Open Compute Project, published 2026-08-31, https://www.opencompute.org/projects/semi-private-workstreams/high-bandwidth-flash/
[^S402]: SanDisk (SNDK) Q1 2027 Earnings Call Transcript, The Motley Fool, published 2026-10-30, https://www.fool.com/earnings/call-transcripts/2026/10/30/sandisk-sndk-q1-2027-earnings-call-transcript/
[^S403]: Sandisk Reportedly Tapes Out First HBF Product, Targets 2027 Samples and 2028 Production, TrendForce News, published 2026-08-14, https://www.trendforce.com/news/2026/08/14/news-sandisk-reportedly-tapes-out-first-hbf-product-targets-2027-samples-and-2028-production/
[^S405]: SK hynix to publish new HBF specification in January and expand cooperation with Google (in Korean), iNews24, published 2026-12-02, https://www.inews24.com/view/2033187
[^S406]: A Discrete-Event Simulation Framework for High-Bandwidth Flash, arXiv, published 2026-12-03, https://arxiv.org/abs/2612.04793
[^S407]: HBF Sucks? A Full-Stack Characterization of High-Bandwidth Flash for KV-Centric LLM Serving, arXiv, published 2026-08-12 (v5 2026-12-06), https://arxiv.org/abs/2608.11668
[^S410]: New HBF spec outlines tech that can give GPUs terabytes of extra memory, Tom's Hardware, published 2026-08-04, https://www.tomshardware.com/pc-components/ssds/sandisk-and-sk-hynix-unveil-hbf-spec-up-to-16-hi-nand-stacks-3-tb-s-bandwidth-ucie
[^S411]: SK hynix Unveils AI Chip Architecture with HBF, Reportedly Boosts Performance per Watt by Up to 2.69x, TrendForce News, published 2026-02-12, https://www.trendforce.com/news/2026/02/12/news-sk-hynix-unveils-ai-chip-architecture-with-hbf-reportedly-boosts-performance-per-watt-by-up-to-2-69x/
[^S412]: The CXL state of play in 2026, Tom's Hardware, published 2026-12-15, https://www.tomshardware.com/pc-components/dram/the-cxl-state-of-play-in-2026-ddr4-returns-to-servers-no-certified-switches-yet-and-memory-pooling-limited-to-one-confirmed-deployment
[^S413]: Introducing NVIDIA BlueField-4-Powered CMX Context Memory Storage Platform for the Next Frontier of AI, NVIDIA Technical Blog, published 2026-03-16, https://developer.nvidia.com/blog/introducing-nvidia-bluefield-4-powered-inference-context-memory-storage-platform-for-the-next-frontier-of-ai/
[^S415]: Nvidia's basic context memory extension infrastructure, Blocks & Files, published 2026-01-12, https://www.blocksandfiles.com/2026/01/12/nvidias-basic-context-memory-extension-infrastructure/4090541
[^S416]: Enterprise SSD roadmaps examined: 245TB drives shipping now, 512TB dated for 2027, and the race to 100 million IOPS rests on PCIe 7.0, Tom's Hardware, published 2026-12-04, https://www.tomshardware.com/pc-components/ssds/enterprise-ssd-roadmaps-examined-245tb-drives-shipping-now-512tb-dated-for-2027-and-the-race-to-100-million-iops-rests-on-pcie-7-0
[^S418]: Micron 6600 ION 245TB SSD Review: A Quarter Petabyte Per Drive Bay, StorageReview, published 2026-06-02, https://www.storagereview.com/review/micron-6600-ion-245tb-ssd-review-a-quarter-petabyte-per-drive-bay
[^S419]: NAND Flash Prices Set to Decline in 2027 as Chinese CSP Order Cuts Outweigh North American Demand Growth, TrendForce, published 2026-11-19, https://www.trendforce.com/presscenter/news/20261119-13314.html
