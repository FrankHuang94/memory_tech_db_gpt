# High Bandwidth Flash Overview: NAND Between HBM And SSD

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- HBF now has a published open specification. Sandisk and SK hynix released OCP v0.7 on 3–4 August 2026: up to 512GB per stack, 8-high or 16-high NAND, three bandwidth grades from about 0.4 to 3.0 TB/s, and a UCIe link to the processor.[^S284][^S400][^S401]
- No HBF product has shipped. Sandisk reported in October that its first HBF memory die has taped out and is in fabrication, with product samples due in calendar 2027. Its August 2025 target was samples in the second half of 2026.[^S402][^S099]
- Sandisk excludes HBF from its FY2028–FY2030 financial model, so any HBF revenue in that window is upside that management is not underwriting.[^S402]
- The evidence for KV cache is split. SK hynix simulations show up to 2.69x better performance per watt with HBF beside HBM; an independent trace-driven study found that swapping HBF into an SSD-style KV-cache pool made serving 2–5.5x slower and wore the flash out faster.[^S411][^S407]
- Read-mostly model weights are the safer first use. In a simulator built on the specification, a write stream equal to 0.3% of traffic raised 99th-percentile read latency 15-fold.[^S406]
- NVIDIA is not a named participant, and SK hynix says customers resist redesigning GPUs around HBF. It is studying a separate high-speed link and accelerator cards as alternatives.[^S403][^S405]

High Bandwidth Flash (HBF) stacks NAND dies on a logic base die and connects them to a processor over a chiplet link, so that flash behaves less like a drive and more like a large, slow neighbor of HBM. It is not HBM: NAND sensing takes microseconds, against nanoseconds for DRAM. It is not an SSD either: the first specification drops NVMe, PCIe and the flash translation layer that define one.[^S406] The commercial idea is a tier with hundreds of gigabytes per stack, at a cost per bit well below HBM, for data that is read often and rewritten rarely.

```mermaid
flowchart TB
    HBM["HBM4 / HBM4E<br/>32-48GB typical per stack, 2-4 TB/s, nanosecond access"] --> Hot["Hot and mutable<br/>active KV cache, activations"]
    HBF["HBF (OCP v0.7)<br/>up to 512GB per stack, 0.4-3.0 TB/s, microsecond access"] --> Warm["Warm, read-mostly<br/>model weights, MoE experts, vectors, shared prefixes"]
    CMX["Pod-level flash (NVIDIA CMX)<br/>PCIe TLC SSDs over Ethernet"] --> Ctx["Reusable context<br/>evicted KV cache"]
    SSD["QLC SSD / HDD<br/>122-245TB per drive"] --> Cold["Cold<br/>datasets, checkpoints, objects"]
    Hot --> Acc["GPU / TPU / ASIC"]
    Warm --> Acc
    Ctx --> Hot
    Cold --> Ctx
```

## Definition And Motivation

HBF exists because AI inference has a memory-capacity problem that HBM alone cannot solve economically. HBM is expensive, supply constrained, power dense and limited by package area. SSDs are cheap and dense, but the path through PCIe, NVMe and host memory can be too slow for data an accelerator needs on every token. HBF targets the gap.

The capacity gap is easy to state. SK hynix's newest HBM4E product holds 32GB in an 8-high stack and 48GB in a 12-high stack.[^S282] A 512GB HBF stack is therefore about 11 times larger than a 12-high HBM4E stack. That sits inside the 8x to 16x range, at comparable cost, that Sandisk and SK hynix advertised in August 2025.[^S099]

The price gap explains the interest. TrendForce put HBM4 at $2.05 per gigabit in 2026 and $3.00–5.50 in 2027, or $16 and $24–44 per gigabyte.[^S297] The 512Gb TLC wafer spot price was $9.236 on 21 December 2026, or about $0.14 per gigabyte of raw die.[^S292] HBF will not inherit that raw price. The dies are specialized parts with a fast interface, not standard 3D NAND, and each stack adds TSVs, a base die, stacking yield and test.[^S410] But a hundredfold difference in media cost leaves room for a large packaging premium.

HBM scarcity adds a second motive. TrendForce expects HBM to take about 30% of DRAM wafer input in 2027, up from 23% in 2026.[^S297] If HBF can hold data that does not need DRAM, it draws on a different wafer base.

## Architecture Concept

An HBF stack has three parts: NAND core dies as the capacity medium, through-silicon vias that carry data down the stack, and a base die that holds the host interface, error correction and scheduling. Bandwidth comes from parallelism. A single NAND plane is slow, but a stack can keep thousands of planes sensing at once. One published design needed 4,916 planes, each sensing in 4 microseconds, to match 4.8 TB/s.[^S406]

Controller location is the central architectural choice, and three families of product should be kept apart:

- **Package-local HBF.** The OCP specification describes a die stack that sits beside the processor and coexists with HBM in one system.[^S400] This gives the best locality and forces the accelerator vendor to spend package area, power and cooling on flash.
- **Near-package or card-level HBF.** SK hynix is considering a separate high-speed link and AI accelerator cards, which avoid a GPU redesign at some cost in distance.[^S405]
- **Fast flash modules and drives.** Kioxia's August 2025 prototype, a 5TB module delivering 64 GB/s over PCIe 6.0 at under 40W, is often called HBF, but it is a PCIe-attached device and does not follow the OCP die-stack architecture.[^S047] High-IOPS SSDs belong here too; see [04-ai-storage-kv-cache-essd.md](04-ai-storage-kv-cache-essd.md).

Academic work anticipated the package-local version. The March 2026 HAVEN paper modeled HBF as an on-package complement to HBM so that a full-precision vector database could stay on the device and avoid the PCIe and DDR path during reranking.[^S100]

### What The Specification Settles

The specification fixes the interface and leaves the flash open. A December 2026 simulator paper built directly on v0.7.0 summarizes it as follows.[^S406]

| Element | OCP HBF v0.7.0 | Consequence |
|---|---|---|
| Host link | AXI protocol carried over UCIe; non-coherent; up to 16 channels, each a 64-lane module | Any processor with UCIe can attach, but software must manage coherence |
| Bandwidth grades | 48 / 96 / 192 GB/s per channel; 0.384 to 3.072 TB/s per stack | The top grade is about eight times the entry grade, so "HBF" alone says little about speed |
| Read unit | 64 bytes to 4 KiB, 16 banks per channel | Fine-grained reads are allowed, but NAND still senses whole pages |
| Write unit | 4 KiB, sequential within a block, acknowledged after programming | Random small updates are not a supported pattern |
| Address translation | No flash translation layer; the host addresses a linear space per channel | Placement and wear become the host software's job |
| Not specified | NAND sense time, program time, planes per bank, ECC | Two compliant parts can differ widely in latency and sustained bandwidth |

At its top grade HBF exceeds the 2 TB/s of the JEDEC HBM4 standard and trails HBM4E. SK hynix's HBM4E runs above 16 Gbps per pin, which over HBM4's 2,048-bit interface gives about 4.1 TB/s.[^S282][^S048] Reading a full 512GB stack once would take about 0.17 seconds at the top grade and 1.3 seconds at the entry grade. That arithmetic shows why the grade matters more than the capacity figure for serving large models.

## Where HBF Fits In The Hierarchy

HBF belongs between HBM and SSDs. HBM keeps the active KV cache, activations and anything written on every token. HBF is plausible for model weights, sparse expert weights in mixture-of-experts models, vector indexes, shared prompt prefixes and other read-mostly data. SSDs and hard drives keep colder data and anything that must survive a rack failure.

HBF will not speed up every AI workload. A dense kernel that streams weights already resident in HBM gains nothing. A model whose weights do not fit in HBM, or a retrieval pipeline that shuttles vectors from SSD to host memory to HBM, may gain a great deal. Training writes too often to be a natural fit.

The hierarchy has also filled in below HBF since mid-2026. NVIDIA's CMX platform places a shared flash tier at pod level, built from ordinary NVMe SSDs behind BlueField-4 processors, specifically for KV cache.[^S413] That tier needs no GPU redesign and can be bought from storage vendors. It takes some of the workload HBF was meant to win, and it sets the benchmark HBF must beat.

```mermaid
flowchart LR
    Request["User query / batch"] --> Route["Routing and prefix lookup"]
    Route --> Weights["HBF: weights, experts, vector index"]
    Weights -- "bulk 4 KiB-aligned reads" --> HBM["HBM: active layers and live KV cache"]
    HBM --> Decode["Token decode"]
    Decode -- "evicted KV cache" --> Pool["Pod flash tier (CMX) or local SSD"]
    Pool -. "prestaged before decode" .-> HBM
    Object["Object store / HDD"] -. "model load, cold refill" .-> Weights
```

## TCO Rationale For Inference

The first lever is GPU count. Large models are often sharded across accelerators only to find enough memory. Sandisk's Investor Day simulation, as relayed by Goldman Sachs and Korean press, showed four HBF-equipped GPUs matching the token output of eight HBM-only GPUs on large models.[^S403] SK hynix's H3 study, which put eight HBF stacks next to eight HBM3E stacks and a B200 GPU, reported up to 2.69x better performance per watt and up to 18.8x larger batches with a 10-million-token KV cache.[^S411] Both are supplier simulations, not measurements of hardware.

The second lever is utilization. Inference infrastructure earns money when it serves tokens, and a GPU stalled on data movement does not. HAVEN modeled up to 20x higher reranking throughput and up to 40x lower latency on billion-scale vector datasets against GPU-DRAM and GPU-SSD systems.[^S100]

The third lever is supply. HBM uses leading-edge DRAM wafers and advanced packaging. NAND uses neither of those front-end lines, and TrendForce expects NAND to move into oversupply during 2027 while DRAM stays tighter for longer.[^S419][^S294] That relative-price shift favors any architecture that substitutes flash for DRAM, whether through HBF or through SSD tiers.

There is an offsetting cost. Every HBF stack placed on the interposer displaces an HBM stack or enlarges the package. A trace-driven study that priced this trade found that losing near-tier capacity and bandwidth outweighed the faster flash.[^S407] Savings depend on HBF adding memory sites, not replacing them.

## Evidence So Far

The published studies agree on the mechanism and disagree on the verdict because they test different data.

| Study | Setup | Result | What it implies |
|---|---|---|---|
| SK hynix H3 (February 2026) | 8 HBM3E + 8 HBF stacks beside a B200, simulated | Up to 2.69x performance per watt; up to 18.8x batch size | Strong when HBF adds capacity beside a full set of HBM[^S411] |
| HAVEN (March 2026) | On-package HBF for vector reranking, modeled | Up to 20x throughput, up to 40x lower latency | Large, structured, read-heavy data suits HBF[^S100] |
| Peking University et al. (August 2026, revised December) | HBF replaces the SSD tier of a KV-cache pool; four production traces, H100 and B200 profiles | End-to-end latency 2–5.5x worse; goodput 1.1–2.7x lower | Transient KV cache is write-heavy and is a poor fit without new placement policy[^S407] |
| Spec-based simulator (December 2026) | OCP v0.7.0 device model; 17 language models | Matches specified peak bandwidth within 0.32%; writes at 0.3% of traffic raise p99 read latency 15x | Peak numbers are reachable, but mixed traffic breaks them[^S406] |

The practical reading is that HBF should hold weights first. Weights are identical for every request, change only when a model is redeployed and are streamed in large sequential reads. KV cache is per-session, grows with every token and is evicted constantly. SK hynix itself noted in the H3 work that write performance matters for KV-cache use and that a better base-die controller will be needed.[^S411]

## Software Requirements

HBF is not plug-and-play. Because the specification exposes a linear address space with no translation layer, the runtime must decide what lives in HBF, interleave it across channels, issue aligned reads and budget writes.[^S406] SK hynix's Lee Seung-pil told a December 2026 workshop that building the software ecosystem is the most important task, ahead of the device itself.[^S405]

Four functions matter most. Placement decides which experts, layers or indexes justify HBF. Prefetch hides microsecond latency by requesting data before the compute kernel needs it. Write control batches or refuses small updates, since NAND wears out and writes stall reads. Wear reporting closes the loop: the specification exposes average program/erase counts to the host so that software can rotate data.[^S407]

Workload fit follows from these limits. Weight streaming and vector search are predictable enough to prefetch. HAVEN's reranking and NVLLM, which offloads feed-forward computation into 3D NAND for edge inference, both rely on structured, page-aligned access.[^S100][^S101] Tiny, random, synchronous reads during decode remain a poor match.

Benchmarks need the same realism. Sequential bandwidth alone will not validate HBF. Useful acceptance tests cover weight streaming at the model's real layer sizes, vector reranking, mixed read sizes with a background write load, several tenants at once, sustained operation at package temperature, and recovery after a die or channel fails. Suppliers can otherwise quote a grade's peak figure while missing the conditions that justify a new tier.

Security and multi-tenancy also move closer to the accelerator. Unlike DRAM, HBF keeps its contents after power-off, so operators need encryption, secure erase and isolation for customer weights and embeddings. The OCP workstream lists management, telemetry and reliability features in its scope.[^S401]

## Vendor And Ecosystem Positions

**Sandisk** is the lead sponsor. It taped out the first memory die in the fiscal quarter ended 2 October 2026, describes customer conversations as "robust" and has named no customer.[^S402] Broker notes from its August Investor Day put mass production in 2028.[^S403]

**SK hynix** co-authored the specification and sells HBF as part of a tiered-memory portfolio next to HBM, DRAM and SSDs.[^S284] Its stated goal is more than ten times the capacity of HBM and more than a hundred times the bandwidth of an SSD, and it showed a target configuration of an AI workstation with two HBF stacks, 640GB of memory and 3.2 TB/s.[^S405] It gave no HBF production date in the August announcement, which did date its next enterprise SSD generation.[^S284]

**Google and Tenstorrent** joined the consortium and helped validate the specification.[^S400] Broker notes also list Meta; SK hynix described Meta as one of about 25 companies giving input, a looser role.[^S403][^S405]

**Samsung** has its own concept, zNAND-O, using TSVs and a UCIe interface. Samsung targets on-device AI, 4- and 8-layer versions and 2028 availability, and says the application differs from HBF.[^S408]

**Kioxia** said in March 2026 that HBF was "under investigation" with NVIDIA leading interconnect discussions, and flagged cost and production efficiency as concerns.[^S409] Its June 2026 Investor Day put its AI investment behind PCIe drives and did not present an HBF product.[^S422]

**NVIDIA, AMD, Broadcom, Intel, Marvell, Micron and Qualcomm** had expressed no interest in the consortium when the specification was released.[^S410] TrendForce noted ten days later that NVIDIA had announced no plan to adopt HBF.[^S403] None of the sources used here names an accelerator with committed HBF sites.

## Adoption Roadmap

The first phase, now under way, is specification and silicon. A follow-up specification with added functions is due in January 2027.[^S405] Sandisk's first dies are in the fab.[^S402]

The second phase is sampling and proof of concept during 2027. Useful signals will be measured bandwidth per watt, sustained rather than peak throughput, read latency under mixed traffic, and data retention next to a hot processor.

The third phase is platform design-in. Accelerator packages are fixed years ahead, so a chip that ships in 2028 or 2029 must commit to HBF sites soon after samples arrive. Custom silicon from cloud companies is the likelier first home because the same company controls the chip, the package and the software. Card-level or link-attached HBF could move sooner.

The fourth phase is volume. In February 2026 Sandisk and SK hynix themselves placed the pick-up in demand around 2030.[^S098] That remains the most useful planning date.

## Risks And Open Questions

**Latency and granularity.** NAND cannot behave like DRAM. The specification does not publish sense times, and the simulator had to assume 2 microseconds.[^S406] Real parts may be slower.

**Endurance and heat.** Writes exhaust NAND cells, and heat accelerates both wear and data loss. The KV-cache study projected thermal throttling below peak bandwidth and a shorter life than the SSD pool it replaced.[^S407]

**Workload fit.** Attention variants, KV compression and better SSD tiers can all shrink the problem HBF solves. HBF's case is strongest if model weights keep growing faster than HBM capacity per package.

**Competing tiers.** CMX-class flash, high-IOPS drives, CXL memory and larger HBM stacks all address part of the same bottleneck and need less redesign. The comparison is in [03-hbf-vs-hbm-vs-cxl.md](03-hbf-vs-hbm-vs-cxl.md).

**Serviceability.** A failed SSD is swapped in minutes. A failed HBF stack on an interposer takes the accelerator with it. Operators will need spare channels, predictive failure data and a clear policy for running a package with degraded flash.

**Supplier concentration.** Two vendors wrote the specification and only one has disclosed a tape-out. Buyers that insist on second sources will wait for SK hynix silicon or for Samsung or Kioxia to join.

**Schedule.** The first sample date has already slipped from the second half of 2026 to calendar 2027, and the first inference hardware that was due in early 2027 will slip with it.[^S099][^S402]

## Bottom Line

HBF moved from concept to specification to first tape-out in 2026. It has not moved to working samples, named customers or measured performance. Investors should treat it as an option on 2028–2030, with no contribution in supplier guidance today. Engineers should plan for weights and indexes first and treat KV cache as unproven.

The next file, [02-hbf-standardization.md](02-hbf-standardization.md), covers the specification, governance and timeline in detail.

## Sources

[^S047]: Kioxia's new 5TB, 64 GB/s flash module puts NAND toward the memory bus for AI GPUs, Tom's Hardware, published 2025-08-23, https://www.tomshardware.com/pc-components/gpus/kioxias-new-5tb-64-gb-s-flash-module-puts-nand-toward-the-memory-bus-for-ai-gpus-hbf-prototype-adopts-familiar-ssd-form-factor
[^S048]: High Bandwidth Memory overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/High_Bandwidth_Memory
[^S098]: SK hynix and SanDisk announce High Bandwidth Flash standard for inference AI servers, Tom's Hardware, published 2026-02, exact day not captured in accessed search result, https://www.tomshardware.com/pc-components/ssds/sk-hynix-and-sandisk-announce-new-high-bandwidth-flash-speedy-hbf-standard-is-targeted-at-inference-ai-servers
[^S099]: SanDisk and SK hynix to standardize High Bandwidth Flash memory, Tom's Hardware, published 2025-08-07, https://www.tomshardware.com/tech-industry/sandisk-and-sk-hynix-join-forces-to-standardize-high-bandwidth-flash-memory-a-nand-based-alternative-to-hbm-for-ai-gpus-move-could-enable-8-16x-higher-capacity-compared-to-dram
[^S100]: HAVEN: High-Bandwidth Flash Augmented Vector Engine for Large-Scale Approximate Nearest-Neighbor Search Acceleration, arXiv, published 2026-03-01, https://arxiv.org/abs/2603.01175
[^S101]: NVLLM: A 3D NAND-Centric Architecture Enabling Edge on-Device LLM Inference, arXiv, published 2026-04-28, https://arxiv.org/abs/2604.25699
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S400]: Sandisk and SK hynix Advance Global Standardization of High Bandwidth Flash with Release of First OCP Technical Specification, Sandisk, published 2026-08-03, https://www.sandisk.com/company/newsroom/press-releases/2026/2026-08-03-Sandisk-and-sk-hynix-advance-global-standardization-of-hbf
[^S401]: High Bandwidth Flash workstream page, Open Compute Project, published 2026-08-31, https://www.opencompute.org/projects/semi-private-workstreams/high-bandwidth-flash/
[^S402]: SanDisk (SNDK) Q1 2027 Earnings Call Transcript, The Motley Fool, published 2026-10-30, https://www.fool.com/earnings/call-transcripts/2026/10/30/sandisk-sndk-q1-2027-earnings-call-transcript/
[^S403]: Sandisk Reportedly Tapes Out First HBF Product, Targets 2027 Samples and 2028 Production, TrendForce News, published 2026-08-14, https://www.trendforce.com/news/2026/08/14/news-sandisk-reportedly-tapes-out-first-hbf-product-targets-2027-samples-and-2028-production/
[^S405]: SK hynix to publish new HBF specification in January and expand cooperation with Google (in Korean), iNews24, published 2026-12-02, https://www.inews24.com/view/2033187
[^S406]: A Discrete-Event Simulation Framework for High-Bandwidth Flash, arXiv, published 2026-12-03, https://arxiv.org/abs/2612.04793
[^S407]: HBF Sucks? A Full-Stack Characterization of High-Bandwidth Flash for KV-Centric LLM Serving, arXiv, published 2026-08-12 (v5 2026-12-06), https://arxiv.org/abs/2608.11668
[^S408]: Samsung Debuts New 3D HBM, Flash Memory Technologies, Mark LaPedus, published 2026-08-04, https://marklapedus.substack.com/p/samsung-debuts-new-3d-hbm-flash-memory
[^S409]: Kioxia eyes GPU memory stack with high-bandwidth flash push, Blocks & Files, published 2026-03-20, https://www.blocksandfiles.com/flash/2026/03/20/kioxia-eyes-gpu-memory-stack-with-high-bandwidth-flash-push/5210520
[^S410]: New HBF spec outlines tech that can give GPUs terabytes of extra memory, Tom's Hardware, published 2026-08-04, https://www.tomshardware.com/pc-components/ssds/sandisk-and-sk-hynix-unveil-hbf-spec-up-to-16-hi-nand-stacks-3-tb-s-bandwidth-ucie
[^S411]: SK hynix Unveils AI Chip Architecture with HBF, Reportedly Boosts Performance per Watt by Up to 2.69x, TrendForce News, published 2026-02-12, https://www.trendforce.com/news/2026/02/12/news-sk-hynix-unveils-ai-chip-architecture-with-hbf-reportedly-boosts-performance-per-watt-by-up-to-2-69x/
[^S413]: Introducing NVIDIA BlueField-4-Powered CMX Context Memory Storage Platform for the Next Frontier of AI, NVIDIA Technical Blog, published 2026-03-16, https://developer.nvidia.com/blog/introducing-nvidia-bluefield-4-powered-inference-context-memory-storage-platform-for-the-next-frontier-of-ai/
[^S419]: NAND Flash Prices Set to Decline in 2027 as Chinese CSP Order Cuts Outweigh North American Demand Growth, TrendForce, published 2026-11-19, https://www.trendforce.com/presscenter/news/20261119-13314.html
[^S422]: Kioxia Investor Day 2026 presentation with script, Kioxia Holdings, published 2026-06-02, https://www.kioxia-holdings.com/content/dam/kioxia-hd/en-jp/ir/library/event/asset/Kioxia_Investor_Day_2026_en_script.pdf
