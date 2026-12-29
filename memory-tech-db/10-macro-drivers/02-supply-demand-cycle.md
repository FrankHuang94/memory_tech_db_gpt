# Supply-Demand Cycle: Why AI Memory Can Stay Tight While Consumer Memory Cracks

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

The memory upcycle that began in the second half of 2025 lifted industry revenue more than fourfold in 2026, and in the fourth quarter it showed its first cracks.[^S279] Contract prices are still rising. Spot prices are falling, Chinese cloud companies have cut orders, and consumer device demand is shrinking. NAND is forecast to enter a downturn in 2027, while DRAM is forecast to stay firm through most of 2027 and weaken in 2028.[^S419][^S294] The industry now has record multi-year contracts to cushion the turn, and those contracts have not yet been tested by falling prices. The price series and contract terms behind this chapter are in [04-memory-pricing-contracts-tracker.md](04-memory-pricing-contracts-tracker.md).

## Key Takeaways

- WSTS puts 2026 memory revenue at about US$1.02 trillion, up roughly 345%, and forecasts US$1.53 trillion in 2027. Growth of about 50% in 2027 rests on DRAM and HBM, because NAND prices are expected to fall.[^S279][^S419]
- DRAM and NAND have split. TrendForce sees NAND contract prices down 0–5% in 1Q27 and falling in every category from 2Q27. Its DRAM base case has gains narrowing to zero by late 2027 and declines from 1Q28.[^S419][^S294]
- Chinese cloud companies started the turn. They cut server DRAM demand from early 4Q26 and enterprise SSD orders by more than North American providers added.[^S294][^S419]
- Consumer demand is being destroyed. IDC forecasts smartphone shipments down 14.0% in 2026 and 12.6% in 2027, and PC shipments down 13.9% and 11.2%.[^S313]
- Suppliers disagree with forecasters. Micron expects DRAM to be tighter in 2027 and 2028 than in 2026, and SK hynix expects demand to exceed supply through 2030.[^S271][^S269]
- This database's base case is a NAND-led downturn in 2027 with DRAM prices flattening in 2H27. The main path to a worse outcome runs through credit: neocloud financing, renegotiated contracts and slower data-center construction.

```mermaid
flowchart TD
    AI["AI training and inference demand"] --> Premium["HBM, server DRAM and eSSD shortage"]
    Premium --> LTA["Multi-year contracts<br/>floors, ceilings, deposits"]
    Premium --> Crowd["Less supply for phones, PCs and retail"]
    Crowd --> Price["Record contract prices<br/>1Q26 to 4Q26"]
    Price --> Destroy["Consumer demand destruction<br/>lower content and fewer units"]
    Price --> Capex["Record capital spending<br/>output mostly 2028 and later"]
    Export["U.S. export controls"] --> China["Chinese cloud order cuts<br/>4Q26"]
    China --> NAND["NAND oversupply<br/>contracts fall in 2027"]
    Destroy --> NAND
    China --> NA["North American clouds absorb DRAM"]
    NA --> DRAM["DRAM firm through most of 2027"]
    Capex --> Risk["Oversupply risk from 2028"]
    Credit["Neocloud financing stress"] --> Risk
    LTA --> Cushion["Slower price falls on contracted bits"]
    DRAM --> Cushion
```

## Where The Cycle Stands In December 2026

| Measure | Reading | Direction |
|---|---|---|
| Conventional DRAM contract, 4Q26 | +10–15% QoQ[^S274] | Up, slowest since 3Q25 |
| NAND contract, 4Q26 | +8–13% QoQ, cut from +15–20%[^S419][^S310] | Up, weakening |
| DDR5 16Gb spot | −16% between early December and 22 December[^S292] | Down |
| 512Gb TLC wafer spot | US$9.236 on 21 December, from a US$22 high[^S292] | Down, first signs of bottoming |
| DRAM industry revenue, 3Q26 | US$192.6 billion, +24.5% QoQ[^S274] | Record |
| Top-five NAND revenue, 3Q26 | US$86.25 billion, +25.2% QoQ[^S276] | Record |
| 2027 AI server shipment growth | 28–29%, cut from 36% in stages[^S296][^S634] | Down |
| Notebook shipments, 3Q26 | −15.8% QoQ[^S500] | Down |

Revenue and contract prices lag, while spot prices and order plans lead. All the leading series in the table turned between October and December. Two features argue for a slower descent than in earlier downturns: suppliers' own inventories were lean in mid-2026, and a large part of output is under contract.[^S312][^S668][^S274]

## A Split Cycle, Not A Uniform Shortage

DRAM, NAND and HBM no longer clear in one market. HBM and high-capacity server modules go to a handful of cloud and accelerator buyers under annual or multi-year terms. HBM takes about 23% of DRAM wafer input in 2026 and is expected to take 30% in 2027 for about 13% of bits, so it removes conventional DRAM supply even when conventional demand softens.[^S297] NAND has no equivalent absorber. Its largest AI product, the enterprise SSD, uses the same wafers as client drives.

Geography is the second split. North American cloud providers signed multi-year agreements in 3Q26 and then ordered more server modules on top, which made them the main source of price increases.[^S274] Chinese providers began cutting server DRAM demand outside their agreements in early 4Q26 and enterprise SSD plans in mid-4Q26. TrendForce blames GPU shortages, high inventory and price competition among Chinese AI services.[^S653][^S419] For DRAM, North American buyers took up the released volume. For NAND, they did not. TrendForce cut its 2027 forecasts to US$1.15 trillion for DRAM and US$419.3 billion for NAND, which are still increases of 69% and 29%.[^S653]

The April 2026 view that shortages would last into 2027 and beyond still holds for HBM and server DRAM.[^S077] It no longer holds for NAND.

## Price Signals And Their Limits

Conventional DRAM contract prices rose 45–50% in 4Q25 and 93–98% in 1Q26, with forecasts of 58–63% for 2Q26, 13–18% for 3Q26 and 10–15% for 4Q26.[^S493][^S312][^S491][^S490][^S274] The deceleration has two causes. Consumer device makers reached the limit of what they can pay, as the July survey already showed.[^S264] Contract ceilings also began to bind, and they now apply to nearly half of DRAM procurement volume.[^S274]

Spot prices need careful reading. The spot market is small and dominated by module houses, brokers and distributors clearing year-end stock. TrendForce attributed December's 20.46% weekly fall in TLC wafers to traders selling to raise cash.[^S501] That says little about what a cloud provider pays. It does show who holds excess inventory and how weak consumer demand is. In NAND it also led the contract market: spot fell from the autumn, client SSD contract growth dropped below 5% in 4Q26, and the blended contract price is forecast to fall in 1Q27.[^S292][^S500][^S419]

DRAM is one step behind. DDR4 and DDR3 spot weakened from November, DDR5 held until early December, and finished 32GB server modules fell from about US$2,200 to about US$1,300.[^S501][^S440] A fall in non-contract server DRAM prices would be the first evidence that the premium tier is turning.

```mermaid
flowchart LR
    Spot["Spot market<br/>falling since autumn"] --> Module["Module houses and brokers"]
    Module --> Client["Client SSD and PC DRAM contracts<br/>slowing"]
    Client --> Blend["Blended NAND contract<br/>negative from 1Q27"]
    Blend --> ESSD["Enterprise SSD contracts<br/>next to turn"]
    Spot -.-> RDIMM["Server module spot<br/>down about 40%"]
    RDIMM -.-> Open["Non-LTA server DRAM<br/>signal to watch"]
    Open -.-> LTA["LTA volume<br/>held by floors"]
```

## Supply Response: Why It Takes Years

Suppliers are spending heavily, but little of it reaches the market before 2028. SEMI forecasts DRAM equipment sales of US$46.1 billion in 2026, up 65%, with a further 43.2% rise in 2027. NAND equipment is forecast at US$16.6 billion in 2026, up 56.3%.[^S280] Samsung told investors that much of the industry's 2027 increase will go to new space, higher construction costs and upfront payments for tools, and is unlikely to lift bit output meaningfully in 2028.[^S346]

| New capacity | Timing | Read-through |
|---|---|---|
| SK hynix M15X | Maximum capacity by end-2026[^S269] | HBM4, already committed |
| SK hynix Yongin, first fab phase 1 | Target 1Q27[^S273] | First large greenfield DRAM addition of the cycle |
| Micron Idaho fab 1 | First wafer mid-2027[^S272] | Meaningful output in 2028 |
| Micron Tongluo, Taiwan | Shipments from mid-2027[^S272] | Bought fab; faster than greenfield |
| CXMT Shanghai | Tools in 2H26, volume in 2027[^S287] | China-facing DRAM |
| YMTC Fab 3 | Start late 2026 or 2027[^S287] | NAND and some DRAM into a falling NAND market |

Bit growth is steadier than capital spending suggests. Micron expects industry DRAM bit shipments to grow in the high-20% range in 2026 and the low-20% range in 2027 and 2028. For NAND it expects low-20% growth in 2026 and low- to mid-20% growth after that.[^S271] TrendForce is higher for NAND, at 25–30% in 2027.[^S419] The difference matters, because a few points of NAND supply growth separate balance from surplus.

The July 2026 investment programs in Korea, including a national plan of about US$520 billion and SK hynix's own plans at Cheongju and Yongin, set the scale of supply that could arrive in 2028–2030.[^S156][^S064] They are commitments to build shells and infrastructure first. Samsung and SK hynix both say they will time tool installation to demand, which is where discipline will be tested.[^S346][^S269]

## NAND Is Pulled By AI But Still Vulnerable

NAND's case for 2027 weakened quickly. In July, TrendForce expected supply to loosen in 2H27.[^S668] By 19 November it had moved the turn forward to 1Q27, citing Chinese order cuts, 25–30% bit growth, capital spending up 26.7% to US$29.9 billion, and falling storage content per device.[^S419]

Enterprise demand remains strong in North America. The five largest enterprise SSD suppliers earned US$55.69 billion in 3Q26, up 48.2% in a quarter, helped by a nearly 20% rise in contract prices and by restocking in China that has since reversed.[^S417] Smartphones and notebooks still account for nearly 40% of NAND bits, so a double-digit fall in both device markets offsets much of that growth.[^S668][^S313]

NAND suppliers have three defences. Contracts now cover about half of Sandisk's fiscal 2027 bits and two-thirds of fiscal 2028, and Kioxia says its 2027 capacity is fully allocated.[^S402][^S286] Suppliers are also moving production capacity toward DRAM and HBM.[^S276] YMTC is the main exception, with bit shipments up 49.8% year on year in 3Q26 and a new fab starting.[^S302]

## Demand Destruction And Substitution

Memory has become expensive enough to shrink its own market. IDC's 2 December forecast has smartphone shipments falling to 953 million in 2027, the first year below one billion since 2012, and PCs to 227 million. It cut its 2027 estimate for phones priced under US$200 to around 180 million units, from 533 million shipped in 2025. IDC also reported that shipments into the channel exceeded sales to consumers in 2H26.[^S313]

Buyers are changing designs as well as volumes:

- PC makers ordered beyond their needs in 1H26, now hold rising DRAM inventories and are renegotiating 2027 requirements toward lower specifications.[^S500]
- Cloud providers moved some server configurations from 96GB and 128GB modules to 32GB and 64GB.[^S656]
- NVIDIA halved the SOCAMM capacity of a Vera Rubin module and began evaluating smaller HBM stacks for Rubin Ultra. The motive is supply, and the effect is fewer bits per accelerator.[^S349]
- Meta reused DDR4 behind a custom CXL device to avoid buying new DDR5.[^S104]

The first two reduce demand permanently if prices fall slowly, because product designs last for years. The third defers demand and would reverse if HBM became plentiful.

## Inventory And Credit

The excess stock sits downstream of the memory makers, at PC makers, module houses, distributors and Chinese cloud companies.[^S500][^S292][^S419] Some of those holders are already selling to raise cash.[^S501]

Credit is the newer risk. Neocloud operators buy accelerators and memory with borrowed money, often supported by NVIDIA. NVIDIA joined a US$500 billion financing platform of which it may backstop up to US$125 billion, and questions about that support grew after Jensen Huang's resignation on 12 November.[^S655] TrendForce names possible changes to NVIDIA's neocloud financing as one of the main reasons for caution on 2028 DRAM demand, along with data-center policy after the U.S. midterm elections and power constraints.[^S294] The November remote-access rule adds a third pressure by limiting what Asian data centers can rent to Chinese customers.[^S296]

The large cloud providers are a different credit. Amazon, Alphabet, Meta, Microsoft and SpaceX spent about US$227 billion in 3Q26 and guided to higher spending in 2027.[^S301] Memory is taking a growing share of that budget, estimated at 47% in 2026 and 68% in 2027.[^S505] Memory prices therefore compete directly with server volumes in the largest buyers' plans.

## Supplier Margins And Capital Discipline

Margins remain near their peak. Micron reported an 87.0% non-GAAP gross margin for the quarter ended 3 December and guided to about 87%.[^S271] SK hynix reported an 80% operating margin in 3Q26, and Sandisk an 85.1% non-GAAP gross margin.[^S269][^S285] For comparison, Micron's margin was 84.9% in its fiscal third quarter, when the shortage was already severe.[^S158]

Margins at this level leave more room to fall than to rise. They also explain the contracts. SK hynix has agreements with 14 customers covering more than half of 2027–28 capacity inside agreed price ranges. Micron has 29 take-or-pay agreements and US$172 billion of backlog valued at minimum prices. Samsung has 10 signed customers and is targeting 60–70% of mid- to long-term capacity.[^S269][^S300][^S346]

LTA ceilings and floors change the shape of the cycle. Ceilings took some of the top off prices in 2026, and Micron says market prices already exceed the limits on some agreements.[^S300] Floors should slow the fall. They also concentrate the adjustment in uncontracted volume, so non-LTA prices could fall faster than in past cycles. The first stress test is under way: The Information reported that Alibaba, ByteDance and Tencent want to cut commitments, although none of the parties has confirmed it.[^S515]

## Cycle Scenarios

| Scenario | Triggers | DRAM | NAND | Equipment and packaging | Weight |
|---|---|---|---|---|---|
| Bull: supply stays short through 2028 | North American capital spending rises again for 2028; HBM4E ramps with 12-high stacks; China licenses resume | Contract prices up modestly through 2027 and flat in 2028 | Declines limited to 1H27, enterprise SSD recovers in 2H27 | WFE at or above the US$206.9 billion SEMI forecast for 2027[^S281] | 25% |
| Base: NAND downturn, DRAM plateau | Current order plans hold; LTAs honoured; consumer demand weak | Gains fade to 0–5% by 2H27, declines from 1Q28 | Contract prices fall from 1Q27 through 2027 | HBM, test and packaging firm; NAND tool orders deferred | 45% |
| Bear: early DRAM turn | Server makers destock; neocloud failures or consolidation; tighter export rules; data-center delays in 2H27 | Declines start in 4Q27 and widen in 2028 | Double-digit quarterly declines, enterprise SSD included | DRAM tool pushouts in 2H27, fab shells left unfilled | 30% |

The base and bear DRAM paths follow TrendForce's two published scenarios.[^S294] The bull path reflects supplier guidance.[^S271][^S269] The weights are this database's judgment. The bear case carries more weight than usual because three of its triggers were already partly visible in December: neocloud funding stress, tighter export rules and Chinese renegotiation.

HBM is the main difference from earlier cycles. TrendForce raised its 2027 HBM price outlook to a 121% increase in blended ASP, and suppliers have sold 2027 volume at agreed prices.[^S499][^S271] HBM should support DRAM revenue through 2027 in every scenario except a severe cut in accelerator output. It resets annually, so 2028 HBM prices will be negotiated in 2H27, when conventional DRAM could be flat or falling.

## KPI Watchlist

| KPI | Latest | Threshold that shifts the scenario weights |
|---|---|---|
| Non-LTA server DRAM contract price | Still rising[^S656][^S274] | First quarterly decline moves weight to bear |
| NAND 1Q27 contract settlement | 0% to −5% forecast[^S419] | Worse than −5% moves weight to bear |
| Enterprise SSD orders from China | Cut for 2027[^S419] | Reinstatement moves weight to bull |
| DRAM capital spending plans for 2027 | Rising at all three majors[^S346][^S269][^S272] | Any cut signals suppliers see weakness |
| 2027 capital spending at the five largest cloud buyers | Guided up[^S301] | A cut by one buyer is a warning, by two is a regime change |
| LTA behavior | Reductions sought by Chinese buyers[^S515] | A waived minimum or a drawn deposit |
| Neocloud funding | Under pressure since November[^S655] | A failed refinancing or canceled deployment |
| Weeks of DRAM inventory at PC makers | Rising in 3Q26 and 4Q26[^S500] | Two quarters of decline ends destocking |
| AI server shipment forecast for 2027 | 28–29%[^S296] | Below 20% implies the bear case |

The practical conclusion has changed since mid-2026. The question then was how long the shortage would last. The questions now are how far NAND falls, whether contracts hold when buyers want out, and whether North American demand keeps absorbing the DRAM that others release. Until non-LTA server DRAM turns, the evidence supports a split cycle and does not yet support a general downturn.

## Sources

[^S077]: Samsung and SK hynix warn AI-driven memory shortages could last until 2027 and beyond, Tom's Hardware, published 2026-04-30, https://www.tomshardware.com/tech-industry/artificial-intelligence/samsung-and-sk-hynix-warn-ai-driven-memory-shortages-could-last-until-2027-and-beyond-as-hbm-demand-explodes-customers-already-reserving-supply-years-ahead-while-the-wider-dram-market-begins-to-tighten
[^S104]: Meta reuses old DDR4 server memory in new DDR5 servers using Vistara CXL 2.0 ASIC, Tom's Hardware, published 2026-06-30, exact day inferred from relative publication age, https://www.tomshardware.com/pc-components/dram/meta-fights-soaring-hardware-costs-by-reusing-old-ddr4-server-memory-in-new-ddr5-only-servers-custom-cxl-2-0-chip-marries-legacy-ddr4-2400-with-cutting-edge-ddr5-6400
[^S064]: SK hynix to invest $712.5 billion in South Korean operations, Tom's Hardware, published 2026-07-02, https://www.tomshardware.com/pc-components/dram/sk-hynix-to-invest-usd712-5-billion-in-south-korean-operations-cheongju-nand-expansion-yongin-semiconductor-cluster-for-dram-detailed
[^S156]: South Korea unveils $520 billion Samsung/SK hynix memory investment plan, Tom's Hardware, published 2026-06-29, https://www.tomshardware.com/tech-industry/semiconductors/south-korea-unveils-usd520-billion-investment-plan-with-samsung-and-sk-hynix-to-expand-memory-chip-dominance-plan-includes-four-new-fabs-and-hbm-facilities-amid-strong-government-support
[^S158]: Micron Technology, Inc. Reports Record Results for the Third Quarter of Fiscal 2026, Micron Investor Relations, published 2026-06-24, https://investors.micron.com/news-releases/news-release-details/micron-technology-inc-reports-record-results-third-quarter
[^S264]: Memory price surge begins to cool as consumers hit affordability limit, Tom's Hardware, published 2026-07-04, https://www.tomshardware.com/pc-components/ram/memory-price-surge-begins-to-cool-as-consumers-hit-affordability-limit-ai-demand-still-keeps-dram-and-nand-prices-climbing-through-q3-2026
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S272]: Micron Technology Form 10-Q for the quarter ended December 3, 2026, U.S. SEC, dated 2026-12-17, https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000044/mu-20261203.htm
[^S273]: SK hynix draft registration statement (Form DRS/A), U.S. SEC, submitted 2026-06-11, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526266801/filename1.htm
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S276]: Global Top Five NAND Flash Suppliers' Combined Revenue Rose by 25.2% QoQ in 3Q26, TrendForce, published 2026-12-02, https://www.trendforce.com/presscenter/news/20261202-13336.html
[^S279]: WSTS lifts its 2027 chip market forecast to $2.6 trillion as memory tops $1 trillion, MLQ.ai, published 2026-12-02, https://mlq.ai/news/wsts-lifts-its-2027-chip-market-forecast-to-26-trillion-as-memory-tops-1-trillion/
[^S280]: SEMI Forecasts 35.1% Growth in Global Chip Equipment Market This Year, DRAM Tools Up 65%, The Elec, published 2026-12-16, https://www.thelec.net/news/articleView.html?idxno=16486
[^S281]: SEMI raises semiconductor equipment forecast to $279bn, IN Electronics & Design, published 2026-12-10, https://www.inelectronics.co.uk/semi-raises-semiconductor-equipment-forecast-to-279bn/
[^S285]: Sandisk Reports Fiscal First Quarter 2027 Financial Results, Sandisk via Business Wire/Yahoo Finance, published 2026-10-29, https://finance.yahoo.com/markets/stocks/articles/sandisk-reports-fiscal-first-quarter-200500680.html
[^S286]: Kioxia Holdings FY2026 Q2 results presentation, Kioxia, published 2026-10-30, https://ssl4.eir-parts.net/doc/285A/ir_material_for_fiscal_ym4/216829/00.pdf
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S296]: 2027 AI Server Shipment Growth Forecast Cut to 28–29%, TrendForce, published 2026-12-23, https://www.trendforce.com/presscenter/news/20261223-13370.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S300]: Micron Q1 FY 2027 Earnings: $172B Backlog, Futurum Group, published 2026-12-18, https://futurumgroup.com/insights/micron-q1-fy-2027-contracted-backlog-reaches-172-billion/
[^S301]: AI hyperscalers are expected to finish the year spending $828 billion on capex, Business Insider via Yahoo Finance, published 2026-10-30, https://finance.yahoo.com/technology/ai/articles/ai-hyperscalers-expected-finish-spending-081101595.html
[^S302]: World NAND revenue of the top five listed suppliers rose 25.2% q/q (reproduces Counterpoint bit-shipment and LTA data), Custer Contexo Group, published 2026-12-03, https://custerconsulting.com/world-nand-flash-memory-revenue-of-the-top-five-listed-suppliers-rose-25-2-q-q-to-more-than-us-86-25-billion-in-the-third-quarter-of-2026-with-kioxia-up-40/
[^S310]: AI Server Demand Sustains Memory Contract Price Increases in 4Q26, While Consumer-Side Pressure Persists, TrendForce, published 2026-09-30, https://www.trendforce.com/presscenter/news/20260930-13258.html
[^S312]: Rapid Contract Price Surge Drives 1Q26 DRAM Industry Up 81% QoQ, TrendForce, published 2026-06-01, https://www.trendforce.com/presscenter/news/20260601-13070.html
[^S313]: Smartphones and PCs Forecast to Drop by Double Digits in 2027 as Memory Crisis Deepens, IDC, published 2026-12-02, https://www.idc.com/resource-center/blog/smartphones-and-pcs-forecast-to-drop-by-double-digits-in-2027/
[^S346]: Samsung Electronics Q3 2026 Earnings Call Transcript, ROIC AI, published 2026-10-29, https://www.roic.ai/quote/KRX-005930/transcripts/2026-year/3-quarter
[^S349]: DRAM Supply to Remain Tight in 2027, Prompting NVIDIA to Lower HBM Configurations for Rubin Ultra, TrendForce via DRAMeXchange, published 2026-08-04, https://www.dramexchange.com/WeeklyResearch/Post/2/12789.html
[^S402]: SanDisk (SNDK) Q1 2027 Earnings Call Transcript, The Motley Fool, published 2026-10-30, https://www.fool.com/earnings/call-transcripts/2026/10/30/sandisk-sndk-q1-2027-earnings-call-transcript/
[^S417]: Combined Revenue of the Global Top Five Enterprise SSD Brands Grew by 48.2% QoQ in 3Q26, TrendForce, published 2026-12-07, https://www.trendforce.com/presscenter/news/20261207-13341.html
[^S419]: NAND Flash Prices Set to Decline in 2027 as Chinese CSP Order Cuts Outweigh North American Demand Growth, TrendForce, published 2026-11-19, https://www.trendforce.com/presscenter/news/20261119-13314.html
[^S440]: Finished 32GB DDR5 RDIMM spot prices fall roughly 38%, Tom's Hardware, published 2026-12-17, https://www.tomshardware.com/pc-components/ddr5/finished-32gb-ddr5-rdimm-spot-prices-fall-roughly-38-percent-signaling-possible-downstream-relief-while-contract-pricing-remains-stubbornly-high
[^S490]: AI Server Demand Continues to Support Memory Prices in 3Q26, but Gains Moderate as Consumer Demand Weakens and High Base Effects Take Hold, TrendForce, published 2026-07-03, https://www.trendforce.com/presscenter/news/20260703-13134.html
[^S491]: AI Server Demand to Drive Memory Contract Price Increases in 2Q26 as CSPs Secure Supply via Long-Term Agreements, TrendForce, published 2026-03-31, https://www.trendforce.com/presscenter/news/20260331-12995.html
[^S493]: Price Rally Drives 4Q25 DRAM Revenue Up 29.4%; Samsung Regains No. 1 Market Share, TrendForce, published 2026-02-26, https://www.trendforce.com/presscenter/news/20260226-12937.html
[^S499]: HBM Supply Constraints Persist, 2027 Price Outlook Revised Upward with Blended ASP Forecast to Rise 121% YoY, TrendForce, published 2026-09-29, https://www.trendforce.com/presscenter/news/20260929-13255.html
[^S500]: Mounting Finished-Goods Inventories Prompt Some PC OEMs to Adjust Memory Procurement Plans for 2027, TrendForce, published 2026-11-11, https://www.trendforce.com/presscenter/news/20261111-13303.html
[^S501]: Memory Spot Price Update: 512Gb TLC NAND Wafer Spot Prices Tumble 20.46% Amid Inventory Sell-Offs, TrendForce, published 2026-12-09, https://www.trendforce.com/news/2026/12/09/insights-memory-spot-price-update-512gb-tlc-nand-wafer-spot-prices-tumble-20-46-amid-inventory-sell-offs
[^S505]: Memory Prices Soar; DRAM and NAND Flash to Account for 68% of Major CSP CapEx in 2027, TrendForce, published 2026-08-25, https://www.trendforce.com/presscenter/news/20260825-13198.html
[^S515]: Chinese AI hyperscalers seek to reduce memory purchases under long-term commitments, Tom's Hardware, published 2026-12-18, https://www.tomshardware.com/pc-components/dram/chinese-ai-hyperscalers-seek-to-reduce-memory-purchases-under-long-term-commitments-3d-nand-and-dram-demand-sinks-due-to-tight-us-chip-export-restrictions
[^S634]: Tighter US Chip Export Controls and Midterm Election Outcomes Introduce Uncertainties in Data Center Construction, TrendForce, published 2026-12-04, https://www.trendforce.com/presscenter/news/20261204-13338.html
[^S653]: Cuts to Chinese CSP Demand Weigh on Price Outlook, Slowing Memory Industry Revenue Growth in 2027, TrendForce, published 2026-11-25, https://www.trendforce.com/presscenter/news/20261125-13321.html
[^S655]: 'That Nvidia guarantee is not worth what it was worth a week ago': What Jensen Huang's exit means for neoclouds, Fortune, published 2026-11-12, https://fortune.com/2026/11/12/nvidia-neoclouds-jensen-huang-resignation/
[^S656]: Long-Term Agreements Cap Price Increases; Server DRAM Contract Prices Expected to Rise 13-18% QoQ in 3Q26, TrendForce, published 2026-07-09, https://www.trendforce.com/presscenter/news/20260709-13140.html
[^S668]: NAND Flash Supply Growth to Outpace Demand in 2027, Easing Supply Constraints in 2H27, TrendForce, published 2026-07-21, https://www.trendforce.com/presscenter/news/20260721-13148.html
