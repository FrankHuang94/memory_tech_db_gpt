# SK hynix Profile: AI Memory Leader, HBM Bottleneck Owner, And Korea Capacity Anchor

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- **Peak earnings with contract cover.** 3Q26 revenue was KRW 104.6 trillion and operating profit KRW 83.3 trillion, an 80% margin. Long-term agreements with 14 customers now cover more than half of 2027–28 capacity, with prices moving inside agreed bands.[^S269]
- **HBM lead is shrinking.** Counterpoint puts SK hynix at 44% of HBM revenue in 3Q26, down from 56% a year earlier. TrendForce forecasts 32% in 2027, behind Samsung at 40%, because NVIDIA supply terms leave SK hynix with lower HBM4 prices than its rivals.[^S277][^S295]
- **DRAM leadership was lost.** SK hynix led global DRAM revenue in 2025 with 34.8% on IDC data. TrendForce has it second in 3Q26 with 28.7% against Samsung's 37.8%.[^S273][^S274]
- **First to volume on HBM4E, in the shorter stack.** Mass production of an 8-high, 32 GB HBM4E began on 27 December 2026. Customers want more cubes from the same constrained DRAM output.[^S282]
- **Capacity is a 2027–2031 story.** M15X reaches its maximum by end-2026; the first Yongin cleanroom is due in 1Q27, P&T7 at end-2027, Indiana in 2H28, M17 in December 2028 and Yongin Y2 in June 2029.[^S269][^S273][^S465]
- **NAND strategy has narrowed.** Solidigm ended its IPO review, citing weak markets, and dropped a planned USD 45 billion New York fab after Dalian export licenses did not arrive.[^S345][^S471]

SK hynix is the memory vendor most directly levered to the AI accelerator cycle. It is not the largest diversified semiconductor vendor, but its product mix and execution in HBM3E and HBM4 made it the clearest listed exposure to high-value DRAM scarcity. The scale of the change is visible in two numbers: FY2025, then a record year, produced revenue of KRW 97.1 trillion and operating profit of KRW 47.2 trillion; the single quarter of 3Q26 exceeded both.[^S144][^S269] For 2027 the open question is how much share and pricing it keeps while Samsung recovers in HBM and the wider memory cycle shows its first signs of cooling.

![SK hynix CES 2026 AI memory exhibition booth](https://d36ae2cxtn9mcr.cloudfront.net/wp-content/uploads/2026/01/05223820/CES-2026_1-1.jpg)

![SK hynix HBM4 16Hi 48GB, SOCAMM2, and LPDDR6 product display](https://d36ae2cxtn9mcr.cloudfront.net/wp-content/uploads/2026/01/05223845/SK-hynix-CES-2026-showcase-products-2.jpg)

![SK hynix GTC 2026 AI memory booth rendering](https://d36ae2cxtn9mcr.cloudfront.net/wp-content/uploads/2026/03/17024846/GTC-2026_TML_680x400_NEW.png)

[FY2025 financial-results video](https://www.youtube.com/embed/7RJOjYtI7Q0) - SK hynix's official earnings video accompanying record FY2025 results.

[321-layer QLC NAND cSSD video](https://www.youtube.com/watch?v=wvxoHiA_QNc/) - Official newsroom-linked product video for SK hynix's AI PC and storage positioning.

[SK hynix newsroom YouTube channel](https://www.youtube.com/@SKhynixNewsroom) - Official video channel for product, executive, and technology updates.

```mermaid
flowchart TB
    AI["AI infrastructure demand"] --> HBM["HBM4 and 8-high HBM4E"]
    AI --> ServerDRAM["1c server DDR5 / SOCAMM"]
    AI --> NAND["321-layer TLC and QLC eSSD"]
    HBM --> M15X["Cheongju M15X<br/>max capacity by end-2026"]
    HBM --> Y1["Yongin fab 1<br/>first cleanroom 1Q27"]
    ServerDRAM --> Icheon["Icheon M14 / M16"]
    ServerDRAM --> Wuxi["Wuxi, China<br/>annual US license"]
    M15X --> PT["Cheongju packaging<br/>P&T7 cleanroom end-2027"]
    Y1 --> PT
    Y1 --> Indiana["Indiana HBM packaging<br/>cleanroom 2H28"]
    NAND --> M17["Cheongju M17<br/>cleanroom Dec 2028"]
    NAND --> Dalian["Dalian (Solidigm)<br/>upgrade license pending"]
    PT --> Customers["NVIDIA, hyperscalers, ASIC designers"]
    Indiana --> Customers
```

## Financial Position After 3Q26

| Metric | FY2025 | 2Q26 | 3Q26 | Source treatment |
|---|---:|---:|---:|---|
| Revenue (KRW trillion) | 97.1 | 79.3 | 104.6 | Company results[^S144][^S269] |
| Operating profit (KRW trillion) | 47.2 | 60.5 | 83.3 | Company results[^S144][^S269] |
| Operating margin | 49% | 76% | 80% | Company results; 2Q26 derived[^S144][^S269] |
| Net profit (KRW trillion) | 42.9 | n/a | 39.8 | Company results[^S144][^S269] |
| Net cash (KRW trillion) | n/a | n/a | 98.7 | Company results[^S269] |

3Q26 net profit was less than half of operating profit because of KRW 32.6 trillion of net non-operating expense, mainly KRW 22.9 trillion of valuation losses on investment assets and an KRW 11.6 trillion currency loss.[^S345] Readers comparing quarters should use operating profit.

Growth came from price more than volume. DRAM bit shipments rose about 10% sequentially and average selling prices rose by a high-20% rate, while NAND bits slipped slightly and NAND prices rose by a mid-20% rate.[^S345] Server DDR5 shipments grew more than 40%.[^S345] For 4Q26 management guided to mid-20% DRAM bit growth, helped by 1c conversion and M15X, and mid-single-digit NAND bit growth.[^S345]

## Strategic Position

SK hynix's advantage is HBM yield learning, customer qualification, packaging execution, and the ability to allocate scarce DRAM bits into AI systems. HBM is qualified platform by platform, so early success compounds. SK hynix prepared HBM4 production in September 2025, moved to full-scale shipments in 3Q26, and expects HBM4 to pass HBM3E in both volume and revenue in 4Q26.[^S144][^S269]

The same early position now carries a cost. TrendForce attributes the forecast loss of HBM revenue leadership to long-standing supply arrangements with NVIDIA, which hold SK hynix's HBM4 prices slightly below competitors' and slow growth in its blended HBM price.[^S295] Samsung and Micron, which came later, are quoting into a tighter market. Counterpoint, which measures shipments in its 2027 forecast, also has Samsung ahead at 40% but keeps SK hynix closer at 37%.[^S480] The two forecasts agree on direction and differ on the size of the gap.

The company's narrower focus cuts both ways. It has no large foundry, smartphone or display business to cushion a memory downturn, and none of those businesses competes for its capital.

## Product Portfolio

| Product family | Position at end-2026 | Strategic read-through |
|---|---|---|
| HBM4 | Full-scale shipments since 3Q26; lead HBM product from 4Q26[^S269] | Highest-value DRAM allocation; 2027 volume and price agreed with major customers[^S345] |
| HBM4E | 8-high 32 GB in mass production from 27 Dec 2026; 12-high 48 GB sampled June 2026[^S282] | More cubes per wafer; volume depends on accelerator schedules |
| Custom HBM | Joint projects with major customers[^S345] | Exposed to customer-owned base dies such as NVHBM[^S298] |
| SOCAMM / LPDDR5X, LPDDR6 | 1c LPDDR6 developed March 2026; AI-server SOCAMM sales expanding[^S147][^S269] | Low-power system memory next to CPUs |
| Server DDR5 | 1c products ramping; 256 GB RDIMM from 32 Gb dies[^S144][^S345] | Largest non-HBM profit driver in 2026 |
| 321-layer NAND / eSSD | More than half of domestic NAND capacity in 4Q26[^S269] | KV-cache and data-lake storage |
| HBF | First OCP specification with Sandisk, August 2026[^S284] | Option on a tier between HBM and SSD |

HBM4E is the newest data point. The product runs above 16 Gbps per pin and improves power efficiency by more than 20% over HBM4, using 1c DRAM, a 12 nm base die and Advanced MR-MUF packaging, according to the company.[^S282] Leading with eight layers is a response to supply. Management told investors that customers lowering stack height are trying to obtain more cubes from limited DRAM, and that moving from 12-high HBM4 to 8-high HBM4E loses only part of the capacity because each die is denser.[^S345] Shorter stacks need more base dies and more back-end steps for the same number of bits, which raises the importance of packaging capacity.

The CES 2026 showcase remains the best public cross-section of adjacent work: 16-layer 48 GB HBM4, custom HBM, PIM-based AiMX, Compute-using-DRAM, a CXL memory module with compute, and computational storage.[^S146] At the October call management added SALT-KV, software that places KV cache across HBM, DRAM and SSD, and CMM-hybrid, a CXL device that holds the full KV cache on SSD and preloads into DRAM.[^S345] None of these is a material revenue line yet.

## HBM And Packaging Execution

HBM execution has three bottlenecks: DRAM die yield, stack assembly yield, and customer qualification. SK hynix says HBM4 yield has passed its original plan, that the target was raised, and that HBM3E has exceeded its mature-yield goal; no percentages were disclosed.[^S345] Independent coverage early in 2026 described its 16-high HBM4 as a 48 GB stack with a 2,048-bit interface and up to 10 GT/s signaling, and stressed the role of MR-MUF in managing thermal and structural stress.[^S149]

Demand still exceeds supply by a wide margin. Management said customers' HBM volume requests are more than double what the company can supply, and that 2027 volume and prices are settled with major customers.[^S345] It also expects the profitability gap between HBM and conventional DRAM to narrow.[^S345] The gap arose because conventional DRAM prices outran annual HBM contracts in 2026: Eugene Investment & Securities estimates USD 1.61 per Gb for HBM against USD 1.82 for commodity DRAM this year, based on Samsung products.[^S480]

HBM share is therefore different from DRAM wafer share. A vendor can have enough wafers and still lose if stack yield, thermal design, base-die integration or test throughput lag. SK hynix sources its HBM4 base die from TSMC, while Samsung uses its own 4 nm foundry process.[^S480] NVIDIA's NVHBM plan, which moves the memory controller into the base die, will test how much of the value in custom HBM stays with the memory vendor.[^S298]

## DRAM Node And Conventional Memory

Conventional DRAM carried the 2026 profit surge. Conversion to the 1c node is the main volume lever before Yongin opens, and management is rapidly raising the 1c share in server products.[^S345] In March 2026 the company announced a 16 Gb 1c LPDDR6 with 33% higher speed and more than 20% better power efficiency than LPDDR5X.[^S147]

On cell architecture, SK hynix intends to extend today's 6F² cell with EUV for as long as it remains economic, then move to 4F² or 3D DRAM.[^S345] It treats the two as parallel options and has not given a commercial date.

## NAND And Solidigm

SK hynix and Solidigm together were the second-largest NAND supplier in 3Q26 with more than USD 17.7 billion of revenue, up 24.1% sequentially, on higher prices and a larger enterprise SSD mix.[^S276] IDC put the group at 20.9% of 2025 NAND revenue.[^S273]

Three events in 4Q26 changed the NAND outlook:

- **IPO dropped.** On 28 October the CEO said Solidigm had ended its review of pre-IPO and IPO options because of market volatility and the correction in semiconductor shares.[^S345]
- **New York fab canceled.** In early December Solidigm withdrew from a plan for two NAND fabs in Marcy, New York, costed at about USD 45 billion or more. Reuters, cited by DatacenterDynamics, linked the decision to the lack of US export licenses for equipment at the Dalian fab, whose output was meant to help fund the project.[^S471]
- **Domestic NAND growth moved to Cheongju.** The board approved KRW 19.1 trillion for the M17 fab, with a first cleanroom in December 2028.[^S465]

TrendForce expects NAND contract prices to begin falling in 1Q27, with 2027 bit supply up 25–30%.[^S293] SK hynix has argued that KV-cache offload will create a new storage tier.[^S345] The NAND business should be modeled with a falling price deck and that demand as upside.

### Kioxia holding

SK hynix entered Kioxia with the 2018 Bain consortium. The Bain fund vehicle, SPC 1, sold its remaining Kioxia shares in June 2026.[^S460] The second vehicle, BCPE Pangea Cayman2, held convertible bonds for SK hynix. On 20 November the company disclosed that JPY 129 billion of bonds would convert into 129,000 shares of the vehicle, with completion scheduled for 4 December, giving it an indirect 14.1% of Kioxia.[^S472] The vehicle had already become the largest registered holder in August, when Toshiba sold down.[^S615] Independent confirmation that the transaction closed was not found by 28 December. Its rights to appoint directors are restricted, so the position is financial and strategic optionality without control.[^S472]

## Manufacturing Footprint

The registration statement gives a clear map. DRAM is made at Icheon (M10, M14, M16) and Wuxi (C2, C2F); NAND at Cheongju (M11, M12, M15) and Dalian; M15X in Cheongju started wafers in 1Q26 for HBM and advanced DRAM.[^S273]

| Project | Purpose | Disclosed cost | Next milestone |
|---|---|---:|---|
| M15X, Cheongju | HBM and advanced DRAM | n/a | Maximum capacity by end-2026[^S269] |
| Yongin fab 1 | DRAM, six cleanrooms | KRW 31.0T, building only | Phase 1 in 1Q27; phases 2–6 by end-2030[^S273][^S460] |
| P&T7, Cheongju | AI-memory packaging | KRW 19.0T incl. equipment | First cleanroom end-2027[^S273][^S460] |
| M17, Cheongju | NAND | KRW 19.1T approved | First cleanroom Dec 2028[^S465] |
| Yongin Y2 | DRAM | KRW 35.2T approved | First cleanroom June 2029[^S465] |
| Indiana | HBM packaging and R&D | KRW 5.9T incl. equipment | First cleanroom 2H28[^S273] |

The stated goal is to double wafer capacity within five years.[^S273] The Elec reported the supplier-facing version of that plan: about 550,000 DRAM wafers a month in mid-2026, including roughly 200,000 at Wuxi, rising to about 1 million by 2030–31, with each Yongin cleanroom adding 60,000 every six months.[^S464] Press estimates of M15X capacity range from 50,000 to 80,000 wafers a month.[^S470][^S464] SK hynix has not confirmed any of these wafer figures. The full fab list, with comparisons, is in the [fab capacity and capex tracker](07-fab-capacity-capex-tracker.md).

China remains a regulatory dependency. Samsung and SK hynix received annual US tool licenses for 2026, and none had been reported for 2027 as of mid-October.[^S265][^S287] The Export Controls Modernization Act, passed by Congress on 21 December and not confirmed as law by the evidence cut-off, exempts existing fabs owned by companies headquartered outside countries of concern. Wuxi and Dalian could qualify, but equipment shipments would still need US licenses.[^S289][^S291]

## Customer Ecosystem

NVIDIA is the key reference customer, and SK Group and NVIDIA signed letters of intent in July 2026 for a relationship valued by the parties at more than USD 500 billion, combining long-term memory supply with a planned 2 GW AI data center in Korea.[^S366] Letters of intent are not purchase orders.

Reported concentration has fallen as conventional DRAM prices rose. The largest customer was 23.9% of revenue in 2025.[^S273] In the first nine months of 2026 the largest customer, widely believed to be NVIDIA, was 14.8% and the second 10.1%. US sales were 62.5% of revenue and China 23.7%.[^S478] The mix explains why a slowdown in US hyperscaler spending would matter more than the loss of any one accelerator socket.

Customers are now sharing risk. The LTAs typically run five years, include deposits, and set a price range within which contract prices follow the market.[^S345] Management says volumes under contract and under negotiation leave DRAM and HBM effectively sold out through 2029; that claim includes volumes not yet signed.[^S345]

## Competitive Positioning Versus Samsung And Micron

Samsung's advantage is scale and vertical integration, and it has now converted that into delivery. Counterpoint shows its HBM share moving from 23% to 35% in a year.[^S277] SK hynix's response is speed on HBM4E, proven MR-MUF packaging, and an external foundry partner for logic.

Micron's advantage is US manufacturing and contract breadth. It has sold its entire 2027 HBM output at fixed price and volume and is co-developing NVHBM with NVIDIA.[^S271] SK hynix's Indiana plant gives it a US back-end anchor for HBM but no US front-end fab.

CXMT is the new factor in conventional DRAM. It held 9.1% of 3Q26 DRAM revenue on TrendForce data.[^S275] It competes in DDR5 and LPDDR and does not yet ship HBM in volume.[^S287]

## Capacity And Execution Risk

Spending is accelerating. Property, plant and equipment additions reached KRW 31.2 trillion in the first nine months of 2026, above the KRW 30.2 trillion for all of 2025, and management guided to the upper-KRW 40 trillion range for the year.[^S478] It expects 2027 to be significantly higher.[^S345] On the nine-month figures capex was about 13% of revenue, far below the mid-30% three-year average that company policy allows.[^S273][^S478] The binding constraints are cleanroom, EUV delivery and packaging throughput.

The July 2026 US listing was designed around those constraints. SK hynix sold 177.9 million American depositary shares at USD 149 on Nasdaq under the ticker SKHY, raising about USD 26.2 billion net.[^S460] The prospectus allocates proceeds to Yongin fab 1, P&T7, and roughly KRW 11.9 trillion of EUV scanners for delivery by December 2027.[^S460]

Management says new shells will be finished early while cleanrooms and tools are released in stages, so output can be slowed if demand falls short.[^S345] That flexibility covers equipment. Buildings, utilities and deposits on tools are committed earlier.

Other risks are more specific:

- **Price cycle.** TrendForce's base case has conventional DRAM contract prices falling in all categories from 1Q28; its bear case starts in 4Q27.[^S294] Yongin's later phases, M17 and Y2 open into that window.
- **Antitrust.** On 14 November a US judge declined to dismiss a proposed class action alleging that SK hynix, Samsung and Micron restricted DRAM supply. The ruling found the claims plausible and did not find wrongdoing.[^S314]
- **Local litigation.** Residents of West Lafayette have challenged the rezoning for the Indiana plant.[^S273]

## KPI Dashboard

| KPI | Latest reading | What would change the view |
|---|---|---|
| HBM revenue share | 44% in 3Q26 (Counterpoint)[^S277] | A 2027 share holding above 40% would contradict both forecasts |
| HBM4 mix | To pass HBM3E in 4Q26[^S269] | Slower crossover would signal yield or qualification trouble |
| LTA coverage | Above 50% of 2027–28 capacity[^S269] | Renegotiation or band resets as spot prices fall |
| M15X output | Maximum by end-2026[^S269] | Any delay removes most 2027 HBM growth |
| Yongin first cleanroom | 1Q27[^S273] | Tool move-in pace, not the opening date, sets 2028 bits |
| Dalian and Wuxi licenses | 2027 status unconfirmed | Denial would strand the 192-layer Dalian base[^S287] |
| Capex | Upper-KRW 40T in 2026[^S478] | A 2027 step-up beyond contracted demand would raise 2029 supply risk |

The most useful single indicator is premium-bit conversion: the share of available DRAM output that becomes qualified HBM or high-capacity server modules under contract.

## Valuation Lens

SK hynix should be modeled as a bottleneck supplier with cyclical tail risk. The near-term variables are HBM price realization, the share of volume under LTA price ceilings, and packaging utilization. The medium-term variables are HBM4E and custom-HBM terms and the slope of conventional DRAM prices in 2H27. The long-term variable is how much supply arrives in 2028–30 from all vendors at once.

The bull case holds that 80% margins fade slowly because contracts set a floor and HBM absorbs a rising share of wafers. The base case has 2027 profit above 2026 with a narrowing price tailwind. The bear case combines earlier contract price declines, HBM share loss and new capacity. Investors should avoid capitalizing 3Q26 as a steady state: TrendForce, Counterpoint and SK hynix itself all describe a market whose pricing depends on constrained supply.

Capital returns are the clearest change since the FY2025 results, when dividends totaled KRW 2.1 trillion.[^S144] For fiscal 2026 the company plans about KRW 100 trillion: at least KRW 30 trillion in dividends and at least KRW 60 trillion in buybacks and cancellations, including a KRW 40 trillion repurchase completed in October.[^S269] The 3Q26 dividend of KRW 20,000 per share included a KRW 10,000 special dividend funded by Kioxia gains.[^S269]

## Role In The Semicap Chain

SK hynix's capex mix is a read-through for equipment vendors. HBM and 1c DRAM pull EUV, high-aspect-ratio etch, deposition, metrology, TSV, wafer thinning, bonding, molding and test. NAND at 321 layers supports channel-hole etch and deposition. The move to 8-high stacks increases the number of cubes, base dies and final tests per bit shipped, which favors bonder and tester volumes over stack-height upgrades.

EUV is the scarcest tool. SK hynix's disclosed order runs to the end of 2027, and ASML has warned that supply will fall short of demand in both 2027 and 2028.[^S486] HBM test remains a distinct bottleneck and is covered in [07-semicap-ecosystem/03-testing-equipment.md](../07-semicap-ecosystem/03-testing-equipment.md).

## Investment Debate

The bull case: contracted volume through 2028, sold-out 2027 HBM, the first HBM4E in production, KRW 98.7 trillion of net cash, and a funded path to double wafer capacity. The company expects demand to exceed supply through 2030.[^S269]

The bear case: the company has already lost DRAM leadership and is forecast to lose HBM leadership, its largest customer negotiated prices that lag the market, NAND contract prices are turning, and DDR5 spot prices fell 16% between early and late December.[^S292] The same operating leverage that produced an 80% margin works in reverse.

## Watchpoints

1. HBM4E volume orders and the final Rubin Ultra memory configuration, which had not been published by the evidence cut-off.
2. The first Yongin cleanroom opening and the pace of tool installation behind it.
3. 2027 US licenses for Wuxi and Dalian, and Solidigm's alternative to the canceled New York site.
4. Whether LTA price bands hold when contract prices stop rising.
5. The 2027 capex figure, expected with FY2026 results.

SK hynix is still the reference case for AI-memory execution. The 2026 evidence shows that execution leadership and share leadership can separate once the whole industry is qualified and supply is short.

## Sources

[^S144]: SK hynix Announces FY25 Financial Results, SK hynix Newsroom, published 2026-01-28, https://news.skhynix.com/sk-hynix-announces-fy25-financial-results/
[^S146]: SK hynix Showcases Next-Generation AI Memory Innovations at CES 2026, SK hynix Newsroom, published 2026-01-05, https://news.skhynix.com/sk-hynix-showcases-next-generation-ai-memory-innovations-at-ces-2026/
[^S147]: SK hynix Develops 1c LPDDR6, 6th-Generation 10nm-Class DRAM, SK hynix Newsroom, published 2026-03-10, https://news.skhynix.com/1c-lpddr6-development-2026/
[^S149]: SK hynix shows 16-Hi HBM4 memory for AI accelerators, Tom's Hardware, published 2026-02, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/sk-hynix-shows-16-hi-hbm4-memory-for-ai-accelerators-48-gb-at-10-gt-s-over-a-2-048-interface
[^S265]: U.S. grants Samsung and SK hynix 2026 licenses for chipmaking tool shipments to China, Tom's Hardware, published 2025-12-30, https://www.tomshardware.com/tech-industry/us-grants-samsung-and-sk-hynix-2026-licenses-for-chipmaking-tool-shipments-to-china
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S273]: SK hynix draft registration statement (Form DRS/A), U.S. SEC, submitted 2026-06-11, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526266801/filename1.htm
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S275]: SK hynix gains DRAM share as industry revenue jumps 24.5% to $192.6 billion (reproduces TrendForce ranking table), MLQ.ai, published 2026-12-01, https://mlq.ai/news/sk-hynix-gains-dram-share-as-industry-revenue-jumps-245-to-1926-billion/
[^S276]: Global Top Five NAND Flash Suppliers' Combined Revenue Rose by 25.2% QoQ in 3Q26, TrendForce, published 2026-12-02, https://www.trendforce.com/presscenter/news/20261202-13336.html
[^S277]: Gap between SK, Samsung in HBM market share narrows to single digits (Counterpoint data), The Korea Times, published 2026-12-13, https://www.koreatimes.co.kr/business/tech-science/20261213/gap-between-sk-samsung-in-hbm-market-share-narrows-to-single-digits
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S289]: The Export Controls Modernization Act Passes Congress, Baker McKenzie, published 2026-12-24, https://sanctionsnews.bakermckenzie.com/the-export-controls-modernization-act-passes-congress-tighter-ai-chip-controls-chip-security-requirements-and-more/
[^S291]: US Senate Passes Tighter Chip Equipment Export Controls on China, The Elec, published 2026-12-22, https://www.thelec.net/news/articleView.html?idxno=16622
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S295]: Samsung Poised to Reclaim HBM Revenue Leadership in 2027, TrendForce, published 2026-12-24, https://www.trendforce.com/presscenter/news/20261224-13372.html
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S460]: SK hynix Inc. prospectus (Form 424B4), U.S. SEC, dated 2026-07-09, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526299963/d32785d424b4.htm
[^S345]: SK hynix Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-28, https://www.fool.com/earnings/call-transcripts/2026/10/28/sk-hynix-skhy-q3-2026-earnings-call-transcript/
[^S464]: SK hynix Plans to Double DRAM Wafer Capacity by 2030-2031, The Elec, published 2026-06-05, https://www.thelec.net/news/articleView.html?idxno=11059
[^S465]: AI bust? Korea presses on with chip republic despite Huang setback, Aju Press, published 2026-11-13, https://www.ajupress.com/view/20261113111917578
[^S470]: Samsung, SK chip investment timelines leave room for adjustment, The Korea Times, published 2026-06-30, https://www.koreatimes.co.kr/business/companies/20260630/samsung-sk-chip-investment-timelines-leave-room-for-adjustment
[^S471]: Solidigm cancels planned $45bn memory chip fab in Marcy New York, DatacenterDynamics, published 2026-12, exact day not listed on page, https://www.datacenterdynamics.com/en/news/solidigm-cancels-planned-45bn-memory-chip-fab-in-marcy-new-york/
[^S472]: SK hynix converts Kioxia bonds into shares, becoming de facto top shareholder, The Herald Business, published 2026-11-20, https://biz.heraldcorp.com/article/10944382
[^S314]: U.S. Judge Rejects Samsung, SK hynix, Micron's DRAM Price-Fixing Dismissal Bid, Citing Plausible Collusion, TrendForce News, published 2026-11-16, https://www.trendforce.com/news/2026/11/16/news-u-s-judge-rejects-samsung-sk-hynix-microns-dram-price-fixing-dismissal-bid-citing-plausible-collusion/
[^S366]: Nvidia and SK Group enter $500 billion AI partnership, Tom's Hardware, published 2026-07-25, https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-and-sk-group-enter-usd500-billion-ai-partnership-plan-to-supercharge-ai-infrastructure-with-next-gen-memory-and-massive-ai-factories
[^S478]: Six in 10 SK hynix sales dollars came from U.S. in 2026, Aju Press, published 2026-11-16, https://www.ajupress.com/view/20261116195120572
[^S480]: Samsung Set to Overtake SK hynix in HBM After DRAM Reversal (Counterpoint data), Seoul Economic Daily, published 2026-12-26, https://en.sedaily.com/business/2026/12/26/samsung-set-to-overtake-sk-hynix-in-hbm-after-dram-reversal
[^S486]: Samsung, SK hynix Reportedly Race for ASML EUV Amid 2027–2028 Shortages, TrendForce News, published 2026-11-10, https://www.trendforce.com/news/2026/11/10/news-samsung-sk-hynix-reportedly-race-for-asml-euv-amid-2027-2028-shortages-orders-worth-up-to-krw-20t-each/
[^S615]: SK hynix effectively becomes Kioxia's top shareholder, The Korea Herald, published 2026-08-12, https://www.koreaherald.com/article/10838975
