# Kioxia, Sandisk, And WD Profile: NAND Joint Venture Scale, AI Storage, And Post-Spin Valuation

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- Kioxia earned JPY 1,988.3 billion of non-GAAP operating profit on JPY 2,480.0 billion of revenue in July–September 2026, an 80% margin. One quarter's revenue exceeded the whole of FY2025.[^S286]
- Sandisk reported $11.03 billion of revenue and an 85.1% non-GAAP gross margin for the quarter ended 2 October 2026, with datacenter revenue up 61% sequentially to about $4.8 billion.[^S285][^S402]
- Together the joint-venture partners took about 26% of TrendForce's 3Q26 NAND revenue ranking, close to Samsung's 27.9%.[^S276]
- Ownership has changed. Bain has exited Kioxia, Toshiba is selling down, and SK hynix is converting bonds into an indirect stake of about 14%, the largest single holding.[^S429][^S424]
- Kioxia plans to buy back up to 25% of its shares by March 2027 and has submitted a draft registration for a U.S. listing. Completing the buyback without reissuing shares would lift the SK hynix vehicle to about 19%, above a 15% cap that applies until 2028 unless Kioxia consents.[^S425][^S428]
- Demand is contracted, but prices are turning. Kioxia's 2027 output is sold out and Sandisk has two-thirds of FY2028 bits under agreement, while TrendForce expects NAND contract prices to fall from 1Q27.[^S286][^S427][^S419]

Kioxia and Sandisk are the most important NAND partnership in the AI storage cycle. They do not make HBM or DRAM. They supply the flash layer beneath it, which holds training checkpoints, retrieval corpora, vector stores, persistent key-value cache and AI data lakes. WD, once Sandisk's parent, now sells hard disk drives only and serves the colder layer below flash. The pace of the upcycle is clear from Kioxia's accounts: revenue for the fiscal year ended March 2026 was JPY 2.3376 trillion, and the September 2026 quarter alone brought in JPY 2.4800 trillion.[^S172][^S286]

![Kioxia BiCS FLASH generation 9 product image](https://www.kioxia.com/content/dam/kioxia/shared/business/memory/bics/img/bics_img_026.jpg)

![Kioxia LC9 high-capacity enterprise SSD](https://www.kioxia.com/content/dam/kioxia/shared/business/ssd/enterprise-ssd/img/lc9_img_001.png)

![Kioxia CM9-V enterprise SSD](https://www.kioxia.com/content/dam/kioxia/shared/business/ssd/enterprise-ssd/img/cm9_img_001.png)

![Kioxia Yokkaichi Plant](https://www.kioxia.com/content/dam/kioxia/en-jp/about/yokkaichi/img/yokkaichi_hero_001_en_pc.png)

![Kioxia Kitakami Plant](https://www.kioxia.com/content/dam/kioxia/en-jp/about/kitakami/img/kitakami_hero_001_en_pc.png)

[BiCS FLASH 3D Flash Memory Migration Strategy](https://www.youtube-nocookie.com/embed/X_7xYCP6hGs?autoplay=0&enablejsapi=1&mute=1) - Official Kioxia product video explaining why BiCS generations are being split across density and performance paths.

[Connected Factory: through technology and people](https://www.youtube-nocookie.com/embed/EaC62LUZ7nM?autoplay=0&enablejsapi=1&mute=1) - Official Yokkaichi Plant video describing Kioxia's AI-enabled smart-factory operation.

[KIOXIA Iwate Corporation introduction movie](https://www.youtube-nocookie.com/embed/f_Go7qZEbRg?autoplay=0&enablejsapi=1&mute=1) - Official Kitakami Plant video for the Iwate manufacturing base.

```mermaid
flowchart TB
    AI["AI data growth"] --> eSSD["Enterprise SSD demand"]
    AI --> HDDd["Nearline HDD demand"]
    eSSD --> Kioxia["Kioxia<br/>process R&D, fabs, SSDs"]
    eSSD --> Sandisk["Sandisk<br/>SSDs, controllers, contracts"]
    Kioxia --> JV["Joint ventures to end-2034"]
    Sandisk --> JV
    JV --> Y7["Yokkaichi, incl. Fab7"]
    JV --> K2["Kitakami Fab1 and Fab2"]
    K2 -. "site preparation" .-> K3["Kitakami Fab3<br/>operations FY2029"]
    HYNIX["SK hynix<br/>about 14% indirect"] --> Kioxia
    TOSH["Toshiba<br/>about 10%, selling"] --> Kioxia
    Sandisk --> HBF["HBF with SK hynix<br/>samples CY2027"]
    HDDd --> WD["WD<br/>HDD only since 2025"]
```

## Strategic Position

The Kioxia-Sandisk complex is best understood as a two-company NAND platform. Kioxia owns the Japanese manufacturing and process-development center of gravity. Sandisk owns a U.S.-listed flash business with its own SSDs, controllers, consumer brands and customer contracts. In January 2026 they extended the Yokkaichi joint venture from the end of 2029 to 31 December 2034, matching the Kitakami agreement. Sandisk agreed to pay Kioxia $1.165 billion between 2026 and 2029, rising from $175 million in April 2026 to $300 million in December 2029.[^S173]

That agreement is the anchor of the profile. It gives Kioxia visibility on fab loading and gives Sandisk long-term access to wafers. It also settled a question that had hung over the industry since the Western Digital separation, namely whether the partnership would be merged, reshaped or weakened.

Scale is the result. TrendForce ranks Kioxia third in 3Q26 with a 15% revenue share after growth of 40% in the quarter, and Sandisk fifth with 11.0%.[^S276] Growth has come from price and mix. Counterpoint puts year-on-year bit growth at only 4.1% for Kioxia and 8.7% for Sandisk, against 49.8% for YMTC, which passed Kioxia in bit shipments.[^S302]

## Ownership And Capital Structure

Kioxia's register has been rebuilt within a year.

| Holder | Position | Direction |
|---|---|---|
| SK hynix, through BCPE Pangea Cayman2 (SPC2) | 14.19% held by the vehicle in August 2026.[^S428] | Announced on 20 November that it would convert JPY 129 billion of bonds into SPC2 shares and buy 1,001 SPC2 shares from Bain. It says it will not add to or sell the stake or seek a management role.[^S424] |
| Toshiba | 10.46% in early November 2026, down from 14.12% in August.[^S424][^S428] | Selling in steps |
| Bain Capital | Said in July 2026 that it no longer had a stake.[^S429] | Exited |
| Public float | The remainder | Growing in weight; a U.S. listing is planned.[^S425] |

The SK hynix position needs a precise description. It was built in 2018 in two parts. SK hynix sold out of the first vehicle, SPC1, by June 2026 and is returning most of the gain through special dividends.[^S424] The second part, the SPC2 bonds, is the strategic stake. As part of the 2018 deal SK hynix agreed to hold no more than 15% of Kioxia's voting rights until 2028 unless Kioxia agrees to more, and Kioxia lists the relationship as a possible conflict of interest.[^S428]

The buyback puts that cap in play. Kioxia said on 4 December that it would repurchase about 400 million shares, up to 25% of those outstanding, for as much as JPY 2.2 trillion between 21 December 2026 and 31 March 2027.[^S425] If the program were completed and the shares were not reissued, a 14.19% holding would become about 19% without any purchase. Kioxia would then have to consent, SK hynix would have to sell or limit its votes, or new shares would have to be issued. The planned U.S. offering of depositary shares, for which Kioxia submitted a draft Form F-1, is one way to reissue them.[^S425]

This was the second buyback of the year after JPY 800 billion in August. Kioxia ended September with net cash of JPY 812.7 billion and a policy of returning all excess cash over the medium to long term.[^S286] The share price tells the other side: on 7 December it was more than 70% below its June peak.[^S425]

Sandisk has no controlling holder. It bought back $5.0 billion of stock in the September quarter, held $5.1 billion of cash and no debt, and split its shares eight for one in November.[^S285][^S402] It also booked a $513 million gain on equity securities, mainly from its investment in the DRAM maker Nanya.[^S402]

## Product Portfolio

| Platform | Owner | Status, December 2026 | Strategic read-through |
|---|---|---|---|
| BiCS FLASH generation 8 | JV | Volume node; Kioxia targets over 80% of output by March 2027.[^S286] | CBA and OPS architecture in TLC and 2Tb QLC |
| BiCS FLASH generation 9 | JV | Performance path. Sandisk's BiCS9 QLC joins a BiCS8 array to a BiCS10 CMOS wafer.[^S427] | Faster interface without a new memory stack |
| BiCS FLASH generation 10 | JV | 332 layers; 1Tb TLC sampling since July 2026; 2Tb QLC announced August.[^S423][^S402] | 59–60% higher bit density than generation 8.[^S423][^S427] |
| LC9 enterprise SSD | Kioxia | 245.76TB version in mass production.[^S422][^S416] | QLC capacity for data lakes and vector stores |
| CM10 enterprise SSD | Kioxia | PCIe 6.0, BiCS10 TLC, sampling since July.[^S416] | KV cache and GPU-local storage |
| CM9-V enterprise SSD | Kioxia | PCIe 5.0 mixed-use; up to 3.4 million read IOPS.[^S176] | Current TLC workhorse |
| GP series with XL-FLASH | Kioxia | GP1 shown at 10 million IOPS; GP2 above 18 million, samples by end-2027.[^S416] | GPU memory extension under NVIDIA Storage-Next |
| Data-center SSDs (TLC, QLC) | Sandisk | QLC in revenue since mid-2026; 128TB and 256TB models announced.[^S402][^S416] | Main driver of datacenter growth |
| High Bandwidth Flash | Sandisk with SK hynix | First die taped out; samples in CY2027; outside the financial model.[^S402] | Option on 2028 and later |
| Nearline HDD | WD | ePMR up to 40TB ramping; HAMR volume in 1H 2027.[^S420] | Cold-data complement to flash |

Kioxia's current generation-8 QLC packs 32 dies of 2Tb into one package, which gives 8TB per package and makes the 245TB drive possible.[^S422] The two partners share silicon but compete in drives, and both owe their recent enterprise growth to North American cloud demand.[^S417]

## Manufacturing Footprint

Kioxia's manufacturing center is Japan. Yokkaichi covers 694,000 square meters and added Fab7 in fall 2022.[^S177] Kitakami, in Iwate, started Fab1 in 2020 and Fab2 in September 2025.[^S178] BiCS10 production is planned at Kitakami Fab2.[^S423]

Expansion follows a clear order. Kioxia will first fill the remaining space in Yokkaichi Fab7 and Kitakami Fab2. It is preparing the site for a third Kitakami fab with operations planned for FY2029, phased to market demand.[^S286] Meaningful new cleanroom output is therefore years away, and near-term bit growth comes from moving wafers to newer generations.

Capital spending has risen from a low base. Kioxia plans about JPY 470 billion a year on average for FY2026–FY2028, up from JPY 283.7 billion in FY2025, and expects to spend JPY 470 billion this year.[^S422][^S286] That is under a fifth of one quarter's revenue at the September run-rate. Sandisk spent $378 million, or 3.4% of revenue, and expects a mid-single-digit percentage for the year.[^S402] Neither is chasing volume. Kioxia expects its 2027 bit growth to match the market, and Sandisk has kept to a mid-to-high-teens rate and said it would not speed up node transitions.[^S286][^S402]

SSD assembly is moving in-house. In December 2026 Kioxia agreed to buy the enterprise SSD manufacturing business of Toshiba's Philippine subsidiary, which already assembles its data-center drives. Closing is expected in November 2027 and Nikkei estimates the price at JPY 30 billion or more. The purchase adds control of a known bottleneck but no flash output.[^S426]

The structure differs from Micron's or Samsung's. Capex timing, wafer allocation and node choice need agreement between two listed companies with different shareholders, tax positions and customer lists. The arrangement has survived several cycles, but it slows any sudden change of plan.

## Financial And Contract Model

```mermaid
xychart-beta
    title "Kioxia quarterly revenue (JPY billion)"
    x-axis ["Jun-25", "Sep-25", "Dec-25", "Mar-26", "Jun-26", "Sep-26", "Dec-26 guide"]
    y-axis "JPY billion" 0 --> 2600
    bar [342.8, 448.3, 543.6, 1002.9, 1767.1, 2480.0, 2500.0]
```

Kioxia's revenue rose 5.5 times in a year while its bit shipments rose about 4%, so price and mix did nearly all the work.[^S286][^S302] In the September quarter alone, blended selling prices rose by a mid-20s percentage and bits by a low-teens percentage. SSD and storage brought in JPY 1,616.0 billion, or 65% of revenue, with data-center and enterprise customers in the mid-60% range of that. Smart devices added JPY 788.9 billion.[^S286]

The December-quarter guide is the first sign of a plateau: revenue of JPY 2,500.0 billion and operating profit of JPY 2,000.0 billion, each up about 1%, after absorbing a currency effect of JPY 55 billion.[^S286]

| Measure | Kioxia, Jul–Sep 2026.[^S286] | Sandisk, quarter to 2 Oct 2026.[^S285][^S402] |
|---|---|---|
| Revenue | JPY 2,480.0bn, +40% QoQ | $11.031bn, +23% QoQ |
| Gross margin (non-GAAP) | 84%, before R&D | 85.1% |
| Operating margin (non-GAAP) | 80% | 80.4% |
| Free cash flow | JPY 1,438.0bn | $5.7bn adjusted |
| Next-quarter guide | JPY 2,500.0bn revenue | $12.2–12.6bn revenue |
| Contract cover | CY2027 sold out; CY2028 well over 50% of volume | About 50% of FY2027 bits, two-thirds of FY2028 |

Sandisk has come further in a shorter time. Revenue was $5.95 billion in the March 2026 quarter and $8.97 billion in the June quarter.[^S179][^S285] In the September quarter 60% of growth came from volume and 40% from price, the reverse of Kioxia's pattern, as Sandisk moved supply toward data centers. Datacenter reached $4.8 billion and Edge $5.8 billion, while Consumer fell 29% to $397 million because buyers balked at higher prices.[^S402]

The commercial model has changed most. Sandisk's New Business Model (NBM) agreements combine committed volumes, minimum financial guarantees and structured pricing. Eight customers have signed, including three U.S. hyperscalers.[^S427][^S403] Management says the pipeline exceeds its supply through the end of the decade.[^S402] Its framework for FY2028–FY2030 assumes revenue growth in the mid-to-high teens and gross margin of about 80%.[^S427] Kioxia is making the same shift, from one-year to multi-year agreements.[^S422]

These contracts are untested in a falling market. They define volume and guarantees, but the companies have not disclosed how far prices can move within them or what a customer pays to leave.

## AI Storage Thesis

HBM sets how fast an accelerator can compute. NAND sets how much context, data and history can be kept near it. The thesis is that inference has moved flash from passive storage into the working path. TrendForce attributes 3Q26 NAND growth to KV cache and retrieval databases that need fast TLC and high-capacity QLC drives.[^S276]

The two partners have placed different bets on the same shift. Kioxia maps three product lines to three jobs: TLC drives for NVIDIA's CMX context tier, XL-FLASH drives for GPU memory extension and vector search, and QLC drives for generated data.[^S422] In November it demonstrated 1.1PB of flash readable by GPUs in a GB200 NVL72 rack with NVIDIA.[^S416] Sandisk is pushing further up the hierarchy with HBF, and expects KV cache to reach about one-third of AI data-center flash by the end of the decade.[^S402]

Share gains support the thesis. In enterprise SSDs Kioxia ranked fourth with 11% and Sandisk fifth with 8% in 3Q26, growing 42% and 61% in the quarter.[^S417] The two still under-index: their combined share of enterprise SSDs is 19%, against about 26% of all NAND.[^S276] Closing that gap is Sandisk's stated aim for 2027.[^S402] The tier is analyzed in [04-ai-storage-kv-cache-essd.md](../04-hbf-emerging-tech/04-ai-storage-kv-cache-essd.md).

## Technology Roadmap

Kioxia's dual-axis strategy treats layer count as one lever among several. The capacity axis runs from generation 8 to 10 and 11 and adds layers and lateral shrink. The performance axis runs through generation 9 and its successor, which attach newer CMOS to an existing cell stack.[^S422] CBA makes this possible, because the logic wafer and the cell wafer are built separately and then bonded.

Generation 10 stops at 332 layers while Samsung and Micron move past 400.[^S408][^S271] Kioxia argues that more layers raise capital cost, process steps and power, and thin the cells enough to hurt retention.[^S422] The measured gains over generation 8 are 59% more bit density, a 33% faster interface at 4.8 Gb/s, and 18% and 30% better write and read power efficiency.[^S423] The TLC die has sampled since July and Kioxia's capital spending already covers generation-10 equipment.[^S286] Neither company has given a volume date in the sources used here.

Old technology is leaving. Kioxia took last orders for 2D NAND and third-generation BiCS until 30 September 2026, with final shipments by the end of 2028.[^S006] The freed resources matter while cleanroom space is short.

HBF is the furthest step. Sandisk has taped out a memory die. Kioxia said in March that HBF was under investigation and voiced concern about cost.[^S409] Because the partners use the same silicon, a decision by one shapes the options of the other.

## Competitive Positioning

Against **Samsung and Micron**, the partners lack DRAM and HBM. That costs them the highest-value profit pool, but in NAND their margins now match. The weakness will show in a downturn, when integrated rivals can lean on DRAM.

Against **SK hynix and Solidigm**, the comparison is direct and awkward. SK hynix competes with Kioxia in enterprise SSDs, partners with Sandisk on HBF and is becoming Kioxia's largest indirect shareholder. Solidigm's high-capacity QLC drives helped the group grow eSSD revenue 56% in the quarter.[^S417] SK hynix also plans 375-layer enterprise SSDs in early 2027.[^S284]

Against **YMTC**, the issue is volume. YMTC has passed both partners in bits and is adding a third fab.[^S302][^S287] It sells mainly to Chinese consumer markets today, and Counterpoint expects server products to approach 39% of its revenue by 2028.[^S288] The partners' defense is qualification at U.S. cloud companies, where YMTC faces U.S. restrictions.

**WD** is now a complement. It reported $4.4 billion of revenue for the quarter to 2 October 2026, with a 58.1% gross margin, 88% of sales to cloud customers and 248 exabytes shipped. Price per terabyte rose 28% in a year, and WD guides to $5.0–5.2 billion next quarter.[^S420] HDD scarcity helps QLC sellers today. A successful HAMR ramp in 2027 would work against them.

## Operational Risk

**Cycle.** TrendForce forecasts NAND contract prices down 0–5% in 1Q27, with every category falling from 2Q27, as supply grows 25–30% and Chinese cloud companies cut enterprise SSD orders.[^S419] The 512Gb TLC wafer spot price fell from $22 to $9.24 by 21 December.[^S292] A pure NAND company at an 80% operating margin has the most to lose from a normal downcycle.

**Customer concentration.** Contract growth ties both companies to a few U.S. cloud buyers. A change in their capital plans would reach Yokkaichi quickly.

**Governance.** An SK hynix stake above 15%, a large buyback and a U.S. listing are being handled at once. Japan's interest in semiconductor sovereignty makes each a political question as well as a corporate one.

**Joint-venture coordination.** Agreements run through 2034, but Sandisk's firm commitments to customers depend on Kioxia delivering capacity and nodes on time.[^S173]

**Intellectual property.** MonolithIC 3D filed a U.S. trade complaint in February 2026 against SK hynix and Kioxia over DRAM and NAND patents. The International Trade Commission opened an investigation in March, and an exclusion order is among the remedies sought.[^S273]

**Product mix.** QLC suits read-heavy storage and has limited write endurance. If KV cache proves more write-heavy than customers plan for, demand shifts toward TLC and SLC, which use more wafers per bit.[^S407]

## Semicap Read-Through

BiCS generations 8 to 10 rely on high-aspect-ratio etch, staircase formation, deposition, metrology and wafer-to-wafer bonding for CBA.[^S174] Spending in the September quarter went mainly to equipment for generations 8 and 10.[^S286] The pattern is conversion and in-fill until Kitakami Fab3, so bonding, etch and deposition upgrades benefit ahead of new-fab infrastructure.

The low capital intensity cuts both ways. Kioxia's JPY 470 billion plan is large for the company and small for the industry, which TrendForce expects to spend $29.9 billion on NAND in 2027.[^S422][^S419] If prices fall as forecast, conversion spending is likely to hold and Fab3 is the item most exposed to delay.

## KPI Dashboard

| KPI | Latest reading | Watchpoint |
|---|---|---|
| Kioxia December-quarter result | Guide: JPY 2,500.0bn revenue, JPY 2,000.0bn operating profit.[^S286] | Whether March-quarter guidance shows the first decline |
| Sandisk Datacenter revenue | $4.8bn, +61% QoQ.[^S402] | Growth after the 4Q26 slowdown TrendForce expects.[^S417] |
| Contract cover | Sandisk two-thirds of FY2028; Kioxia well over half of CY2028.[^S427][^S286] | New signings, renegotiations, disclosed guarantees |
| BiCS8 share and BiCS10 ramp | Over 80% by March 2027; TLC sampling.[^S286][^S423] | First BiCS10 revenue and Fab2 output |
| SK hynix voting share | About 14%.[^S428] | Kioxia's consent, or steps to stay below 15% |
| U.S. listing | Draft Form F-1 submitted.[^S425] | Public filing, size, use of repurchased shares |
| HBF | Die in fabrication.[^S402] | Samples in CY2027 and a named customer |
| WD price per terabyte | +28% YoY.[^S420] | HAMR qualification in 1Q 2027 |

## Investment Debate

The bull case is that AI has turned NAND into contracted infrastructure. Kioxia and Sandisk have a leading bonded-NAND architecture, a joint venture secured to 2034, low capital intensity, net cash, and customers committed into 2028 and beyond. They return almost all free cash to shareholders. Enterprise share is still below their NAND share, so mix can improve even if prices soften.[^S417][^S276]

The bear case is that NAND remains cyclical and the cycle has turned. Spot prices have more than halved, contract declines are forecast from 1Q27, supply is set to grow faster than demand and YMTC is adding capacity.[^S292][^S419] Margins of 80% leave a long way to fall. Contracts may slow the decline without preventing it, and equity markets have already marked Kioxia down sharply.[^S425]

The evidence that would settle the debate is close. If the March and June 2027 quarters show enterprise prices holding under contract while consumer prices fall, the structural case gains credibility. If contract customers defer volumes or renegotiate, September 2026 will look like the peak.

For this database, Kioxia, Sandisk and WD are the storage counterpart to the DRAM and HBM profiles. Kioxia and Sandisk define the flash layer, and WD defines the disk layer beneath it. Investors can now value each separately, which was not possible before the 2025 separation.[^S179]

## Sources

[^S172]: Consolidated Financial Results for the Fiscal Year Ended March 31, 2026, Kioxia Holdings, published 2026-05-15, https://ssl4.eir-parts.net/doc/285A/tdnet/2815628/00.pdf
[^S173]: Regarding Extension of Yokkaichi Joint Venture Agreement, Kioxia Holdings, published 2026-01-30, https://ssl4.eir-parts.net/doc/285A/tdnet/2745765/00.pdf
[^S174]: 3D Flash Memory BiCS FLASH product page, Kioxia, accessed 2026-07-06, no stable page publish date listed, https://www.kioxia.com/en-jp/business/memory/bics.html
[^S176]: CM9-V Series enterprise SSD product page, Kioxia, accessed 2026-07-06, no stable page publish date listed, https://www.kioxia.com/en-jp/business/ssd/enterprise-ssd/cm9-v.html
[^S177]: Yokkaichi Plant page, Kioxia, Accessed 2026-07-06, no stable page publish date listed, https://www.kioxia.com/en-jp/about/yokkaichi.html
[^S178]: Kitakami Plant page, Kioxia, Accessed 2026-07-06, no stable page publish date listed, https://www.kioxia.com/en-jp/about/kitakami.html
[^S179]: Sandisk Reports Fiscal Third Quarter 2026 Financial Results, Sandisk Investor Relations, published 2026-04-30, https://investor.sandisk.com/news-releases/news-release-details/sandisk-reports-fiscal-third-quarter-2026-financial-results
[^S006]: Kioxia discontinues 2D NAND products, Tom's Hardware, published 2026-03-31, https://www.tomshardware.com/pc-components/ssds/kioxia-discontinues-2d-nand-products-last-shipments-to-be-made-in-2028-1980s-planar-nand-memory-reaches-end-of-life
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S273]: SK hynix draft registration statement (Form DRS/A), U.S. SEC, submitted 2026-06-11, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526266801/filename1.htm
[^S276]: Global Top Five NAND Flash Suppliers' Combined Revenue Rose by 25.2% QoQ in 3Q26, TrendForce, published 2026-12-02, https://www.trendforce.com/presscenter/news/20261202-13336.html
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
[^S285]: Sandisk Reports Fiscal First Quarter 2027 Financial Results, Sandisk via Business Wire/Yahoo Finance, published 2026-10-29, https://finance.yahoo.com/markets/stocks/articles/sandisk-reports-fiscal-first-quarter-200500680.html
[^S286]: Kioxia Holdings FY2026 Q2 results presentation, Kioxia, published 2026-10-30, https://ssl4.eir-parts.net/doc/285A/ir_material_for_fiscal_ym4/216829/00.pdf
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S288]: YMTC Files for Landmark IPO After Climbing to No. 3 in Global NAND Race, With DRAM Next, Counterpoint Research, published 2026-10-13, https://counterpointresearch.com/en/insights/ymtc-files-for-landmark-ipo-after-climbing-to-no-3-in-global-nand-race-with-dram-next
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S302]: World NAND revenue of the top five listed suppliers rose 25.2% q/q (reproduces Counterpoint bit-shipment and LTA data), Custer Contexo Group, published 2026-12-03, https://custerconsulting.com/world-nand-flash-memory-revenue-of-the-top-five-listed-suppliers-rose-25-2-q-q-to-more-than-us-86-25-billion-in-the-third-quarter-of-2026-with-kioxia-up-40/
[^S402]: SanDisk (SNDK) Q1 2027 Earnings Call Transcript, The Motley Fool, published 2026-10-30, https://www.fool.com/earnings/call-transcripts/2026/10/30/sandisk-sndk-q1-2027-earnings-call-transcript/
[^S403]: Sandisk Reportedly Tapes Out First HBF Product, Targets 2027 Samples and 2028 Production, TrendForce News, published 2026-08-14, https://www.trendforce.com/news/2026/08/14/news-sandisk-reportedly-tapes-out-first-hbf-product-targets-2027-samples-and-2028-production/
[^S407]: HBF Sucks? A Full-Stack Characterization of High-Bandwidth Flash for KV-Centric LLM Serving, arXiv, published 2026-08-12 (v5 2026-12-06), https://arxiv.org/abs/2608.11668
[^S408]: Samsung Debuts New 3D HBM, Flash Memory Technologies, Mark LaPedus, published 2026-08-04, https://marklapedus.substack.com/p/samsung-debuts-new-3d-hbm-flash-memory
[^S409]: Kioxia eyes GPU memory stack with high-bandwidth flash push, Blocks & Files, published 2026-03-20, https://www.blocksandfiles.com/flash/2026/03/20/kioxia-eyes-gpu-memory-stack-with-high-bandwidth-flash-push/5210520
[^S416]: Enterprise SSD roadmaps examined: 245TB drives shipping now, 512TB dated for 2027, and the race to 100 million IOPS rests on PCIe 7.0, Tom's Hardware, published 2026-12-04, https://www.tomshardware.com/pc-components/ssds/enterprise-ssd-roadmaps-examined-245tb-drives-shipping-now-512tb-dated-for-2027-and-the-race-to-100-million-iops-rests-on-pcie-7-0
[^S417]: Combined Revenue of the Global Top Five Enterprise SSD Brands Grew by 48.2% QoQ in 3Q26, TrendForce, published 2026-12-07, https://www.trendforce.com/presscenter/news/20261207-13341.html
[^S419]: NAND Flash Prices Set to Decline in 2027 as Chinese CSP Order Cuts Outweigh North American Demand Growth, TrendForce, published 2026-11-19, https://www.trendforce.com/presscenter/news/20261119-13314.html
[^S420]: WDC (WDC) Q1 2027 Earnings Call Transcript, The Motley Fool, published 2026-10-22, https://www.fool.com/earnings/call-transcripts/2026/10/22/wdc-wdc-q1-2027-earnings-call-transcript/
[^S422]: Kioxia Investor Day 2026 presentation with script, Kioxia Holdings, published 2026-06-02, https://www.kioxia-holdings.com/content/dam/kioxia-hd/en-jp/ir/library/event/asset/Kioxia_Investor_Day_2026_en_script.pdf
[^S423]: Kioxia Commences Sample Shipments of 10th-Generation BiCS FLASH Devices, Kioxia, published 2026-07-03, https://apac.kioxia.com/en-apac/about/news/2026/20260703-1.html
[^S424]: SK hynix to convert Kioxia bonds to become Japanese NAND firm's largest indirect shareholder, Korea JoongAng Daily, published 2026-11-20, https://www.koreajoongangdaily.com/business/sk-hynix-to-convert-kioxia-bonds-to-become-japanese-nand-firms-largest-indirect-shareholder/12983073
[^S425]: Kioxia shares surge on $13.7 bln buyback, U.S. listing plans, Investing.com via Yahoo Finance, published 2026-12-07, https://finance.yahoo.com/markets/stocks/articles/kioxia-shares-surge-13-7-035243314.html
[^S426]: Kioxia to buy Toshiba's Philippine enterprise SSD assembly business, Tom's Hardware, published 2026-12-21, https://www.tomshardware.com/pc-components/ssds/kioxia-to-buy-the-toshiba-business-that-assembles-its-data-center-ssds-as-ai-demand-grows-toshiba-keeps-hard-drives-and-aims-to-nearly-double-production-capacity
[^S427]: Sandisk Details Growth Strategy and Long-Term Financial Model at 2026 Investor Day, Sandisk, published 2026-08-13, https://www.sandisk.com/company/newsroom/press-releases/2026/2026-08-13-sandisk-investor-day-2026
[^S428]: Kioxia says investment vehicle for SK Hynix is top shareholder, The Japan Times, published 2026-08-11, https://www.japantimes.co.jp/business/2026/08/11/companies/kioxia-sk-hynix-top-shareholder/
[^S429]: Bain Capital exits Kioxia after chip deal yields big returns, The Japan Times, published 2026-07-09, https://www.japantimes.co.jp/business/2026/07/09/companies/bain-exits-kioxia-big-returns/
