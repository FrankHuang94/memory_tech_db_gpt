# Fab Capacity And Capex Tracker

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- **2027 adds floor space, 2028 adds bits.** M15X, P4's third cleanroom, Yongin's first cleanroom, Idaho ID1 and Tongluo all start or ramp between late 2026 and 2027. P5, Hiroshima, Micron's Singapore NAND fab, M17 and Onyang's new line all fall in 2028.[^S269][^S468][^S272][^S465]
- **Capex is rising faster than output.** DRAM equipment spending is forecast at USD 46.1 billion in 2026 (+65%) and to grow a further 43.2% in 2027, while Omdia data cited by IBK shows 2027 DRAM wafer output up only 1.3% at Samsung, 8.3% at Micron and 11.9% at SK hynix.[^S280][^S489]
- **China is expanding through the same window.** CXMT is reported to be going from about 320,000 to 420,000 wafers a month by 2027, and YMTC's third fab opens around year-end 2026.[^S485]
- **EUV is the hardest bottleneck to buy around.** ASML has said planned supply will fall short of demand in 2027 and 2028.[^S486]
- **The wave meets a softer price outlook.** TrendForce's base case has DRAM contract prices falling from 1Q28.[^S294]

This file tracks memory fabs and advanced-packaging sites by company. Three rules apply. Capacity is in 300 mm wafer starts a month (wpm). Each figure is labeled as company-disclosed, analyst estimate or press report. Announced investment is kept separate from approved spending, and a cleanroom opening is not counted as output: tools, qualification and yield usually add several quarters.

```mermaid
gantt
    title New memory capacity milestones, 2026 to 2031
    dateFormat YYYY-MM
    axisFormat %Y
    section DRAM and HBM
    SK hynix M15X ramp to full           :2026-01, 2026-12
    Samsung P4 third cleanroom tool-in    :2026-10, 2027-12
    SK hynix Yongin fab 1 phase 1         :2027-02, 2027-12
    Micron Idaho ID1 first wafers         :2027-06, 2028-06
    Micron Tongluo shipments              :2027-06, 2028-06
    Nanya Fab 5A first phase              :2027-07, 2029-12
    Samsung P5 first cleanroom            :2028-01, 2028-12
    Micron Hiroshima cleanroom            :2028-07, 2029-06
    Micron Idaho ID2 cleanroom            :2028-10, 2029-12
    SK hynix Yongin Y2                    :2029-06, 2030-12
    Micron Clay first wafers              :2030-01, 2031-06
    section NAND
    YMTC Fab 3 start                      :2026-12, 2027-12
    Samsung Xian V9 conversion            :2027-02, 2027-11
    Micron Singapore NAND                 :2028-07, 2029-12
    SK hynix M17                          :2028-12, 2030-06
    Kioxia K3                             :2029-04, 2030-03
    section Packaging
    Micron Singapore HBM packaging        :2027-01, 2027-12
    SK hynix PT7 first cleanroom          :2027-12, 2028-12
    Samsung Onyang line 5                 :2028-06, 2029-06
    SK hynix Indiana                      :2028-07, 2029-12
    Micron Marcy own facility             :2031-01, 2031-12
```

Bars start at the reported milestone. Their length indicates a typical ramp and is not company guidance.

## Where Capacity Stands

| Company | DRAM wpm, 2026 | HBM wafer input, 2026 | NAND wpm | Source label |
|---|---:|---:|---:|---|
| Samsung | 720,000–750,000 | ~200,000 in 4Q26 | ~300,000 in 2Q26 | Press estimates[^S476][^S467][^S468][^S469] |
| SK hynix | ~595,000 | 150,000–200,000 | ~100,000 at Dalian; Cheongju not reported | Press estimates[^S476][^S482][^S287] |
| Micron | ~370,000 | ~100,000 by year-end | Not reported | Press estimates[^S476][^S482] |
| CXMT | ~320,000 | Pre-volume | None | Press report[^S485] |
| YMTC | ~5,000 in development | None | ~200,000 | Press report[^S287] |
| Winbond | 15,000, to 24,000 by end-2026 | None | Specialty only | Company comments via press[^S463] |

None of the big three publishes wafer starts. Estimates differ by source and date: The Elec put SK hynix at about 550,000 in June 2026, including roughly 200,000 at Wuxi.[^S464] HBM figures are wafers allocated to HBM and are part of the DRAM total.

## Samsung

| Site | Product | Status | Next output | Capacity | Capex and risk |
|---|---|---|---|---|---|
| Pyeongtaek P1–P3 | DRAM, NAND | In production | P3 lines converting to 1c for HBM4E | 30,000–40,000 wpm of conversion reported[^S467] | Conversion downtime |
| Pyeongtaek P4 | 1c DRAM | Third cleanroom opened Oct 2026; fourth still empty[^S468] | Phase 3 in 2027, phase 4 in 2028 | 50,000 wpm each[^S470] | EUV deliveries |
| Pyeongtaek P5 | DRAM for HBM | Under construction | First cleanroom 1H28[^S468] | 100,000 wpm in phase 1[^S470] | Opens into forecast price decline |
| Hwaseong, Giheung | DRAM, logic, R&D | In production | Next-node development | Not reported | KRW 20T Giheung R&D complex by 2030[^S465] |
| Xi'an X1 and X2 | NAND | Converting to V9; tools due Feb 2027 | V9 at 50,000 wpm by Nov 2027 | ~100,000 wpm total, unchanged[^S469] | Annual US license |
| Onyang and Cheonan | HBM packaging | New Onyang line broke ground 12 Nov 2026 | June 2028[^S465] | Not disclosed | KRW 46T over five lines[^S465] |
| Taylor, Texas | Logic, HBM base dies | Cleanroom running, tools going in[^S346] | Operations in 2027[^S270] | Not disclosed | Plan raised to USD 133B[^S466] |

Taylor is not a DRAM fab. It appears here because base dies are part of HBM supply and because the December 2026 plan includes advanced packaging.[^S466] Samsung's reported goal is to raise HBM-dedicated DRAM capacity from 200,000 wpm in 4Q26 to about 300,000 in 2028.[^S468]

## SK hynix

| Site | Product | Status | Next output | Capacity | Capex and risk |
|---|---|---|---|---|---|
| Icheon M14, M16 | DRAM | In production since 2015 and 2021[^S273] | 1c conversion | Not split by fab | Limited floor space |
| Cheongju M15X | HBM, DRAM | Wafers since 1Q26[^S273] | Maximum capacity by end-2026[^S269] | 50,000–80,000 wpm[^S470][^S464] | Main source of 2027 HBM growth |
| Yongin fab 1 | DRAM | Phase 1 due 1Q27 | Phases 2–6 by end-2030[^S273] | 60,000 wpm per cleanroom, six planned[^S464] | KRW 31.0T, building only[^S460] |
| Yongin Y2 | DRAM | Approved Aug 2026 | First cleanroom June 2029 | Not disclosed | KRW 35.2T[^S465] |
| Cheongju M17 | NAND[^S064] | Approved Aug 2026 | First cleanroom Dec 2028 | Not disclosed | KRW 19.1T[^S465] |
| Cheongju P&T7 | HBM packaging | Under construction | First cleanroom end-2027 | Not disclosed | KRW 19.0T incl. tools[^S460] |
| Indiana | HBM packaging | Under construction | First cleanroom 2H28 | Not disclosed | KRW 5.9T; zoning lawsuits[^S273] |
| Wuxi | DRAM | In production | 1a node, EUV steps done in Korea[^S287] | ~200,000 wpm[^S464] | Annual US license |
| Dalian | NAND (Solidigm) | 192-layer; upgrade sought | Not scheduled | ~100,000 wpm[^S287] | License delay ended the New York fab plan[^S471] |

Management intends to double wafer capacity within five years.[^S273] The supplier-facing schedule reported by The Elec reaches about 1 million wpm by 2030–31.[^S464]

## Micron

| Site | Product | Status | Next output | Capex and risk |
|---|---|---|---|---|
| Boise ID1 | DRAM | First tools moved in | First wafers mid-2027[^S271] | Tool lead times |
| Boise ID2 | DRAM | Construction since 2026 | Cleanroom ready late 2028[^S272] | September guidance had said output by then[^S368] |
| Clay, NY | DRAM, up to four fabs | Foundations poured July 2026 | First wafers 2030[^S272] | Two court petitions[^S272] |
| Marcy, NY | HBM and vHBM packaging | Leased cleanroom from 2028 | Own facility ~2031[^S271] | USD 25B |
| Manassas | 1α DDR4, LPDDR5X | DDR4 started 2026[^S272] | LPDDR5X from 2028[^S271] | Apple program |
| Taichung | DRAM, HBM | In production | Node conversion | Most Micron DRAM is made in Taiwan[^S272] |
| Taoyuan Fab 11E | DRAM, HBM | Construction paused, Nov 2026 | Had been due 2028[^S484] | USD 4.5B; profit-sharing dispute |
| Tongluo | DRAM | Bought from PSMC, March 2026 | Shipments mid-2027; second cleanroom started[^S272] | USD 1.8B purchase[^S076] |
| Hiroshima | Advanced DRAM | Ground broken July 2026 | 2H28[^S272] | Node transition support |
| Singapore packaging | HBM | Ahead of plan in September[^S368] | Early 2027[^S272] | Critical for 2027 HBM volume |
| Singapore NAND | NAND | Ground broken Jan 2026 | 2H28[^S272] | USD 24B over ten years[^S167] |
| Sanand, Gujarat | Assembly and test | Commercial shipments 2026[^S272] | Ramping | Back-end only |

A majority of Micron's 2026 DRAM output came from Taiwan.[^S272] The US, Japanese and Singapore projects would reduce that share only from 2028 onward.

## Kioxia And Sandisk

| Site | Status | Next step |
|---|---|---|
| Yokkaichi (Y7) | In production; expansion at existing fab[^S286] | BiCS8 mix rising |
| Kitakami K1, K2 | In production; expansion at K2[^S286] | Fill remaining space first |
| Kitakami K3 | Site preparation | Operations planned in fiscal 2029, phased to demand[^S286] |

Kioxia raised gross capex to about JPY 470 billion for fiscal 2026, from JPY 283.7 billion the year before, mainly for 8th- and 10th-generation equipment, and says calendar 2027 capacity is fully allocated.[^S286] It does not publish wafer capacity. The Yokkaichi and Kitakami joint-venture agreements run to the end of 2034.[^S173]

## China

| Company and site | Product | Status | Capacity | Risk |
|---|---|---|---|---|
| CXMT Hefei, two fabs | DRAM | In production | ~100,000 wpm each[^S287] | No EUV |
| CXMT Beijing | DRAM | In production; second fab in funding talks | ~100,000 wpm[^S287] | Tool controls |
| CXMT Shanghai and new Hefei fab | DRAM | Tools from 2H26, volume 2027 | Could take the total past 600,000 wpm[^S287] | Export Controls Modernization Act |
| YMTC Fab 1 and Fab 2, Wuhan | NAND; LPDDR5 development | In production | ~200,000 wpm combined[^S287] | Entity List |
| YMTC Fab 3, Wuhan | NAND and DRAM | Equipping | 50,000 wpm by 2027, 100,000 at full scale[^S287] | Over half of tools domestic[^S188] |

The Act passed Congress on 21 December 2026 and had not been confirmed as law by the cut-off. It covers immersion DUV, TC bonders and servicing, which would slow Chinese expansions more than it would affect existing foreign-owned fabs.[^S289][^S291]

## Taiwan Specialty Suppliers

- **Nanya** approved up to NT$346.6 billion for Fab 5A in 2026–29. Wafer starts are due in 2H27, with 30,000 wpm in 2028 and 35,900 in 2029; the full plan is 45,000. Its 2026 budget rose to NT$69.7 billion.[^S488]
- **Winbond** is lifting Kaohsiung to 24,000 wpm and plans a Module B fab with production in 2029.[^S463]
- **PSMC** sold Tongluo to Micron and remains a small DRAM supplier, with USD 200 million of own-product DRAM revenue in 3Q26.[^S272][^S274]

## Company Capex

| Company | 2025 | 2026 | 2027 | Notes |
|---|---:|---:|---:|---|
| Samsung, DS division | KRW 47.5T | KRW 76.8T guided | Not guided | Includes foundry; group total KRW 84.4T[^S270][^S346] |
| Samsung, DRAM only | ~USD 20B, derived | ~USD 30B | +32% | BofA estimate[^S489] |
| SK hynix | KRW 30.2T | Upper-KRW 40T guided | "Significant" increase | KRW 31.2T spent by September[^S478][^S345] |
| Micron, fiscal years | USD 13.8B | USD 27.4B | ~USD 24B in 1H, more in 2H | Net of incentives[^S368][^S272] |
| Kioxia, fiscal years | JPY 283.7B | JPY 470B guided | Not guided | Gross[^S286] |
| Nanya | Not listed | up to NT$69.7B | Part of NT$346.6B plan | Board approval[^S488] |

Industry totals point the same way. SEMI expects DRAM equipment sales of USD 46.1 billion in 2026 and USD 78.8 billion in 2028, and NAND equipment of USD 16.6 billion and USD 20.8 billion.[^S280] TrendForce puts 2027 NAND capex at USD 29.9 billion, up 26.7%.[^S293] These series are not additive: company figures include buildings, while SEMI counts tools.

## Timeline Of New Output

| Window | What becomes available | Effect on supply |
|---|---|---|
| 2026 | M15X; node conversion; OSAT and existing packaging lines | HBM4 volume; little new conventional DRAM |
| 2027 | P4 phase 3, Yongin phase 1, ID1, Tongluo, CXMT Shanghai, YMTC Fab 3, Nanya 5A | First new wafers, weighted to 2H27 |
| 2028 | P4 phase 4, P5, Hiroshima, Singapore NAND, Onyang, Indiana, M17 at year-end | Largest single-year step |
| 2029 | Y2, ID2 output, K3, Winbond Module B | Second DRAM wave |
| 2030 and later | Clay, remaining Yongin phases, Marcy, undated Korean south-west fabs[^S470] | Depends on demand visible by 2028 |

## Bottlenecks

**Cleanroom.** New-fab construction has stretched from about 18 months to more than three years, according to KB Securities.[^S489] This is why suppliers are building shells early and buying existing sites such as Tongluo.

**EUV.** SK hynix disclosed a KRW 11.95 trillion order for delivery by the end of 2027, and lead times are reported to have doubled.[^S486] Micron prepaid ASML for capacity through the end of the decade.[^S271] 1c, 1γ and 1δ ramps draw on the same pool as leading-edge logic.

**Back-end tools.** Order backlogs for bonders and related equipment are reported at two to three years.[^S486] Eight-high HBM4E increases the number of stacks for a given number of bits, which raises bonder and test demand.

**Helium.** Qatar supplied about 30% of world helium before the 2026 conflict stopped output at Ras Laffan, and two-thirds of South Korea's helium imports came from Qatar in 2025.[^S223] Liquid helium can be stored for only about six weeks, so diversification of suppliers matters more than stockpiles.[^S223]

**Labor.** Samsung settled hours before a planned strike in May 2026.[^S487] Micron's Taoyuan pause shows that profit-sharing disputes can now delay capacity.[^S484]

**HBM trade ratio.** Micron puts the wafer cost of an HBM4E bit at about four times that of standard DRAM, rising above five for HBM5.[^S271] Rising HBM mix absorbs new wafers before they reach the conventional market.

## What The Supply Wave Means For 2028 And Beyond

Suppliers and forecasters now disagree openly. SK hynix expects demand to exceed supply through 2030.[^S269] Micron sees DRAM tighter in 2027 and 2028 than in 2026.[^S271] TrendForce's base case has contract prices flat in 2H27 and falling in every DRAM category from 1Q28, with a bear case that starts in 4Q27.[^S294] It expects NAND to turn first, with prices falling from 1Q27.[^S293]

Three points help reconcile the views.

1. **Phasing.** SK hynix and Samsung both say they will finish shells early and install tools in line with demand.[^S345][^S346] Announced floor space is an upper limit on supply, and the tool order is the signal to watch.
2. **Contracts.** More than half of SK hynix's 2027–28 capacity is under long-term agreements.[^S269] Contracted volume protects utilization. It does not protect prices above the agreed floor.
3. **HBM absorption.** If HBM keeps growing faster than conventional DRAM, higher trade ratios soak up wafers. If accelerator demand slows, the same wafers return to DDR5 at the ratio of three or four conventional bits for each HBM bit given up. Micron lists that shift as a risk in its 10-Q.[^S272]

The most exposed period is 2H28 to 2029, when P5, Hiroshima, ID2, M17 and Y2 overlap with Chinese additions. An investor who needs one early indicator should compare quarterly tool move-in at P4, Yongin and ID1 with contract coverage for 2028. If tools move faster than signed volume, the risk of oversupply rises well before spot prices show it.

## Update Rules

- Change a milestone only on a company filing, results call or named press report, and keep the previous date when it slips.
- Record cleanroom opening, first wafer and meaningful output as separate events.
- Do not add up wpm figures from different publishers.
- Share data belong in the [market share tracker](06-market-share-tracker.md); equipment demand is covered in [07-semicap-ecosystem](../07-semicap-ecosystem/03-testing-equipment.md).

## Sources

[^S064]: SK hynix to invest $712.5 billion in South Korean operations, Tom's Hardware, published 2026-07-02, https://www.tomshardware.com/pc-components/dram/sk-hynix-to-invest-usd712-5-billion-in-south-korean-operations-cheongju-nand-expansion-yongin-semiconductor-cluster-for-dram-detailed
[^S167]: Micron starts building new 3D NAND fab in Singapore, Tom's Hardware, published 2026-01-28, https://www.tomshardware.com/pc-components/ssds/micron-starts-building-new-3d-nand-fab-in-singapore-fab-10b-promises-to-more-than-double-the-companys-local-flash-production-capacity
[^S076]: Micron signs deal to acquire PSMC Tongluo foundry, PC Gamer, published 2026-01-19, https://www.pcgamer.com/hardware/memory/micron-signs-a-deal-to-acquire-a-chip-foundry-in-taiwan-for-usd1-8-billion-though-it-wont-make-a-dent-in-the-memory-supply-crisis-until-2027-at-the-earliest/
[^S173]: Regarding Extension of Yokkaichi Joint Venture Agreement, Kioxia Holdings, published 2026-01-30, https://ssl4.eir-parts.net/doc/285A/tdnet/2745765/00.pdf
[^S188]: China's premier memory-maker YMTC plans two additional Wuhan fabs using homegrown chipmaking tools, Tom's Hardware, published 2026-05, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/semiconductors/ymtc-planms-two-additional-wuhan-fabs
[^S223]: Air Liquide opens Taiwan factory as helium shortage tightens around chip makers, Tom's Hardware, published 2026-04, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/semiconductors/air-liquide-opens-taiwan-factory-as-helium-shortage-tightens-around-chip-makers
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S270]: Samsung Electronics Announces Third Quarter 2026 Results, Samsung Global Newsroom, published 2026-10-29, https://news.samsung.com/global/samsung-electronics-announces-third-quarter-2026-results
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S272]: Micron Technology Form 10-Q for the quarter ended December 3, 2026, U.S. SEC, dated 2026-12-17, https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000044/mu-20261203.htm
[^S273]: SK hynix draft registration statement (Form DRS/A), U.S. SEC, submitted 2026-06-11, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526266801/filename1.htm
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S280]: SEMI Forecasts 35.1% Growth in Global Chip Equipment Market This Year, DRAM Tools Up 65%, The Elec, published 2026-12-16, https://www.thelec.net/news/articleView.html?idxno=16486
[^S286]: Kioxia Holdings FY2026 Q2 results presentation, Kioxia, published 2026-10-30, https://ssl4.eir-parts.net/doc/285A/ir_material_for_fiscal_ym4/216829/00.pdf
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S289]: The Export Controls Modernization Act Passes Congress, Baker McKenzie, published 2026-12-24, https://sanctionsnews.bakermckenzie.com/the-export-controls-modernization-act-passes-congress-tighter-ai-chip-controls-chip-security-requirements-and-more/
[^S291]: US Senate Passes Tighter Chip Equipment Export Controls on China, The Elec, published 2026-12-22, https://www.thelec.net/news/articleView.html?idxno=16622
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S460]: SK hynix Inc. prospectus (Form 424B4), U.S. SEC, dated 2026-07-09, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526299963/d32785d424b4.htm
[^S345]: SK hynix Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-28, https://www.fool.com/earnings/call-transcripts/2026/10/28/sk-hynix-skhy-q3-2026-earnings-call-transcript/
[^S346]: Samsung Electronics Q3 2026 Earnings Call Transcript, ROIC AI, published 2026-10-29, https://www.roic.ai/quote/KRX-005930/transcripts/2026-year/3-quarter
[^S463]: Winbond Says Customers Seek LTAs Through 2030; Adata Expects Even Tighter DRAM Supply in 2027, TrendForce News, published 2026-08-07, https://www.trendforce.com/news/2026/08/07/news-winbond-says-customers-seek-ltas-through-2030-adata-expects-even-tighter-dram-supply-in-2027/
[^S464]: SK hynix Plans to Double DRAM Wafer Capacity by 2030-2031, The Elec, published 2026-06-05, https://www.thelec.net/news/articleView.html?idxno=11059
[^S465]: AI bust? Korea presses on with chip republic despite Huang setback, Aju Press, published 2026-11-13, https://www.ajupress.com/view/20261113111917578
[^S466]: Samsung Electronics raises Texas chip investment to 180 trillion won, The Kyunghyang Shinmun, published 2026-12-17, https://www.khan.co.kr/en/article/202612171728027/
[^S467]: Samsung's slow start in the HBM race may pay off, Aju Press, published 2026-12-22, https://www.ajupress.com/view/20261222162622116
[^S468]: Samsung Pulls HBM4E Launch Forward by Three Months, Eyes 43% Share in 2027, Seoul Economic Daily, published 2026-12-14, https://en.sedaily.com/business/2026/12/14/samsung-pulls-hbm4e-launch-forward-by-three-months-to
[^S469]: Samsung Reportedly to Complete Xi'an Fab Upgrade for V9 NAND by Late 2027 amid Rising AI SSD Demand, TrendForce News, published 2026-11-24, https://www.trendforce.com/news/2026/11/24/news-samsung-reportedly-to-complete-xian-fab-upgrade-for-v9-nand-by-late-2027-amid-rising-ai-ssd-demand/
[^S470]: Samsung, SK chip investment timelines leave room for adjustment, The Korea Times, published 2026-06-30, https://www.koreatimes.co.kr/business/companies/20260630/samsung-sk-chip-investment-timelines-leave-room-for-adjustment
[^S471]: Solidigm cancels planned $45bn memory chip fab in Marcy New York, DatacenterDynamics, published 2026-12, exact day not listed on page, https://www.datacenterdynamics.com/en/news/solidigm-cancels-planned-45bn-memory-chip-fab-in-marcy-new-york/
[^S476]: Perennial No. 3 bets big on US chip revival to close gap with Samsung, SK hynix, The Herald Business, published 2026-12-02, https://biz.heraldcorp.com/article/10956983
[^S478]: Six in 10 SK hynix sales dollars came from U.S. in 2026, Aju Press, published 2026-11-16, https://www.ajupress.com/view/20261116195120572
[^S368]: Micron FQ4 2026 Financial Results presentation, Micron Technology, published 2026-09-30, https://s25.q4cdn.com/621799436/files/doc_financials/2026/q4/Q4-26-Earnings-Deck.pdf
[^S482]: Micron Reportedly to Add 60K HBM Wafers/M, Reaching 100K by Year-End, TrendForce News, published 2026-09-04, https://www.trendforce.com/news/2026/09/04/news-micron-reportedly-to-add-60k-hbm-wafersm-reaching-100k-by-year-end-to-narrow-gap-with-samsung-sk-hynix/
[^S484]: Ongoing labor dispute sees Micron pause construction at its $4.5bn memory fab in Taoyuan Taiwan, DatacenterDynamics, published 2026-11-06, https://www.datacenterdynamics.com/en/news/ongoing-labor-dispute-sees-micron-pause-construction-at-its-45bn-memory-fab-in-taoyuan-taiwan-report/
[^S485]: CXMT, YMTC Ramp Memory Capacity, but China's AI, Cloud Boom Could Soak Up New Supply Through 2027, TrendForce News, published 2026-09-24, https://www.trendforce.com/news/2026/09/24/news-cxmt-ymtc-ramp-memory-capacity-but-chinas-ai-cloud-boom-could-soak-up-new-supply-through-2027/
[^S486]: Samsung, SK hynix Reportedly Race for ASML EUV Amid 2027–2028 Shortages, TrendForce News, published 2026-11-10, https://www.trendforce.com/news/2026/11/10/news-samsung-sk-hynix-reportedly-race-for-asml-euv-amid-2027-2028-shortages-orders-worth-up-to-krw-20t-each/
[^S487]: Samsung chip workers vote to accept $340,000 average bonus, ending months-long strike threat, Tom's Hardware, published 2026-05-27, https://www.tomshardware.com/tech-industry/samsung-chip-workers-vote-to-accept-340000-average-bonus-ending-months-long-strike-threat
[^S488]: Nanya Tech Unveils Up to US$10.7B Fab 5A Investment Plan Through 2029; Targets 10nm-Class DRAM with EUV, TrendForce News, published 2026-08-06, https://www.trendforce.com/news/2026/08/06/news-nanya-unveils-up-to-us10-7b-fab-5a-investment-plan-through-2029-targets-10nm-class-dram-with-euv/
[^S489]: Samsung's DRAM investment to nearly triple as production gains lag, The Korea Herald, published 2026-12-02, https://www.koreaherald.com/article/10956800
