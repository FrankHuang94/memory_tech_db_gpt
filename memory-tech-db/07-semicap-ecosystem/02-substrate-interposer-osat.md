# Substrates, Interposers, And OSAT: Amkor, ASE, CoWoS, EMIB, And AI Packaging Capacity

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- The tightest packaging constraint is moving from CoWoS slots to substrates. TSMC said in August that CoWoS capacity was close to demand. Unimicron projects a 20% shortfall in critical materials for 2027, and Ibiden expects substrates to stay short until about 2030.[^S533][^S539][^S536]
- Analysts put TSMC CoWoS at more than 130,000 wafers per month in 2026 and 200,000–227,500 in 2027. TSMC does not publish wafer figures.[^S532]
- Customers now pay for capacity before it exists. NVIDIA and Tesla are reported to be funding Samsung Electro-Mechanics lines, Amkor holds advance payments from a dozen customers, and some FC-BGA tools take 30 months to arrive.[^S538][^S535]
- Intel's EMIB has named customers and a yield problem. Microsoft is the first announced EMIB customer; EMIB-T substrate yields were reported near 35% in 3Q26 against a 50% year-end goal.[^S541][^S542]
- JEDEC's SPHBM4 standard lets HBM4-class memory sit on organic substrates. It relieves interposer demand and adds to substrate demand, where the shortage is worse.[^S283]
- Hybrid bonding for HBM has slipped behind thermocompression. Samsung is installing about 50 bonders from late 2026 but volume use is expected in 2029–2030, which extends the TC-bonder cycle.[^S364][^S549]

Advanced memory is package-constrained as much as wafer-constrained. HBM stacks become useful only when they are routed into a GPU, ASIC or switch package through silicon interposers, embedded bridges, redistribution layers, organic substrates, underfill, thermal materials and test. The package determines HBM stack count, routing density, power delivery, thermal gradients, warpage and qualification time, which is why foundry packaging lines, OSATs and substrate makers now negotiate multi-year commitments with AI customers.[^S050][^S057][^S535]

```mermaid
flowchart TB
    Logic["GPU or ASIC logic die"] --> Interposer["Silicon interposer or embedded bridge"]
    HBM["HBM4 and HBM4E stacks"] --> Interposer
    SP["SPHBM4 stacks"] --> Substrate
    Interposer --> Substrate["Organic FC-BGA substrate<br/>ABF film, T-glass core"]
    Substrate --> Board["Accelerator board or module"]
    Interposer --> OSAT["Foundry or OSAT packaging"]
    OSAT --> Test["Package test, x-ray, burn-in"]
    Test --> Rack["Qualified AI server shipment"]
    Glass["T-glass cloth, ABF, copper-clad laminate"] --> Substrate
    Tools["FC-BGA tools, lead times up to 30 months"] --> Substrate
```

## Packaging Stack

The simplified stack is logic die plus HBM on an interposer, interposer on an organic substrate, and package onto the board. Silicon interposers provide very fine-pitch routing between accelerator and HBM. Embedded bridges such as Intel EMIB use small silicon regions inside an organic substrate instead of a full interposer. Fan-out and wafer-level packaging redistribute signals across dielectric and metal layers. The substrate provides power, signal escape, mechanical support and the board interface.[^S050][^S054][^S057]

More HBM stacks raise bandwidth and capacity but also expand package footprint, routing density, power delivery and thermal load. Larger logic dies and chiplets create expansion mismatch between silicon, organic substrate, copper, underfill and heat spreader. A 2025 STAMP-2.5D paper reported that a structural and thermal-aware floorplanning method cut stress by 11% while holding the temperature increase to 0.5% and reducing wirelength by 11% against temperature-only optimization.[^S056]

## Capacity Map

| Layer | Key suppliers | State at end-2026 | Memory relevance |
|---|---|---|---|
| Foundry advanced packaging | TSMC CoWoS and SoIC, Intel EMIB and Foveros, Samsung I-Cube and Cube-E | CoWoS nearing demand; EMIB-T ramp planned for 2H27 | Sets how many HBM stacks can be attached |
| OSAT | ASE/SPIL, Amkor, JCET | ASE near full utilization; Amkor 2.5D programs starting | Overflow, test, geographic diversity |
| FC-BGA substrates | Ibiden, Unimicron, Shinko, Samsung Electro-Mechanics, Nan Ya PCB, Kinsus, AT&S | Short; most new Japanese and Korean capacity lands 2028–2030 | Escape routing, power, package size |
| Upstream materials | Ajinomoto ABF film, Nittobo T-glass, laminates | About 20% shortfall of critical materials projected for 2027 | Hard ceiling on substrate output |
| Interposers | TSMC, UMC, GlobalFoundries from 1H28 | Being outsourced to mature-node fabs | HBM-to-logic bandwidth path |
| Bonders | Hanmi, ASMPT, Hanwha Semitech, SEMES, Besi | TC bonding extended; hybrid bonding in pilot | HBM stack assembly |

Sources for status: TSMC, ASE, Amkor, Ibiden and Unimicron commentary cited in the sections below; substrate field from Tom's Hardware.[^S684][^S533][^S534][^S535][^S536][^S539][^S547][^S364]

## CoWoS As The Reference Bottleneck

TSMC's CoWoS remains the reference architecture for high-end AI processors. At the OCP APAC Summit in August 2026, TSMC's vice president for advanced packaging said 5.5-reticle CoWoS is in volume production with yields consistently above 98%, that capacity has nearly doubled every year for three years, and that the company is "getting very close" to meeting demand.[^S533] He named memory and ABF substrates as the next AI bottlenecks.[^S533] A 14-reticle version able to carry about 10 large compute dies and 20 HBM stacks is planned for production in 2028.[^S533]

Published capacity numbers are estimates. Analysts cited by Commercial Times expect more than 130,000 wafers per month in 2026 and 200,000 in 2027. Goldman Sachs projects 1.275 million wafers for 2026 (about 106,000 per month on average), 2.73 million in 2027 and 3.48 million in 2028.[^S532] TSMC and OSATs were reported in October to be weighing a further 10–20% price increase, and packaging-tool lead times had stretched to six to eight months from three to six.[^S532] These estimates supersede the Counterpoint-based view of early 2026 that industry advanced-packaging capacity would grow about 80% that year.[^S205]

Interposer supply is being separated from CoWoS assembly. TSMC signed a $2 billion silicon-interposer agreement with GlobalFoundries, with production ramping in 1H28, and UMC is reported to be doubling interposer output to 6,000 wafers per month.[^S547] Interposers use mature 65 nm-class processes, so outsourcing frees TSMC fab space for logic and bonding steps.

```mermaid
flowchart LR
    Demand["AI accelerator demand"] --> CoWoS["TSMC CoWoS<br/>130k plus wpm 2026, about 200k 2027 est."]
    Demand --> EMIB["Intel EMIB and EMIB-T<br/>New Mexico, Penang"]
    Demand --> OSAT["ASE, SPIL, Amkor full-process 2.5D"]
    Demand --> Panel["Panel level: CoPoS, Cube-E, Rapidus"]
    CoWoS --> Sub["Large FC-BGA substrates"]
    EMIB --> Sub
    OSAT --> Sub
    Panel --> Sub
    Sub --> Gap["Substrate shortage to about 2030, per Ibiden"]
```

## Panel-Level Packaging And CoPoS

TSMC said in June 2026 that panel-level packaging would not soon replace wafer-level CoWoS for the largest processors, because panel processes do not yet match wafer-level interconnect density or tooling maturity.[^S057] That view has held, but the timetable is firmer. TSMC is selecting tools for CoPoS, with mass production widely expected around 2028 and equipment spending likely to step up in 2027.[^S543]

Competitors may reach products first. Samsung is considering a second panel line while Broadcom validates a 100 × 100 mm package with 12 HBM stacks on Samsung's panel platform. Rapidus showed a 600 × 600 mm redistribution-layer interposer panel that yields 121 packages, each with two logic chips and eight HBM stacks.[^S543] For memory suppliers, panels matter if they raise the number of HBM stacks per package at acceptable warpage. None of these programs changes 2027 HBM demand.

## ASE/SPIL: OSAT Scale And AI Spillover

ASE is the scale incumbent among OSATs and is now capacity-limited. Third-quarter 2026 revenue was a record NT$244.2 billion, up 45% year on year, and assembly and test gross margin reached 30.6%.[^S534] Management raised its 2026 target for leading-edge packaging and test (LEAP) to more than $4 billion from $3.7 billion and expects that revenue to double in 2027. Within it, full-process CoWoS is about $300 million in 2026 and targeted above $1 billion in 2027.[^S534]

The 2026 budget rose to $11.5 billion from $10.5 billion, with 22 building projects under way in Taiwan.[^S534] More than half of third-quarter equipment spending went to test, and management is prioritizing wafer sort over final test. Counterpoint ranked ASE second behind TSMC in its expanded 2025 foundry market.[^S205] Customers that cannot obtain CoWoS from TSMC now have a second full-process route.

## Amkor: U.S. And Korean Expansion

Amkor's third-quarter 2026 revenue was about $2 billion, with computing sales up 37% year on year.[^S535] Two 2.5D programs in networking and data center start in the fourth quarter, and management expects computing revenue to grow 30% or more in 2027.[^S535]

The Arizona campus has grown. Phase 1 in Peoria broke ground in October 2025 and was described then as a $2 billion first step toward a $7 billion site, with production in early 2028 and up to $400 million of proposed CHIPS support.[^S053] In September 2026 Amkor announced Phase 2; the two phases now carry a $12 billion estimate and more than 90,000 square meters of cleanroom, with Phase 2 to break ground in late 2027.[^S535] The site is designed to support TSMC CoWoS and InFO flows for wafers fabricated in Phoenix, with Apple and NVIDIA as lead customers.[^S053][^S209] Combined with GlobalFoundries interposers from 1H28, it is the first credible path to a CoWoS-type supply chain wholly inside the United States.[^S547] It offers no relief for 2026–2027 HBM packages.

Korea carries the nearer-term growth. Amkor is adding two buildings in Gwangju for high-density fan-out, including NVIDIA work, and a test building in Songdo. System-in-package work is moving to Vietnam to free Korean cleanroom.[^S535]

## Intel EMIB And EMIB-T

EMIB has moved from rumor to announced business. In May 2026 SK hynix was reported to be studying EMIB for HBM integration, and in April Intel was said to be negotiating with Google and Amazon.[^S054][^S210] By December, Microsoft was the first named EMIB customer and Intel had completed its first customer tape-out on EMIB-T, the version with through-silicon vias in the bridge, with volume planned for 2027.[^S541] Intel is opening its PG18 packaging plant in Penang in January 2027 and plans about $2.7 billion of facilities and automation spending there in 2027–2028, alongside New Mexico.[^S541]

Substrate yield is the gating item. EMIB-T bridges must be aligned and bonded inside the organic substrate, and yields were reported at about 35% in 3Q26.[^S542] Intel is said to have commissioned custom bonding tools from Toray Engineering for Ibiden, Shinko and Unimicron ahead of a second-half 2027 ramp.[^S540] Ibiden calls the electrical connection beneath the bridge the hardest step but says its own schedule is unchanged.[^S536] Google's MediaTek-designed "HumuFish" TPU is reported to rely only on EMIB-T, with mass production in 1H28, while the Broadcom-designed variant stays on CoWoS-L.[^S542] Intel already takes just over 20% of global substrate demand and says it may need twice that share.[^S540] EMIB therefore diversifies interposer risk and concentrates substrate risk.

## Substrate Suppliers And Long-Dated Contracts

Substrates have become the longest-lead item in AI packaging. AI GPU and ASIC substrates grow in area and layer count with each generation. Ibiden's planning case has AI GPU and ASIC substrate demand, measured as semi-additive processing load, rising 5.4 times between 2026 and 2030 and total demand 3.5 times, while its own Japanese capacity doubles.[^S672]

| Supplier | Commitment | Timing |
|---|---|---|
| Ibiden | ¥150 billion more at Gama for EMIB substrates; ¥171.5 billion more at Ono for GPU substrates | Gama 2H FY2029; Ono FY2030 |
| Unimicron | 2027 capex budget raised 50% to NT$89.1 billion, plus NT$45.5 billion of long-lead equipment orders | 2027 budget year |
| Samsung Electro-Mechanics | KRW 6.78 trillion across Sejong and Vietnam; Rubin GPU substrate samples under way | Rubin output 2H27; Sejong expansion September 2028; Vietnam June 2030 |

Sources: company notices and press reports.[^S536][^S537][^S540][^S538][^S545]

Contract terms have changed with the shortage. NVIDIA is reported to want 2.5 times today's substrate capacity within three years and is working with Samsung Electro-Mechanics, Ibiden and Unimicron to get it. Tesla is reported to be contributing KRW 1.1 trillion to Samsung Electro-Mechanics' Sejong site in return for guaranteed supply from 2029 to 2033.[^S538] Ibiden expects the shortage to last until around 2030, says four years pass between an investment decision and output from a new building, and believes demand will ultimately have to be constrained because no alternative to leading-edge substrates exists.[^S536]

Ibiden acknowledges that a Korean entrant brings the high-end AI field to three.[^S536] Samsung Electro-Mechanics began Rubin GPU sample production on 18 December, with volume in 2H27 after qualification.[^S545]

### T-Glass, ABF And Tools

Three upstream limits sit behind substrates. Nittobo's low-expansion T-glass cloth stiffens the core; the company plans to triple capacity by the year ending March 2029 and says even that will not be enough.[^S546] It has no further price increases planned. Ajinomoto supplies a reported 95% or more of ABF film, and each added build-up layer consumes more of it.[^S684] Unimicron's chairman projected a 20% shortfall in critical materials for 2027.[^S539] On tools, lead times for some FC-BGA equipment have gone from about six months to 30, largely because Japanese motors and controllers are short.[^S538] Materials detail is in [04-materials-chemicals.md](04-materials-chemicals.md).

### Glass Core

Glass-core substrates have passed a first real test and slipped a year. Samsung Electro-Mechanics' glass substrate reportedly cleared Broadcom's initial package-level reliability assessment in December, with TSMC doing the packaging. An earlier prototype had failed at another customer in August, and the mass-production target moved from 2H27 to 2028.[^S544] Further qualification is needed, and no product has been named. Glass is a 2028-or-later option for very large packages.

## SPHBM4: HBM On Organic Substrates

JEDEC published JESD330-4 on 13 July 2026. SPHBM4 uses the same DRAM dies as HBM4 with a new base die that cuts the interface to 512 data signals at 4:1 serialization, so bump pitch relaxes enough for organic substrates and the channel can be longer.[^S283] Capacity per stack is unchanged.

The effect on this supply chain runs in two directions. SPHBM4 removes the silicon interposer for designs that accept it, which opens HBM-class memory to second-tier ASICs and networking chips that lack CoWoS allocation. The longer channel may allow more stacks per package, so it enlarges the organic substrate and adds layers. With interposers easing and FC-BGA substrates short, the net benefit before 2028 is limited. No volume SPHBM4 product had been announced in the sources reviewed.

## TC And Hybrid Bonders

Stacking HBM requires a bonder for every DRAM layer. Thermocompression (TC) bonding is still the volume process, and the expected switch to copper hybrid bonding keeps moving out. SK hynix completed validation of a 12-high hybrid-bonded stack in April 2026 but said in August that the technology will not be ready for HBM4E, which points to HBM5 at the earliest.[^S577][^S336]

| Supplier | Position | Latest evidence |
|---|---|---|
| Hanmi Semiconductor | TC bonders for Micron and SK hynix | 3Q26 revenue KRW 181.0 billion, down 27.9% on quarter as deliveries slipped to 4Q; operating margin 50.2% |
| ASMPT | TC bonders for logic and HBM | Repeat HBM orders in 1H26, with new tool decisions tied to HBM4 schedules; July bulk order for more than 50 logic-package bonders |
| Hanwha Semitech | TC bonder challenger, hybrid bonder in evaluation | Second-generation hybrid bonder delivered to SK hynix in April 2026; patent dispute with Hanmi in mediation |
| SEMES | Samsung's captive supplier | Hybrid bonder believed to have passed Samsung qualification |
| Besi | About 70% of hybrid-bonding equipment by one press estimate | 3Q26 orders €342.6 million, up 96.1%; more than 215 hybrid systems of cumulative demand; Applied raising its stake to about 20% |

Sources: company results and Korean press.[^S548][^S599][^S364][^S378][^S575][^S699]

Three points follow. First, CLSA estimates that Micron drove Hanmi's third quarter, with no SK hynix contribution, and that TC-bonder investment will be extended while stacks stay at 16 layers or fewer.[^S549] Second, scarcity is shortening stacks. Besi says severe memory shortages have prolonged lower stack heights beyond expectations, and SK hynix started HBM4E mass production with an 8-high version.[^S575][^S282] Shorter stacks need fewer bonds per cube but more cubes, base dies and package sites. Third, Samsung is the most committed to hybrid bonding, with about 50 die-to-wafer bonders planned at Pyeongtaek from late 2026 for volume use around 2029–2030.[^S364]

TC bonders and hybrid bonders are named targets in the MATCH Act provisions passed by Congress in December, which would affect any Korean or European sales to Chinese HBM lines. The impact on Samsung's and SK hynix's existing Chinese fabs is expected to be limited.[^S551] Hybrid-bonding technology and tool detail is in [09-research-frontier/02-hybrid-bonding-advanced-packaging.md](../09-research-frontier/02-hybrid-bonding-advanced-packaging.md).

## Customer Architecture Pressure

Micron's HBM4 runs above 11 Gb/s per pin and 2.8 TB/s per 12-high stack.[^S059] SK hynix's HBM4E exceeds 16 Gb/s.[^S282] The interposer, substrate, socket and qualification vehicle must scale with the stack.

Rubin Ultra showed that package risk can change product architecture. NVIDIA was reported in June to have dropped a quad-die design for a dual-GPU version because of manufacturing concerns.[^S089] Its final memory configuration has not been disclosed. Allocation also shapes products: in May, NVIDIA was expected to take about 60% of 2026 CoWoS demand and Broadcom plus AMD another 26%.[^S054] Smaller accelerator vendors must choose among OSAT CoWoS, EMIB, SPHBM4 or designs with less HBM.

## Inspection, Test, And Reliability

Advanced packaging turns inspection into a yield gate. A June 2026 paper on in-line x-ray inspection for CoWoS argued that 2.5D and 3D structures are difficult to inspect nondestructively and proposed design rules to improve defect detection.[^S206] Voids, bump defects, interposer cracks, warpage and underfill problems can turn an expensive accelerator into scrap or a latent field failure. Final test is lengthening too: Nomura estimates that Blackwell takes about four times as long as Hopper and that Rubin could take seven times as long.[^S532] Test capacity is covered in [03-testing-equipment.md](03-testing-equipment.md).

## KPI Watchlist

- Substrate lead times, T-glass and ABF allocation, and any delay to Unimicron or Samsung Electro-Mechanics capacity due in 2027–2028.
- EMIB-T substrate yield against the 50% year-end 2026 goal and the second-half 2027 ramp.
- CoWoS price changes and whether TSMC declares supply and demand balanced.
- ASE's 2027 full-process CoWoS revenue against the $1 billion target.
- Amkor Arizona Phase 1 construction, due to near completion in late 2027, and production in early 2028.
- First disclosed SPHBM4 design win.
- Hybrid-bonder orders tied to HBM5, and Hanmi's customer mix.

If memory wafers are available but substrates are not, HBM revenue does not convert into shipped AI systems. On current evidence, organic substrates are the item most likely to cause that in 2027.

## Database Links

Read this file with [03-hbm-deep-dive/01-hbm-fundamentals.md](../03-hbm-deep-dive/01-hbm-fundamentals.md) for HBM package architecture, [03-hbm-deep-dive/03-hbm-vendor-roadmaps.md](../03-hbm-deep-dive/03-hbm-vendor-roadmaps.md) for vendor packaging capacity, [01-wafer-fab-equipment-vendors.md](01-wafer-fab-equipment-vendors.md) for front-end tools, [08-manufacturing-process/03-hbm-packaging-process-flow.md](../08-manufacturing-process/03-hbm-packaging-process-flow.md) for the stacking flow, and [09-research-frontier/02-hybrid-bonding-advanced-packaging.md](../09-research-frontier/02-hybrid-bonding-advanced-packaging.md) for hybrid-bonding research.

## Sources

[^S050]: 2.5D integrated circuit overview, Wikipedia, crawled 2026-03, no stable page publish date listed, https://en.wikipedia.org/wiki/2.5D_integrated_circuit
[^S053]: Amkor breaks ground on Arizona advanced packaging campus, Tom's Hardware, published 2025-10-07, https://www.tomshardware.com/tech-industry/semiconductors/amkor-breaks-ground-on-arizona-advanced-packaging-campus
[^S054]: Intel, SK hynix shares surge following reports of chip packaging partnership, Tom's Hardware, published 2026-05-11, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-shares-surge-to-all-time-high-on-reports-of-intel-emib-partnership
[^S057]: TSMC says panel packaging won't replace CoWoS anytime soon for the largest future AI processors, Tom's Hardware, published 2026-06-16, https://www.tomshardware.com/tech-industry/semiconductors/tsmc-says-panel-packaging-wont-replace-cowos-anytime-soon-for-the-largest-future-ai-processors-wafer-level-tech-can-scale-to-58-massive-dies-in-one-package
[^S059]: Micron enters high-volume production of HBM4 for Nvidia Vera Rubin, Tom's Hardware, published 2026-03-16, https://www.tomshardware.com/pc-components/dram/micron-enters-high-volume-production-of-hbm4-for-nvidia-vera-rubin
[^S089]: Nvidia reportedly cancels quad-die Rubin Ultra GPU in favor of dual-GPU design, Tom's Hardware, published 2026-06-30, exact day inferred from relative publication age, https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-reportedly-cancels-quad-die-rubin-ultra-gpu-in-favor-of-dual-gpu-design-report-claims-complex-design-purportedly-scrapped-over-manufacturing-execution-concerns
[^S205]: Global semiconductor foundry market hit a record $320 billion in 2025 as TSMC pulled further ahead, Tom's Hardware, published 2026-04-02, https://www.tomshardware.com/tech-industry/global-semiconductor-foundry-market-hit-a-record-320-billion-in-2025
[^S206]: Design Guidelines for In-line X-ray Inspection in Advanced Packaging Technology: A CoWoS Case Study, arXiv, published 2026-06-24, https://arxiv.org/abs/2606.26430
[^S056]: STAMP-2.5D: Structural and Thermal Aware Methodology for Placement in 2.5D Integration, arXiv, published 2025-04-29, https://arxiv.org/abs/2504.21140
[^S209]: Amkor's Arizona mega-plant could plug the holes in America's chip ambitions, Tom's Hardware, published 2025-09-02, https://www.tomshardware.com/tech-industry/semiconductors/amkor-arizona-plant-plans-approved
[^S210]: Intel reportedly in talks with Google and Amazon over advanced packaging, Tom's Hardware, published 2026-04-07, https://www.tomshardware.com/tech-industry/semiconductors/intel-reportedly-in-talks-with-google-and-amazon-over-advanced-packaging
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S283]: New JEDEC SPHBM4 Standard Enables HBM4-Class Bandwidth on Organic Substrates, JEDEC via Business Wire/Yahoo Finance, published 2026-07-13, https://finance.yahoo.com/technology/ai/articles/jedec-sphbm4-standard-enables-hbm4-150000348.html
[^S364]: Samsung Reportedly Builds Hybrid Bonding Mass Production Line; Full-Scale Deployment Seen in 2029–2030, TrendForce News, published 2026-07-22, https://www.trendforce.com/news/2026/07/22/news-samsung-reportedly-builds-hybrid-bonding-mass-production-line-full-scale-deployment-seen-in-2029-2030/
[^S378]: Hanmi Semiconductor, Hanwha Semitech Agree to Mediate TC Bonder Patent Dispute, The Elec, published 2026-11-03, https://www.thelec.net/news/articleView.html?idxno=15242
[^S532]: TSMC Reportedly Eyes 20% CoWoS Price Hike, Skips Equipment Price Renegotiations Amid AI Demand Surge, TrendForce News, published 2026-10-27, https://www.trendforce.com/news/2026/10/27/news-tsmc-reportedly-eyes-20-cowos-price-hike-skips-equipment-price-renegotiations-amid-ai-demand-surge/
[^S533]: TSMC's 5.5-Reticle CoWoS Reportedly Tops 99% Yield; Flags Memory, ABF as AI Bottlenecks, TrendForce News, published 2026-08-11, https://www.trendforce.com/news/2026/08/11/news-tsmcs-5-5-reticle-cowos-reportedly-tops-99-yield-flags-memory-abf-as-ai-bottlenecks/
[^S534]: ASE Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-29, https://www.fool.com/earnings/call-transcripts/2026/10/29/ase-asx-q3-2026-earnings-call-transcript/
[^S535]: Amkor Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-26, https://www.fool.com/earnings/call-transcripts/2026/10/26/amkor-amkr-q3-2026-earnings-call-transcript/
[^S536]: Key Q&A: Financial Presentation for the 2nd Quarter Year Ended March 31, 2027, Ibiden, published 2026-10-30, https://www.ibiden.com/ir/items/en_QA_FY2026Q2.pdf
[^S537]: Notice Regarding Capital Investment for High-Performance IC Package Substrates, Ibiden, published 2026-11-30, https://www.ibiden.com/ir/items/261130_koteshisan.pdf
[^S538]: FC-BGA Equipment Lead Times Reportedly Jump Fivefold to 30 Months amid Surging AI Substrate Demand, TrendForce News, published 2026-11-26, https://www.trendforce.com/news/2026/11/26/news-fc-bga-equipment-lead-times-reportedly-jump-fivefold-to-30-months-amid-surging-ai-substrate-demand/
[^S539]: Unimicron Warns of IC Substrate Crunch: Up to 30-Month Equipment Lead Times, 20% Material Gap in 2027, TrendForce News, published 2026-10-20, https://www.trendforce.com/news/2026/10/20/news-unimicron-warns-of-ic-substrate-crunch-up-to-30-month-equipment-lead-times-20-material-gap-in-2027/
[^S540]: Intel Reportedly Taps Japan's Toray for Custom Bonding Equipment to Scale EMIB Amid Substrate Bottlenecks, TrendForce News, published 2026-12-16, https://www.trendforce.com/news/2026/12/16/news-intel-reportedly-taps-japans-toray-for-custom-bonding-equipment-to-scale-emib-amid-substrate-bottlenecks/
[^S541]: Intel Sets January Opening for Penang Plant: Inside Its Global Advanced Packaging Push, TrendForce News, published 2026-12-11, https://www.trendforce.com/news/2026/12/11/news-intel-sets-january-opening-for-penang-plant-inside-its-global-advanced-packaging-push/
[^S542]: Google Reportedly Sticks With Intel EMIB-T Despite 35% Substrate Yields as HumuFish Schedule Tightens, TrendForce News, published 2026-10-22, https://www.trendforce.com/news/2026/10/22/breaking-google-reportedly-sticks-with-intel-emib-t-despite-35-substrate-yields-as-humufish-schedule-tightens/
[^S543]: Panel-Level Packaging May Accelerate in 2027 as TSMC Eyes CoPoS Tools; Samsung, Intel Advance Plans, TrendForce News, published 2026-12-28, https://www.trendforce.com/news/2026/12/28/news-panel-level-packaging-may-accelerate-in-2027-as-tsmc-eyes-copos-tools-samsung-intel-advance-plans/
[^S544]: Samsung Electro-Mechanics Glass Substrate Reportedly Passes Broadcom Initial Tests, Packaged by TSMC, TrendForce News, published 2026-12-24, https://www.trendforce.com/news/2026/12/24/news-samsung-electro-mechanics-glass-substrate-reportedly-passes-broadcoms-initial-tests-packaged-by-tsmc/
[^S545]: Samsung Electro-Mechanics Begins FC-BGA Sampling for Nvidia's Rubin GPU, The Elec, published 2026-12-21, https://www.thelec.net/news/articleView.html?idxno=16614
[^S546]: Nittobo Raises FY2027 Net Profit Forecast by JPY 3B; No Further T-Glass Price Hikes Planned, TrendForce News, published 2026-08-06, https://www.trendforce.com/news/2026/08/06/news-nittobo-raises-fy2027-net-profit-forecast-by-jpy-3b-no-further-t-glass-price-hikes-planned/
[^S547]: TSMC's $2B Silicon Interposer Deal with GF Could Fast-Track U.S. Packaging to 1H28, Free Up Fab Capacity, TrendForce News, published 2026-10-12, https://www.trendforce.com/news/2026/10/12/news-tsmcs-2b-silicon-interposer-deal-with-gf-could-fast-track-u-s-packaging-to-1h28-free-up-fab-capacity/
[^S548]: Hanmi Semiconductor Q3 Profit Rises Year on Year but Falls 30% Sequentially, The Elec, published 2026-10-30, https://www.thelec.net/news/articleView.html?idxno=15108
[^S549]: Hanmi Semiconductor: Fourth-Quarter Recovery and Customer Diversification Expected (CLSA report), The Asia Business Daily, published 2026-11-02, https://view.asiae.co.kr/en/article/2026110214484021685
[^S551]: US Targets HBM Bonding Equipment Exports to China, The Elec, published 2026-12-22, https://www.thelec.net/news/articleView.html?idxno=16635
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
[^S575]: BE Semiconductor Industries Q3 2026 Earnings Call Transcript, StockAnalysis, published 2026-10-22, https://stockanalysis.com/quote/ams/BESI/transcripts/655426-q3-2026/
[^S577]: SK hynix Reportedly Completes 12-High Hybrid Bonding HBM Validation, Raises Yields for Mass Production, TrendForce News, published 2026-04-29, https://www.trendforce.com/news/2026/04/29/news-sk-hynix-reportedly-completes-12-high-hybrid-bonding-hbm-validation-works-to-raise-yields-for-mass-production/
[^S599]: ASMPT Announces 2026 Interim Results, ASMPT, published 2026-07-29, https://www.asmpt.com/en/investor-relations/news-events/asmpt-announces-2026-interim-results/
[^S672]: Financial presentation for the 2nd quarter, year ended March 31, 2027, Ibiden, published 2026-10-30, https://www.ibiden.com/ir/items/en_kessannsetsumei2026Q2.pdf
[^S684]: The state of ABF substrates in data center silicon in 2026, Tom's Hardware, published 2026-09-10, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-abf-substrates-in-data-center-silicon-in-2026-solving-the-supply-crunch-and-material-wall-beneath-every-ai-accelerator
[^S699]: Applied Materials to Double BESI Stake to 20% on Hybrid Bonding Demand, Pending U.S. Antitrust Review, TrendForce News, published 2026-10-27, https://www.trendforce.com/news/2026/10/27/news-applied-materials-to-double-besi-stake-to-20-on-hybrid-bonding-demand-pending-u-s-antitrust-review/
