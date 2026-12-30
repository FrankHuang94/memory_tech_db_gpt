# Power And Thermal Challenges

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- Power per stack is rising even as energy per bit falls. A KAIST roadmap puts HBM4 at 75–80 W per stack and HBM5 at about 100 W.[^S594][^S062] Vendors do not publish stack power, so these remain research estimates.
- HBM4E efficiency claims are modest against its speed gain. SK hynix claims more than 20% better power efficiency than HBM4 at pin speeds above 16 Gb/s, double the 8 Gb/s it lists for HBM4.[^S282][^S336]
- The hottest region is the die-to-die interface on the base die. Samsung shows power density there rising from 0.5 to more than 2.0 W/mm² between its HBM4E and HBM5 designs, and both Korean vendors have cooling structures planned for HBM5.[^S336][^S573]
- A Vera Rubin NVL72 rack is rated at 227 kW at maximum performance and 187 kW in its efficiency mode, with about 96% of heat captured by liquid.[^S592] The next rack, Kyber, is reported to have slipped to 2028.[^S593]
- Temperature sets refresh cost directly. DDR5 must refresh twice as often above 85 °C, and modeling of future 3D DRAM predicts new disturbance limits.[^S442][^S596]
- Stacking memory on the processor is the largest open thermal problem. Imec needed several combined measures, including a halved GPU clock, to bring a simulated HBM-on-GPU stack from 141.7 °C to 70.8 °C.[^S595]

Power and thermal behavior are now first-order memory-roadmap constraints. In AI systems memory is part of the heat source, the power-delivery problem, the package floorplan and the datacenter cooling loop. HBM stacks sit beside kilowatt-class accelerators, CXL devices add capacity through links that consume power, SSDs are moving into liquid-cooled trays, and advanced packages turn thermal gradients into reliability and yield risk.[^S061][^S062][^S228]

```mermaid
flowchart TB
    Workload["AI workload<br/>training, inference, vector search"] --> Traffic["Memory traffic"]
    Traffic --> HBM["HBM stack power and D2D PHY heat"]
    Traffic --> DDR["DDR/CXL capacity tier power"]
    Traffic --> SSD["SSD/NAND power and cooling"]
    HBM --> Package["Package thermal gradients"]
    DDR --> Rack["Rack power and airflow/liquid cooling"]
    SSD --> Rack
    Package --> Throttle["Throttling, reliability, guardband"]
    Rack --> Throttle
```

Power and thermals change what capacity means. A terabyte of memory that cannot be cooled at its target bandwidth is not usable at that bandwidth, and a stack with headline speed that throttles will not deliver platform throughput.

## HBM: Heat At The Interface

HBM's thermal problem is concentrated. The DRAM die and TSVs generate heat through the stack, but the hardest hotspot is the die-to-die PHY between the HBM base die and the processor.

```mermaid
flowchart LR
    DRAM["DRAM core dies<br/>thinner die, more oxide"] --> StackHeat["Stack heat"]
    Base["Base die / PHY"] --> D2D["Die-to-die PHY hotspot"]
    Logic["GPU / ASIC logic die"] --> D2D
    D2D --> Spread["iHBM blocks / Heat Path Block / heat spreader"]
    StackHeat --> Spread
    Spread --> Cool["Cold plate, liquid loop"]
```

### Power By Generation

| Generation | Bandwidth per stack | Vendor efficiency claim | Stack power estimate |
|---|---|---|---|
| HBM4 | 2 TB/s at base speed; 2.8 TB/s (Micron) to 3.3 TB/s (Samsung) | Micron: more than 20% better than its HBM3E. Samsung: about 40% better. SK hynix: more than 40% gain.[^S038][^S059][^S572] | 75–80 W (KAIST roadmap).[^S594] |
| HBM4E | Up to 4 TB/s at 16 Gb/s (derived) | SK hynix: more than 20% better than HBM4.[^S282] | Not published |
| HBM5 | About 4 TB/s in the KAIST roadmap; above 6 TB/s in Samsung's chart.[^S062][^S573] | Not published | About 100 W (KAIST roadmap).[^S062] |

The arithmetic behind these figures is simple. At 2 TB/s a stack moves 16 trillion bits per second, so each picojoule per bit costs 16 W. The KAIST estimate of 75 W therefore implies about 4.7 pJ/bit, and 100 W at 4 TB/s implies about 3.1 pJ/bit. If a 4 TB/s HBM4E stack kept HBM4's implied energy per bit it would draw about 150 W; a 20% cut in energy per bit would bring that to roughly 120 W. These are rough estimates, but they explain why energy per bit has to fall faster than it has so far.

Micron's first vertical edge memory targets less than 1 pJ/bit at 2 TB/s, or below 16 W for data transfer, because the connection to the processor is short.[^S569] NVIDIA claims its NVHBM base die reduces HBM power by 15% against standard HBM4E by integrating its own controller.[^S298] That figure has not been independently verified.

### Cooling Structures For HBM5

SK hynix's iHBM embeds thermally conductive, electrically insulating blocks in the PHY region and is claimed to cut thermal resistance by more than 30%.[^S061][^S336] Its IEDM 2026 paper gives a related result: an integrated cooling element beside the DRAM die lowered junction temperature by 20–30% in simulation.[^S442] Samsung's Heat Path Block uses separate pillars to carry heat to a spreader. Samsung says it lowers peak temperature by more than 35% when it covers more than half of the PHY, and that it has already been verified on HBM4E.[^S062][^S573] The two companies measure different quantities, so the percentages should not be compared.

Neither design is expected in mass production before 2028. SK hynix says iHBM cannot be retrofitted to products already in design because it needs co-design with the customer's processor.[^S336] Hybrid bonding is a second lever: SK hynix's data at 20-high show thermal resistance about 35% lower than TC-NCF and about 25% lower than MR-MUF, and Samsung claims more than 20% against thermocompression bonding.[^S572][^S335] Taller stacks make the problem worse, because thinner die leave proportionally more oxide in the heat path. SK hynix estimates a 2.2-fold increase in thermal burden across the HBM generations it compared.[^S336]

A supplier with good DRAM bits but weak package thermals can fail customer qualification, while one with lower headline speed and better sustained behavior can win. The market's move toward 8-high HBM4E also has a thermal benefit, because shorter stacks have a shorter heat path.

## Memory On The Processor

Samsung's zHBM and Micron's vHBM would remove the interposer and place DRAM directly on the accelerator. Samsung's example has four zHBM stacks with a 1,200 W GPU saving about 100 W of interface power.[^S573] The cost is that processor heat must pass through the memory, or memory heat through the processor.

Imec's simulation of four 12-high stacks on a GPU reached 141.7 °C without mitigation, against 69.1 °C for the same system in 2.5D form. Stack merging, extra thermal silicon, double-sided cooling and halving the GPU clock brought it to 70.8 °C. The lower clock slowed training steps by 28%, although throughput density remained above the 2.5D baseline.[^S595] University simulations at IEDM 2026 found similar gains only with diamond-based materials or dual-side liquid cooling.[^S442] Micron says vHBM will complement conventional HBM and is developing heat-spreading structures for it.[^S569]

## Package And EDA Guardbands

Heat moves through logic die, HBM stacks, interposers, substrates, underfills, thermal interface materials, spreaders and cold plates. The 3D-ICE 4.0 paper argued that 2.5D and 3D systems exceed what traditional compact thermal models handle, and reported faster simulation without losing accuracy.[^S228] A 2026 firmware co-optimization paper modeled Foveros Direct, PowerVia, EMIB-T, UCIe and HBM5 over a 90,000-step inference dataset and projected smaller guardbands, with silicon validation still pending.[^S229]

```mermaid
flowchart TB
    Floorplan["Chiplet/HBM floorplan"] --> ThermalModel["Thermal model"]
    WorkloadTrace["Workload trace"] --> ThermalModel
    ThermalModel --> Guardband["Voltage/frequency/thermal guardband"]
    Guardband --> Perf["Released compute or throttling"]
    Guardband --> Reliability["Electromigration, retention, package stress"]
    Reliability --> Feedback["Design and firmware feedback"]
    Feedback --> Floorplan
```

EDA and firmware now sit inside the memory performance story. A pessimistic model leads customers to over-cool or under-clock. An optimistic one leads to throttling and field failures. Samsung's IEDM 2026 study shows the value of better models: conventional extrapolation overestimated aging in the tail of 12-high HBM products and predicted failures that did not occur.[^S442] Samsung also plans thermal, voltage, process and aging sensors in custom HBM base die.[^S573]

## Rack Power And Liquid Cooling

HBM power is a visible share of rack power. The Vera Rubin NVL72 carries up to 1.15 TB of HBM4 per compute tray, which corresponds to 288 GB per GPU, or eight 36 GB stacks.[^S592] At the KAIST estimate of 75 W per stack, 576 stacks would draw about 43 kW, or 19% of the rack's 227 kW rating. This is a derived estimate, and actual power depends on utilization.

| System | Rack power | Cooling | Status |
|---|---|---|---|
| Vera Rubin NVL72 | 187 kW (MaxQ) to 227 kW (MaxP).[^S592] | About 96% liquid, 4% air; four 110 kW power shelves.[^S592] | NVIDIA's first HBM4 platform |
| Kyber NVL144 (Rubin Ultra) | No current official figure used here | Liquid cooling by default; 144 packages per cabinet.[^S593] | SemiAnalysis reports a slip of more than 12 months to 2028 because of midplane manufacturing problems.[^S593] |

The Kyber report matters for memory timing. The same July coverage said NVIDIA had moved Rubin Ultra from four compute die per package to two.[^S593][^S089] TrendForce expects AI server shipment growth of 28–29% in 2027, down from an earlier 36%.[^S296] The final Rubin Ultra memory configuration is not public.

Liquid cooling is a performance tool as well as a facilities choice. A 2025 study of H100 systems measured 41–50 °C under load with liquid cooling against 54–72 °C with air, and 17% higher performance.[^S257] A 2026 design paper for GB200 cold plates reported more than 35 °C lower maximum temperature than a baseline parallel-channel design.[^S258] Cooling geometry is being co-designed with package heat maps, and HBM needs its own allowance because its temperature limit is lower than the processor's.

```mermaid
flowchart TB
    Grid["Utility / datacenter power"] --> PSU["Rack power shelves<br/>4 x 110 kW on NVL72"]
    PSU --> Board["Bus bar, board regulators"]
    Board --> Package["Package substrate / interposer power network"]
    Package --> Logic["GPU / ASIC"]
    Package --> HBM["HBM stacks"]
    HBM --> Sensor["Telemetry: temperature, current, errors"]
    Sensor --> Scheduler["Firmware/runtime scheduler"]
    Scheduler --> HBM
```

Power also has to reach the package. If rail droop forces lower clocks, a delivery problem becomes a memory-bandwidth problem. Samsung presented on-chip capacitors built with DRAM cell structures at IEDM 2026, with more than 200 times the capacitance of conventional MOS capacitors, to stabilize power in 3D-stacked AI chips and HBM.[^S442] Its ISSCC 2027 HBM4E adds voltage-droop detection for wafer-level test.[^S561]

Infrastructure can become the long pole. Reporting on Micron's Singapore expansion said the site could need 400 to 500 power transformers, far more than a standard fab, while AI datacenters compete for the same equipment.[^S078]

## DRAM Refresh, Disturbance, And Temperature

DRAM power includes activation, refresh, leakage, termination and interface activity. Temperature links them. Leakage rises with temperature, so cells hold charge for less time and need more frequent refresh, which adds power and heat. Micron's 16Gb DDR5 data sheet specifies 8,192 refresh commands in 32 ms up to 85 °C and in 16 ms from 85 °C to 95 °C.[^S596] Each refresh blocks a bank, so a hotter device also loses bandwidth.

```mermaid
flowchart LR
    Temp["Higher temperature"] --> Leak["More leakage / weaker retention margin"]
    Leak --> Refresh["More refresh or tighter guardband"]
    Refresh --> Power["Higher memory power"]
    Power --> Temp
    Temp --> Error["More disturbance and error risk"]
    Error --> RAS["ECC, repair, throttling, page retirement"]
```

HBM makes the loop more visible because the stack sits beside a hot accelerator. Samsung reports refresh measurements at 120 °C on 12-high HBM built with its 1c cell, and attributes the result to lower leakage in the access transistor.[^S562] SK hynix's capacitor-less cell shows how strong the temperature effect is: retention falls from 8,000 seconds at 25 °C to 170 seconds at 85 °C.[^S442]

Read disturbance is the second problem. A 2025 study found column-based disturbance in DDR4 and HBM2 chips from three manufacturers that worsens with scaling.[^S237] DRAM makers are building defenses into the device: Samsung's LPDDR6 paper at ISSCC 2026 includes per-row activation counting.[^S563] Such counters and preventive refreshes consume area, bandwidth and power, so disturbance is also an energy issue. For 3D DRAM, a Georgia Tech model predicts thresholds of about 57,000 row and 120,000 column activations, and proposes a tracking scheme with under 1% performance cost.[^S442]

## CXL And Capacity-Tier Power

CXL expands memory capacity but shifts power and latency into links, switches, retimers and controllers. Heterogeneous tiers can reduce local DDR bandwidth under heavy CXL load, and one proposal throttles requests to preserve it.[^S245] The ITME paper reported higher throughput by using workload predictability to manage movement across tiers.[^S246]

```mermaid
flowchart LR
    GPU["GPU / CPU request"] --> Local["Local HBM or DDR"]
    GPU --> CXL["CXL-attached memory"]
    CXL --> LinkPower["Link + controller power"]
    CXL --> Tail["Higher latency / tail risk"]
    Local --> Contention["Bandwidth contention"]
    LinkPower --> TCO["Power and TCO"]
    Tail --> SLO["SLO compliance"]
    Contention --> SLO
```

KV caches, embedding tables and cold model weights may tolerate slower tiers if placement is predictable. Hot activation paths may not. A module that saves HBM capacity can still lose if it raises rack power, reduces DDR bandwidth or creates tail latency.

## NAND, SSD, And Storage Cooling

AI storage has moved SSDs into high-density racks beside GPUs. Micron's Vera Rubin announcement included PCIe 6.0 SSDs with 28 GB/s reads for liquid-cooled environments.[^S059] Storage that stays fan-cooled in a liquid-cooled rack leaves the operator paying for both systems.[^S256]

```mermaid
flowchart TB
    AI["AI node"] --> GPUHeat["GPU/HBM heat"]
    AI --> SSDHeat["SSD/NAND controller heat"]
    GPUHeat --> Liquid["Liquid cooling loop"]
    SSDHeat --> Air["Legacy fan cooling"]
    Air --> Mixed["Mixed cooling inefficiency"]
    Liquid --> Unified["Unified liquid-cooled rack"]
    Mixed --> TCO["Power, reliability, service burden"]
    Unified --> TCO
```

Controller power, DRAM cache, PCIe interfaces and drive density all matter. NAND generations help at the device level: Samsung claims more than 25% lower power for V10 than V9, and Kioxia's BiCS10 improves write and read power efficiency by 18% and 30%.[^S581][^S582] SK hynix projects a further 32% cut in energy per bit from ferroelectric NAND, which is still research.[^S442]

## PIM And Energy Per Token

Processing-in-memory reduces energy per moved bit as well as bandwidth demand. TokenStack, a 2026 HBM-PIM architecture/runtime paper for LLM inference, argued that KV-cache serving wastes resources when all HBM layers are treated uniformly; it proposed dense capacity layers plus PIM-enabled compute layers using the HBM4 logic die as a stack-local control point and reported 1.62x geometric-mean token-throughput improvement, 1.70x SLO-compliant serving-capacity improvement, and 30-47% lower per-token energy versus its AttAcc baseline.[^S259]

```mermaid
flowchart LR
    KV["KV cache traffic"] --> Move["Move data to GPU"]
    KV --> PIM["Process hot blocks near memory"]
    Move --> Energy["High data-movement energy"]
    PIM --> LessMove["Lower movement and lower per-token energy"]
    LessMove --> Serve["Higher serving capacity"]
```

PIM is not free. Logic in or near memory consumes area and power and may complicate thermal behavior. Samsung's Hot Chips roadmap makes the same point about processing elements in the HBM base die, naming limited silicon area and thermal density as the main challenges.[^S573] Its LPDDR5X-PIM device at ISSCC 2027 takes a lower-power route.[^S561]

## Reliability And Fleet Operations

Thermal behavior is also a fleet-management problem. The same HBM stack has a different thermal history under training, batched inference or mixed tenants. Operators need temperature, current, throttling, corrected-error and cooling-loop data with enough detail to separate workload effects from hardware drift.

```mermaid
flowchart LR
    Telemetry["Thermal / power / error telemetry"] --> Detect["Hotspot and drift detection"]
    Detect --> Policy["Placement, throttling, migration policy"]
    Policy --> Workload["Training / inference workload"]
    Workload --> Telemetry
    Detect --> RMA["Failure analysis and RMA feedback"]
```

Vendors with better field data can tune retention bins, refresh policy and thermal models faster. Operators want to avoid cliff behavior: a small thermal excursion should trigger migration or throttling, not data corruption or a rack-level event.

## KPI Watchlist

- **Stack power:** any vendor disclosure of watts per stack or pJ/bit for HBM4E and HBM5.
- **Interface cooling:** movement of iHBM and Heat Path Block from mockups to a named customer platform, and the common metric used to compare them.
- **Stack mix:** the 8-high share of HBM4E, which lowers thermal resistance per cube but raises the number of PHYs per package.
- **Rack schedule:** official Kyber timing and rack power, and the Rubin Ultra memory configuration.
- **Refresh and disturbance:** adoption of per-row activation counting in DDR5, LPDDR6 and HBM, and its measured overhead.
- **3D stacks:** measured temperatures from a memory-on-logic prototype with a real accelerator.
- **Capacity tiers:** CXL tail latency and link power, and the share of SSDs that are liquid-cooled in dense GPU racks.

Memory efficiency is a coupled system variable. The suppliers that benefit will be those that turn bandwidth into sustained throughput within package temperature, rack power and facilities limits.

## Sources

[^S038]: Samsung says it took the leap with HBM4, TechRadar, published 2026-02-13, https://www.techradar.com/pro/samsung-says-it-took-the-leap-with-hbm4-as-it-starts-shipping-faster-ai-memory-built-on-advanced-process-nodes
[^S059]: Micron enters high-volume production of HBM4 for Nvidia Vera Rubin, Tom's Hardware, published 2026-03-16, https://www.tomshardware.com/pc-components/dram/micron-enters-high-volume-production-of-hbm4-for-nvidia-vera-rubin
[^S061]: SK hynix unveils iHBM thermal architecture for future HBM5 accelerators, Tom's Hardware, published 2026-05-26, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-unveils-ihbm-thermal-architecture-that-cools-ai-memory-at-the-source-integrated-cooling-elements-inside-hbm-interface-cut-thermal-resistance-by-30-percent-target-next-gen-hbm5-accelerators-and-dense-ai-data-centers
[^S062]: Samsung shows first HBM5 mockup with Heat Path Block cooling, Tom's Hardware, published 2026-06-03, https://www.tomshardware.com/tech-industry/semiconductors/samsung-shows-first-hbm5-mockup-at-computex-with-heat-path-block-cooling
[^S078]: Micron's $24 billion Singapore fab could need 500 transformers, Tom's Hardware, published 2026-03-25, https://www.tomshardware.com/pc-components/dram/microns-24-billion-singapore-fab-could-need-500-transformers
[^S089]: Nvidia reportedly cancels quad-die Rubin Ultra GPU in favor of dual-GPU design, Tom's Hardware, published 2026-06-30, exact day inferred from relative publication age, https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-reportedly-cancels-quad-die-rubin-ultra-gpu-in-favor-of-dual-gpu-design-report-claims-complex-design-purportedly-scrapped-over-manufacturing-execution-concerns
[^S228]: 3D-ICE 4.0: Accurate and efficient thermal modeling for 2.5D/3D heterogeneous chiplet systems, arXiv, published 2025-12-05, https://arxiv.org/abs/2512.05823
[^S229]: Toward Mitigating Process-Induced Performance Degradation in 3.5D Heterogeneous Packages via Pre-Silicon Firmware Co-Optimization, arXiv, published 2026-06-24, https://arxiv.org/abs/2606.26176
[^S237]: ColumnDisturb: Understanding Column-based Read Disturbance in Real DRAM Chips and Implications for Future Systems, arXiv, published 2025-10-16, https://arxiv.org/abs/2510.14750
[^S245]: Architectural and System Implications of CXL-enabled Tiered Memory, arXiv, published 2025-03-22, https://arxiv.org/abs/2503.17864
[^S246]: ITME: Inference Tiered Memory Expansion with Disaggregated CXL-Hybrid Memories, arXiv, published 2026-06-10, https://arxiv.org/abs/2606.12556
[^S256]: Why liquid-cooled storage is the secret to scalable AI performance, Business Insider, published 2026-05, exact day not captured in accessed search result, https://www.businessinsider.com/sc/why-liquid-cooled-storage-is-secret-to-scalable-ai-performance
[^S257]: Cooling Matters: Benchmarking Large Language Models and Vision-Language Models on Liquid-Cooled Versus Air-Cooled H100 GPU Systems, arXiv, published 2025-07-22, https://arxiv.org/abs/2507.16781
[^S258]: Generative Design for Direct-to-Chip Liquid Cooling for Data Centers, arXiv, published 2026-04-13, https://arxiv.org/abs/2604.10941
[^S259]: TokenStack: A Heterogeneous HBM-PIM Architecture and Runtime for Efficient LLM Inference, arXiv, published 2026-05-07, https://arxiv.org/abs/2605.05639
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S296]: 2027 AI Server Shipment Growth Forecast Cut to 28–29%, TrendForce, published 2026-12-23, https://www.trendforce.com/presscenter/news/20261223-13370.html
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S442]: 2026 IEDM Technical Program (version 3, abstracts for the 12-16 December 2026 conference), IEEE IEDM, published 2026-11, exact day not listed, https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf
[^S561]: ISSCC 2027 Advance Program, IEEE Solid-State Circuits Society, published 2026-12-21, https://submissions.mirasmart.com/ISSCC2027/PDF/ISSCC2027AdvanceProgram.pdf
[^S562]: 2026 IEEE/JSAP Symposium on VLSI Technology and Circuits Technical Program, VLSI Symposium, published 2026-05, exact day not listed, https://archive.vlsisymposium.org/26web/wp-content/uploads/2026/05/VLSI26_Program_Finalv2.pdf
[^S563]: ISSCC 2026 Advance Program, IEEE Solid-State Circuits Society, published 2026-02-12, https://submissions.mirasmart.com/ISSCC2026/PDF/ISSCC2026AdvanceProgram.pdf
[^S569]: Micron plans to use wafer bonding and High-NA EUV for next-gen DRAM, Tom's Hardware, published 2026-10-26, https://www.tomshardware.com/pc-components/dram/micron-plans-to-use-wafer-bonding-and-high-na-euv-for-next-gen-dram-company-also-developing-vertical-high-bandwidth-memory-and-vertical-edge-inference-memory-integrated-directly-on-top-of-processors
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
[^S572]: SK hynix HBM Packaging at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/sk-hynix-hbm-packaging-at-hot-chips-2026/
[^S573]: Samsung Evolving HBM Base Die at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/samsung-evolving-hbm-base-die-at-hot-chips-2026/
[^S581]: V10 BV-NAND: Pushing the Boundaries of AI Storage Beyond 400 Layers, Samsung Semiconductor Tech Blog, published 2026-08-31, https://semiconductor.samsung.com/news-events/tech-blog/fms-2026-3d-nand-innovation-award-v10-bv-nand-pushing-the-boundaries-of-ai-storage-beyond-400-layers/
[^S582]: Kioxia and Sandisk sample shipping 332-layer 3D NAND, Blocks and Files, published 2026-07-03, https://www.blocksandfiles.com/flash/2026/07/03/kioxia-and-sandisk-sample-shipping-332-layer-3d-nand/5266362
[^S592]: Lenovo NVIDIA Vera Rubin NVL72 Product Guide, Lenovo Press, accessed 2026-12-29, no stable page publish date listed, https://lenovopress.lenovo.com/lp2527
[^S593]: Nvidia's Kyber rack for Rubin Ultra reportedly delayed to 2028, Tom's Hardware, published 2026-07-06, https://www.tomshardware.com/pc-components/gpus/nvidias-kyber-rack-for-rubin-ultra-slips-to-2028
[^S594]: AI GPUs will soon need more power than a small country, as HBM memory growth spirals out of control (KAIST roadmap), TechRadar, published 2025-06-19, https://www.techradar.com/pro/ai-gpu-accelerators-with-6tb-hbm-memory-could-appear-by-2035-as-ai-gpu-die-sizes-set-to-shrink-but-theres-far-worse-coming-up
[^S595]: Imec mitigates thermal bottleneck in 3D HBM-on-GPU architectures using a system-technology co-optimization approach, imec, published 2025-12-08, https://www.imec-int.com/en/press/imec-mitigates-thermal-bottleneck-3d-hbm-gpu-architectures-using-system-technology-co
[^S596]: 16Gb DDR5 SDRAM Die Revision D data sheet addendum, Micron Technology (hosted by DigiKey), accessed 2026-12-29, no stable page publish date listed, https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7969/16gb-ddr5-sdram-dierevd.pdf
[^S335]: The current state of Hybrid Bonding in 2026, Tom's Hardware, published 2026-09-02, https://www.tomshardware.com/tech-industry/semiconductors/hybrid-bonding-roadmap-examined
