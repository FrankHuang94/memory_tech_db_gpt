# Memory Market Size and Segmentation

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- WSTS's autumn forecast puts memory chip sales at $1.02 trillion in 2026, up about 345% from $230 billion in 2025, and at $1.53 trillion in 2027. The June 2026 forecast had 2027 memory at $1.06 trillion.[^S278][^S279]
- Samsung leads DRAM again: 37.8% of 3Q26 revenue against 28.7% for SK hynix, 20.6% for Micron and 9.1% for CXMT. The three largest suppliers now hold about 87%, down from the 93% reported for Q2 2025.[^S274][^S275][^S021]
- Growth has been almost entirely price. Micron expects 2026 industry DRAM bit shipments to rise only in the high-20s percent, so a fourfold-plus revenue increase implies average selling prices roughly 3.5 times the 2025 level.[^S271][^S279]
- The cycle is showing its first cracks. DDR5 16Gb spot prices fell 16% between early December and 22 December, 512Gb TLC wafers have fallen from about $22 to $9.24, and TrendForce expects NAND contract prices to start declining in 1Q27.[^S292][^S293]
- Suppliers and forecasters disagree about what follows. TrendForce's base case has DRAM contract prices falling in every category from 1Q28, while Micron and SK hynix describe demand above supply through 2028 and 2030 respectively.[^S294][^S271][^S269]
- Multi-year contracts are now a primary segmentation variable. SK hynix has more than half of 2027–2028 capacity under long-term agreements, and Micron reports a $172 billion contracted backlog at minimum prices.[^S269][^S300]

In the first half of 2026 memory behaved as one shortage. By December it had split into several markets with different clearing prices: contracted server DRAM and HBM that remain tight, conventional DRAM whose contract gains are slowing, NAND whose contract prices are about to turn, and a spot market that is already falling. The segments also clear through different bottlenecks. DRAM output depends on wafer starts and node migration, HBM on trade ratio and stacking yield, enterprise SSDs on NAND allocation, controllers and qualification.[^S274][^S292][^S293][^S297]

## Top-Down TAM

The top-down anchor is the WSTS/SIA product-category series. WSTS's autumn forecast, released on 1 December 2026, raised 2026 semiconductor sales to $1.80 trillion (+126.6%) and 2027 to $2.60 trillion (+44.1%). Memory accounts for most of the revision and passes logic by a wide margin.[^S278][^S279] SIA reported October 2026 sales of $182.7 billion, up 5.9% month on month and 149.9% year on year, the twentieth consecutive monthly increase.[^S278]

| WSTS category (US$ billion) | 2025 | 2026F | 2027F | 2026 growth | 2027 growth |
|---|---:|---:|---:|---:|---:|
| Total semiconductors | ~796 | 1,803 | 2,599 | +126.6% | +44.1% |
| Memory | 230 | 1,023 | 1,535 | ~+345% | +50% |
| Logic | 300 | 464 | 691 | +55% | +49% |
| Memory share of total | ~29% | ~57% | ~59% | | |

Source: WSTS autumn 2026 forecast as reported by SIA and MLQ.ai; the 2025 total and the share row are derived from the published growth rates.[^S278][^S279]

Two definitional points matter when comparing with older figures. SIA's February 2026 summary put 2025 memory sales at $223.1 billion and total sales at $791.7 billion, slightly below the current WSTS base, so growth rates computed across the two vintages will not match exactly.[^S019][^S279] February's projection of roughly $1 trillion for all 2026 chip sales is now the approximate figure for memory alone.[^S019][^S279] Micron uses a similar number, about $1 trillion of combined DRAM and NAND industry revenue in calendar 2026, or more than half of the semiconductor industry.[^S271]

| Segment | Current market anchor | Practical SAM | Constraint to model |
|---|---|---|---|
| All memory | $1.02T in 2026F, $1.53T in 2027F[^S279] | DRAM, HBM, NAND, NOR and specialty memory | Price, not bits, drives revenue |
| DRAM including HBM | $192.6B in 3Q26, +24.5% QoQ[^S274] | DDR5, LPDDR, graphics DRAM, HBM, legacy DDR4/DDR3 | Wafer starts, node migration, HBM trade ratio |
| HBM | Industry TAM expected to triple in 2027, approaching $200B[^S271] | AI accelerator attach, custom base dies | Stack yield, packaging, customer qualification |
| NAND flash | $86.25B for the top five listed suppliers in 3Q26, +25.2% QoQ[^S276] | Enterprise SSD, client SSD, mobile, embedded | Enterprise SSD allocation, controllers, layer migration |
| End-device pull | 2026 PC units −13.9%, smartphone units −14.0%[^S313] | Client and mobile DRAM/NAND | Memory cost in the bill of materials |

Micron's HBM figure allows a useful cross-check. A 2027 market near $200 billion that has tripled implies roughly $65 billion in 2026, or about 6% of WSTS's 2026 memory total, rising to about 13% in 2027. HBM meanwhile takes about 23% of DRAM wafer input in 2026 and about 30% in 2027, when it should supply about 13% of bits.[^S271][^S279][^S297] HBM's economic weight therefore lies in the supply it removes from conventional DRAM at least as much as in its own revenue.

## Vendor Revenue and Share

### DRAM

The DRAM ranking has changed twice since this database's first snapshot. SK hynix led in Q2 2025 with 38%, against 32% for Samsung and 23% for Micron, and no other supplier was above 5%.[^S021] SK hynix still led full-year 2025 with 34.8% on IDC's count.[^S273] Samsung was already back in front by 1Q26 on conventional DRAM pricing and has held the position since.[^S312][^S274]

| DRAM supplier | 1Q26 revenue / share | 2Q26 share | 3Q26 revenue / share | Direction |
|---|---|---:|---|---|
| Samsung | $37.3B / 38.5% | 39.4% | $72.8B / 37.8% | Leads on server DRAM; HBM4 ramp raising ASP |
| SK hynix | $28.0B / 28.8% | 24.9% | $55.3B / 28.7% | Fastest 3Q26 ASP growth of the three |
| Micron | $21.8B / 22.4% | 23.3% | $39.8B / 20.6% | Share slipped after a strong 2Q26 |
| CXMT | not in release | 9.5% | $17.6B / 9.1% | Fourth-largest; listed July 2026 |
| Nanya | $1.6B | n/a | $4.2B / 2.2% | DDR4 and DDR3 scarcity |
| Winbond | $0.6B | n/a | $1.5B / 0.8% | Specialty DRAM |
| **Industry** | **$97.0B** | **$154.7B total** | **$192.6B** | +24.5% QoQ in 3Q26 |

Sources: TrendForce 1Q26 and 3Q26 releases; 2Q26 shares and CXMT from the reproduced 3Q26 ranking.[^S312][^S274][^S275]

```mermaid
pie title Global DRAM revenue share, 3Q26 (TrendForce)
    "Samsung" : 37.8
    "SK hynix" : 28.7
    "Micron" : 20.6
    "CXMT" : 9.1
    "Nanya" : 2.2
    "Winbond" : 0.8
    "Others" : 0.8
```

CXMT is the structural change. A supplier with about 9% of world DRAM revenue, three fabs of roughly 100,000 wafers per month each and nine-month 2026 revenue of ¥269.0 billion can no longer be treated as "all others".[^S287] TrendForce attributes part of the 2028 downside risk to bit supply growth across the industry, and Chinese capacity additions sit outside the discipline that the three incumbents showed after 2023.[^S294]

```mermaid
xychart-beta
    title "DRAM industry revenue by quarter, US$ billion"
    x-axis ["4Q25", "1Q26", "2Q26", "3Q26"]
    y-axis "US$ billion" 0 --> 200
    bar [53.6, 97.0, 154.7, 192.6]
```

The 4Q25 bar is derived from the 81% sequential growth TrendForce reported for 1Q26; the other quarters are as reported.[^S312][^S274][^S275]

### NAND

| NAND supplier | 3Q26 revenue | 3Q26 share | Note |
|---|---:|---:|---|
| Samsung | $28.0B | 27.9% | Share down as rivals grew faster |
| SK hynix including Solidigm | $17.7B | ~17.6% (derived) | Bit shipments slightly down QoQ, ASP up |
| Kioxia | >$15B | 15.0% | +40% QoQ; back to third by revenue |
| Micron | $14.5B | 14.5% | Data-center SSD revenue up more than tenfold YoY |
| Sandisk | >$11B | 11.0% | +23% QoQ |
| YMTC | not in TrendForce top five | 13% (Counterpoint) | Third by bits, bits +49.8% YoY |

Sources: TrendForce for the five listed suppliers; Counterpoint, via Custer Contexo, for YMTC. The two trackers use different totals, so the YMTC line should not be added to the others.[^S276][^S302]

YMTC's gap between bit rank and revenue rank reflects mix. Its output still leans toward non-server products with lower prices, and controller gaps have limited its enterprise SSD business.[^S302] Older snapshots retain value only with their dates attached: Counterpoint-based coverage in June 2026 put quarterly NAND industry revenue at $46 billion for Q1 2026 with YMTC at 13%.[^S022]

### HBM

HBM share has moved faster than any other segment. Counterpoint puts 3Q26 revenue share at 44% for SK hynix (56% a year earlier), 35% for Samsung (23%) and 21% for Micron.[^S277] The 2025 full-year split reported in June 2026 was 61%, 17% and 21%.[^S023] TrendForce estimates 45/34/21 for full-year 2026 and expects Samsung to lead in 2027 with 40%, ahead of SK hynix at 32% and Micron at 23%, because SK hynix's NVIDIA-weighted contracts carry somewhat lower HBM4 prices.[^S295] A thesis built on SK hynix holding a durable HBM majority no longer matches the data.

## Segment Economics By Product Type

**Conventional DRAM** has produced most of the 2026 profit growth. The product families behind it, from RDIMM and MRDIMM to SOCAMM2 and GDDR7, are covered in [the module-family chapter](../05-other-emerging-memory/05-lpddr-gddr-ddr-module-families.md). Contract prices for conventional DRAM rose about 93–98% QoQ in 1Q26 alone.[^S312] On TrendForce's description the marginal buyer is a North American cloud provider adding RDIMM orders after signing a multi-year agreement, while PC and smartphone makers approach the limit of what they can absorb.[^S274]

**HBM** is priced annually and has lagged. TrendForce puts HBM4 at $2.05 per Gb in 2026 and expects $3.00–5.50 per Gb in 2027, with HBM4E above $5 and 8-high stacks carrying a 10–20% per-Gb premium.[^S297] For comparison, the late-December spot quote of $38.56 for an 8Gb DDR4-3200 chip works out at about $4.80 per Gb.[^S292] Spot and annual contract prices are different instruments, but the comparison explains why suppliers had an incentive to favor conventional server DRAM in 2026 and why 2027 HBM contracts reset sharply higher. Micron says its 2027 HBM is sold out with price and volume fixed.[^S271]

**NAND** revenue has migrated toward enterprise SSDs. In 3Q26 AI server demand for TLC and QLC enterprise drives offset declining consumer applications, and enterprise SSD was the only category for which TrendForce expected faster price growth in 4Q26.[^S276][^S310] Micron's data-center SSD revenue reached nearly $13 billion in the quarter ended 3 December, more than three quarters of its NAND revenue.[^S271] The consumer side has weakened further: PC makers are cutting SSD capacity per device and smartphone brands are drawing down inventory.[^S310]

```mermaid
flowchart LR
    W["Memory wafer capacity"] --> D["Conventional DRAM"]
    W --> H["HBM die path"]
    W --> N["3D NAND"]
    D --> SRV["Server RDIMM and SOCAMM2<br/>LTA price bands"]
    D --> CLI["PC, mobile, consumer<br/>demand destruction"]
    H --> AI["AI accelerators<br/>annual contracts, 2027 price reset"]
    N --> ES["Enterprise SSD<br/>tight, but 2027 orders cut in China"]
    N --> CS["Client and mobile NAND<br/>spot and contract falling"]
    CLI -. "leading indicator" .-> SPOT["Spot market"]
    CS -. "leading indicator" .-> SPOT
```

## Contracts, Spot Prices And The Two-Tier Market

The most important change since mid-2026 is the divergence between contract and spot prices. Contract prices are still rising for DRAM, but more slowly every quarter; NAND contract forecasts have been cut; spot prices are falling in both.

| Period | Conventional DRAM contract, QoQ | NAND contract, QoQ |
|---|---|---|
| 1Q26 | +93–98%[^S312] | n/a |
| 2Q26 | about +60%[^S264] | about +60%[^S264] |
| 3Q26 | +13–18% (forecast)[^S264] | +10–15% (forecast)[^S264] |
| 4Q26 | +10–15%; +15–20% including HBM[^S274] | +15–20% forecast in September, cut to +8–13% in November[^S310][^S293] |
| 1Q27 | +5–10% on TrendForce's 18 November table; +3–8% in press reports of its 27 November note[^S297][^S293] | 0 to −5%[^S293] |
| 2H27 | Flat in the base case[^S294] | Broad downcycle from 2Q27[^S293] |
| 1Q28 | Falls in all categories in the base case; from 4Q27 in the bear case[^S294] | n/a |

The spot market moved first. TrendForce reported on 23 December that DDR5 16Gb (2Gx8) prices had fallen 16% since early December and that even sharp concessions drew little buying. The 512Gb TLC wafer, at $9.236 on 21 December, had lost more than half its value from a high near $22, though sellers had become firmer and TrendForce saw early signs of a floor.[^S292] Spot volume is small relative to contract volume, and year-end inventory clearance exaggerates the move. It is still the only price that clears daily, and it turned before NAND contracts did this time.

Long-term agreements are the reason the two prices can diverge for longer than usual. Nearly half of DRAM procurement volume is subject to price ceilings written into these agreements.[^S274]

| Supplier | Disclosed contract cover | Price mechanism |
|---|---|---|
| SK hynix | 14 customers; more than 50% of 2027–2028 capacity; typically five years[^S269] | Moves with the market inside an agreed band[^S269] |
| Micron | 29 take-or-pay agreements; remaining performance obligations of ~$172B, up from ~$100B; $41B of customer financial commitments[^S300] | Backlog stated at minimum prices; some ceilings already below market[^S300] |
| Sandisk | About two thirds of fiscal 2028 bits across eight customers[^S302] | Company-specific "new business model" agreements[^S285] |
| Kioxia | Calendar 2027 capacity fully allocated[^S302] | Not disclosed |
| Samsung | Describes multi-year agreements, gives no share[^S302] | Not disclosed |

These structures cut both ways. Bands and ceilings limited supplier upside in 2026, and floors and take-or-pay terms should slow the fall in reported average prices if spot keeps declining. They do not protect the uncontracted half of output, and their value in a downturn depends on customers honoring minimums rather than renegotiating, which no supplier has yet had to test in this cycle.

## Scenario Framework For 2026-2028

Into mid-2026 the common base case was tight supply through late 2027, in line with SK hynix's guidance.[^S021] Events have partly overtaken it: DRAM remains tight for servers, but NAND's turn has been brought forward to 1Q27 and forecasters now date the DRAM decline.[^S293][^S294]

| Scenario | Price path | What drives it | Evidence that would confirm it |
|---|---|---|---|
| Base (TrendForce) | DRAM contract gains narrow through 2027, flat in 2H27, falling from 1Q28; NAND falling from 1Q27[^S294][^S293] | Bit supply growth plus server shipments slowing in 2028 | Quarterly DRAM contract increases below 5% by mid-2027 |
| Supplier case | DRAM tighter in 2027–2028 than 2026; demand above supply through 2030[^S271][^S269] | HBM trade ratio rising from about 3:1 to more than 5:1; enterprise AI adoption[^S271] | LTA extensions at higher floors; server DRAM contract gains re-accelerating |
| Bear (TrendForce) | DRAM contract prices fall from 4Q27 and faster in 2028[^S294] | Server OEM inventory cuts, neocloud retrenchment, tighter export controls[^S294] | Requests to defer LTA volumes; North American cloud capex guidance cut |

WSTS's $1.53 trillion for 2027 is less demanding than it looks. DRAM revenue of $192.6 billion and NAND revenue of about $100 billion (Samsung's $28.0 billion at a 27.9% share) put 3Q26 near $293 billion. Applying TrendForce's 4Q26 price forecasts with flat bits gives roughly $337 billion, or $1.35 trillion annualized. The forecast then needs about 14% more, which low-20s percent annual bit growth could come close to supplying at flat prices.[^S274][^S276][^S293][^S279][^S271] It also shows the exposure: a contract-price decline during 2027 on the scale of the recent spot move would put the number out of reach.

Demand indicators are mixed. Five large U.S. buyers spent about $227 billion on capex in 3Q26 and guide to a combined $803–828 billion for 2026 with further increases signaled for 2027.[^S301] TrendForce nevertheless cut its 2027 AI server shipment growth forecast to 28–29% and expects about 8% in 2028, citing export controls, data-center policy and component shortages.[^S296] Chinese cloud providers reduced server DRAM demand from early 4Q26 and cut 2027 enterprise SSD orders.[^S294][^S293]

## Pricing Cycle History, 2016-2026

The memory cycle has followed a repeated sequence: a demand surprise, supplier pricing power, a capex response, bit growth, and an inventory correction. What distinguished 2025–2026 was the size of the price response and the delay in new supply after the 2023 losses.

```mermaid
timeline
    title Memory Pricing Cycle, 2016-2026
    2016 : DRAM recovery begins after weak 2015 pricing
    2017 : Server and smartphone demand tighten DRAM supply
    2018 : Peak memory margins, then a turn late in the year
    2019 : Inventory correction and price decline
    2020 : Pandemic demand mix shift, cloud and PC pull-forward
    2021 : Tight logistics and electronics demand support pricing
    2022 : PC weakness and inventory build
    2023 : Severe downturn, supplier losses and capex cuts
    2024 : AI accelerator demand lifts HBM and high-end DRAM
    2025 : HBM and enterprise SSD demand absorb capacity, prices surge in 4Q
    1H 2026 : Contract prices nearly double in 1Q and rise about 60 percent in 2Q
    2H 2026 : Contract gains slow, spot prices fall, long-term agreements spread
```

Retail prices moved first in the upswing. A 32GB G.Skill DDR5-6000 kit rose from $124.99 in September 2025 to $389.99 in December.[^S021] The effect on devices proved larger than early forecasts. In March 2026 Gartner expected PC shipments to fall 10.4% in 2026.[^S024] By December IDC forecast a 13.9% decline in 2026 and 11.2% in 2027 for PCs, and 14.0% and 12.6% for smartphones, taking 2027 smartphone volume to 953 million, the first year below one billion since 2012. IDC does not expect relief before the second half of 2028.[^S313]

The price surge also has a legal tail. A proposed class action filed on 25 June 2026 accuses Samsung, SK hynix and Micron of coordinating to restrict DRAM supply.[^S025] In mid-November Judge Noël Wise of the Northern District of California denied the companies' motion to dismiss, finding the new allegations sufficient to support a plausible inference of collusion. That is a pleading-stage ruling, not a finding of wrongdoing. The initial case management conference is scheduled for 12 January 2027, and discovery could reach allocation criteria and capacity decisions.[^S314]

## Current Shortage and 2027-2028 Outlook

The mechanism behind the shortage is unchanged. HBM needs about three times the wafers of standard DRAM per bit at HBM3E, near four times at HBM4E and more than five times at HBM5 on Micron's estimate, so each HBM transition removes conventional supply.[^S271] New cleanroom space arrives slowly: Micron's first Idaho fab targets initial wafers in mid-2027, SK hynix's first Yongin phase targets 1Q27, and output becomes meaningful some quarters later.[^S272][^S273]

What has changed is demand elasticity. In 1H26 cloud providers accepted the increases and other customers followed to protect their allocation.[^S312] By 4Q26 those other customers were buying less: consumer and mobile demand is contracting, Chinese cloud demand has weakened under export controls, and NAND, with capex rising 26.7% to $29.9 billion in 2027 and bits growing 25–30%, faces the earliest oversupply.[^S293][^S294][^S313] Equipment spending points the same way on a longer horizon: SEMI expects DRAM equipment sales of $46.1 billion in 2026, up 65%, with a further 43.2% increase in 2027.[^S280]

A conservative model should therefore treat the segments separately: NAND contract prices easing through 2027, conventional DRAM flat by the second half of 2027 with declines possible from late 2027 to early 2028, and HBM revenue rising in 2027 on contracts already signed.

## Implications for Database Modeling

1. Treat HBM as DRAM plus packaging and model its wafer consumption explicitly, because its effect on conventional supply exceeds its revenue share.
2. Separate bits from price. Micron's outlook of low-20s percent DRAM bit growth in 2027 and 2028 is stable; the revenue range comes from price.[^S271]
3. Record the source and quarter with every share figure. TrendForce, Counterpoint and IDC differ in scope, and TrendForce's published NAND ranking covers only the top five listed suppliers.[^S276][^S302][^S273]
4. Track contract cover and price bands by supplier, since reported average prices will lag spot in both directions.
5. Keep the denominators apart. WSTS's $1.02 trillion is an annual product-category forecast, TrendForce's $192.6 billion is a quarterly supplier-revenue estimate, and Micron's HBM figure is a vendor's TAM view.[^S279][^S274][^S271]

## Sources

[^S019]: Semiconductor industry on track to hit $1 trillion in sales in 2026, SIA predicts, Tom's Hardware, published 2026-02-06, https://www.tomshardware.com/tech-industry/semiconductors/semiconductor-industry-on-track-to-hit-usd1-trillion-in-sales-in-2026-sia-predicts-bumper-forecast-follows-usd791-7-billion-haul-for-2025
[^S021]: RAM is ruining everything, The Verge, published 2025-12-09, https://www.theverge.com/report/839506/ram-shortage-price-increases-pc-gaming-smartphones
[^S022]: NAND flash makers earned a record $46 billion in revenues over the first quarter of 2026, PC Gamer, published 2026-06-03, https://www.pcgamer.com/hardware/ssds/nand-flash-makers-earned-a-record-usd46-billion-in-revenues-over-the-first-quarter-of-2026-a-shocking-3-5-times-more-than-last-year/
[^S023]: SK hynix passes Samsung as South Korea's most valuable company, Tom's Hardware, published 2026-06-23, https://www.tomshardware.com/tech-industry/sk-hynix-passes-samsung-as-south-koreas-most-valuable-company-on-hbm-demand
[^S024]: Gartner predicts sub-$500 entry-level PC segment will disappear by 2028, PC Gamer, published 2026-03-02, https://www.pcgamer.com/hardware/gaming-pcs/top-analyst-firm-gartner-predicts-the-sub-usd500-entry-level-pc-segment-will-disappear-by-2028-along-with-worldwide-pc-shipment-decline-of-10-4-percent-in-2026/
[^S025]: Samsung, SK hynix, and Micron sued over alleged DRAM price fixing amid record memory costs, Tom's Hardware, published 2026-06-29, https://www.tomshardware.com/tech-industry/samsung-sk-hynix-and-micron-sued-over-alleged-dram-price-fixing-amid-record-memory-costs
[^S264]: Memory price surge begins to cool as consumers hit affordability limit, Tom's Hardware, published 2026-07-04, https://www.tomshardware.com/pc-components/ram/memory-price-surge-begins-to-cool-as-consumers-hit-affordability-limit-ai-demand-still-keeps-dram-and-nand-prices-climbing-through-q3-2026
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S272]: Micron Technology Form 10-Q for the quarter ended December 3, 2026, U.S. SEC, dated 2026-12-17, https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000044/mu-20261203.htm
[^S273]: SK hynix draft registration statement (Form DRS/A), U.S. SEC, submitted 2026-06-11, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526266801/filename1.htm
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S275]: SK hynix gains DRAM share as industry revenue jumps 24.5% to $192.6 billion (reproduces TrendForce ranking table), MLQ.ai, published 2026-12-01, https://mlq.ai/news/sk-hynix-gains-dram-share-as-industry-revenue-jumps-245-to-1926-billion/
[^S276]: Global Top Five NAND Flash Suppliers' Combined Revenue Rose by 25.2% QoQ in 3Q26, TrendForce, published 2026-12-02, https://www.trendforce.com/presscenter/news/20261202-13336.html
[^S277]: Gap between SK, Samsung in HBM market share narrows to single digits (Counterpoint data), The Korea Times, published 2026-12-13, https://www.koreatimes.co.kr/business/tech-science/20261213/gap-between-sk-samsung-in-hbm-market-share-narrows-to-single-digits
[^S278]: Global Semiconductor Sales Increase 5.9% Month-to-Month in October, Semiconductor Industry Association, published 2026-12-04, https://www.semiconductors.org/global-semiconductor-sales-increase-5-9-month-to-month-in-october/
[^S279]: WSTS lifts its 2027 chip market forecast to $2.6 trillion as memory tops $1 trillion, MLQ.ai, published 2026-12-02, https://mlq.ai/news/wsts-lifts-its-2027-chip-market-forecast-to-26-trillion-as-memory-tops-1-trillion/
[^S280]: SEMI Forecasts 35.1% Growth in Global Chip Equipment Market This Year, DRAM Tools Up 65%, The Elec, published 2026-12-16, https://www.thelec.net/news/articleView.html?idxno=16486
[^S285]: Sandisk Reports Fiscal First Quarter 2027 Financial Results, Sandisk via Business Wire/Yahoo Finance, published 2026-10-29, https://finance.yahoo.com/markets/stocks/articles/sandisk-reports-fiscal-first-quarter-200500680.html
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S295]: Samsung Poised to Reclaim HBM Revenue Leadership in 2027, TrendForce, published 2026-12-24, https://www.trendforce.com/presscenter/news/20261224-13372.html
[^S296]: 2027 AI Server Shipment Growth Forecast Cut to 28–29%, TrendForce, published 2026-12-23, https://www.trendforce.com/presscenter/news/20261223-13370.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S300]: Micron Q1 FY 2027 Earnings: $172B Backlog, Futurum Group, published 2026-12-18, https://futurumgroup.com/insights/micron-q1-fy-2027-contracted-backlog-reaches-172-billion/
[^S301]: AI hyperscalers are expected to finish the year spending $828 billion on capex, Business Insider via Yahoo Finance, published 2026-10-30, https://finance.yahoo.com/technology/ai/articles/ai-hyperscalers-expected-finish-spending-081101595.html
[^S302]: World NAND revenue of the top five listed suppliers rose 25.2% q/q (reproduces Counterpoint bit-shipment and LTA data), Custer Contexo Group, published 2026-12-03, https://custerconsulting.com/world-nand-flash-memory-revenue-of-the-top-five-listed-suppliers-rose-25-2-q-q-to-more-than-us-86-25-billion-in-the-third-quarter-of-2026-with-kioxia-up-40/
[^S310]: AI Server Demand Sustains Memory Contract Price Increases in 4Q26, While Consumer-Side Pressure Persists, TrendForce, published 2026-09-30, https://www.trendforce.com/presscenter/news/20260930-13258.html
[^S312]: Rapid Contract Price Surge Drives 1Q26 DRAM Industry Up 81% QoQ, TrendForce, published 2026-06-01, https://www.trendforce.com/presscenter/news/20260601-13070.html
[^S313]: Smartphones and PCs Forecast to Drop by Double Digits in 2027 as Memory Crisis Deepens, IDC, published 2026-12-02, https://www.idc.com/resource-center/blog/smartphones-and-pcs-forecast-to-drop-by-double-digits-in-2027/
[^S314]: U.S. Judge Rejects Samsung, SK hynix, Micron's DRAM Price-Fixing Dismissal Bid, Citing Plausible Collusion, TrendForce News, published 2026-11-16, https://www.trendforce.com/news/2026/11/16/news-u-s-judge-rejects-samsung-sk-hynix-microns-dram-price-fixing-dismissal-bid-citing-plausible-collusion/
