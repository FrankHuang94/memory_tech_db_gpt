# Memory Pricing And Contracts Tracker: Contract Prices, Spot, HBM $/Gb, And Long-Term Agreements

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

This file is the numeric companion to [02-supply-demand-cycle.md](02-supply-demand-cycle.md). It records what memory cost quarter by quarter, what the December 2026 spot market is signaling, how the new multi-year agreements are built, and which indicators should lead the next turn. Contract figures come from TrendForce releases unless stated. TrendForce publishes ranges, usually as forecasts issued just before or during a quarter, and confirms outcomes only for some quarters, so the table separates the two.

## Key Takeaways

- Conventional DRAM contract prices have risen in every quarter since at least 3Q25. The peak quarter was 1Q26, when they rose 93–98%, and the pace has since slowed to a projected 10–15% in 4Q26.[^S312][^S274]
- NAND turns first. TrendForce cut its 4Q26 NAND contract forecast from +15–20% to +8–13% and expects a 0–5% decline in 1Q27, with every NAND category falling from 2Q27.[^S310][^S419]
- Spot has already broken. The 512Gb TLC wafer fell from a US$22 high to US$9.236 on 21 December 2026, below its US$13.055 level of a year earlier, and DDR5 16Gb chips lost 16% in the first three weeks of December.[^S292][^S502]
- Nearly half of DRAM procurement volume is under long-term agreements (LTAs) with price ceilings, which slows contract increases now and should slow decreases later.[^S274]
- Contract security differs widely. Micron discloses US$26.69 billion of contract liabilities, mostly customer deposits, and US$6.65 billion of letters of credit; Samsung, SK hynix and the Chinese vendors disclose far less.[^S272]
- HBM is on a separate clock. TrendForce puts HBM4 at US$2.05 per gigabit in 2026 and US$3.00–5.50 in 2027, so HBM prices should be rising while NAND contract prices fall.[^S297]

## Quarterly Contract Price Changes, 1Q25 To 4Q27

| Quarter | Conventional DRAM, QoQ | DRAM including HBM, QoQ | NAND Flash, QoQ | Status and source |
|---|---|---|---|---|
| 1Q25 | −8% to −13% | 0% to −5% | −10% to −15% | Forecasts, December 2024[^S497][^S498] |
| 2Q25 | 0% to −5% | +3% to +8% | n/a; wafers +10–15%, client SSD +3–8%, enterprise SSD flat | Forecasts, March 2025[^S496][^S662] |
| 3Q25 | +10% to +15% | +15% to +20% | +5% to +10% | Forecasts, July 2025[^S494][^S495] |
| 4Q25 | +45% to +50% | +50% to +55% | n/a; early forecast of +5–10% was overtaken | DRAM outcome; NAND forecast of September 2025[^S493][^S663] |
| 1Q26 | +93% to +98% | +80% to +85% (forecast) | +85% to +90% (forecast) | Conventional DRAM is an outcome[^S312][^S493][^S492] |
| 2Q26 | +58% to +63% | n/a | +70% to +75% | Forecasts, March 2026[^S491] |
| 3Q26 | +13% to +18% | n/a | +10% to +15% | Forecasts, July 2026[^S490] |
| 4Q26 | +10% to +15% | +15% to +20% | +8% to +13% | Forecasts, November–December 2026[^S274][^S419] |
| 1Q27F | +5% to +10%, or +3% to +8% | n/a | 0% to −5% | See conflict note below[^S297][^S293][^S419] |
| 2Q27F | +3% to +8% | n/a | Decline in every category; no range published | [^S297][^S419] |
| 3Q27F | 0% to +5% | n/a | Decline may widen; no range published | [^S297][^S419] |
| 4Q27F | 0% to +5%; bear case turns negative | n/a | Decline may widen; no range published | [^S297][^S294][^S419] |

The two 1Q27 DRAM figures come from different points in November. The 5–10% range is from TrendForce's Seoul roadshow on 18 November.[^S297] The 3–8% range was reported by the press from TrendForce's 27 November note, whose public release carries no percentages.[^S293][^S294] The direction of revision matters more than the gap: each successive reading has been lower. IDC is more bullish on the near term and expects memory prices to rise 20–30% in 4Q26, with no stabilization before the second half of 2028.[^S313]

Compounding the midpoints gives a rough sense of level. Conventional DRAM contract prices would stand at about 6.0 times their 3Q25 level by the end of 4Q26, and NAND contract prices at about 4.0 times their 4Q25 level. These are this database's calculations from the table above. They mix outcomes with forecasts and ignore product mix, so they should be used for order of magnitude only.

TrendForce's forecasts ran well behind the market on the way up. The 4Q25 conventional DRAM forecast moved from +8–13% to +18–23% in October 2025 and the outcome was +45–50%.[^S666][^S493] The 1Q26 forecast moved from +55–60% to +90–95% and the outcome was +93–98%.[^S665][^S312] Consensus forecasts have therefore been slow to catch turning points in this cycle, and a reader should allow for the same lag on the way down.

### Product Dispersion Inside The Average

| Segment | Latest contract reading | What it shows |
|---|---|---|
| Server DRAM | +13–18% in 3Q26 (forecast); tight in 4Q26, with some suppliers held below the average by LTA pricing[^S656][^S310] | Price growth has moved to non-LTA buyers and to volume above LTA allocations |
| PC DRAM | +13–18% in 4Q26 (forecast)[^S500] | PC makers over-ordered and are renegotiating 2027 mix |
| PC DDR4 8Gb fixed price | US$28.0 in November 2026, a record, but only +1.8% month on month[^S652] | Eighth monthly rise, smallest of the run |
| Enterprise SSD | Up nearly 20% in 3Q26; slower in 4Q26 as Chinese orders fall[^S417] | The last NAND segment to roll over |
| Client SSD | Below +5% in 4Q26 (forecast)[^S500] | Buyers have stock and are resisting |
| 128Gb MLC NAND fixed price | US$28.2 in November 2026, −8.0% month on month, the first fall since December 2024[^S652] | Substitution out of legacy NAND |

## Spot Price Snapshots

| Date | DDR4 8Gb (1Gx8) 3200 | 512Gb TLC wafer | Context |
|---|---|---|---|
| Late December 2025 | US$23.746 | US$13.055 | Rally ahead of 1Q26 contracts[^S502] |
| 19–20 October 2026 | US$46.357 | US$18.592 | DRAM near its high; NAND already off its US$22 peak[^S503][^S292] |
| 7–8 December 2026 | US$40.80 | US$10.069 | TLC wafer down 20.46% in one week on forced selling[^S501] |
| 21–22 December 2026 | US$38.56 | US$9.236 | DRAM selling spreads to DDR5; NAND shows early signs of bottoming[^S292] |

Finished server modules fell faster than chips. TrendForce data cited by Tom's Hardware showed 32GB DDR5 RDIMM spot prices dropping from about US$2,200 in the autumn to just over US$1,300 on 7 December.[^S440] The volumes are thin, and TrendForce describes buyers as inactive even at lower offers, so the prints overstate how much product can be bought at these levels.[^S292]

The spread between spot and contract is the more useful number. DDR4 8Gb spot stood at about 1.5 times the November fixed price at the start of December and about 1.4 times three weeks later, on this database's arithmetic from the two series.[^S501][^S652][^S292] Spot above contract still pulls contract prices up. If the ratio falls through 1.0, buyers outside LTAs will have a cheaper alternative and the case for further contract increases weakens. NAND wafers are closer to that point: China Flash Market reported in late November that most spot NAND wafers traded more than 30% below suppliers' official prices.[^S287]

## HBM Price Per Gigabit

| Product and period | Price | Source and status |
|---|---|---|
| HBM3E, 2026 | About US$1.50/Gb | Korean press figure for Samsung, reported by Tech Times; not disclosed by the company[^S297] |
| HBM4, 2026 | US$2.05/Gb | TrendForce estimate[^S297] |
| HBM4, 2027 | US$3.00–5.50/Gb | TrendForce forecast[^S297] |
| HBM4, 2027, Samsung ask | Mid-to-high US$4/Gb | Korean press report of an asking price[^S297] |
| HBM4E, 2027 | Above US$5/Gb | TrendForce forecast[^S297] |
| Blended HBM ASP, 2027 | +121% YoY | TrendForce forecast, raised in September 2026[^S499] |
| 8-high premium over 12-high | +10–20% per Gb | TrendForce; the base-die cost is spread over fewer DRAM layers[^S499] |

HBM is priced annually and conventional DRAM is priced monthly or quarterly, which created an unusual inversion in 2026. HBM contract prices fell in 2026 while conventional DRAM roughly tripled in two quarters, and SK hynix, with the richest HBM mix, posted slower price growth than its peers in 1Q26.[^S312] The 2027 reset is the correction. Micron says all of its calendar 2027 HBM is sold with price and volume agreed, Samsung says its 2027 HBM volume is sold out, and Micron's management said the reset narrows the profitability gap with conventional DRAM without closing it.[^S271][^S346][^S300] Pricing will also differ by vendor. TrendForce says SK hynix accepts slightly lower HBM4 prices because of its long partnership with NVIDIA, while Samsung and Micron quote at the high end.[^S295]

Illegal channels give a separate scarcity signal. A Shenzhen broker told The Information that a single HBM3E stack sold in China for about US$4,000 in the autumn of 2026, against several hundred dollars a year earlier.[^S650] That price reflects export controls and should not be read across to contract markets.

## How The Long-Term Agreements Compare

The current agreements go well beyond annual volume commitments. They run for several years, set price limits and, in several cases, hold customer cash.

| Supplier and vehicle | Term | Disclosed coverage | Price mechanism | Customer security | Disclosure quality |
|---|---|---|---|---|---|
| Micron strategic customer agreements (SCAs) | Multi-year, annual extensions; backlog recognized within seven years | 29 agreements; close to 40% of revenue through 2030; more than 80% of remaining FY27 and nearly half of FY28 volume including annual deals | Most have minimum and maximum price bands; ceilings on some are below market | Take-or-pay; US$26.69B contract liabilities, US$6.65B letters of credit, US$41B total commitments | High: SEC filing[^S272][^S271][^S300] |
| SK hynix LTAs | Typically five years; extensions under discussion | 14 customers; more than 50% of 2027–28 capacity | Price follows the market inside an agreed range; terms vary by customer and product | Deposits and purchase commitments; amounts not disclosed | Medium: company statements[^S269][^S345] |
| Samsung multi-year contracts | Rolling, extended by annual negotiation | 10 customers signed, 10 in talks; target 60–70% of mid- to long-term capacity | Floor on commodity products; BofA describes cuts capped at 5% a quarter and almost no ceiling | About a quarter of contract deposits reported as collected | Low: call remarks plus broker and press reports[^S346][^S504] |
| Sandisk New Business Model (NBM) agreements | Multi-year; pipeline discussed to 2030 and beyond | About 50% of FY27 bits and two-thirds of FY28 bits; eight customers | Structured volume and pricing; bands not published | Prepayments and deposits; 95% of agreements with investment-grade customers | Medium: company statements[^S402][^S302][^S285] |
| Kioxia LTAs | Multi-year | CY27 capacity fully allocated; well over 50% of CY28 bit shipments | Not disclosed | Not disclosed | Medium: investor deck[^S286] |
| CXMT supply deals | Tencent: three or five years by source; ByteDance: five years | More than ¥20B with Tencent and more than US$7B with ByteDance | Not disclosed | Not disclosed | Low: Reuters sources, unconfirmed by the parties[^S651][^S631] |
| YMTC | Not disclosed | Not disclosed | Not disclosed | Not disclosed | None: the only top-three NAND shipper without a comparable statement[^S302] |

```mermaid
flowchart LR
    Spot["Spot price falls"] --> Open["Uncontracted volume reprices first"]
    Spot --> Band{"Market price versus LTA band"}
    Band -->|"Above ceiling"| Cap["Customer pays the ceiling<br/>Supplier forgoes upside"]
    Band -->|"Inside band"| Float["Price follows the market"]
    Band -->|"Below floor"| Floor["Customer owes the floor price<br/>on committed volume"]
    Floor --> Pay["Customer honours contract"]
    Floor --> Reneg["Customer seeks lower volume or price"]
    Reneg --> Sec["Supplier draws deposit<br/>or letter of credit"]
    Reneg --> Amend["Supplier amends to keep the account"]
    Amend --> Spot
```

## What The Contracts Protect

Micron's 10-Q gives the clearest view of the mechanics. Customers that meet minimum purchases get their deposits back, nearly all of which are scheduled for repayment between 2028 and 2033. If a customer falls short, Micron may keep all or part of the deposit and book it as revenue.[^S272] The US$172 billion of remaining performance obligations is valued at committed volumes and minimum prices, with about one-quarter due within twelve months.[^S272] Actual revenue should exceed that figure while market prices sit above the floors.

The agreements protect suppliers from three things. They set a floor under price on committed bits. They reduce the risk that new fabs start up without customers, which is why SK hynix and Micron cite them when raising capital spending.[^S269][^S271] They also shift some inventory risk to buyers, who must take product or lose money.

Buyers get allocation, delivery dates and, in Micron's and SK hynix's case, a cap on price. At nearly half of DRAM procurement volume, that cap is large enough to slow the industry average.[^S274]

## What They Do Not Protect

- **Volume outside the agreements.** Roughly half of Micron's FY28 volume, up to half of SK hynix's 2027–28 capacity and a third of Sandisk's FY28 bits are still open. That volume will reprice first.[^S300][^S269][^S402]
- **HBM price beyond a year.** Micron's HBM contracts reset each 1 January and sit outside the multi-year price bands.[^S300]
- **The gap between floor and market.** A floor signed in mid-2026 can be far below the prices now being booked. Revenue can fall a long way before the floor binds. Backlog at minimum price shows the protected amount, and none of the Korean suppliers publishes an equivalent.
- **Counterparty behavior.** The Information reported in December that Alibaba, ByteDance and Tencent were trying to reduce DRAM and NAND commitments with Samsung, SK hynix, CXMT and YMTC, and that some wanted lower prices. None of the companies confirmed it.[^S515] This is the first public test of whether the new agreements hold when a buyer's needs change.
- **Credit quality of smaller buyers.** Deposits and letters of credit help only up to their size. Neocloud operators that depend on borrowed money are the weakest counterparties, and NVIDIA's willingness to support their financing is now in question.[^S294][^S655]
- **Legal risk.** The same agreements that stabilize revenue are being examined in court, as the next section describes.

## Litigation And Price Scrutiny

A proposed class action filed on 25 June 2026 in the Northern District of California alleges that Micron, Samsung and SK hynix conspired from 26 October 2022 to restrict DRAM supply and fix prices. A similar complaint followed in the District of Hawaii on 17 July. On 14 November the California court denied the motion to dismiss.[^S272] Judge Noël Wise held that the allegations supported a plausible inference of collusion. The ruling makes no finding of wrongdoing and no class has been certified. Defendants had to answer by 7 December, and an initial case management conference is set for 12 January 2027.[^S314]

The court treated the HBM shift alone as insufficient. It gave weight to the combination of alleged conduct, which included refusals to sign long-term agreements with conventional DRAM customers, near-simultaneous DDR4 exit announcements, and similar customer-screening questions introduced in January 2026.[^S314] Two consequences follow for pricing. Discovery could expose internal allocation and capacity decisions, and suppliers have a new reason to document independent commercial grounds for output cuts. Neither changes 2027 prices directly.

No price-control order or public enforcement case against a DRAM or NAND supplier appeared in the sources reviewed for this file. The exposure to watch is political. TrendForce estimates that DRAM and NAND will take 47% of major cloud providers' capital spending in 2026 and 68% in 2027, and IDC now expects 2027 smartphone shipments below one billion because of memory cost.[^S505][^S313] Patent settlements that affect cost of goods are covered in [04-hbm-key-tech-patents-ip.md](../03-hbm-deep-dive/04-hbm-key-tech-patents-ip.md).

## Leading Indicators Dashboard

| Indicator | Reading at 28 December 2026 | Current signal | What would change the view |
|---|---|---|---|
| Spot-to-contract ratio, DDR4 8Gb | About 1.4 times | Weakening | Below 1.1 times for four weeks |
| 512Gb TLC wafer spot | US$9.236, first signs of stabilizing[^S292] | Negative | A sustained move above US$11, or a break below US$8 |
| DDR5 16Gb spot | −16% in three weeks[^S292] | Negative | Declines continuing after the Lunar New Year restock |
| NAND 1Q27 contract | 0% to −5% forecast[^S419] | Negative | A print worse than −5%, or enterprise SSD joining the fall |
| DRAM 1Q27 contract | +3% to +10% across forecasts[^S293][^S297] | Positive, slowing | A flat or negative server DRAM print |
| Share of volume under LTA ceilings | Nearly half of DRAM procurement[^S274] | Stabilising | Evidence of waived minimums or returned deposits |
| Micron contract liabilities and RPO | US$26.69B and US$172B[^S272] | Positive | A sequential fall in either |
| Chinese cloud orders | Cut for both server DRAM and enterprise SSD[^S294][^S419] | Negative | Reinstatement after licensing clarity |
| North American cloud orders | Absorbing volume released by China[^S274] | Positive | Any large provider trimming 2027 capital spending |
| PC and phone channel stock | Rising at PC makers; sell-in above sell-out[^S500][^S313] | Negative | Two quarters of falling weeks of stock |
| HBM 2027 price | Reset agreed at Micron and Samsung[^S271][^S346] | Positive | Mid-year renegotiation or slower Rubin Ultra ramp |

Thresholds in the last column are this database's working triggers. They are meant to force a review and are not sourced forecasts.

```mermaid
flowchart TD
    A["Spot NAND wafers<br/>fell from autumn 2026"] --> B["Client SSD contracts<br/>under 5% growth in 4Q26"]
    B --> C["Blended NAND contracts<br/>negative in 1Q27"]
    C --> D["All NAND categories falling<br/>from 2Q27"]
    E["Spot DDR4 and DDR3<br/>fell from November 2026"] --> F["Spot DDR5 and RDIMM<br/>fell in December 2026"]
    F --> G["DRAM contract growth narrows<br/>through 2027"]
    G --> H["Base case: decline from 1Q28"]
    G --> I["Bear case: decline from 4Q27"]
    D -.-> G
```

## How To Use This Tracker

Four rules help avoid common errors. First, compare like with like: TrendForce's conventional and blended DRAM figures differ by 5 to 10 percentage points in most quarters. Second, check whether a figure is a forecast or an outcome before putting it in a model. Third, treat vendor price growth as a mix number. Micron's conventional DRAM prices rose about 10% sequentially in the quarter to early December 2026 and its NAND prices rose in the low 20% range, while Kioxia's blended price rose by a mid-20% and its like-for-like price by a low-30% in July–September.[^S300][^S286] Fourth, translate backlog into floor revenue only where a filing says so. Micron does; the others report shares of capacity or bits, which are not comparable with each other.

The disagreement between suppliers and forecasters is wider than at any point in this upcycle. TrendForce's base case has every DRAM category falling from 1Q28.[^S294] Micron says DRAM will be tighter in 2027 and 2028 than in 2026, SK hynix expects demand to exceed supply through 2030, and Samsung expects tight supply to continue in 2028.[^S271][^S269][^S346] The suppliers have order books that TrendForce cannot see, and they also have the stronger interest in the outcome. The cheapest way to arbitrate is to watch non-LTA server DRAM pricing, which carries no floor and no ceiling.

## Sources

[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S272]: Micron Technology Form 10-Q for the quarter ended December 3, 2026, U.S. SEC, dated 2026-12-17, https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000044/mu-20261203.htm
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S285]: Sandisk Reports Fiscal First Quarter 2027 Financial Results, Sandisk via Business Wire/Yahoo Finance, published 2026-10-29, https://finance.yahoo.com/markets/stocks/articles/sandisk-reports-fiscal-first-quarter-200500680.html
[^S286]: Kioxia Holdings FY2026 Q2 results presentation, Kioxia, published 2026-10-30, https://ssl4.eir-parts.net/doc/285A/ir_material_for_fiscal_ym4/216829/00.pdf
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S295]: Samsung Poised to Reclaim HBM Revenue Leadership in 2027, TrendForce, published 2026-12-24, https://www.trendforce.com/presscenter/news/20261224-13372.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S300]: Micron Q1 FY 2027 Earnings: $172B Backlog, Futurum Group, published 2026-12-18, https://futurumgroup.com/insights/micron-q1-fy-2027-contracted-backlog-reaches-172-billion/
[^S302]: World NAND revenue of the top five listed suppliers rose 25.2% q/q (reproduces Counterpoint bit-shipment and LTA data), Custer Contexo Group, published 2026-12-03, https://custerconsulting.com/world-nand-flash-memory-revenue-of-the-top-five-listed-suppliers-rose-25-2-q-q-to-more-than-us-86-25-billion-in-the-third-quarter-of-2026-with-kioxia-up-40/
[^S310]: AI Server Demand Sustains Memory Contract Price Increases in 4Q26, While Consumer-Side Pressure Persists, TrendForce, published 2026-09-30, https://www.trendforce.com/presscenter/news/20260930-13258.html
[^S312]: Rapid Contract Price Surge Drives 1Q26 DRAM Industry Up 81% QoQ, TrendForce, published 2026-06-01, https://www.trendforce.com/presscenter/news/20260601-13070.html
[^S313]: Smartphones and PCs Forecast to Drop by Double Digits in 2027 as Memory Crisis Deepens, IDC, published 2026-12-02, https://www.idc.com/resource-center/blog/smartphones-and-pcs-forecast-to-drop-by-double-digits-in-2027/
[^S314]: U.S. Judge Rejects Samsung, SK hynix, Micron's DRAM Price-Fixing Dismissal Bid, Citing Plausible Collusion, TrendForce News, published 2026-11-16, https://www.trendforce.com/news/2026/11/16/news-u-s-judge-rejects-samsung-sk-hynix-microns-dram-price-fixing-dismissal-bid-citing-plausible-collusion/
[^S345]: SK hynix Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-28, https://www.fool.com/earnings/call-transcripts/2026/10/28/sk-hynix-skhy-q3-2026-earnings-call-transcript/
[^S346]: Samsung Electronics Q3 2026 Earnings Call Transcript, ROIC AI, published 2026-10-29, https://www.roic.ai/quote/KRX-005930/transcripts/2026-year/3-quarter
[^S402]: SanDisk (SNDK) Q1 2027 Earnings Call Transcript, The Motley Fool, published 2026-10-30, https://www.fool.com/earnings/call-transcripts/2026/10/30/sandisk-sndk-q1-2027-earnings-call-transcript/
[^S417]: Combined Revenue of the Global Top Five Enterprise SSD Brands Grew by 48.2% QoQ in 3Q26, TrendForce, published 2026-12-07, https://www.trendforce.com/presscenter/news/20261207-13341.html
[^S419]: NAND Flash Prices Set to Decline in 2027 as Chinese CSP Order Cuts Outweigh North American Demand Growth, TrendForce, published 2026-11-19, https://www.trendforce.com/presscenter/news/20261119-13314.html
[^S440]: Finished 32GB DDR5 RDIMM spot prices fall roughly 38%, Tom's Hardware, published 2026-12-17, https://www.tomshardware.com/pc-components/ddr5/finished-32gb-ddr5-rdimm-spot-prices-fall-roughly-38-percent-signaling-possible-downstream-relief-while-contract-pricing-remains-stubbornly-high
[^S490]: AI Server Demand Continues to Support Memory Prices in 3Q26, but Gains Moderate as Consumer Demand Weakens and High Base Effects Take Hold, TrendForce, published 2026-07-03, https://www.trendforce.com/presscenter/news/20260703-13134.html
[^S491]: AI Server Demand to Drive Memory Contract Price Increases in 2Q26 as CSPs Secure Supply via Long-Term Agreements, TrendForce, published 2026-03-31, https://www.trendforce.com/presscenter/news/20260331-12995.html
[^S492]: AI Server Storage Demand Surges; Top Five NAND Flash Suppliers Post 23.8% QoQ Revenue Growth in 4Q25, TrendForce, published 2026-03-03, https://www.trendforce.com/presscenter/news/20260303-12943.html
[^S493]: Price Rally Drives 4Q25 DRAM Revenue Up 29.4%; Samsung Regains No. 1 Market Share, TrendForce, published 2026-02-26, https://www.trendforce.com/presscenter/news/20260226-12937.html
[^S494]: Transition between DRAM Generations Drives Diverging 3Q25 Price Trends; Consumer DDR4 Prices Expected to Surge Over 40%, TrendForce, published 2025-07-07, https://www.trendforce.com/presscenter/news/20250707-12633.html
[^S495]: 3Q25 NAND Flash Contract Prices Projected to Rise 5–10%; Weak Smartphone Demand Limits eMMC and UFS Growth, TrendForce, published 2025-07-09, https://www.trendforce.com/presscenter/news/20250709-12638.html
[^S496]: Downstream Inventory Reduction Eases DRAM Price Decline in 2Q25, TrendForce, published 2025-03-25, https://www.trendforce.com/presscenter/news/20250325-12528.html
[^S497]: Passive Buyer Strategies Drive DRAM Contract Prices Down Across the Board in 1Q25, TrendForce, published 2024-12-30, https://www.trendforce.com/presscenter/news/20241230-12424.html
[^S498]: Rising Inventories and Weak Seasonal Demand May Push 1Q25 NAND Flash Prices Down by Over 10%, TrendForce, published 2024-12-31, https://www.trendforce.com/presscenter/news/20241231-12427.html
[^S499]: HBM Supply Constraints Persist, 2027 Price Outlook Revised Upward with Blended ASP Forecast to Rise 121% YoY, TrendForce, published 2026-09-29, https://www.trendforce.com/presscenter/news/20260929-13255.html
[^S500]: Mounting Finished-Goods Inventories Prompt Some PC OEMs to Adjust Memory Procurement Plans for 2027, TrendForce, published 2026-11-11, https://www.trendforce.com/presscenter/news/20261111-13303.html
[^S501]: Memory Spot Price Update: 512Gb TLC NAND Wafer Spot Prices Tumble 20.46% Amid Inventory Sell-Offs, TrendForce, published 2026-12-09, https://www.trendforce.com/news/2026/12/09/insights-memory-spot-price-update-512gb-tlc-nand-wafer-spot-prices-tumble-20-46-amid-inventory-sell-offs
[^S502]: Memory Spot Price Update: DDR4 Spot Prices Climb as Samsung Holds EOL Line, TrendForce, published 2025-12-31, https://www.trendforce.com/news/2025/12/31/insights-memory-spot-price-update-ddr4-spot-prices-climb-as-samsung-holds-eol-line/
[^S503]: Memory Spot Price Update: DDR5 Supply Tight, DDR4 Trading Weak Despite 0.84% Gain in Mainstream Prices, TrendForce, published 2026-10-21, https://www.trendforce.com/news/2026/10/21/insights-memory-spot-price-update-ddr5-supply-tight-ddr4-trading-subdued-despite-0-84-gain-in-mainstream-prices/
[^S504]: Samsung's Superior Bargaining Power Locks In Best Memory Supply Terms, Seoul Economic Daily, published 2026-08-03, https://en.sedaily.com/finance/2026/08/03/samsungs-superior-bargaining-power-locks-in-best-memory
[^S505]: Memory Prices Soar; DRAM and NAND Flash to Account for 68% of Major CSP CapEx in 2027, TrendForce, published 2026-08-25, https://www.trendforce.com/presscenter/news/20260825-13198.html
[^S515]: Chinese AI hyperscalers seek to reduce memory purchases under long-term commitments, Tom's Hardware, published 2026-12-18, https://www.tomshardware.com/pc-components/dram/chinese-ai-hyperscalers-seek-to-reduce-memory-purchases-under-long-term-commitments-3d-nand-and-dram-demand-sinks-due-to-tight-us-chip-export-restrictions
[^S631]: CXMT's 471% STAR Debut Makes It China's Top Listed Firm, TrendForce News, published 2026-07-27, https://www.trendforce.com/news/2026/07/27/news-cxmts-471-star-debut-makes-it-chinas-top-listed-firm-reshaping-global-memory-dynamics/
[^S650]: AI chip smugglers exploit trade control loophole to bring banned HBM from South Korea into China, Tom's Hardware, published 2026-11-03, https://www.tomshardware.com/tech-industry/semiconductors/ai-chip-smugglers-exploit-trade-control-loophole-to-bring-banned-hbm-from-south-korea-into-china-expensive-memory-chips-packaged-with-cheap-unsanctioned-processors-to-become-legal-exports
[^S651]: China's CXMT wins 20 billion yuan memory supply deal with Tencent, sources say, Reuters via The Standard, published 2026-06-29, https://www.thestandard.com.hk/innovation/article/335878/Chinas-CXMT-wins-20-billion-yuan-memory-supply-deal-with-Tencent-sources-say
[^S652]: NAND Prices Fall for the First Time in 23 Months; DRAM Price Gains Also Slow (DRAMeXchange data), Edaily, published 2026-12-01, https://en.edaily.co.kr/news/eda202612015613/
[^S655]: 'That Nvidia guarantee is not worth what it was worth a week ago': What Jensen Huang's exit means for neoclouds, Fortune, published 2026-11-12, https://fortune.com/2026/11/12/nvidia-neoclouds-jensen-huang-resignation/
[^S656]: Long-Term Agreements Cap Price Increases; Server DRAM Contract Prices Expected to Rise 13-18% QoQ in 3Q26, TrendForce, published 2026-07-09, https://www.trendforce.com/presscenter/news/20260709-13140.html
[^S662]: NAND Flash Prices Begin to Recover in 2Q25 as Production Cuts and Inventory Rebuilding Take Effect, TrendForce, published 2025-03-26, https://www.trendforce.com/presscenter/news/20250326-12530.html
[^S663]: NAND Flash Prices to Rise 5–10% in 4Q25, Driven by Spillover Demand for QLC Products, TrendForce, published 2025-09-25, https://www.trendforce.com/presscenter/news/20250925-12736.html
[^S665]: Memory Price Outlook for 1Q26 Sharply Upgraded; QoQ Increases of All Product Categories to Hit Record Highs, TrendForce, published 2026-02-02, https://www.trendforce.com/presscenter/news/20260202-12911.html
[^S666]: Tight DRAM Supply to Boost DDR5 Contract Prices—Profitability in 2026 Expected to Surpass HBM3e, TrendForce, published 2025-10-29, https://www.trendforce.com/presscenter/news/20251029-12758.html
