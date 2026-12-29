# EDA And Design Tools For Memory, HBM, Chiplets, And Advanced Packaging

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- The HBM base die has become a leading-edge logic design. NVIDIA's NVHBM puts its memory controller in the base die, and NVIDIA is reported to have asked all three memory makers to build it on TSMC's 3 nm process.[^S298][^S697]
- HBM4E interface IP is ready ahead of volume. GUC taped out a 16 Gb/s HBM4E PHY on TSMC N2P with CoWoS-L, and Rambus has licensed a 16 Gb/s controller since March 2026.[^S689][^S690]
- UCIe 4.0 adds UCIe.mem, a standard link between a compute chiplet and a memory-logic die, so on-package memory no longer needs a proprietary interface.[^S607]
- EDA vendors are selling into memory's spending boom. Synopsys ended fiscal 2026 with about $14 billion of backlog and Design IP growing 29% in the last quarter; Cadence has $8.2 billion of backlog and guides to 21% growth.[^S685][^S686]
- The 2025 U.S. license requirement on EDA sales to China lasted from late May to early July 2025. China has kept building its own tools: Huawei and Phlexing say a domestic sign-off flow has supported chip tape-outs.[^S693][^S694]

EDA turns memory hardware into a buildable product. It already mattered for DRAM periphery, sense amplifiers, repair, NAND controllers and module validation. In AI memory systems the package floorplan, HBM interface, interposer or bridge routing, thermal model, power integrity, die-to-die links, base-die logic and firmware all need co-design before silicon exists. Synopsys, Cadence and Siemens EDA dominate the commercial stack, and IP vendors, ASIC design houses, open-source tools and internal hyperscaler and foundry flows fill specialized roles.[^S224][^S225][^S226]

```mermaid
flowchart TB
    Workload["AI workload and bandwidth target"] --> Arch["Architecture exploration"]
    Arch --> HBM["HBM stack count, height, speed"]
    Arch --> Base["Base die: standard, custom, or NVHBM"]
    Arch --> Chiplets["Logic chiplets and UCIe links"]
    Base --> IP["HBM4E PHY, controller, die-to-die IP"]
    IP --> Floorplan["2.5D and 3D floorplanning"]
    HBM --> Floorplan
    Chiplets --> Floorplan
    Floorplan --> SI["Signal and power integrity"]
    Floorplan --> Thermal["Thermal, mechanical, warpage"]
    SI --> Signoff["Timing, EMIR, DRC, LVS, package signoff"]
    Thermal --> Signoff
    Signoff --> Tapeout["Base die, compute die, interposer tape-outs"]
    Tapeout --> Test["ATE, package and system validation"]
```

## Vendor Results And Position

Synopsys reported fiscal fourth-quarter 2026 revenue of $2.612 billion, up about 16%, and $9.774 billion for the year, including about $3 billion from Ansys, which it now owns.[^S685] Backlog reached about $14 billion, up $3.1 billion in a quarter, driven mainly by application-optimized IP deals and EDA demand. Design IP revenue rose about 29%, with strength in memory interfaces and die-to-die links.[^S685] Management describes its fiscal 2027 guide as pragmatic on export rules and says customer behavior in China has not changed.[^S685]

Cadence reported third-quarter revenue of $1.633 billion, up 22%, record backlog of $8.2 billion and a raised 2026 outlook of $6.387–6.417 billion.[^S686] Its CEO said business at memory companies has improved sharply from a year or two ago, and verification-software use rose at major hyperscaler and memory accounts.[^S687] Siemens reported that Digital Industries software revenue rose 13% on a comparable basis to €7.2 billion in fiscal 2026, with EDA among the main contributors in the final quarter; it does not disclose EDA separately.[^S688]

| EDA or IP participant | Core role | Memory and packaging linkage |
|---|---|---|
| Synopsys, including Ansys | Implementation, verification, signoff, IP, multiphysics | HBM, DDR and LPDDR PHY and controllers; die-to-die IP; thermal, power and mechanical analysis |
| Cadence | Custom and digital IC, verification, emulation, packaging and system analysis, IP | Package co-design, LPDDR6 and HBM IP, emulation for memory-heavy systems |
| Siemens EDA | Calibre, Tessent, Questa, Veloce, HyperLynx, Xpedition, Solido | Physical verification, test and yield, package and PCB analysis |
| Rambus | Memory controller IP | HBM4E controller up to 16 Gb/s per pin |
| GUC and other ASIC houses | PHY, controller, turnkey custom silicon | HBM4E PHY on N2P; base-die and 3D-stack variants |
| Arteris and other IP vendors | Network-on-chip, system IP | Data movement between chiplets |
| Empyrean, Phlexing | Chinese domestic tools | 3D physical verification, extraction and sign-off |
| Open-source and academic EDA | Exploration, floorplanning, thermal, automation | Early-stage 2.5D and 3D research |

Public summaries put the three leaders at about 75% of the global EDA market as of 2024.[^S224]

## Custom HBM Base Dies

The largest change since mid-2026 is who designs the base die. Through HBM3E it was a memory-maker product with limited logic. SK hynix and Samsung moved it onto foundry logic processes at HBM4, Micron follows at HBM4E, and HBM4E also opens it to customer functions.[^S353][^S573] Specifications and commercial terms are in [03-hbm-deep-dive/06-hbm4e-custom-hbm-base-die.md](../03-hbm-deep-dive/06-hbm4e-custom-hbm-base-die.md); this section covers the design-tool consequences.

| Program | Base-die design and process | Status |
|---|---|---|
| SK hynix HBM4 and HBM4E | 12 nm TSMC base die | HBM4E 8-high in mass production from December 2026 |
| Samsung HBM4 and HBM4E | Samsung 4 nm | HBM4 shipping; HBM4E sampled, volume in 2027 |
| Micron HBM4E | External foundry logic base die | Sampling |
| NVIDIA NVHBM | NVIDIA controller and custom PHY; TSMC 3 nm reported | Announced August 2026; Annapurna Labs first partner |
| Samsung custom HBM4E for Meta | Samsung 2 nm reported | In development, unconfirmed |

Sources: company statements and Korean press.[^S282][^S347][^S271][^S298][^S697][^S353][^S696]

NVHBM is the most aggressive case. NVIDIA supplies the controller and offers it through NVLink Fusion. It claims up to 30% more bandwidth, 15% lower HBM power and up to 25% of accelerator area freed against HBM4E.[^S298] The figures are vendor claims without independent verification. Seoul Economic Daily reported that NVIDIA asked Samsung, SK hynix and Micron to use TSMC's 3 nm process so that parts from three suppliers behave alike and need less validation; Samsung is qualifying its own 2 nm process as a fallback.[^S697]

For EDA, this has four consequences:

1. **More advanced-node design starts per HBM generation.** A cube used to need one memory-maker base die. HBM4E may need a standard die plus several customer versions, each with sign-off, masks and verification.
2. **Split ownership of verification.** The controller owner, foundry and memory maker each hold part of the model. Someone must sign off timing, power and repair across the TSV interface.
3. **Portable IP matters more.** A controller that works on both TSMC and Samsung processes gives the customer supplier choice. Base-die wafer supply is itself short: Samsung's internal demand is reported to be doubling to 30,000 wafers a month in 2027.[^S365]
4. **Memory makers become EDA customers at 3 nm and 2 nm.** That adds spending from companies whose tool budgets were built around DRAM design.

## HBM Interface IP And Verification

A stack can offer terabytes per second, but the accelerator must place controllers, arbitrate channels, balance traffic, and handle refresh, repair, ECC, telemetry and throttling. PHY and controller quality decides whether the package reaches usable bandwidth or only its data-sheet number.

Third-party HBM4E IP now matches announced DRAM speeds. GUC said on 22 September 2026 that its HBM4E PHY and controller are design-ready, adopted in customer AI ASICs and taped out on TSMC N2P with CoWoS-L, at up to 16 Gb/s. A face-up version is built to sit under a compute die in SoIC-X stacks. GUC calls its HBM4 IP on N3P silicon-proven at 12 Gb/s.[^S689] Rambus introduced an HBM4E controller in March that supports 16 Gb/s per pin and 4.1 TB/s per device and pairs with third-party PHYs.[^S690] SK hynix's production HBM4E exceeds 16 Gb/s.[^S282] The tape-out is not yet a silicon result, so timing correlation at 16 Gb/s across an interposer is the open technical question.

Verification load rises with customization. Teams must cover training, low-power states, repair, thermal excursions, error injection, reset, telemetry and corner-case traffic in addition to normal reads and writes. The link to test is direct: vectors are easier to write when the design exposes observability, repair data and failure isolation. GUC embeds interconnect-health monitoring from proteanTecs in its PHY for that purpose.[^S689] Tester implications are in [03-testing-equipment.md](03-testing-equipment.md).

## LPDDR6 And SPHBM4 IP

Accelerators and server CPUs are adding LPDDR as a capacity tier, so LPDDR6 IP belongs in the same stack. JEDEC published LPDDR6 as JESD209-6 in July 2025.[^S317] Cadence announced tape-out of a 14.4 Gb/s LPDDR6/5X memory IP system the same week.[^S692] Synopsys reported in January 2026 that its LPDDR6 PHY, brought up on TSMC N2P, achieved clean read and write eyes at 10.67 Gb/s, the limit of the first LPDDR6 samples.[^S691] The gap between 10.67 Gb/s in silicon and 14.4 Gb/s in specification reflects DRAM availability as much as PHY design.

SPHBM4 opens another IP slot. The standard published in July 2026 keeps HBM4 DRAM dies and changes the base die to 512 serialized data signals on organic substrates.[^S283] Hosts need a different PHY from HBM4 with higher per-pin speed and longer reach, plus package models for organic routing. Controller logic can largely carry over.

## UCIe 4.0 And On-Package Memory

UCIe 4.0, released on 12 November 2026, adds a standard memory link. It succeeds version 3.0 of August 2025, which raised data rates to 64 GT/s.[^S612] UCIe.mem connects compute chiplets to memory-logic dies over the existing UCIe physical and adapter layers. The consortium cites data efficiency up to 93.75%, about 2.5 TB/s per millimeter of die edge, and up to 80% better power efficiency, and says version 4.0 is backward compatible.[^S607] The release also adds link-health monitoring and security features for chiplet state.[^S607]

This formalizes an idea already in the literature. A 2025 paper proposed on-package memory with UCIe, either by placing LPDDR6 or HBM behind a logic die or by giving a DRAM die native UCIe, and claimed up to 10 times higher bandwidth density and up to three times lower latency and power against HBM4 and LPDDR on-package options.[^S230] Those are modeled results.

UCIe.mem competes with NVHBM on principle. Both move the controller or memory logic away from the compute die. NVHBM does so inside one vendor's ecosystem, and UCIe.mem does so through an open standard. Hyperscalers building their own ASICs gain a non-NVIDIA route, but only when a memory maker ships a logic die that supports it. No such product had been announced in the sources reviewed.

```mermaid
flowchart LR
    A["Standard HBM4E on interposer"] --> Compare["PPA, thermal, cost and supply comparison"]
    B["NVHBM or custom base die"] --> Compare
    C["UCIe.mem memory-logic die"] --> Compare
    D["SPHBM4 on organic substrate"] --> Compare
    E["LPDDR6 capacity tier"] --> Compare
    Compare --> Select["Architecture selection"]
    Select --> Collateral["RTL, Liberty, LEF, package constraints"]
    Collateral --> Signoff["EDA signoff and verification"]
```

## Memory Compilers, PHYs, And IP Collateral

Memory design tools also sit below the HBM headline. Logic designers need SRAM compilers, register files, one-time-programmable macros, embedded non-volatile options, controller and PHY IP, calibration firmware, timing libraries, signal-integrity models and verification IP. A macro is useful only when it arrives with timing, power, variation, DFT, repair and reliability collateral that the rest of the flow accepts.

Compilers are yield tools as well. If redundancy, repair, ECC, built-in self-test and voltage corners are exposed correctly, the team can trade area for yield and power. If they are hidden, timing or yield problems surface late, and in an AI package one repair-policy error can propagate from die yield into stack, package and field reliability. The commercial value of IP vendors is confidence that the model will match silicon.

## AI-Assisted EDA

AI assistance has moved from optimization features to agents. Synopsys says it has more than 100 active engagements for its agent tools and that customers adopting agentic flows renewed with more licenses in the fourth quarter.[^S685] Cadence launched a portfolio of domain-specific models and agent products; it cites a 34-fold productivity gain on some tasks at Renesas and faster power, performance and area exploration at Samsung Foundry.[^S686][^S687] These are vendor-reported cases.

For memory and packaging, the useful targets are floorplan and stack-placement search under thermal limits, triage of DRC, LVS and timing violations, and generation of verification tests for base-die variants. The risk is overtrust. A legal-looking script or floorplan can pass an intermediate check and fail signoff correlation, so foundry-certified physical signoff remains the gate.

```mermaid
flowchart LR
    Logs["EDA logs, PDK notes, package constraints"] --> Agent["AI-assisted EDA agent"]
    Agent --> Scripts["Scripts and flow tuning"]
    Agent --> Plan["Floorplan and package exploration"]
    Agent --> Debug["Violation triage and test generation"]
    Scripts --> Human["Expert review"]
    Plan --> Human
    Debug --> Human
    Human --> Signoff["Foundry and package signoff"]
```

## Architecture Exploration, Thermal And Signoff

Early-stage tools for 2.5D systems remain immature. CLIPGen, a May 2026 paper, argued that architects face a gap between inflexible detailed models and overly abstract ones, and generates link models with Verilog, Liberty, LEF and datasheets for UCIe interfaces across packaging options.[^S227] The need is practical: a choice among HBM, LPDDR, UCIe memory, EMIB, CoWoS or organic paths cannot wait until physical design, because it fixes bandwidth, latency, power, cost, cooling and supply risk. In 2026 supply risk joined the list. A design tied to EMIB-T or CoWoS-L inherits that technology's substrate yield and slot allocation.

Thermal modeling has to run early enough to change the floorplan. The 3D-ICE 4.0 paper reported speedups of 3.61–6.46 times over existing tools with 23.3% less grid complexity and no accuracy loss.[^S228] A June 2026 paper on 3.5D packages modeled Foveros Direct, EMIB-T, UCIe and HBM5 with firmware in the loop and projected 20–30% released compute and 65–68% smaller guardbands, while noting that silicon validation was pending.[^S229] The Synopsys–Ansys combination is a commercial bet on the same convergence of electrical, thermal and mechanical analysis.

HBM constraints sharpen the need. SK hynix says thermal burden has risen 2.2 times across recent HBM generations while cube height is capped at 775 microns.[^S336] Signoff rules that are too loose fail in silicon; rules that are too conservative waste bandwidth already paid for in scarce DRAM wafers.

## China And EDA Export Controls

U.S. controls on EDA have been brief so far. In late May 2025 the Commerce Department told Synopsys, Cadence and Siemens that sales to China needed licenses. It rescinded the letters in early July 2025 as bilateral trade tensions eased, and the vendors resumed sales.[^S693] The Export Controls Modernization Act that Congress passed in December 2026 centers on AI chips and manufacturing equipment, and was not confirmed as law on 28 December.[^S289][^S290] The episode showed Chinese customers that access can be withdrawn within days.

Domestic tools are advancing where Huawei needs them most: 3D stacking. Peking University built a prototype flow for Huawei's LogicFolding architecture that reported a 30% cut in internal wire length.[^S231] In November 2026 Huawei and Hangzhou-based Phlexing said a jointly developed extraction and sign-off toolchain, integrated with other Chinese software, had supported the tape-out of a large batch of Huawei chips.[^S694] Empyrean launched a 3D physical-verification platform in June and says AI agents cut one layout task from four weeks to one.[^S694][^S695] These are company claims, and trade press still describes place-and-route and sign-off as dominated by Synopsys and Cadence.[^S694]

For CXMT and YMTC the relevance is indirect but growing. Domestic HBM needs a logic base die, PHY and package signoff, and YMTC's bonded-array NAND expertise is a natural base for 3D flows. Commercial-grade EDA still requires years of foundry data and customer correlation. Open tools lower the entry barrier: IICPilot, a 2024 framework, used language-model agents to automate backend tasks across OpenROAD and iEDA.[^S232]

## KPI Watchlist

- First silicon results for 16 Gb/s HBM4E PHYs, and Synopsys or Cadence HBM4E tape-out announcements.
- Whether NVHBM base dies are single-sourced at TSMC or Samsung's 2 nm version qualifies.
- Number of custom base-die programs per memory maker, starting with NVIDIA, AMD, Meta and Annapurna Labs.
- First memory-logic die that supports UCIe.mem.
- Synopsys Design IP growth after the backlog jump, and Cadence IP growth in 2027.
- LPDDR6 speed grades above 10.67 Gb/s demonstrated with DRAM.
- Any new U.S. license requirement on EDA, and Chinese adoption of domestic 3D sign-off at memory makers.

The core risk remains correlation. A thermal model, extraction or timing method that misses package reality causes respins, yield loss or excess guardband. The core opportunity is that each HBM generation now consumes leading-edge logic design effort, a market that barely existed for EDA and IP vendors before HBM4.

## Database Links

This file connects [03-hbm-deep-dive/05-hbm-customer-ecosystem.md](../03-hbm-deep-dive/05-hbm-customer-ecosystem.md), [02-substrate-interposer-osat.md](02-substrate-interposer-osat.md), [03-testing-equipment.md](03-testing-equipment.md), [08-manufacturing-process/03-hbm-packaging-process-flow.md](../08-manufacturing-process/03-hbm-packaging-process-flow.md), and [09-research-frontier/02-hybrid-bonding-advanced-packaging.md](../09-research-frontier/02-hybrid-bonding-advanced-packaging.md).

## Sources

[^S224]: Synopsys overview, Wikipedia, Crawled 2026-06, no stable page publish date listed, https://en.wikipedia.org/wiki/Synopsys
[^S225]: Cadence Design Systems overview, Wikipedia, Crawled 2026-06, no stable page publish date listed, https://en.wikipedia.org/wiki/Cadence_Design_Systems
[^S226]: Siemens Digital Industries Software overview, Wikipedia, Crawled 2026-06, no stable page publish date listed, https://en.wikipedia.org/wiki/Siemens_Digital_Industries_Software
[^S227]: CLIPGen: A Chiplet Link IP Modeling and Generation Framework for 2.5D Architecture Exploration, arXiv, published 2026-05-26, https://arxiv.org/abs/2605.27757
[^S228]: 3D-ICE 4.0: Accurate and efficient thermal modeling for 2.5D/3D heterogeneous chiplet systems, arXiv, published 2025-12-05, https://arxiv.org/abs/2512.05823
[^S229]: Toward Mitigating Process-Induced Performance Degradation in 3.5D Heterogeneous Packages via Pre-Silicon Firmware Co-Optimization, arXiv, published 2026-06-24, https://arxiv.org/abs/2606.26176
[^S230]: On-Package Memory with Universal Chiplet Interconnect Express, arXiv, published 2025-10-07, https://arxiv.org/abs/2510.06513
[^S231]: Chinese university builds 3D chip design tool tailored to Huawei's LogicFolding architecture, Tom's Hardware, published 2026-05-28, https://www.tomshardware.com/tech-industry/semiconductors/peking-university-builds-3d-chip-design-tool-tailored-to-huaweis-logicfolding-architecture
[^S232]: IICPilot: An Intelligent Integrated Circuit Backend Design Framework Using Open EDA, arXiv, published 2024-07-17, https://arxiv.org/abs/2407.12576
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S283]: New JEDEC SPHBM4 Standard Enables HBM4-Class Bandwidth on Organic Substrates, JEDEC via Business Wire/Yahoo Finance, published 2026-07-13, https://finance.yahoo.com/technology/ai/articles/jedec-sphbm4-standard-enables-hbm4-150000348.html
[^S289]: The Export Controls Modernization Act Passes Congress, Baker McKenzie, published 2026-12-24, https://sanctionsnews.bakermckenzie.com/the-export-controls-modernization-act-passes-congress-tighter-ai-chip-controls-chip-security-requirements-and-more/
[^S290]: Trump says he won't sign chip export control bill but will let it become law, ABC News, published 2026-12-28, https://abcnews.com/Politics/trump-sign-chip-export-control-bill-become-law/story?id=139199507
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S317]: JEDEC Releases New LPDDR6 Standard to Enhance Mobile and AI Memory Performance, JEDEC, published 2025-07-09, https://www.jedec.org/news/pressreleases/jedec%C2%AE-releases-new-lpddr6-standard-enhance-mobile-and-ai-memory-performance
[^S347]: SK hynix Hits HBM4E Mass Production Milestone, Betting on 8-High over 12-High as NVIDIA Demand Reportedly Shifts, TrendForce News, published 2026-12-28, https://www.trendforce.com/news/2026/12/28/news-sk-hynix-hits-hbm4e-mass-production-milestone-betting-on-8-high-over-12-high-as-nvidia-demand-reportedly-shifts/
[^S353]: NVIDIA's NVHBM Reshapes Base Die Strategies: How Micron, Samsung Are Bringing TSMC Into the Fold, TrendForce News, published 2026-10-09, https://www.trendforce.com/news/2026/10/09/news-nvidias-nvhbm-reshapes-memory-makers-base-die-strategies-as-micron-samsung-turn-to-external-foundries/
[^S365]: Samsung Grapples with HBM Base Die Crunch as Internal Demand Seen Doubling to 30K per Month in 2027, TrendForce News, published 2026-11-25, https://www.trendforce.com/news/2026/11/25/breaking-samsung-grapples-with-hbm-base-die-crunch-as-internal-wafer-demand-seen-doubling-to-30k-per-month-in-2027/
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
[^S573]: Samsung Evolving HBM Base Die at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/samsung-evolving-hbm-base-die-at-hot-chips-2026/
[^S607]: UCIe 4.0 intros means to boost chiplet memory bandwidth and power efficiency, SDxCentral, published 2026-12-01, https://www.sdxcentral.com/news/ucie-40-intros-means-to-boost-chiplet-memory-bandwidth-and-power-efficiency/
[^S612]: UCIe Consortium press releases, UCIe Consortium, accessed 2026-12-29, https://www.uciexpress.org/press-releases
[^S685]: Synopsys Q4 2026 Earnings Call Transcript, The Motley Fool via Yahoo Finance, published 2026-12-09, https://finance.yahoo.com/markets/stocks/articles/synopsys-snps-q4-2026-earnings-150125403.html
[^S686]: Cadence Reports Third Quarter 2026 Financial Results, Cadence via Business Wire/AOL, published 2026-10-26, https://www.aol.com/articles/cadence-reports-third-quarter-2026-200200000.html
[^S687]: Cadence Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-26, https://www.fool.com/earnings/call-transcripts/2026/10/26/cadence-cdns-q3-2026-earnings-call-transcript/
[^S688]: Q4 2026: Automation Boosts Siemens' Earnings, Computer&Automation, published 2026-11, exact day not listed on page, https://www.computer-automation.de/industrial-software/q4-2026--automation-boosts-siemens--earnings.htm?thema=plc-830294
[^S689]: GUC Announces 2nm 16 Gbps HBM4E IP, Global Unichip Corp., published 2026-09-22, https://www.guc-asic.com/en/news/PressReleases/PR_20260922
[^S690]: Rambus targets AI memory bottlenecks with new HBM4E controller IP, SiliconANGLE, published 2026-03-04, https://siliconangle.com/2026/03/04/rambus-targets-ai-memory-bottlenecks-new-hbm4e-controller-ip-1/
[^S691]: Delivering LPDDR6 Read/Write Eyes at 10.67 Gb/s, Synopsys, published 2026-01-20, https://www.synopsys.com/blogs/chip-design/delivering-lpddr6-read-write-eyes-10-6-gbps.html
[^S692]: Cadence IP for LPDDR6 Launched, ServeTheHome, published 2025-07-12, https://www.servethehome.com/cadence-ip-for-lpddr6-launched/
[^S693]: US lifts export control of chip design software to China, South China Morning Post, published 2025-07-03, https://www.scmp.com/tech/policy/article/3316742/tech-war-us-lifts-export-control-chip-design-software-china
[^S694]: Huawei Claims Domestic EDA Breakthrough for Tau Scaling Law, Backed by Successful Chip Tape-Outs, TrendForce News, published 2026-11-30, https://www.trendforce.com/news/2026/11/30/news-huawei-claims-domestic-eda-breakthrough-for-tau-scaling-law-backed-by-successful-chip-tape-outs/
[^S695]: China's Empyrean Reportedly Cuts Chip Design Task from 4 Weeks to One with AI, TrendForce News, published 2026-09-15, https://www.trendforce.com/news/2026/09/15/news-chinas-empyrean-reportedly-cuts-chip-design-task-from-4-weeks-to-one-with-ai-eyes-new-eda-opening-with-tau-law/
[^S696]: Samsung Reportedly Developing Custom HBM4E for Meta, Plans 2nm Base Die Production, TrendForce News, published 2026-11-17, https://www.trendforce.com/news/2026/11/17/news-samsung-reportedly-developing-custom-hbm4e-for-meta-plans-2nm-base-die-production/
[^S697]: NVIDIA Reportedly Pushes TSMC 3nm NVHBM Base Dies for Samsung, SK hynix, Micron, TrendForce News, published 2026-10-19, https://www.trendforce.com/news/2026/10/19/news-nvidia-reportedly-pushes-tsmc-3nm-nvhbm-base-dies-for-samsung-sk-hynix-micron-in-unlikely-foundry-tie-up/
