# Deals, Listings, Litigation And 2027 Catalysts

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

This file logs the transactions, court rulings and scheduled events that move memory valuations and supply. It records what was signed, by whom, and what remains open. Operating results are in the vendor profiles; policy detail is in [geopolitics and export controls](../10-macro-drivers/03-geopolitics-export-controls.md).

## Key Takeaways

- Two record listings financed the 2026 build-out. SK hynix raised $26.5 billion in American depositary receipts on 10 July, and CXMT raised at least RMB 57.9 billion on Shanghai's STAR Market on 27 July.[^S630][^S631]
- Ownership of Kioxia changed hands. Bain Capital confirmed its exit in July 2026, and a special-purpose company funded by SK hynix became the largest holder in August with 14.19%.[^S429][^S615]
- Customers now prepay. Micron's 29 strategic agreements carry $41 billion of customer financial commitments, and Apple committed about $8.5 billion for LPDDR5X made in Virginia from 2028.[^S300][^S621]
- The U.S. price-fixing case against Samsung, SK hynix and Micron is proceeding after a judge denied dismissal in November 2026. The ruling is about plausibility and makes no finding of collusion.[^S314]
- The first dates to watch in 2027 are the expiry of China tool licenses on 31 December 2026 and the point at which the Export Controls Modernization Act becomes law, reported as 1 January 2027.[^S623][^S624]

## Capital Markets And Ownership

| Date | Transaction | Terms | Read-through |
|---|---|---|---|
| Feb 2025 | Sandisk separated from Western Digital | Western Digital is now a hard-drive company | Sandisk became a listed pure-play on NAND; see the [Kioxia, Sandisk and WD profile](../06-competitive-landscape/04-kioxia-sandisk-wd-profile.md) |
| Mar 2026 | Micron closed the Tongluo fab purchase from Powerchip (PSMC) | Announced at about $1.8 billion; shipments from mid-2027[^S076][^S272] | Bought cleanroom instead of waiting for new construction |
| 8 Jul 2026 | Bain Capital exited Kioxia | Bain said it no longer holds a stake[^S429] | Ended the 2018 buyout; removed a share overhang |
| 10 Jul 2026 | SK hynix ADR listing, ticker SKHY | 177.9 million ADRs at $149, $26.5 billion raised[^S630] | Largest U.S. listing by a foreign company, by Seoul Economic Daily's account; funds expansion |
| 24 Jul 2026 | NVIDIA and SK Group letters of intent | Headline value above $500 billion across AI data centers and memory supply[^S366] | A statement of intent over several years, not a binding HBM purchase order |
| 25 Jul 2026 | Samsung and Broadcom memorandum of understanding | Memory and foundry collaboration the companies estimate at more than $200 billion through 2030[^S635] | Non-binding; pairs HBM supply with 2nm foundry work |
| 27 Jul 2026 | CXMT listing on STAR Market | RMB 8.66 per share, at least RMB 57.9 billion raised; closed at RMB 49[^S631][^S632] | Gives China's DRAM leader public capital for new fabs |
| Aug 2026 | SK hynix-funded vehicle became Kioxia's top holder | BCPE Pangea Cayman2 14.19% against Toshiba 14.12%[^S615] | Voting rights still limited; a 2018 agreement caps SK hynix at 15% until 2028[^S633] |
| 21 Aug 2026 | YMTC filed for a STAR Market listing | Price and valuation not set as of October; Reuters sources said on 4 November that the sale was on hold[^S288][^S510] | Would fund Fab 3 and a move into DRAM; 1H27 is now the likely window |
| 19 Nov 2026 | Sandisk eight-for-one share split | Effective after market close[^S285] | No change in value; widens employee ownership |
| 20 Nov 2026 | SK hynix said it would convert its Kioxia-linked bonds | JPY 129 billion of bonds into shares of the vehicle, an indirect stake of about 14%; closing not confirmed in sources reviewed[^S424] | Turns a financial holding into equity; SK hynix says it seeks no management role |
| 4 Dec 2026 | Kioxia buyback and planned U.S. listing | Up to 25% of shares, for as much as JPY 2.2 trillion, by 31 March 2027[^S425] | Could push the SK hynix vehicle above its 15% voting cap if shares are not reissued |

```mermaid
flowchart LR
    AI["AI demand and record margins"] --> EQ["Equity raised<br/>SK hynix ADR, CXMT IPO"]
    AI --> PRE["Customer prepayment<br/>SCAs, LTAs, Apple agreement"]
    EQ --> CAP["Fab and packaging capex 2026 to 2030"]
    PRE --> CAP
    CAP --> SUP["New bits from mid-2027"]
    SUP --> RISK["Price risk if demand slows"]
    POL["Export controls and licenses"] --> CAP
    LIT["Price-fixing case"] --> PRE
```

## Supply Agreements With Disclosed Terms

| Parties | Date | Disclosed terms |
|---|---|---|
| Micron and 29 customers | Through Dec 2026 | Multi-year take-or-pay agreements; about $172 billion of remaining performance obligations at minimum prices; $41 billion of customer financial commitments[^S300] |
| SK hynix and 14 customers | Oct 2026 | More than half of 2027–2028 capacity; typical term five years; prices move inside an agreed band[^S269] |
| Apple and Micron | 16 Dec 2026 | About $8.5 billion; LPDDR5X on the 1-alpha node in Manassas, Virginia, from 2028[^S621][^S271] |
| NVIDIA and SK hynix | Jun and Jul 2026 | Multi-year memory supply and co-development; volumes not disclosed[^S366] |

Contract mechanics, floors, ceilings and deposits are compared in the [pricing and contracts tracker](../10-macro-drivers/04-memory-pricing-contracts-tracker.md).

## Litigation And Regulatory Cases

| Case | Status at 28 December 2026 | What to watch |
|---|---|---|
| U.S. DRAM price-fixing class action (Northern District of California, filed June 2026) | Motion to dismiss denied in November. The court accepted that a shift to HBM alone would not imply collusion, but found the combined allegations plausible.[^S314] | Discovery, class certification, copycat suits |
| Netlist v. Samsung | Settled 5 August 2026 with a five-year cross-license and supply agreement[^S370] | None pending between the parties |
| Netlist v. Micron | Settled in early October 2026; Micron pays $600 million over five years[^S371] | None pending between the parties |
| Netlist HBM complaint at the International Trade Commission | Filed late September 2026 against Micron, Broadcom, Google and NVIDIA; Micron has since settled[^S371] | Whether the remaining respondents settle |
| Federal Circuit ruling on Netlist patents | Upheld invalidation of three patents behind the $445 million Micron verdict, November 2026[^S372] | Weakens those patents against others |
| MonolithIC 3D v. SK hynix and Kioxia, ITC investigation 337-TA-1492 | Instituted March 2026 and pending; the notice names high-bandwidth-memory DRAM chips among the accused products[^S373] | An import ban would affect accelerator makers as well as SK hynix |
| Section 1260H listing of CXMT | Pentagon removed CXMT from its list of Chinese military companies in a notice filed 28 December, citing an August court ruling in a case brought by Hesai[^S622] | Relisting risk; customer qualification outside China |

The price-fixing case matters for contracts as well as for damages. The judge noted the alleged refusal by Samsung and SK hynix to sign long-term agreements with conventional DRAM customers as one of the facts supporting an inference of coordination.[^S314] Suppliers now signing such agreements have a commercial reason to do so and may gain a legal one.

## Catalyst Calendar

| Date | Event | Why it matters |
|---|---|---|
| 31 Dec 2026 | Annual U.S. licenses for tools shipped to Samsung and SK hynix fabs in China expire; no 2027 renewal reported as of 28 December[^S623][^S624] | Affects Xi'an NAND, Wuxi DRAM and Dalian NAND output |
| About 1 Jan 2027 | Export Controls Modernization Act expected to become law without the president's signature[^S290][^S624] | Starts a 150-day clock on allied equipment controls, which points to late May or early June |
| Jan 2027 | Samsung preliminary results, then full fourth-quarter results from Samsung and SK hynix | First view of 1Q27 contract pricing and 2027 capital spending |
| Jan 2027 | Next HBF specification release, according to SK hynix[^S405] | Shows whether media timing and compliance tests are standardized |
| 10 Jan 2027 | Suspension of the U.S. Affiliates Rule ends unless formally extended[^S645] | A lapse would extend controls to subsidiaries of listed Chinese companies |
| 14–18 Feb 2027 | ISSCC, San Francisco[^S628] | Peer-reviewed HBM, DRAM and NAND papers |
| 1Q 2027 | SK hynix Yongin fab 1, phase 1 completion target[^S273] | First large new Korean DRAM cleanroom of the cycle |
| 15–18 Mar 2027 | NVIDIA GTC, San Jose[^S626] | Rubin Ultra memory configuration and custom HBM plans |
| 2Q 2027 | Broad NAND contract decline begins, by TrendForce's forecast[^S293] | Tests how well floors and multi-year agreements hold |
| 9–12 May 2027 | IEEE International Memory Workshop, Monterey[^S629] | 4F², 3D DRAM and bonded-wafer results |
| Mid-2027 | First wafers at Micron ID1 in Idaho and shipments from Tongluo[^S271][^S272] | Start of new U.S. DRAM output |
| 10 Jul 2027 | U.S.–China trade truce expires[^S641] | China's widest rare-earth export rules could return |
| 2H 2027 | Micron 1-delta DRAM and G11 NAND ramps[^S271] | First Micron NAND built with wafer-on-wafer bonding |
| 4Q 2027 or 1Q 2028 | Conventional DRAM contract prices turn down, in TrendForce's bear and base cases respectively[^S294] | The central valuation question for the sector |
| 23 Dec 2027 | U.S. federal procurement restriction on CXMT and YMTC parts takes effect | Remains in force despite the 1260H removal; see the [China vendor profile](../06-competitive-landscape/05-chinese-vendors-cxmt-yangtze.md) |

## Using This File

Add a row when a transaction signs, closes or fails, and keep the original date. Separate letters of intent from binding contracts, and separate allegations from findings. When a catalyst passes, move the outcome into the relevant chapter and delete the row here.

## Sources

[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S272]: Micron Technology Form 10-Q for the quarter ended December 3, 2026, U.S. SEC, dated 2026-12-17, https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000044/mu-20261203.htm
[^S273]: SK hynix draft registration statement (Form DRS/A), U.S. SEC, submitted 2026-06-11, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526266801/filename1.htm
[^S285]: Sandisk Reports Fiscal First Quarter 2027 Financial Results, Sandisk via Business Wire/Yahoo Finance, published 2026-10-29, https://finance.yahoo.com/markets/stocks/articles/sandisk-reports-fiscal-first-quarter-200500680.html
[^S288]: YMTC Files for Landmark IPO After Climbing to No. 3 in Global NAND Race, With DRAM Next, Counterpoint Research, published 2026-10-13, https://counterpointresearch.com/en/insights/ymtc-files-for-landmark-ipo-after-climbing-to-no-3-in-global-nand-race-with-dram-next
[^S290]: Trump says he won't sign chip export control bill but will let it become law, ABC News, published 2026-12-28, https://abcnews.com/Politics/trump-sign-chip-export-control-bill-become-law/story?id=139199507
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S300]: Micron Q1 FY 2027 Earnings: $172B Backlog, Futurum Group, published 2026-12-18, https://futurumgroup.com/insights/micron-q1-fy-2027-contracted-backlog-reaches-172-billion/
[^S076]: Micron signs deal to acquire PSMC Tongluo foundry, PC Gamer, published 2026-01-19, https://www.pcgamer.com/hardware/memory/micron-signs-a-deal-to-acquire-a-chip-foundry-in-taiwan-for-usd1-8-billion-though-it-wont-make-a-dent-in-the-memory-supply-crisis-until-2027-at-the-earliest/
[^S429]: Bain Capital exits Kioxia after chip deal yields big returns, The Japan Times, published 2026-07-09, https://www.japantimes.co.jp/business/2026/07/09/companies/bain-exits-kioxia-big-returns/
[^S615]: SK hynix effectively becomes Kioxia's top shareholder, The Korea Herald, published 2026-08-12, https://www.koreaherald.com/article/10838975
[^S370]: Netlist, Samsung settle multi-venue patent dispute, sign five-year memory patent cross-licensing deal, ip fray, published 2026-08-05, https://ipfray.com/netlist-samsung-settle-multi-venue-patent-dispute-sign-five-year-memory-patent-cross-licensing-deal/
[^S371]: Micron and Netlist settle all patent litigation; Micron to pay $600M for 5-year license, ip fray, published 2026-10-06, https://ipfray.com/micron-and-netlist-settle-all-patent-litigation-micron-to-pay-600m-for-5-year-license/
[^S372]: Federal Circuit Voids Netlist Memory Patents Aimed at Micron, Bloomberg Law, published 2026-11-13, https://news.bloomberglaw.com/ip-law/federal-circuit-voids-netlist-memory-patents-aimed-at-micron
[^S314]: U.S. Judge Rejects Samsung, SK hynix, Micron's DRAM Price-Fixing Dismissal Bid, Citing Plausible Collusion, TrendForce News, published 2026-11-16, https://www.trendforce.com/news/2026/11/16/news-u-s-judge-rejects-samsung-sk-hynix-microns-dram-price-fixing-dismissal-bid-citing-plausible-collusion/
[^S366]: Nvidia and SK Group enter $500 billion AI partnership, Tom's Hardware, published 2026-07-25, https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-and-sk-group-enter-usd500-billion-ai-partnership-plan-to-supercharge-ai-infrastructure-with-next-gen-memory-and-massive-ai-factories
[^S621]: Apple inks $8.5B deal with Micron to buy its American-made memory chips, SiliconANGLE, published 2026-12-17, https://siliconangle.com/2026/12/16/apple-agrees-8-5b-deal-with-micron-to-buy-its-american-made-memory-chips/
[^S622]: Pentagon removes Chinese RAM manufacturer CXMT from its blacklist, Engadget, published 2026-12-29, https://engadget.com/2358525/pentagon-removes-cxmt-blacklist
[^S623]: Samsung, SK hynix face tougher fight to sustain China operations, The Korea Times, published 2026-12-22, https://www.koreatimes.co.kr/business/tech-science/20261222/samsung-sk-hynix-face-tougher-fight-to-sustain-china-operations
[^S624]: Trump Won't Sign Chip Export Law; Samsung, SK hynix China Fab Licenses Expire Day Before It Starts, Tech Times, published 2026-12-28, https://www.techtimes.com/articles/333086/20261228/trump-wont-sign-chip-export-law-samsung-sk-hynix-china-fab-licenses-expire-day-before-it-starts.htm
[^S626]: FAQs about the Conference, NVIDIA GTC San Jose 2027, NVIDIA, accessed 2026-12-29, https://www.nvidia.com/gtc/faq/
[^S628]: ISSCC 2027 home page, IEEE Solid-State Circuits Society, accessed 2026-12-29, https://www.isscc.org/
[^S629]: 2027 IEEE International Memory Workshop home page, IEEE Electron Devices Society, accessed 2026-12-29, https://ewh.ieee.org/soc/eds/imw/
[^S630]: SK hynix Debuts on Nasdaq, Pledges U.S. Investment, Seoul Economic Daily, published 2026-07-11, https://en.sedaily.com/finance/2026/07/10/sk-hynix-debuts-on-nasdaq-pledges-us-investment
[^S631]: CXMT's 471% STAR Debut Makes It China's Top Listed Firm, TrendForce News, published 2026-07-27, https://www.trendforce.com/news/2026/07/27/news-cxmts-471-star-debut-makes-it-chinas-top-listed-firm-reshaping-global-memory-dynamics/
[^S632]: CXMT Lists on the STAR Market as China's DRAM Localization Enters a Capital-Intensive Expansion Phase, TrendForce DataTrack, no publish date shown on page, https://datatrack.trendforce.com/blog/content/61608/cxmt-lists-on-the-star-market-as-chinas-dram-localization-enters-a-capital-intensive-expansion-phase
[^S633]: SK hynix is now Kioxia's biggest shareholder, but taking control won't be easy, TechSpot, published 2026-08-14, https://www.techspot.com/news/113474-sk-hynix-now-kioxia-biggest-shareholder-but-taking.html
[^S373]: Certain NAND and DRAM Memory Chips; Institution of Investigation 337-TA-1492, U.S. International Trade Commission via Federal Register, published 2026-03-30, https://www.govinfo.gov/content/pkg/FR-2026-03-30/pdf/2026-06113.pdf
[^S405]: SK hynix to publish new HBF specification in January and expand cooperation with Google (in Korean), iNews24, published 2026-12-02, https://www.inews24.com/view/2033187
[^S424]: SK hynix to convert Kioxia bonds to become Japanese NAND firm's largest indirect shareholder, Korea JoongAng Daily, published 2026-11-20, https://www.koreajoongangdaily.com/business/sk-hynix-to-convert-kioxia-bonds-to-become-japanese-nand-firms-largest-indirect-shareholder/12983073
[^S425]: Kioxia shares surge on $13.7 bln buyback, U.S. listing plans, Investing.com via Yahoo Finance, published 2026-12-07, https://finance.yahoo.com/markets/stocks/articles/kioxia-shares-surge-13-7-035243314.html
[^S635]: Samsung Electronics and Broadcom Expand Strategic Collaboration Across Memory and Foundry Technologies, Samsung Global Newsroom, published 2026-07-25, https://news.samsung.com/global/samsung-electronics-and-broadcom-expand-strategic-collaboration-across-memory-and-foundry-technologies
[^S510]: Chinese chipmaker YMTC puts IPO on hold as weaker markets weigh, sources say, Reuters via The Standard, published 2026-11-04, https://www.thestandard.com.hk/finance/article/347524/Chinese-chipmaker-YMTC-puts-IPO-on-hold-as-weaker-markets-weigh-sources-say
[^S645]: BIS Extends Suspension of the "Affiliates Rule" Through January 10, 2027, Baker McKenzie, published 2026-11-05, https://sanctionsnews.bakermckenzie.com/bis-extends-suspension-of-the-affiliates-rule-through-january-10-2027/
[^S641]: US-China trade truce extension dispels fears of rare earth ban, Asia Times, published 2026-12-24, https://asiatimes.com/2026/12/us-china-trade-truce-extension-dispels-fears-of-rare-earth-ban/
