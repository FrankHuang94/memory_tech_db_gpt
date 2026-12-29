# Computational Storage And Near-Memory Compute

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- **Memory is moving to the compute die faster than compute is moving into memory.** d-Matrix, Qualcomm and Micron have all disclosed DRAM stacked directly with logic. Qualcomm plans samples in 1H27 and Micron targets 2028, so none ships in volume today.[^S453][^S454][^S457]
- **SRAM-first inference chips are the version already on sale.** NVIDIA put its Groq-derived LPX rack into full production in August 2026. Each rack holds 128 GB of SRAM at 40 PB/s, and it works beside HBM-based Rubin GPUs, not in place of them.[^S449][^S450]
- **DRAM PIM from the large memory makers is still pre-commercial.** Samsung measured 3.01x token output from LPDDR5X-PIM on its own edge accelerator. The first product candidate, an AI PC chip called GAIA, could enter production as early as 2027.[^S451]
- **The LPDDR6-PIM standard matters more than any single chip.** JEDEC's first specification was reported near final in August, and no publication announcement was found by the cut-off date. SK hynix's roadmap places LPDDR6-PIM around 2028.[^S451][^S036]
- **Computational storage has survived as a controller feature.** ScaleFlux, an early specialist, now describes itself as a silicon platform supplier and says hyperscalers have only recently learned to exploit its transparent compression.[^S455]

Computational storage and near-memory compute rest on the same economic claim: data movement is too expensive, so some computation should move toward the bytes. Computational storage pushes work into or beside SSDs. Near-memory compute pushes it into CXL devices, DRAM banks, HBM base dies, or DRAM stacked on logic. The categories overlap, because CXL SSDs, CXL expanders, and stacked-DRAM accelerators all ask where filtering, compression, search, security, or KV-cache selection should run.

```mermaid
flowchart TB
    App["Application / runtime"] --> Host["Host CPU / GPU"]
    Host --> NVMe["NVMe SSD path"]
    Host --> CXL["CXL memory path"]
    Host --> DRAMp["DRAM-PIM path"]
    Host --> Stack["Memory-on-logic path"]
    NVMe --> CSD["Compression, crypto, filtering<br/>shipping"]
    CXL --> NDP["Inline compression announced, sampling in 1Q27<br/>KV-cache selection in demos"]
    DRAMp --> PIM["LPDDR-PIM, GDDR6-AiM, HBM-PIM<br/>pre-commercial"]
    Stack --> SRAM["SRAM-first: Groq 3 LPX, Cerebras<br/>shipping"]
    Stack --> D3["Stacked DRAM: Raptor, HBC, vHBM<br/>2027-2028"]
```

## Why The Idea Keeps Returning

The classical server I/O stack treats storage as a passive block device and memory as a passive load/store substrate. That model breaks down when workloads move petabytes through CPUs only to discard most bytes after filtering, decompression, hashing, scans, or vector search. The benefit of near-data processing is not that an SSD controller is faster than a GPU. The host simply avoids spending PCIe bandwidth, DRAM bandwidth, and CPU cycles on data that a local engine can reduce first.

Large-model inference has sharpened the case. Generating tokens one at a time is limited by memory bandwidth, not arithmetic, and dominates run time in most serving workloads.[^S453] The energy ladder explains the direction of travel. By d-Matrix's figures, on-die SRAM costs about 50 fJ per bit, vertical DRAM-on-logic links 0.3–0.4 pJ, and 2.5D HBM4 systems 2.5–5 pJ once chip-level energy is included.[^S453]

The difficulty is that the compute must be programmable enough to matter, simple enough to verify, and cool enough to survive inside a memory or storage thermal envelope. A 2025 survey of computational storage noted commercial devices such as Samsung SmartSSD and ScaleFlux drives.[^S127] The sector's stop-start history follows from that tension. The architecture is compelling, while programmability and standard software have lagged.

## Computational Storage: From SmartSSD To Compression SSDs

Samsung's SmartSSD, developed with Xilinx, put an FPGA beside the NAND. It effectively faded after its second generation, held back by Gen3 limits, hardware complexity, and the shift of AI spending toward capacity and accelerator memory.[^S126] The customer had to write and validate kernels, manage deployment, and trust a storage device with application logic.

ScaleFlux took the narrower path of fixed-function compression. Its CSD 5320 is a PCIe Gen5 enterprise SSD with built-in compression, up to 128 TB of physical and 256 TB of effective capacity, and tested compressible reads above 14 GB/s.[^S125] The benefit appears in ordinary storage metrics, and the host needs no custom kernels. The value still depends on compressibility. Logs, telemetry, and JSON benefit, while already-compressed media does not.

The company's own repositioning is the best reality check. In October 2026 ScaleFlux said it now sells controllers, firmware, and reference designs instead of drives. It said transparent compression found limited uptake at first, and that CXL attached to NAND is still at an early pilot stage. Its next parts are a PCIe 6.0 SSD controller, with availability targeted for mid-2027, and a CXL 3.2 memory controller.[^S455] Computational storage has not become a category that buyers specify by name. It is a set of functions inside merchant and custom controllers.

## SSD-Near-Data Research

Recent research is trying to make SSD-side compute less brittle. Conduit, a January 2026 paper, notes that SSDs support in-storage processing, processing in the SSD's DRAM, and in-flash processing. Its compiler and runtime choose among them at instruction granularity, and it claims a 1.8x speedup over the best prior offloading policy with 46% less energy.[^S128]

The WIO paper, retitled ReFlux in its August 2026 revision, argues that no computational storage platform has achieved broad deployment because device processors throttle under heat and vendor interfaces are opaque. It proposes migratable WebAssembly storage actors on CXL SSDs, so logic can move between host and device as conditions change. The revision reports more than twice the throughput of thermally throttled drives under 30-minute sustained writes.[^S129] Both papers treat offload as a placement decision that needs a cost model, closer to query planning than to SSD procurement.

## NVMe-oF, SmartNICs, And Security Offload

When NVMe devices sit behind a fabric, the near-data engine may be in the drive, a storage server, or a DPU. A 2025 sNVMe-oF paper proposed confidentiality, integrity, and freshness guarantees using confidential-computing-capable SmartNIC accelerators, with as little as 2% degradation for synthetic patterns and AI training.[^S130]

NVIDIA has turned this into a product tier. Its CMX platform uses BlueField-4 to manage NVMe SSDs as a pod-level KV-cache tier and offloads data integrity and encryption from the host.[^S452] The compute sits in the DPU, not in the drive. For buyers the label is unimportant. For suppliers it decides whether the extra gates and SRAM accrue to the SSD controller, the DPU, or the CXL device.

## CXL Near-Memory Compute

CXL lets the host reach device memory with load/store semantics.[^S105] A passive expander adds capacity; an active one can compress, filter, or select data before it crosses the link, which raises effective bandwidth.

Inline compression is the first function to reach product specifications. Marvell's second-generation Structera X offers LZ4 at up to 250 GB/s and samples in 1Q27.[^S434] SK hynix demonstrated CMM-Ax, a CXL module with embedded compute, on long-context serving at the October 2026 OCP summit without publishing performance figures.[^S437]

The research claims are larger. CXL-NDP reported 43% higher throughput, 87% longer maximum context, and a 46.9% smaller KV cache without accuracy loss.[^S109] A 2025 paper on computational CXL memory reported up to 50.4% lower end-to-end runtime through better host-device coordination.[^S132] A processing-near-memory design for 1M-token inference moved token-page selection into the CXL device and claimed up to 21.9x throughput and up to 60x lower energy per token.[^S133] A 2024 paper argued that low-overhead, memory-mapped invocation is essential, because slow device commands suit only coarse kernels.[^S134] These are evaluations by the authors against baselines they chose, not product results.

CXL hybrid memory is the variant closest to deployment. ITME pairs a small amount of DRAM with SSD capacity behind a CXL interface and moves weights and prefix caches ahead of need, using SK hynix modules and Gen5 SSDs in its evaluation.[^S246] The compute involved is modest, mainly prefetching and data movement, which is why it is easier to deploy than general kernels.

## PIM In DRAM: HBM, GDDR, And LPDDR

Processing-in-memory places arithmetic beside the DRAM banks. Samsung announced HBM-PIM in 2021, with a DRAM-optimized AI engine inside the memory banks.[^S048] Five years later no PIM product from a major DRAM maker has reached volume. A 2026 study using Samsung's Aquabolt-XL reported up to 14.9 GFLOP/s on a single HBM pseudo-channel for matrix tiles, which shows feasibility and also how far bank-level engines are from replacing a GPU.[^S135]

The commercial effort has shifted to LPDDR, where power matters most and volumes are large. At Hot Chips in August 2026 Samsung compared LPDDR5X-PIM with ordinary LPDDR5X on the same edge accelerator:

| Measure | LPDDR5X | LPDDR5X-PIM | Change |
|---|---|---|---|
| Test workload time | 12.3 s | 5.4 s | 2.28x faster |
| Output rate (tokens per second) | 27.0 | 81.3 | 3.01x |

Source: TrendForce, citing ZDNet Korea's report of Samsung's presentation.[^S451] An address-alignment mode lets the part work with existing memory controllers. Samsung's GAIA chip, built on its 4 nm process, is reported to be in validation with Lenovo and HP, and would be the first commercial use of PIM if it ships.[^S451]

SK hynix's AiMX card, built around GDDR6-AiM, was still described as a prototype in 2026.[^S451] LPDDR6-PIM is the more consequential step, because a JEDEC standard would let customers source the same commands from several suppliers. Single-vendor interfaces have been an obstacle to adoption alongside immature software.

The constraint on all PIM is programmability. Memory arrays excel at bandwidth and local parallelism, but reductions, synchronization, and control flow pull work back to the host. PIM fits matrix-vector, elementwise, embedding, and attention kernels. It fits poorly with training that needs high precision and frequent reductions.

The HBM base die is a related route. It is a logic die under the DRAM stack, so work can move there without changing the DRAM. SK hynix's HBM4E uses a 12 nm base die, and NVIDIA's NVHBM places its own memory controller in the base die. NVIDIA claims this frees up to 25% of accelerator area and cuts HBM power by 15%, without third-party verification.[^S282][^S298] The function moved so far is control, not arithmetic. It still establishes the commercial pattern for later compute functions: the customer specifies the logic, and the memory vendor supplies the stack.

## SRAM-First Inference Chips

A second route skips DRAM for the hottest data. NVIDIA licensed Groq's technology on a non-exclusive basis in December 2025 and hired its leaders, in a deal reported to be worth as much as $20 billion.[^S431] The resulting Groq 3 LPX rack links 256 processors, each with 500 MB of SRAM at 150 TB/s.[^S450] In NVIDIA's design the Rubin GPUs run full-context attention from HBM, while LPX runs the latency-sensitive feed-forward layers of each decode step.[^S450] Nebius was the first cloud to adopt it.[^S449]

Cerebras applies the same principle at wafer scale. It reported core revenue of $231 million in 3Q26, up 70%, with $26.1 billion of remaining performance obligations, and has signed AWS, Oracle, and Microsoft in 2026. Management markets the absence of HBM as a supply advantage while memory is short.[^S456]

Capacity is the limit. A whole LPX rack holds 128 GB of SRAM, less than four 36 GB HBM4 stacks.[^S450][^S454] An SRAM cell is roughly ten times larger than a DRAM cell, and leakage reaches tens of watts at gigabyte scale.[^S453] SRAM-first systems therefore spread models across many chips or hold only part of the model. They change how much HBM is needed per token at the low-latency end of the market. They do not remove the need for a large DRAM tier.

## DRAM Stacked On Logic

Vertical stacking tries to combine DRAM density with near-SRAM bandwidth.

| Design | Structure | Claimed benefit | Status |
|---|---|---|---|
| d-Matrix Raptor | TSMC N4 logic on custom DRAM, 36 µm face-to-face bonds, 32 GB per card | About 100 TB/s; 0.37 pJ/bit for the vertical link | Presented at Hot Chips 2026, not shown running; no volume date given there[^S453] |
| Qualcomm HBC | LPDDR stacked on a compute die | More than 5x HBM4's bandwidth per watt, measured by Qualcomm | First silicon validated; AI250 samples 1H27[^S457] |
| Micron vEIM | LPDDR on logic for edge devices | 2 TB/s at under 1 pJ/bit | Targeted for 2028[^S454] |
| Micron vHBM | DRAM stack on top of the processor | Greater bandwidth at lower power than HBM | Targeted for 2028[^S454][^S271] |

The bandwidth and efficiency numbers are vendor claims, and heat is the shared problem. d-Matrix says DRAM retention falls from 32 ms at 85°C to 4 ms at 105°C, which forces eight times more refresh. It limits its stack to a single DRAM layer at no more than 0.5 W/mm² so that liquid cooling can hold the memory below 100°C.[^S453] Analysts at BNP Paribas expect vHBM to be used alongside conventional HBM for the same thermal reason.[^S454]

These designs matter to memory suppliers in two ways. They move value from a standard HBM cube to a co-designed part, where the customer or foundry owns more of the logic. They also change which DRAM is scarce. HBC uses LPDDR5X dies and may avoid CoWoS-class packaging, while Micron expects the wafers needed per bit to keep rising in vHBM, beyond the ratio of more than five to one against standard DRAM that it forecasts for HBM5.[^S457][^S271]

## Market Structure

Four layers have different risk.

1. **Fixed-function offload** in SSD controllers, DPUs, and CXL expanders: compression, crypto, checksum, erasure coding. It is commercial and measured in capacity, endurance, and watts.
2. **SRAM-first accelerators.** They are commercial and growing, but concentrated in a few vendors and customers.
3. **Memory-on-logic.** It is the most strategic layer for DRAM makers, and unproven in volume before 2027.
4. **Programmable near-data platforms and DRAM PIM.** They need standards, compilers, and a second source.

For semicap, computational storage creates no wafer category. It adds logic area, SRAM, and validation work to controllers. Memory-on-logic does matter to equipment demand, because it requires hybrid or fine-pitch bonding, TSV processing, and known-good-die testing outside the traditional HBM flow.

## Adoption Barriers

**Software transparency** comes first. Enterprises hesitate to move application logic into storage or memory unless failure semantics are routine. Reversible offload and programmer-transparent frameworks recur in research for this reason.[^S128][^S129]

**Thermal headroom** is second. SSDs run close to power limits under sustained writes. In DRAM, compute competes with refresh and retention, as Raptor's 105°C figures show.[^S453]

**Standardization** is third. A buyer wants portability across devices, security isolation, and observability. Compression inside an NVMe or CXL device passes that test, because the interface stays standard. PIM will not pass until LPDDR6-PIM is published and supported by more than one supplier.

## Workload Fit

The best workloads combine high data reduction, predictable kernels, and little synchronization. Compression fits because every byte already crosses the controller. Encryption, authentication, and metadata checks fit because they sit in the I/O path. Scan filtering fits when predicates are simple and datasets are large.

The weakest workloads have branch-heavy control flow, small working sets, or tight host interaction. If the host must invoke a kernel for every small object, command overhead dominates. Full SQL execution inside a drive is hard, because query plans, transactions, and isolation are system-level concerns.

LLM inference is a different fit. The kernels are simple and the data volume is very large. KV-cache management, token-page selection, and low-precision weight movement can dominate long-context serving.[^S109][^S133] Value is measured in effective context length, GPU idle time, and energy per token, not in SSD IOPS. Vector search is also a candidate, provided that offload does not reduce recall.

## Buyer Diligence Checklist

1. What fraction of wall-clock time is data movement, not compute?
2. How much of that movement can be removed before PCIe, CXL, Ethernet, or HBM interfaces?
3. Does the device return identical results, or is behavior approximate?
4. Who debugs failures when a memory or storage device executes code?
5. Does the application still run when the device is absent, throttled, or upgraded?
6. For stacked DRAM, what are the retention, refresh, and repair assumptions at the maximum junction temperature?
7. Is there a second source for the memory die and for the programming interface?

A compression SSD answers these cleanly. A KV-cache accelerator must answer them at the model-serving layer. A programmable platform must also cover kernel loading, sandboxing, observability, and fleet rollout. The more general the accelerator, the heavier the operational burden.

## Outlook

Computational storage is unlikely to become a broad replacement for ordinary NVMe SSDs. Compression, integrity, and security offloads will look like normal controller and DPU features. CXL near-memory compute will appear first at hyperscalers that control software placement. LPDDR-PIM has its first real product test in 2027, in AI PCs.

The change since mid-2026 is on the accelerator side. Inference vendors now treat memory placement as the main design variable, with SRAM-first chips in production and stacked DRAM scheduled for 2027–2028. Near-data compute remains a placement decision, not a memory type: the practical question is where the cheapest correct operation should run. Stacked DRAM shifts more of the answer, and more of the margin, to whoever owns the logic die.

## Sources

[^S036]: SK hynix reveals DRAM development roadmap through 2031, Tom's Hardware, published 2025-11-01, https://www.tomshardware.com/pc-components/dram/sk-hynix-reveals-dram-development-roadmap-through-2031-ddr6-gddr8-lpddr6-and-3d-dram-incoming
[^S105]: Compute Express Link overview, Wikipedia, Crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/Compute_Express_Link
[^S109]: Amplifying Effective CXL Memory Bandwidth for LLM Inference via Transparent Near-Data Processing, arXiv, published 2025-09-03, https://arxiv.org/abs/2509.03377
[^S125]: ScaleFlux CSD 5320 compression SSD review summary, TechRadar, published 2025-09-21, https://www.techradar.com/pro/like-nothing-else-out-there-scaleflux-extraordinary-ssd-compresses-datasets-on-the-fly-and-delivers-equally-extraordinary-performance-says-review
[^S126]: Samsung and AMD SmartSSD computational storage retrospective, TechRadar, published 2025-09-16, https://www.techradar.com/pro/samsung-and-amd-made-a-revolutionary-ssd-together-then-it-was-left-to-wither-in-the-shadows-and-nobody-knows-exactly-why
[^S127]: Revisiting Computational Storage for Data Integrity and Security, arXiv, published 2025-04-12, https://arxiv.org/abs/2504.15293
[^S128]: Conduit: Programmer-Transparent Near-Data Processing Using Multiple Compute-Capable Resources in Solid State Drives, arXiv, published 2026-01-24, https://arxiv.org/abs/2601.17633
[^S129]: WIO: Upload-Enabled Computational Storage on CXL SSDs, arXiv, published 2026-04-02, https://arxiv.org/abs/2604.02442
[^S130]: sNVMe-oF: Secure and Efficient Disaggregated Storage, arXiv, published 2025-10-21, https://arxiv.org/abs/2510.18756
[^S048]: High Bandwidth Memory overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/High_Bandwidth_Memory
[^S132]: Offloading to CXL-based Computational Memory, arXiv, published 2025-12-04, https://arxiv.org/abs/2512.04449
[^S133]: Scalable Processing-Near-Memory for 1M-Token LLM Inference, arXiv, published 2025-10-31, https://arxiv.org/abs/2511.00321
[^S134]: Low-overhead General-purpose Near-Data Processing in CXL Memory Expanders, arXiv, published 2024-04-30, https://arxiv.org/abs/2404.19381
[^S135]: AME-PIM: Can Memory be Your Next Tensor Accelerator?, arXiv, published 2026-04-30, https://arxiv.org/abs/2604.27808
[^S246]: ITME: Inference Tiered Memory Expansion with Disaggregated CXL-Hybrid Memories, arXiv, published 2026-06-10, https://arxiv.org/abs/2606.12556
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S431]: Nvidia licenses Groq's inferencing chip tech and hires its leaders, Network World, published 2025-12-30, https://www.networkworld.com/article/4112131/nvidia-licenses-groqs-inferencing-chip-tech-and-hires-its-leaders.html
[^S434]: Marvell Unveils Second-generation Structera X CXL 3.2 Memory Expanders, Marvell Technology, published 2026-10-12, https://www.marvell.com/company/newsroom/marvell-structera-x-cxl-3-2-memory-expanders-ai-inference.html
[^S437]: SK hynix Presents Its Next-Generation AI Infrastructure Vision at OCP Global Summit 2026, SK hynix Newsroom, published 2026-10-16, https://news.skhynix.com/en/ocp-global-summit-2026/
[^S449]: NVIDIA Advances Vera Rubin Inference With New LPX and CPX Platforms, NVIDIA Blog, published 2026-08-24, https://blogs.nvidia.com/blog/vera-rubin-lpx-spectrum-x-nvlink-fusion/
[^S450]: Inside NVIDIA Groq 3 LPX: The Low-Latency Inference Accelerator for the NVIDIA Vera Rubin Platform, NVIDIA Technical Blog, published 2026-03-16, https://developer.nvidia.com/blog/inside-nvidia-groq-3-lpx-the-low-latency-inference-accelerator-for-the-nvidia-vera-rubin-platform/
[^S451]: Samsung's 4nm GAIA Could Mark First PIM Commercialization in AI PCs, TrendForce, published 2026-08-26, https://www.trendforce.com/news/2026/08/26/news-samsungs-4nm-gaia-could-mark-first-pim-commercialization-in-ai-pcs-mass-production-as-early-as-2027/
[^S452]: NVIDIA CMX Context Memory Storage Platform product page, NVIDIA, accessed 2026-12-29, no stable page publish date listed, https://www.nvidia.com/en-us/data-center/ai-storage/cmx/
[^S453]: d-Matrix Raptor 3D-DRAM Accelerator for Generative Inference at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/d-matrix-raptor-3d-dram-accelerator-for-generative-inference-at-hot-chips-2026/
[^S454]: Micron skipping planned NAND generation (covers the October 2026 vHBM and vEIM roadmap), Blocks and Files, published 2026-10-22, https://www.blocksandfiles.com/flash/2026/10/22/micron-skipping-planned-nand-generation/5304729
[^S455]: ScaleFlux Moves from Computational Storage to a Silicon Platform for the AI Data Pipeline, Security Storage und Channel Germany, published 2026-10-14, https://security-storage-und-channel-germany.de/language/en/scaleflux-moves-from-computational-storage-to-a-silicon-platform-for-the-ai-data-pipeline/
[^S456]: Cerebras (CBRS) Q3 2026 Earnings Call Transcript, The Motley Fool via Yahoo Finance, published 2026-11-13, https://finance.yahoo.com/markets/stocks/articles/cerebras-cbrs-q3-2026-earnings-150350547.html
[^S457]: Qualcomm Completes HBC Validation, Claims 5x+ HBM4 Bandwidth Efficiency; AI250 Sampling in 1H27, TrendForce, published 2026-11-04, https://www.trendforce.com/news/2026/11/04/news-qualcomm-completes-hbc-validation-claims-5x-hbm4-bandwidth-efficiency-ai250-sampling-in-1h27
