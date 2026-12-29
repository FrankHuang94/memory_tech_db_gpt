# Samsung Memory Profile: Scale, HBM Catch-Up, And Vertical Integration

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- **The HBM reset worked.** HBM4 revenue more than tripled sequentially in 3Q26 and reached 60% of HBM sales. Counterpoint puts Samsung at 35% of HBM revenue in 3Q26, up from 23% a year earlier, and TrendForce forecasts 40% and the lead in 2027.[^S346][^S277][^S295]
- **Memory is almost all of the profit.** 3Q26 operating profit was KRW 107.4 trillion, of which the chip division earned KRW 106.5 trillion. Phones, TVs and appliances lost money as memory costs rose.[^S270]
- **It leads DRAM again.** Samsung held 37.8% of 3Q26 DRAM revenue and 27.9% of NAND revenue on TrendForce data.[^S274][^S276]
- **HBM4E is the next test.** Samsung sampled first, in May 2026, and guides to mass production in 1H27. SK hynix announced mass production of an 8-high version on 27 December 2026.[^S346][^S282]
- **Capacity arrives in steps.** The third P4 cleanroom opened in October 2026, P5's first cleanroom is planned for 1H28, and the first new Onyang HBM packaging line for June 2028.[^S468][^S465]
- **Labor is now a cost line.** The May 2026 settlement gives chip staff 12% of division operating profit as bonuses for ten years, subject to profit targets.[^S487]

Samsung Electronics is the broadest memory competitor in the AI infrastructure cycle. It combines DRAM, NAND, foundry, logic base-die capability, advanced packaging and one of the largest capex budgets in the industry. It entered the HBM3E generation behind SK hynix on qualification. By the end of 2026 it had recovered DRAM revenue leadership, closed most of the HBM gap, and become the first technology company to report more than KRW 100 trillion of operating profit in a quarter.[^S270] The debate has moved from whether Samsung can qualify at NVIDIA to how long its pricing advantage lasts and what its expansion does to 2028 supply.

![Samsung HBM4 product photo](https://img.kr.news.samsung.com/kr/wp-content/uploads/2026/02/12151545/%EC%82%BC%EC%84%B1%EC%A0%84%EC%9E%90-%EB%B0%98%EB%8F%84%EC%B2%B4-HBM4-%EC%96%91%EC%82%B0-%EC%B6%9C%ED%95%98-1.jpg)

![Samsung HBM4 product and base-die view](https://img.kr.news.samsung.com/kr/wp-content/uploads/2026/02/12151559/%EC%82%BC%EC%84%B1%EC%A0%84%EC%9E%90-%EB%B0%98%EB%8F%84%EC%B2%B4-HBM4-%EC%96%91%EC%82%B0-%EC%B6%9C%ED%95%98-2.jpg)

![Samsung HBM4 mass-production shipment](https://img.kr.news.samsung.com/kr/wp-content/uploads/2026/02/12151658/%EC%82%BC%EC%84%B1%EC%A0%84%EC%9E%90-%EB%B0%98%EB%8F%84%EC%B2%B4-HBM4-%EC%96%91%EC%82%B0-%EC%B6%9C%ED%95%98-4.jpg)

[Samsung Newsroom YouTube](https://www.youtube.com/SamsungNewsroom/) - Official Samsung channel for product launches, executive messages, and corporate announcements.

[Samsung Semiconductor Global YouTube](https://www.youtube.com/@SamsungSemiconductorGlobal) - Official semiconductor channel for memory, foundry, and device-solution product videos.

[Samsung Semiconductor HBM4 product page](https://semiconductor.samsung.com/dram/hbm/hbm4/) - Official interactive HBM4 launch page with product positioning and technical claims.

```mermaid
flowchart TB
    AI["AI accelerator demand"] --> HBM["HBM4 now, HBM4E from 1H27"]
    AI --> ServerDRAM["8,000 Mbps server DDR5, SOCAMM2, GDDR7"]
    AI --> NAND["PCIe Gen6 TLC and high-capacity QLC SSD"]
    HBM --> Core["1c DRAM core dies<br/>Pyeongtaek P3 / P4, then P5"]
    HBM --> Base["4nm base die<br/>Samsung Foundry"]
    HBM --> Pack["Cheonan and Onyang packaging<br/>new Onyang line June 2028"]
    Core --> Customers["NVIDIA, AMD, Google ASIC programs"]
    Base --> Customers
    Pack --> Customers
    Base --> Taylor["Taylor, Texas<br/>2nm logic, base dies, packaging"]
    NAND --> Xian["Xi'an V9 conversion by late 2027"]
    NAND --> PT["Pyeongtaek V9 and V10"]
```

## Financial Position After 3Q26

| Metric | 4Q25 | FY2025 | 3Q26 | Source treatment |
|---|---:|---:|---:|---|
| Consolidated revenue (KRW trillion) | 93.8 | 333.6 | 195.3 | Company results[^S151][^S270] |
| Consolidated operating profit (KRW trillion) | 20.1 | 43.6 | 107.4 | Company results[^S151][^S270] |
| DS division revenue (KRW trillion) | 44.0 | n/a | 147.1 | Company results[^S151][^S270] |
| DS division operating profit (KRW trillion) | 16.4 | n/a | 106.5 | Company results[^S151][^S270] |
| DS operating margin | 37% | n/a | 72% | Derived |
| Total capex (KRW trillion) | n/a | 52.7 | 29.0 | FY2025 derived from 2026 guidance[^S270][^S346] |

Price did most of the work in 3Q26. DRAM bits grew by a low- to mid-single-digit percentage and DRAM prices by about 20%; NAND bits grew by a mid-single-digit percentage and prices by a high-teens percentage.[^S346] Currency moves cut operating profit by about KRW 10 trillion against the prior quarter.[^S346] For 4Q26 the company guided to mid- to high-teens DRAM bit growth and mid-teens NAND growth.[^S346] Preliminary 4Q26 results had not been published by 28 December.

The DX division, which makes phones, TVs and appliances, lost KRW 0.8 trillion in the same quarter, and management expects component costs to weigh on it through 2027.[^S270][^S346] Samsung therefore has a partial internal hedge: falling memory prices would relieve DX while hurting DS, though the two are far from equal in size.

## Strategic Position

Samsung is the integrated-supplier option in HBM. Its claim is that future HBM is a coordinated product spanning memory cell, logic base die, foundry process, packaging, power delivery and thermal path. The February 2026 HBM4 launch framed the company as the only manufacturer covering all of those steps and argued that the base die matters more with each generation.[^S152]

The 2026 results support part of that claim. Samsung co-developed the HBM4 base die on its own 4 nm process, and its foundry business reported better earnings on base-die sales.[^S270][^S346] The company met its target of matching HBM share to overall DRAM share in 3Q26, at the start of the second-half window it had set.[^S346] Timing also helped. Later contracts carried higher prices, while SK hynix's long-standing NVIDIA arrangements held its HBM4 prices slightly lower.[^S295][^S467] Press reports in October put Samsung's HBM quotes at about USD 4.50 per Gb, against USD 3.60–3.80 for SK hynix and USD 4 for Micron, without disclosing specifications or terms.[^S467]

The evidence does not yet show that integration itself wins sockets. Tight supply, proven HBM4 yield and later contract dates would have helped any qualified vendor.

## Product Portfolio

| Product family | Position at end-2026 | Competitive issue |
|---|---|---|
| HBM4 | 60% of HBM sales in 3Q26; 2027 HBM volume sold out at agreed prices[^S346] | Holding price once SK hynix and Micron HBM4 broadens |
| HBM4E | Samples shipped May 2026; mass production planned 1H27, volume in 2H27[^S346] | Accelerator configurations still open; buyers are considering less HBM per device[^S297] |
| HBM3E | Growing on Google ASIC demand, per TrendForce[^S295] | Ageing product in a rising-price year |
| Server DDR5, SOCAMM2, GDDR7 | Focus on 8,000 Mbps and faster DDR5[^S346] | Largest earnings pool; exposed to contract price turn |
| Enterprise SSD | 35.1% revenue share in 2Q26, first in TrendForce's ranking[^S469] | NAND contract prices forecast to fall from 1Q27[^S293] |
| Foundry base die | 4 nm in production; next generation in development[^S346] | NVIDIA's NVHBM would move controller logic into a customer-defined base die[^S298] |

Samsung's product page lists HBM4 at up to 13 Gbps and 3,300 GB/s, about 2.7 times the prior generation, with 2,048 I/O pins.[^S153] The same page claims about 40% better energy efficiency, 10% lower thermal resistance and 30% better heat dissipation.[^S153] The launch announcement gave 11.7 Gbps as the stable operating speed, 24–36 GB capacities in 12-high stacks, and a 48 GB 16-high extension.[^S152] These are vendor figures.

## HBM Catch-Up And Reset

The recovery had four steps. HBM3E reached all related customers by 3Q25, with HBM4 samples in parallel.[^S154] HBM4 mass production and shipment were announced in February 2026.[^S152] HBM4 revenue then more than tripled in 3Q26.[^S346] Counterpoint's market data confirmed the share shift in December.[^S277]

Yield is the least certain part of the record. Korean press reports put HBM4 yield near 80% by early September, up from about 60% six months earlier; Samsung has not disclosed a figure.[^S482] The same reports put Samsung's HBM wafer input at about 150,000 a month, half of it for HBM4.[^S482]

HBM4E timing moved forward. Samsung guided to mass production in 1H27 with volume in 2H27.[^S346] Press reports in December said the start had been pulled to March 2027 and that first core-die wafers had been loaded.[^S468] Aju Press reported a KRW 20 trillion-plus investment to process up to 160,000 wafers a month for HBM4E at P3, P4 and P5; a source told the outlet that neither figure could be confirmed.[^S467] SK hynix's 27 December announcement removes Samsung's claim to be first in production, although both vendors depend on the same accelerator launch schedule for volume.[^S282]

For HBM5, Samsung showed a mock-up at Computex 2026 with Heat Path Block cooling, a thermal-pillar structure that draws heat out of the stack, and said the base die would use its 2 nm process.[^S062] Seoul Economic Daily reports a 2028 target for HBM5.[^S480]

## Manufacturing Footprint

Pyeongtaek is the center of Samsung's memory output. P4 holds four cleanrooms' worth of space: the third opened in October 2026 and a fourth remains.[^S468] The Korea Times put each of the third and fourth P4 phases at 50,000 wafers a month and P5's first phase at 100,000.[^S470] P5 was described at the HBM4 launch as a core HBM hub from 2028, and current reporting puts its first cleanroom in 1H28.[^S152][^S468] Aju Press estimates Samsung's total DRAM capacity at 750,000 wafers a month at the end of 2026.[^S467]

Packaging is the second constraint. Samsung broke ground at Onyang on 12 November 2026 on the first of five planned HBM lines. The plan totals KRW 46 trillion, KRW 40 trillion of it for equipment, and the first line is due in June 2028.[^S465] Until then, 2027 HBM growth depends on existing Cheonan and Onyang space.

The Taylor site matters to memory through base dies. Samsung says the Taylor cleanroom is running, tools are being installed, and wafers are being used to set up the line, with operations starting in 2027.[^S346][^S270] That is later than the 2026 start the company described in October 2025 and that press coverage repeated in April 2026.[^S154][^S070] On 16 December 2026 Samsung raised its planned Texas investment from USD 37 billion to as much as USD 133 billion, including USD 75 billion for three more Taylor fabs that would make sub-2 nm logic, HBM base dies and advanced packages.[^S466] DRAM production stays in Korea under that plan.

Longer-dated commitments are larger and less firm. Samsung and SK hynix each pledged KRW 400 trillion for new fabs in Korea's south-west as part of the government's June 2026 program, without construction dates.[^S156][^S470]

## NAND And AI Storage

Samsung remains the largest NAND supplier with 3Q26 revenue of USD 28.0 billion.[^S276] Management sees two sources of AI demand: KV-cache growth for fast TLC drives, and per-user virtual machines for personal AI agents, which favor QLC.[^S346]

The roadmap has three parts:

- **V9** is the current volume node. A 256 TB drive based on 2 Tb V9 QLC with 32-die stacks is planned for early 2027.[^S346]
- **V10** uses wafer bonding. Management called V10 TLC production-ready as of 3Q26.[^S346] A volume date has not been given.
- **Xi'an** is being converted to V9. Reports say V9 output at the second fab would rise from about 10,000 to 50,000 wafers a month by November 2027, with no added capacity.[^S469]

Xi'an carries regulatory risk. The two fabs there run about 100,000 wafers a month, against 200,000 for NAND at Pyeongtaek, according to Seoul Economic Daily.[^S469] Tools need an annual US license, and the status for 2027 was unconfirmed at the evidence cut-off.[^S265] The pending Export Controls Modernization Act contains an exemption that Xi'an could meet as an existing foreign-owned fab.[^S291]

NAND should be modeled as cyclical. TrendForce expects contract prices to fall from 1Q27 and to enter a broad decline from 2Q27.[^S293]

## Competitive Positioning

Against SK hynix, Samsung now leads in DRAM revenue and is forecast to lead in HBM. SK hynix still held the larger HBM share in 3Q26, reports a higher margin than the DS division (which includes foundry), and reached HBM4E production first.[^S277][^S269][^S282]

Against Micron, Samsung's Korean manufacturing base is a political exposure. US officials have pressed both Korean vendors to build memory in the United States; Samsung answered with logic, base dies and packaging.[^S466] Micron offers customers US-made DRAM from 2027.[^S271]

Against CXMT, Samsung's risk sits in PC, mobile and legacy DRAM, where the Chinese vendor held 9.1% of the global market in 3Q26.[^S275]

Internal complexity remains a cost. Memory competes for capital with foundry, displays and device businesses, and the bonus settlement has widened pay gaps between divisions.[^S487]

## Financial And Capital-Allocation Lens

Samsung expects 2026 capex of KRW 84.4 trillion, including KRW 76.8 trillion for the DS division, up KRW 29.3 trillion from 2025.[^S270][^S346] The DS figure covers foundry as well as memory. The company does not publish a memory split.

Spending is buying floor space more than near-term bits. BofA estimates Samsung's DRAM capex at USD 30 billion in 2026, rising a further 32% in 2027, while a separate IBK report using Omdia data has Samsung's DRAM wafer output growing just 1.3% in 2027, compared with 11.9% for SK hynix and 8.3% for Micron.[^S489] Samsung's own argument is similar: higher building costs, tool prepayments and larger HBM dies mean that 2027 capex will add little to 2028 bits.[^S346]

Shareholder returns rose with cash flow. The company estimates total 2026 returns of KRW 90–110 trillion. KRW 35 trillion was planned or completed by October, including a KRW 30 trillion dividend for 3Q26 at KRW 4,601 per share. The balance and the policy from 2027 are to be settled at a January 2027 board meeting.[^S270]

Multi-year contracts are the main support for visibility. Samsung had signed 10 major customers by October, was negotiating with 10 more, and targets 60–70% of medium- to long-term capacity under contract on rolling terms.[^S346]

## KPI Dashboard

| KPI | Latest reading | Watchpoint |
|---|---|---|
| HBM revenue share | 35% in 3Q26 (Counterpoint)[^S277] | TrendForce's 40% for 2027 requires both price and volume gains[^S295] |
| HBM4E mass production | Planned 1H27[^S346] | Customer qualification and 8-high versus 12-high mix |
| Contract coverage | 10 customers signed[^S346] | Progress toward 60–70% of capacity |
| P4 and P5 | P4 third cleanroom open; P5 1H28[^S468] | Tool deliveries, especially EUV |
| Onyang line | June 2028[^S465] | Packaging gap in 2027 if core-die output rises first |
| Taylor | Start of operations in 2027[^S270] | Base-die production in the US and foundry losses |
| Xi'an license | 2027 status unconfirmed | V9 tool move-in reported for February 2027[^S469] |

The most important KPI is realized HBM price against peers. Share gains earned through scarcity can fade when supply catches up; a price premium that survives 2028 would show that customers value integration.

## Operational Risk

**Synchronisation.** HBM4 needs core dies, base dies, assembly, test and customer qualification to converge. Integration removes external coordination and adds internal dependency: a base-die delay in foundry would idle DRAM and packaging that rivals could route elsewhere.

**Labor.** Samsung avoided an 18-day general strike by about 90 minutes in May 2026. An April rally of more than 40,000 workers had already cut night-shift fab output by 58%. The ratified deal allocates 10.5% of chip-division operating profit in stock and 1.5% in cash, plus a 6.2% average raise.[^S487] At 3Q26 profit levels the 12% share would exceed KRW 12 trillion a quarter, by simple arithmetic.

**Thermal margin.** The 2,048-bit interface raises power density. Samsung's published efficiency and heat figures address the right constraint, but accelerator vendors qualify behavior under sustained workloads, which product pages do not show.[^S153]

**Antitrust.** Samsung, SK hynix and Micron failed on 14 November 2026 to have a proposed US class action on DRAM supply restriction dismissed. The judge found the allegations plausible; no wrongdoing has been established.[^S314] Discovery could expose capacity and allocation decisions while the company is expanding.

## Customer Qualification And Commercial Proof

Until mid-2026 the missing item was evidence of shipments into customer systems. That evidence now exists in aggregate. HBM4 is the majority of HBM revenue, Counterpoint attributes the share gain to shipments to NVIDIA and other large customers, and the 2027 book is closed.[^S277][^S346] What remains undisclosed is the split by customer. TrendForce ties the 2027 outlook to NVIDIA's Rubin Ultra, AMD's MI500 series and Google ASICs.[^S295]

The Rubin Ultra memory configuration had not been published by the evidence cut-off. TrendForce says GPU and ASIC makers are considering less HBM per device because supply is scarce, and expects 8-high stacks to carry a 10–20% price premium per gigabit over 12-high in 2027.[^S297] A move to shorter stacks would lower spending per accelerator and raise the number of base dies and packaging steps Samsung needs per bit.

## Technology Roadmap

| Period | HBM and DRAM | NAND | Logic and packaging |
|---|---|---|---|
| 2026 | HBM4 on 1c DRAM; HBM4E samples[^S346] | V9 volume; V10 production-ready[^S346] | 4 nm base die |
| 2027 | HBM4E mass production; 1d DRAM reported target[^S486] | 256 TB QLC drive; Xi'an V9 conversion[^S346][^S469] | Taylor starts[^S270] |
| 2028 | HBM5 reported target; P5 output[^S480][^S468] | V10 ramp, date not disclosed | Onyang line in June[^S465] |
| Later | 4F² and 3D DRAM options[^S299] | Layer counts above V10 not disclosed | 2 nm base die; additional Taylor fabs[^S062][^S466] |

If HBM stays standardized, packaging yield and price decide share. If it becomes customer-specific, base-die design capability gains value, and Samsung competes with TSMC and with NVIDIA's own controller design as well as with memory vendors.

## Why Samsung Still Matters If It Trails HBM Share

Samsung trailed in HBM revenue in every quarter of 2026 reported so far and still led total DRAM revenue in each of them.[^S474] Customers need multiple sources while supply is short, and Samsung has the largest DRAM wafer base to draw on. It is also the only supplier selling at scale across HBM, server DRAM, GDDR, LPDDR and SSDs while making its own base dies. If the 2027 forecasts prove wrong and SK hynix keeps the HBM lead, Samsung would still set the marginal supply and price of conventional DRAM.

## Semicap Read-Through

Samsung touches almost every equipment category. HBM4 and HBM4E need 1c patterning, TSV, wafer thinning, stacking, underfill, metrology and test. V10 adds wafer bonding to the NAND tool list. Onyang alone carries KRW 40 trillion of planned equipment spending in stages.[^S465] Samsung has reportedly ordered lithography tools for P5 ahead of the cleanroom, and equipment lead times have doubled according to the same report.[^S486]

## Investment Debate

The bull case: DRAM and HBM leadership together in 2027, sold-out HBM at agreed prices, rising contract coverage, a profitable base-die business, and a large capital return decision due in January.

The bear case: DS margins above 70% have no precedent and depend on price. TrendForce sees DRAM contract prices falling in 2028 and possibly from 4Q27, NAND prices are already turning, and P4, P5, Onyang and Taylor add fixed cost into that period.[^S294][^S293] Profit-linked bonuses soften the downside slightly but take a fixed share of the upside.

For this database, Samsung is the integrated counterweight to SK hynix. The 2026 record shows that scale and patience can recover a lost generation; 2027 will show whether that translates into durable pricing.

## Sources

[^S151]: Samsung Electronics Announces Fourth Quarter and FY 2025 Results, Samsung Global Newsroom, published 2026-01-29, https://news.samsung.com/global/samsung-electronics-announces-fourth-quarter-and-fy-2025-results
[^S152]: Samsung Electronics begins mass production and shipment of HBM4, Samsung Newsroom Korea, published 2026-02-12, https://news.samsung.com/kr/%EC%82%BC%EC%84%B1%EC%A0%84%EC%9E%90-%EC%84%B8%EA%B3%84-%EC%B5%9C%EC%B4%88-%EC%97%85%EA%B3%84-%EC%B5%9C%EA%B3%A0-%EC%84%B1%EB%8A%A5%EC%9D%98-hbm4-%EC%96%91%EC%82%B0-%EC%B6%9C%ED%95%98
[^S153]: Samsung HBM4 product page, Samsung Semiconductor Global, Accessed 2026-07-06, no stable page publish date listed, https://semiconductor.samsung.com/dram/hbm/hbm4/
[^S154]: Samsung Electronics Announces Third Quarter 2025 Results, Samsung Global Newsroom, published 2025-10-30, https://news.samsung.com/global/samsung-electronics-announces-third-quarter-2025-results
[^S062]: Samsung shows first HBM5 mockup with Heat Path Block cooling, Tom's Hardware, published 2026-06-03, https://www.tomshardware.com/tech-industry/semiconductors/samsung-shows-first-hbm5-mockup-at-computex-with-heat-path-block-cooling
[^S156]: South Korea unveils $520 billion Samsung/SK hynix memory investment plan, Tom's Hardware, published 2026-06-29, https://www.tomshardware.com/tech-industry/semiconductors/south-korea-unveils-usd520-billion-investment-plan-with-samsung-and-sk-hynix-to-expand-memory-chip-dominance-plan-includes-four-new-fabs-and-hbm-facilities-amid-strong-government-support
[^S070]: Samsung inches closer to opening $17B Taylor, Texas chip factory, MySA, published 2026-04-30, https://www.mysanantonio.com/business/article/samsung-chip-factory-taylor-texas-22232085.php
[^S265]: U.S. grants Samsung and SK hynix 2026 licenses for chipmaking tool shipments to China, Tom's Hardware, published 2025-12-30, https://www.tomshardware.com/tech-industry/us-grants-samsung-and-sk-hynix-2026-licenses-for-chipmaking-tool-shipments-to-china
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S270]: Samsung Electronics Announces Third Quarter 2026 Results, Samsung Global Newsroom, published 2026-10-29, https://news.samsung.com/global/samsung-electronics-announces-third-quarter-2026-results
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S275]: SK hynix gains DRAM share as industry revenue jumps 24.5% to $192.6 billion (reproduces TrendForce ranking table), MLQ.ai, published 2026-12-01, https://mlq.ai/news/sk-hynix-gains-dram-share-as-industry-revenue-jumps-245-to-1926-billion/
[^S276]: Global Top Five NAND Flash Suppliers' Combined Revenue Rose by 25.2% QoQ in 3Q26, TrendForce, published 2026-12-02, https://www.trendforce.com/presscenter/news/20261202-13336.html
[^S277]: Gap between SK, Samsung in HBM market share narrows to single digits (Counterpoint data), The Korea Times, published 2026-12-13, https://www.koreatimes.co.kr/business/tech-science/20261213/gap-between-sk-samsung-in-hbm-market-share-narrows-to-single-digits
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S291]: US Senate Passes Tighter Chip Equipment Export Controls on China, The Elec, published 2026-12-22, https://www.thelec.net/news/articleView.html?idxno=16622
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S295]: Samsung Poised to Reclaim HBM Revenue Leadership in 2027, TrendForce, published 2026-12-24, https://www.trendforce.com/presscenter/news/20261224-13372.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S299]: Micron's Technology Webinar Routes DRAM Scaling to 3D, Futurum Group, published 2026-10-26, https://futurumgroup.com/insights/micron-accelerates-3d-dram-from-a-fifth-consecutive-node-of-process-leadership/
[^S346]: Samsung Electronics Q3 2026 Earnings Call Transcript, ROIC AI, published 2026-10-29, https://www.roic.ai/quote/KRX-005930/transcripts/2026-year/3-quarter
[^S465]: AI bust? Korea presses on with chip republic despite Huang setback, Aju Press, published 2026-11-13, https://www.ajupress.com/view/20261113111917578
[^S466]: Samsung Electronics raises Texas chip investment to 180 trillion won, The Kyunghyang Shinmun, published 2026-12-17, https://www.khan.co.kr/en/article/202612171728027/
[^S467]: Samsung's slow start in the HBM race may pay off, Aju Press, published 2026-12-22, https://www.ajupress.com/view/20261222162622116
[^S468]: Samsung Pulls HBM4E Launch Forward by Three Months, Eyes 43% Share in 2027, Seoul Economic Daily, published 2026-12-14, https://en.sedaily.com/business/2026/12/14/samsung-pulls-hbm4e-launch-forward-by-three-months-to
[^S469]: Samsung Reportedly to Complete Xi'an Fab Upgrade for V9 NAND by Late 2027 amid Rising AI SSD Demand, TrendForce News, published 2026-11-24, https://www.trendforce.com/news/2026/11/24/news-samsung-reportedly-to-complete-xian-fab-upgrade-for-v9-nand-by-late-2027-amid-rising-ai-ssd-demand/
[^S470]: Samsung, SK chip investment timelines leave room for adjustment, The Korea Times, published 2026-06-30, https://www.koreatimes.co.kr/business/companies/20260630/samsung-sk-chip-investment-timelines-leave-room-for-adjustment
[^S314]: U.S. Judge Rejects Samsung, SK hynix, Micron's DRAM Price-Fixing Dismissal Bid, Citing Plausible Collusion, TrendForce News, published 2026-11-16, https://www.trendforce.com/news/2026/11/16/news-u-s-judge-rejects-samsung-sk-hynix-microns-dram-price-fixing-dismissal-bid-citing-plausible-collusion/
[^S474]: Global DRAM and HBM Market Share: Quarterly, Counterpoint Research, published 2026-12-10, https://counterpointresearch.com/en/insights/global-dram-and-hbm-market-share
[^S480]: Samsung Set to Overtake SK hynix in HBM After DRAM Reversal (Counterpoint data), Seoul Economic Daily, published 2026-12-26, https://en.sedaily.com/business/2026/12/26/samsung-set-to-overtake-sk-hynix-in-hbm-after-dram-reversal
[^S482]: Micron Reportedly to Add 60K HBM Wafers/M, Reaching 100K by Year-End, TrendForce News, published 2026-09-04, https://www.trendforce.com/news/2026/09/04/news-micron-reportedly-to-add-60k-hbm-wafersm-reaching-100k-by-year-end-to-narrow-gap-with-samsung-sk-hynix/
[^S486]: Samsung, SK hynix Reportedly Race for ASML EUV Amid 2027–2028 Shortages, TrendForce News, published 2026-11-10, https://www.trendforce.com/news/2026/11/10/news-samsung-sk-hynix-reportedly-race-for-asml-euv-amid-2027-2028-shortages-orders-worth-up-to-krw-20t-each/
[^S487]: Samsung chip workers vote to accept $340,000 average bonus, ending months-long strike threat, Tom's Hardware, published 2026-05-27, https://www.tomshardware.com/tech-industry/samsung-chip-workers-vote-to-accept-340000-average-bonus-ending-months-long-strike-threat
[^S489]: Samsung's DRAM investment to nearly triple as production gains lag, The Korea Herald, published 2026-12-02, https://www.koreaherald.com/article/10956800
