# Latest Developments: July To December 2026

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

Start here for what changed since the July 2026 edition. Each entry links to the chapter that carries the detail.

## Key Takeaways

- Memory became more than half of the chip industry by value. WSTS forecasts 2026 memory sales of about $1.02 trillion, up roughly 345%, and $1.53 trillion in 2027.[^S279]
- Samsung is back on top in DRAM and is forecast to retake HBM. It held 37.8% of third-quarter DRAM revenue against 28.7% for SK hynix, and TrendForce projects Samsung at 40% of HBM revenue in 2027 with SK hynix at 32%.[^S274][^S295]
- The price cycle has split. Contract prices still rose in the fourth quarter, while DDR5 spot prices fell 16% in December and 512Gb NAND wafers dropped from $22 to about $9.[^S274][^S292]
- HBM competition has moved to the base die and to stack count. SK hynix began mass production of an 8-high, 32GB HBM4E on 27 December because customers want more stacks, and NVIDIA, Micron and others are building custom versions.[^S282][^S271]
- Policy risk rose sharply in December. Congress passed the Export Controls Modernization Act, which reaches allied equipment makers and tool servicing in China.[^S289]

## The Numbers That Moved

| Measure | July 2026 edition | December 2026 edition |
|---|---|---|
| 2026 semiconductor sales | About $1 trillion projected (SIA, February) | $1.80 trillion forecast (WSTS, December)[^S278] |
| 2026 memory sales | $223.1 billion in 2025 was the last full year shown | About $1.02 trillion forecast[^S279] |
| DRAM leader by revenue | SK hynix, 38% (Q2 2025, Counterpoint) | Samsung, 37.8% (3Q26, TrendForce)[^S274] |
| Combined big-three DRAM share | 93% (Q2 2025) | 87.1% (3Q26); CXMT at 9.1%[^S275] |
| HBM leader by revenue | SK hynix, 61% (2025) | SK hynix, 44%; Samsung 35%; Micron 21% (3Q26, Counterpoint)[^S277] |
| Quarterly NAND revenue | $46 billion (Q1 2026, whole market) | More than $86.25 billion for the top five (3Q26)[^S276] |
| Micron quarterly revenue | $41.46 billion (quarter to May 2026) | $63.61 billion (quarter to 3 December 2026)[^S271] |
| Semiconductor equipment sales, 2026 | Not in database | $182 billion forecast, DRAM tools up 65%[^S280] |

The DRAM and HBM rows use different research firms and definitions between editions, so the direction is firmer than the exact size of the change. The [market share tracker](../06-competitive-landscape/06-market-share-tracker.md) keeps the full series.

## Timeline

```mermaid
timeline
    title Second half of 2026 in memory
    July : SK hynix raises $26.5B on Nasdaq : JEDEC publishes SPHBM4 : NVIDIA and SK Group sign letters of intent : CXMT lists in Shanghai
    August : First HBF specification : NVIDIA announces NVHBM : SK hynix vehicle becomes top Kioxia holder : YMTC files for listing
    September to October : Micron outlines DRAM roadmap without 4F² : SK hynix and Samsung report record quarters : Sandisk and Kioxia report record quarters
    November : TrendForce forecasts NAND decline in 2027 and DRAM decline in 2028 : UCIe 4.0 and DDR6 preview : BIS remote-access rule : Price-fixing case survives dismissal motion
    December : Micron sells out 2027 HBM : Export Controls Modernization Act passes Congress : SK hynix starts HBM4E mass production : CXMT leaves Pentagon list
```

## Technology

**HBM4 is now the volume product and HBM4E has started.** SK hynix said HBM4 entered full-scale production in the third quarter and would pass HBM3E in both shipments and revenue in the fourth.[^S269] Its HBM4E runs above 16 Gb/s per pin with more than 20% better power efficiency than its HBM4, on 1c DRAM and a 12nm base die.[^S282] Micron is sampling HBM4E and expects HBM4 bits to exceed HBM3E in early 2027.[^S271] See [HBM generations](../03-hbm-deep-dive/02-hbm-generations.md) and [HBM4E, custom HBM and the base die](../03-hbm-deep-dive/06-hbm4e-custom-hbm-base-die.md).

**Customers are trading stack height for stack count.** An 8-high stack holds less memory but uses fewer good dies, so a fixed supply of DRAM yields more cubes. TrendForce expects 8-high parts to carry a 10–20% premium per gigabit in 2027 because the base die is spread over fewer layers.[^S297] NVIDIA has not published a final memory configuration for Rubin Ultra.

**The base die is the contested layer.** NVIDIA's NVHBM moves its memory controller into the HBM base die and is offered to partners through NVLink Fusion. NVIDIA claims up to 30% more bandwidth and 15% lower HBM power than HBM4E.[^S298] Micron says NVHBM is the first custom HBM4E implementation and has also signed a custom HBM5 program with an unnamed customer.[^S271]

**Flash moved closer to the processor.** The first HBF specification covers stacks up to 512GB with a UCIe interface, and Google and Tenstorrent have joined the consortium.[^S284] No confirmed sample shipments were found by late December. See [HBF standardization](../04-hbf-emerging-tech/02-hbf-standardization.md).

**DRAM scaling paths diverged.** Micron will extend the 6F² cell through its 1-delta node, introduce wafer bonding at 1-epsilon and skip 4F², while Samsung, SK hynix and CXMT pursue 4F².[^S299] See [DRAM scaling, 4F² and 3D DRAM](../09-research-frontier/04-dram-scaling-4f2-3d-dram.md).

## Companies

| Company | Latest quarter | What changed |
|---|---|---|
| Samsung | Revenue KRW 195.3 trillion, operating profit KRW 107.4 trillion (3Q26)[^S270] | HBM4 sales scaled; foundry earnings helped by base dies; Taylor fab to start in 2027 |
| SK hynix | Revenue KRW 104.6 trillion, operating profit KRW 83.3 trillion (3Q26)[^S269] | Nasdaq listing; agreements for more than half of 2027–2028 capacity; HBM share fell as Samsung grew faster |
| Micron | Revenue $63.61 billion, 87.0% non-GAAP gross margin (quarter to 3 December)[^S271] | 2027 HBM sold out; $25 billion packaging site in Marcy, New York; Apple agreement |
| Kioxia | Revenue JPY 2,480 billion, 80% non-GAAP operating margin (July to September)[^S286] | Regained third place in NAND; Bain Capital exited |
| Sandisk | Revenue $11.03 billion, 85.1% non-GAAP gross margin (quarter to 2 October)[^S285] | Data-center sales up 61% on the quarter |
| CXMT | Revenue ¥269.0 billion, net profit ¥132.0 billion (nine months)[^S287] | Listed in Shanghai; about 9% of world DRAM revenue; removed from the Pentagon's 1260H list[^S622] |
| YMTC | Third in NAND bit shipments, fifth in revenue (3Q26)[^S302] | Filed to list in Shanghai, then put the sale on hold in November[^S510]; developing DRAM |

## Market And Cycle

Suppliers and forecasters disagree about 2027 and 2028. SK hynix expects demand to exceed supply through 2030, and Micron expects DRAM to be tighter in 2027 and 2028 than in 2026.[^S269][^S271] TrendForce expects NAND contract prices to slip in the first quarter of 2027 and fall broadly from the second, with conventional DRAM declining from the first quarter of 2028 in its base case and from the fourth quarter of 2027 in its bear case.[^S293][^S294]

Four developments since October support the more cautious reading:

- Chinese cloud companies cut server DRAM and enterprise SSD orders.[^S294][^S293]
- TrendForce lowered 2027 AI server shipment growth from 36% to 28–29%, and expects about 8% in 2028.[^S296][^S634]
- Spot prices for DDR5 and NAND fell while contract prices held.[^S292]
- Nearly half of DRAM purchase volume now sits under price ceilings in long-term agreements, which limits further gains.[^S274]

Against that, hyperscalers signaled higher 2027 spending in October, and contract floors and customer deposits give suppliers protection that earlier cycles lacked.[^S301][^S300] The scenarios are set out in [supply-demand cycle](../10-macro-drivers/02-supply-demand-cycle.md) and the price series in the [pricing and contracts tracker](../10-macro-drivers/04-memory-pricing-contracts-tracker.md).

## Policy

The Export Controls Modernization Act passed the Senate on 20 December and the House on 21 December by 331 to 0. It presses allied governments to match U.S. equipment controls, extends control to servicing, and exempts existing fabs in China owned by companies headquartered elsewhere.[^S289] The president said on 27 December that he will not sign it but will let it become law, which reports place at about 1 January 2027.[^S290][^S624] The act names immersion lithography, thermo-compression bonders and hybrid bonding tools among its targets.[^S291]

Samsung and SK hynix face a nearer date. Their annual licenses to bring U.S. tools into Chinese fabs expire on 31 December 2026, and no 2027 renewal had been reported by 28 December.[^S624] See [geopolitics and export controls](../10-macro-drivers/03-geopolitics-export-controls.md).

## New Chapters In This Edition

| Chapter | Question it answers |
|---|---|
| [HBM4E, custom HBM and the base die](../03-hbm-deep-dive/06-hbm4e-custom-hbm-base-die.md) | Who controls the logic under the DRAM stack |
| [AI storage and key-value cache](../04-hbf-emerging-tech/04-ai-storage-kv-cache-essd.md) | How inference turned SSDs into a memory tier |
| [LPDDR, GDDR, DDR and module families](../05-other-emerging-memory/05-lpddr-gddr-ddr-module-families.md) | Which mainstream DRAM products compete for AI servers |
| [Fab capacity and capex tracker](../06-competitive-landscape/07-fab-capacity-capex-tracker.md) | Where new bits come from, and when |
| [DRAM scaling, 4F² and 3D DRAM](../09-research-frontier/04-dram-scaling-4f2-3d-dram.md) | What follows the 1c generation |
| [Pricing and contracts tracker](../10-macro-drivers/04-memory-pricing-contracts-tracker.md) | How prices are set and what contracts protect |
| [Glossary](../11-reference/01-glossary.md), [standards](../11-reference/02-standards-tracker.md), [deals and catalysts](../11-reference/03-deals-litigation-catalysts.md) | Reference material |

## Sources

[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S270]: Samsung Electronics Announces Third Quarter 2026 Results, Samsung Global Newsroom, published 2026-10-29, https://news.samsung.com/global/samsung-electronics-announces-third-quarter-2026-results
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S275]: SK hynix gains DRAM share as industry revenue jumps 24.5% to $192.6 billion (reproduces TrendForce ranking table), MLQ.ai, published 2026-12-01, https://mlq.ai/news/sk-hynix-gains-dram-share-as-industry-revenue-jumps-245-to-1926-billion/
[^S276]: Global Top Five NAND Flash Suppliers' Combined Revenue Rose by 25.2% QoQ in 3Q26, TrendForce, published 2026-12-02, https://www.trendforce.com/presscenter/news/20261202-13336.html
[^S277]: Gap between SK, Samsung in HBM market share narrows to single digits (Counterpoint data), The Korea Times, published 2026-12-13, https://www.koreatimes.co.kr/business/tech-science/20261213/gap-between-sk-samsung-in-hbm-market-share-narrows-to-single-digits
[^S278]: Global Semiconductor Sales Increase 5.9% Month-to-Month in October, Semiconductor Industry Association, published 2026-12-04, https://www.semiconductors.org/global-semiconductor-sales-increase-5-9-month-to-month-in-october/
[^S279]: WSTS lifts its 2027 chip market forecast to $2.6 trillion as memory tops $1 trillion, MLQ.ai, published 2026-12-02, https://mlq.ai/news/wsts-lifts-its-2027-chip-market-forecast-to-26-trillion-as-memory-tops-1-trillion/
[^S280]: SEMI Forecasts 35.1% Growth in Global Chip Equipment Market This Year, DRAM Tools Up 65%, The Elec, published 2026-12-16, https://www.thelec.net/news/articleView.html?idxno=16486
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
[^S285]: Sandisk Reports Fiscal First Quarter 2027 Financial Results, Sandisk via Business Wire/Yahoo Finance, published 2026-10-29, https://finance.yahoo.com/markets/stocks/articles/sandisk-reports-fiscal-first-quarter-200500680.html
[^S286]: Kioxia Holdings FY2026 Q2 results presentation, Kioxia, published 2026-10-30, https://ssl4.eir-parts.net/doc/285A/ir_material_for_fiscal_ym4/216829/00.pdf
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S289]: The Export Controls Modernization Act Passes Congress, Baker McKenzie, published 2026-12-24, https://sanctionsnews.bakermckenzie.com/the-export-controls-modernization-act-passes-congress-tighter-ai-chip-controls-chip-security-requirements-and-more/
[^S290]: Trump says he won't sign chip export control bill but will let it become law, ABC News, published 2026-12-28, https://abcnews.com/Politics/trump-sign-chip-export-control-bill-become-law/story?id=139199507
[^S291]: US Senate Passes Tighter Chip Equipment Export Controls on China, The Elec, published 2026-12-22, https://www.thelec.net/news/articleView.html?idxno=16622
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S295]: Samsung Poised to Reclaim HBM Revenue Leadership in 2027, TrendForce, published 2026-12-24, https://www.trendforce.com/presscenter/news/20261224-13372.html
[^S296]: 2027 AI Server Shipment Growth Forecast Cut to 28–29%, TrendForce, published 2026-12-23, https://www.trendforce.com/presscenter/news/20261223-13370.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S299]: Micron's Technology Webinar Routes DRAM Scaling to 3D, Futurum Group, published 2026-10-26, https://futurumgroup.com/insights/micron-accelerates-3d-dram-from-a-fifth-consecutive-node-of-process-leadership/
[^S300]: Micron Q1 FY 2027 Earnings: $172B Backlog, Futurum Group, published 2026-12-18, https://futurumgroup.com/insights/micron-q1-fy-2027-contracted-backlog-reaches-172-billion/
[^S301]: AI hyperscalers are expected to finish the year spending $828 billion on capex, Business Insider via Yahoo Finance, published 2026-10-30, https://finance.yahoo.com/technology/ai/articles/ai-hyperscalers-expected-finish-spending-081101595.html
[^S302]: World NAND revenue of the top five listed suppliers rose 25.2% q/q (reproduces Counterpoint bit-shipment and LTA data), Custer Contexo Group, published 2026-12-03, https://custerconsulting.com/world-nand-flash-memory-revenue-of-the-top-five-listed-suppliers-rose-25-2-q-q-to-more-than-us-86-25-billion-in-the-third-quarter-of-2026-with-kioxia-up-40/
[^S622]: Pentagon removes Chinese RAM manufacturer CXMT from its blacklist, Engadget, published 2026-12-29, https://engadget.com/2358525/pentagon-removes-cxmt-blacklist
[^S624]: Trump Won't Sign Chip Export Law; Samsung, SK hynix China Fab Licenses Expire Day Before It Starts, Tech Times, published 2026-12-28, https://www.techtimes.com/articles/333086/20261228/trump-wont-sign-chip-export-law-samsung-sk-hynix-china-fab-licenses-expire-day-before-it-starts.htm
[^S634]: Tighter US Chip Export Controls and Midterm Election Outcomes Introduce Uncertainties in Data Center Construction, TrendForce, published 2026-12-04, https://www.trendforce.com/presscenter/news/20261204-13338.html
[^S510]: Chinese chipmaker YMTC puts IPO on hold as weaker markets weigh, sources say, Reuters via The Standard, published 2026-11-04, https://www.thestandard.com.hk/finance/article/347524/Chinese-chipmaker-YMTC-puts-IPO-on-hold-as-weaker-markets-weigh-sources-say
