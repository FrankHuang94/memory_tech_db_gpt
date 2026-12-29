# Testing Equipment: Advantest, Teradyne, HBM Known-Good-Die, And AI Package Validation

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- Test is taking a larger share of semiconductor capex. SEMI forecasts $17.7 billion of test-equipment sales in 2026 (+50.8%) and another 33% in 2027; Teradyne puts test at 8.1% of semi capex for the first eight months of 2026, up from 6.4% in 2025.[^S280][^S554]
- Memory testers are still the smaller pool. Advantest sizes the 2026 memory-tester market near the midpoint of $2.5–3.0 billion, against about $11.5 billion for SoC testers.[^S552]
- The move from 12-high to 8-high HBM raises stack-test demand. Teradyne and FormFactor both say more finished stacks per DRAM wafer favors final performance test.[^S554][^S558]
- SK hynix is equipping HBM4 wafer test with Korean suppliers. Seven disclosed 2026 contracts with Unitest and DI's Digital Frontier total about $277 million, including some other equipment.[^S555]
- Probe-card makers are at capacity. Micronics Japan's quarterly probe-card sales rose 91%, Technoprobe plans about €2.0 billion of installed capacity by end-2027, and FormFactor's new Texas plant shipped its first unit in October.[^S559][^S670][^S558]
- Testers are short of memory themselves. Advantest says higher DRAM prices are a main reason its second-half operating margin will fall below the first half.[^S553]

HBM sells as qualified stacks inside customer-approved accelerator platforms. The supply chain must screen dies before stacking, test stacks after assembly, validate packages after interposer and substrate attach, and run system-level reliability screens before a GPU, ASIC or TPU ships. As HBM4, HBM4E, custom base dies, 2.5D packages and high-capacity enterprise SSDs scale together, test time has become a constraint in its own right.[^S059][^S206][^S532]

```mermaid
flowchart TB
    Wafer["DRAM, NAND or logic wafer"] --> Probe["Wafer probe and wafer burn-in"]
    Probe --> KGD["Known-good-die binning<br/>singulated die probe"]
    KGD --> Stack["HBM stack assembly"]
    Stack --> StackTest["Stack performance and thermal test"]
    StackTest --> Package["Interposer, substrate, package attach"]
    Package --> PackageTest["Package test, x-ray, burn-in"]
    PackageTest --> System["Board and system validation"]
    System --> Ship["Qualified AI server shipment"]
    Probe --> Scrap["Early scrap prevents expensive package loss"]
    PackageTest --> FA["Failure analysis feedback to process and design"]
```

## Why Memory Test Is Different Now

Commodity DRAM and NAND testing always required high volume, low cost per test, repair, speed binning and reliability screening. HBM changes the penalty for a miss. A single bad die can impair a stack; a marginal stack can scrap a package with an expensive logic die; and an escape can become a field failure inside an AI cluster.

Simple arithmetic shows the effect. If each die entering assembly were independently good 99% of the time, an 8-high stack would contain only good dies about 92% of the time, a 12-high stack about 89% and a 16-high stack about 85%. This is an illustration and not an industry yield figure. It explains why suppliers pay for more screening before stacking, and why shorter stacks are easier to yield.

The HBM flow has at least four test gates. Wafer probe screens DRAM and base dies and repairs defects. Known-good-die handling tracks identity, bin, repair state and stack eligibility. Stack test screens TSV connectivity, thermal behavior, retention and high-speed interface quality. Package and system test validate the accelerator under power, thermal, signal-integrity, firmware and workload conditions. An SK hynix official said in August that HBM4 takes longer to test than HBM3E and needs more checks, so the same output requires more testers; the company said it was adding capacity early so that test would not become a bottleneck.[^S555]

```mermaid
flowchart LR
    Short["Memory shortage"] --> Low["Customers shift 12-high to 8-high"]
    Low --> More["More stacks per DRAM wafer"]
    More --> Perf["More final stack performance tests"]
    More --> Sock["More package sites and sockets"]
    Speed["HBM4 above 11 Gb/s, HBM4E above 16 Gb/s"] --> Perf
    Custom["Custom base dies, controller in base die"] --> Vec["More test states and vectors"]
    Vec --> Perf
    Perf --> Cap["Tester and probe-card demand"]
    Sock --> Cap
```

## Market Size

SEMI's December 2026 forecast puts test equipment at $17.7 billion in 2026, with growth of 33% in 2027 and 18.6% in 2028.[^S280] A year earlier the same association expected test sales to grow 12% in 2026 and 7.1% in 2027 from $11.2 billion in 2025.[^S215] Test is growing twice as fast as assembly and packaging equipment (+25.8%), and the driver is AI compute first and memory second.

| Indicator | Latest reading | Read-through |
|---|---|---|
| SEMI test equipment, 2026 | $17.7B, +50.8% | Test grows faster than wafer fab equipment (+34.1%) |
| Advantest SoC tester market view, 2026 | About $11.5B | GPUs, custom ASICs and server CPUs dominate |
| Advantest memory tester market view, 2026 | Midpoint of $2.5–3.0B | HBM, DDR5 and NAND all contribute |
| Teradyne memory test revenue, 3Q26 | $301M, record | HBM and DRAM plus a NAND recovery |
| SK hynix HBM4 wafer-tester orders, 2026 | About $277M at two Korean suppliers, partly other equipment | Dedicated HBM4 testers replace adapted DRAM tools |

Sources: SEMI, company briefings and Korean filings.[^S280][^S552][^S554][^S555]

## Advantest: Center Of Memory And AI Test

Advantest supplies memory and SoC testers, handlers, device interfaces and system-level test.[^S213] For the quarter to September 2026 it reported SoC test sales of ¥353.3 billion and memory test sales of ¥53.4 billion, both higher sequentially.[^S552] The fiscal-year operating-margin forecast rose to 51.9%. Memory growth in the second half is expected to come mainly from DRAM back-end testers, with non-volatile memory also up.[^S552]

Management said the tester market has grown about 50% a year or slightly more in recent years and sees no slowdown. It will give a 2027 figure in January.[^S553] Its SoC share rose from 56% in 2024 to 66% in 2025 by its own estimate.[^S553] Trade-press estimates put its share of memory testers above 50%.[^S556]

Two constraints are worth watching. Capacity: Advantest can build more than 5,000 SoC systems a year, targets 10,000 well ahead of its original FY2028 date, and is studying 20,000. Memory-tester output is being expanded in parallel.[^S552][^S553] Cost: testers contain large amounts of DRAM, so the memory shortage raises Advantest's own bill of materials.[^S553]

## Teradyne: Rising In Memory And Second Sourcing

Teradyne's third-quarter 2026 revenue was $1.306 billion. Memory test contributed a record $301 million, its fourth consecutive quarter above $200 million.[^S554] For scale, total company revenue was $1.283 billion in the first quarter, when roughly 70% was tied to AI infrastructure.[^S211] The company expects a fourth straight quarter above $1.25 billion.[^S554]

Its memory argument has a specific mechanism. Management says memory supply is so constrained that accelerator makers are choosing lower HBM stack heights to obtain more stacks from the same DRAM wafers. That expands HBM performance test, where Teradyne says its share is higher than in wafer sort.[^S554] A new Magnum V2 DRAM tester targets faster HBM, DDR and LPDDR generations.[^S554]

In compute, customers are qualifying two tester vendors to secure capacity. Teradyne describes one hyperscaler in mature dual sourcing with a ramp in mid-2027, a merchant GPU customer at the follower stage and two more hyperscalers behind them.[^S554] Advantest's rising SoC share and the gains Teradyne expects are therefore in tension.

## Korean HBM4 Test Suppliers

HBM4 has opened room for domestic testers because memory makers now want purpose-built equipment. SK hynix first sample-tested HBM with reconfigured DRAM tools and began requiring HBM-specific wafer testers with HBM4.[^S555]

| Supplier | Product | Latest evidence |
|---|---|---|
| Digital Frontier (DI) | HBM4 wafer testers, wafer burn-in | KRW 49.2 billion SK hynix contract disclosed 21 December, running to June 2027 |
| Unitest | HBM4 wafer burn-in tester | KRW 35.64 billion SK hynix contract, its largest HBM4 order of 2026; qualified in February |
| Techwing | Cube Prober for singulated HBM die; memory test handlers | 3Q26 revenue about KRW 87.8 billion, up 110%; supplies HBM test equipment to all three HBM makers |
| Exicon | Low-frequency chamber tester for DRAM after burn-in; interface boards | KRW 9.69 billion Samsung interface-board order in May 2026, following a KRW 30.2 billion tester contract in March |

Sources: Korean filings as reported by Tech Times and The Elec.[^S555][^S557][^S550] Techwing's Cube Prober tests 256 dies at once between −40 and 150 °C and works with Advantest or Teradyne testers behind it.[^S557] Testing after dicing catches damage that wafer sort cannot see, which is why the tool sits between sort and stacking.

Two cautions apply. Order sizes are small relative to Advantest and Teradyne, and SK hynix pays on delivery without advances, so the suppliers carry working capital.[^S555] SK hynix also dominates the disclosed list, which leaves DI and Unitest exposed to one customer's HBM4 schedule at a time when SK hynix is moving to HBM4E.

China remains import-dependent. Foreign equipment accounts for more than 80% of the installed base in Chinese back-end memory test. TBSTest, which supplies DRAM wafer and final testers, has booked more than 300 systems and is expected to take nearly 15% of China's memory ATE market in 2026.[^S556]

## Probe Cards, Interfaces And Prober Capacity

A probe card is specific to each chip design, so product mix moves suppliers' revenue quickly. FormFactor's third-quarter revenue was a record $280.5 million, but its HBM revenue fell and DDR5 rose as customers moved wafer starts toward higher-priced DDR5. It expects such swings to continue while bits are constrained, and still forecasts strong HBM growth on HBM4E and HBM5 designs.[^S558] It adds that shorter stacks help it, because final stack test is where it is most differentiated.[^S558]

| Supplier | Latest result | Capacity plan |
|---|---|---|
| FormFactor | 3Q26 revenue $280.5M; full-year 2026 above $1B for the first time | Farmers Branch, Texas: about $400M of annual revenue capability exiting 2027 |
| Technoprobe | First nine months €787.4M, +68.8%; EBITDA margin 47.8% | About €2.0B of installed capacity by end-2027 |
| Micronics Japan | July–September probe-card sales ¥32.3B, +91%; orders up sharply on DRAM and HBM | Sales pulled forward to support expansion |

Sources: company releases and calls.[^S558][^S670][^S559] The interface layer is consolidating around the tester vendors. Teradyne, already a Technoprobe partner, agreed to invest $300 million in FormFactor, which also has a multi-year partnership with Advantest.[^S558][^S554]

Probers are the other half of a wafer-test cell. Tokyo Electron expects prober shipments to rise about 60% this fiscal year.[^S522] Device interface boards, pin electronics and power supplies sit inside the tester: Analog Devices said its data-center and test businesses together run above $2 billion a year, about 40% of it test, with content of tens of thousands of dollars per tester.[^S214]

## Burn-In And Thermal Test

Burn-in applies heat and voltage to expose early failures. Moving it to wafer level finds weak dies before they enter a stack, at the cost of long insertions. Unitest and Digital Frontier supply this step for HBM4.[^S555] Aehr Test Systems shows how fast the same idea is spreading in logic: quarterly revenue reached a record $33.0 million, backlog $100.9 million, and it guides to $150 million for fiscal 2027.[^S671] Its named drivers are AI processors, photonics and power devices. The release names no memory production program, so Aehr should not be modeled as an HBM supplier.

Thermal hardware is a further limit. HBM stacks must be screened across realistic temperatures, and liquid-cooled accelerator modules may behave differently from air-cooled fixtures. A supplier can own enough electrical testers and still lack handlers, chambers and thermal heads.

## How HBM Generations Change Test

Each generation adds load in a different place. HBM4 uses 2,048 data signals, and Micron's product runs above 11 Gb/s per pin and 2.8 TB/s per stack.[^S059][^S283] SK hynix's HBM4E exceeds 16 Gb/s, so at-speed test needs faster channels and tighter signal integrity.[^S282]

Custom base dies add test states. NVIDIA's NVHBM places its memory controller in the base die, which means that controller logic, PHY, repair, telemetry and DRAM behavior must be verified together before the stack is joined to an accelerator.[^S298] Generic vectors cover less of that product, and test content becomes part of the customer relationship. Responsibility for a failing part also blurs when the memory maker, a foundry and the accelerator designer each own part of the cube.

SPHBM4 will need its own test solution. It keeps the HBM4 DRAM dies but serializes to 512 data signals, so per-pin speed rises four-fold for the same throughput.[^S283]

## Package And System Test

A June 2026 paper on CoWoS x-ray inspection argued that 2.5D and 3D packages are hard to inspect nondestructively and need design rules that improve defect detection.[^S206] Electrical test has the same problem: no single pass/fail screen proves long-term behavior. Package test must cover signal and power integrity, thermal gradients, interposer routing, HBM-to-logic links and high-speed SerDes. System-level test adds firmware, fabric links, cooling and telemetry.

Time is the measurable symptom. Nomura estimates that Blackwell's final test takes about four times as long as Hopper's and that Rubin could take seven times as long.[^S532] ASE directed slightly more than half of its third-quarter equipment spending to test and is prioritizing wafer sort over final test.[^S534] Moving too much test late risks scrapping expensive assemblies; moving too much early slows die flow. The best flows use cheap early screens and reserve the most expensive high-speed, thermal and system tests for units likely to ship.

## SSD And NAND Test

Enterprise SSDs need endurance modeling, firmware validation, power-loss behavior, latency-tail characterization and controller/NAND pairing. In the first quarter of 2026 enterprise SSDs were about 40% of the NAND market and were forecast to exceed 60% by year-end.[^S022] Third-quarter results support the direction: Sandisk's data-center revenue reached about $4.8 billion, up 61% sequentially.[^S285]

Higher layer counts add vertical string variability, contact defects, retention spread and read disturb. Teradyne cited a resurgence in NAND test demand.[^S554] The cycle risk is nearer here than in DRAM: NAND contract prices are forecast at flat to −5% in 1Q27 with broader declines from 2Q27, while bit supply grows 25–30%.[^S293]

## Competitive Dynamics And Risks

The bull case is that HBM4E, custom base dies, multi-chiplet packages, optics and AI server CPUs keep test intensity rising faster than units. The bear case has three parts:

- **Digestion.** Customers may overbuy during shortage. TrendForce cut its 2027 AI server shipment growth forecast to 28–29% and sees about 8% in 2028.[^S296]
- **Mix.** HBM test demand swings with DDR5 pricing, as FormFactor's third quarter showed.
- **Dual sourcing.** Second-source programs help capacity and Teradyne; they weaken pricing for the incumbent.

## KPI Watchlist

- Advantest's January 2027 market forecast for SoC and memory testers, and progress toward 10,000 SoC units a year.
- Teradyne memory revenue above $300 million per quarter and any disclosed HBM4E performance-test win.
- HBM stack-height mix. A further move to 8-high or below favors final test and sockets; a return to 16-high favors wafer sort and wafer burn-in.
- SK hynix, Samsung and Micron orders for HBM4E-specific testers, and whether Techwing's Micron business extends to volume Cube Prober orders.
- Probe-card lead times as FormFactor and Technoprobe add 2027 capacity.
- Tester lead times against DRAM price relief, since component cost now affects margins.

## Database Links

This file connects [03-hbm-deep-dive/01-hbm-fundamentals.md](../03-hbm-deep-dive/01-hbm-fundamentals.md), [03-hbm-deep-dive/03-hbm-vendor-roadmaps.md](../03-hbm-deep-dive/03-hbm-vendor-roadmaps.md), [02-substrate-interposer-osat.md](02-substrate-interposer-osat.md) for OSAT capacity and bonders, [05-eda-design-tools.md](05-eda-design-tools.md) for base-die verification, and [08-manufacturing-process/03-hbm-packaging-process-flow.md](../08-manufacturing-process/03-hbm-packaging-process-flow.md).

## Sources

[^S022]: NAND flash makers earned a record $46 billion in revenues over the first quarter of 2026, PC Gamer, published 2026-06-03, https://www.pcgamer.com/hardware/ssds/nand-flash-makers-earned-a-record-usd46-billion-in-revenues-over-the-first-quarter-of-2026-a-shocking-3-5-times-more-than-last-year/
[^S059]: Micron enters high-volume production of HBM4 for Nvidia Vera Rubin, Tom's Hardware, published 2026-03-16, https://www.tomshardware.com/pc-components/dram/micron-enters-high-volume-production-of-hbm4-for-nvidia-vera-rubin
[^S206]: Design Guidelines for In-line X-ray Inspection in Advanced Packaging Technology: A CoWoS Case Study, arXiv, published 2026-06-24, https://arxiv.org/abs/2606.26430
[^S211]: Chip Testing Stock Sees More Red, Yet Wall Street Has High Profit Hopes, Investor's Business Daily, published 2026-06-09, https://www.investors.com/research/chip-robotics-company-semiconductor-memory-testing-ter/
[^S213]: Advantest overview, Wikipedia, Crawled 2025-11, no stable page publish date listed, https://en.wikipedia.org/wiki/Advantest
[^S214]: Why This 60-Year-Old Chipmaker's Stock Just Hit A Record High, Investor's Business Daily, published 2026-05-15, https://www.investors.com/research/the-new-america/analog-devices-artificial-intelligence-data-centers/
[^S215]: Sales of chip production equipment to reach $156 billion by 2027, Tom's Hardware, published 2026-01, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/semiconductors/sales-of-chip-production-equipment-to-reach-usd156-billion-by-2027-china-taiwan-and-korea-lead-intense-demand
[^S280]: SEMI Forecasts 35.1% Growth in Global Chip Equipment Market This Year, DRAM Tools Up 65%, The Elec, published 2026-12-16, https://www.thelec.net/news/articleView.html?idxno=16486
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S283]: New JEDEC SPHBM4 Standard Enables HBM4-Class Bandwidth on Organic Substrates, JEDEC via Business Wire/Yahoo Finance, published 2026-07-13, https://finance.yahoo.com/technology/ai/articles/jedec-sphbm4-standard-enables-hbm4-150000348.html
[^S285]: Sandisk Reports Fiscal First Quarter 2027 Financial Results, Sandisk via Business Wire/Yahoo Finance, published 2026-10-29, https://finance.yahoo.com/markets/stocks/articles/sandisk-reports-fiscal-first-quarter-200500680.html
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S296]: 2027 AI Server Shipment Growth Forecast Cut to 28–29%, TrendForce, published 2026-12-23, https://www.trendforce.com/presscenter/news/20261223-13370.html
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S522]: FY2027 Q2 Earnings Briefing presentation transcript, Tokyo Electron, published 2026-10-30, https://www.tel.com/ir/library/report/i61j9u00000000gf-att/fy27q2transcript-e.pdf
[^S532]: TSMC Reportedly Eyes 20% CoWoS Price Hike, Skips Equipment Price Renegotiations Amid AI Demand Surge, TrendForce News, published 2026-10-27, https://www.trendforce.com/news/2026/10/27/news-tsmc-reportedly-eyes-20-cowos-price-hike-skips-equipment-price-renegotiations-amid-ai-demand-surge/
[^S534]: ASE Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-29, https://www.fool.com/earnings/call-transcripts/2026/10/29/ase-asx-q3-2026-earnings-call-transcript/
[^S550]: Exicon Wins First CIB Order of 2026 From Samsung Electronics, The Elec, published 2026-05-07, https://www.thelec.net/news/articleView.html?idxno=10220
[^S552]: Q2 FY2026 Financial Briefing presentation notes, Advantest, published 2026-10-28, https://www.advantest.com/document/en/investors/ir-library/result/JE_BIZ_261028_note.pdf
[^S553]: Q2 FY2026 Financial Briefing Q&A Summary, Advantest, published 2026-10-28, https://www.advantest.com/document/en/investors/ir-library/result/JE_BIZ_261028_QA.pdf
[^S554]: Teradyne Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-28, https://www.fool.com/earnings/call-transcripts/2026/10/28/teradyne-ter-q3-2026-earnings-call-transcript/
[^S555]: SK hynix Hands Unitest Its Biggest HBM4 AI Memory Chip Tester Order So Far, Tech Times, published 2026-12-22, https://www.techtimes.com/articles/332854/20261222/sk-hynix-hands-unitest-its-biggest-hbm4-ai-memory-chip-tester-order-so-far.htm
[^S556]: AI, HBM Drive Memory Testing Demand: How China's Suppliers Are Challenging an 80%-Import Market, TrendForce News, published 2026-10-05, https://www.trendforce.com/news/2026/10/05/news-ai-hbm-drive-memory-testing-demand-how-chinas-suppliers-are-challenging-an-80-import-market/
[^S557]: Techwing's Third-Quarter Revenue More Than Doubles on Memory Chip Boom, The Elec, published 2026-10-16, https://www.thelec.net/news/articleView.html?idxno=14624
[^S558]: FormFactor Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-29, https://www.fool.com/earnings/call-transcripts/2026/10/29/formfactor-form-q3-2026-earnings-call-transcript/
[^S559]: Quarterly Financial Result Supplementary Materials, three months ended September 30 2026, Micronics Japan, published 2026-11-12, https://tdnet-pdf.kabutan.jp/20261112/140120261112575386.pdf
[^S670]: The Board of Directors approves the consolidated results as of September 30, 2026, Technoprobe, published 2026-11-11, https://www.technoprobe.com/wp-content/uploads/2026/11/PR-9M-2026.pdf
[^S671]: Aehr Test Systems Reports Record First Quarter Fiscal 2027 Revenue of $33.0 Million, Aehr Test Systems, published 2026-11-02, https://www.aehr.com/2026/11/aehr-test-systems-reports-record-first-quarter-fiscal-2027-revenue-of-33-0-million-raises-full-year-revenue-outlook-to-150-million-triple-fiscal-2026-revenue/
