# Geopolitics And Export Controls: Memory As A Strategic Chokepoint

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

Memory is a controlled technology in its own right. U.S. rules restrict HBM sales to China, the tools that make advanced DRAM and NAND, and the servicing of foreign-owned fabs on Chinese soil. Memory bandwidth is also one of the parameters that decides whether an AI chip can be exported at all. Congress passed the broadest package yet in December 2026, China has threatened countermeasures, and the licenses that keep Korean fabs in China supplied expire at the end of the year.

## Key Takeaways

- The Export Controls Modernization Act (S. 6088) had passed Congress but was not yet law as of 28 December 2026. President Trump said he will neither sign nor veto it, and it is expected to become law around 1 January 2027.[^S290][^S649]
- Its MATCH Act title gives allies about 150 days to align controls on immersion lithography, thermocompression and hybrid bonders and through-silicon-via tools, and it reaches servicing of installed machines. Existing fabs owned by companies based outside China are exempt from the countrywide controls.[^S291][^S289]
- The exemption does not replace licenses. Samsung's and SK hynix's annual approvals for Xi'an, Wuxi and Dalian expire on 31 December 2026, and no 2027 renewal had been reported by 28 December.[^S623][^S291]
- No Section 232 tariff applies to memory chips as such. The January 2026 duty covers a narrow set of advanced processors, and the broader second phase had not been proclaimed.[^S517][^S647]
- China's leverage is real and mostly on hold. The trade truce runs to 10 July 2027, which keeps its widest rare-earth rules suspended, but Reuters says Beijing was weighing a full rare-earth export ban two days after the bill passed.[^S641][^S640]
- The first commercial effects are already visible: Chinese cloud companies cut memory orders, Solidigm dropped a US$45 billion New York NAND project, and NVIDIA stopped shipping several licensed chips to China.[^S419][^S643][^S642]

```mermaid
flowchart TD
    US["U.S. controls<br/>HBM, chips, tools, remote access"] --> HBM["HBM sales to China barred"]
    US --> Tools["Tool sales and servicing"]
    US --> Compute["AI chips and rented compute"]
    Tools --> KR["Korean fabs in China<br/>annual licenses"]
    Tools --> CN["CXMT, YMTC and other<br/>Chinese-owned fabs"]
    HBM --> Dom["Domestic HBM effort<br/>and smuggling"]
    Compute --> Orders["Chinese clouds cut<br/>DRAM and SSD orders"]
    Orders --> Price["NAND price downturn"]
    KR --> Supply["Global NAND and DRAM supply risk"]
    China["China's response"] --> Min["Rare earths, gallium,<br/>germanium, antimony"]
    China --> Local["Limits on Micron and<br/>technology export rules"]
    Min --> Global["Toolmakers and materials<br/>worldwide"]
```

## Control Logic

U.S. policy targets the inputs that China finds hardest to replace. The December 2024 rules added about 140 companies to the Entity List and restricted HBM for the first time.[^S186] The HBM test is technical. ECCN 3A090.c covers any stack with memory bandwidth density above 2 GB/s per square millimeter, and BIS said every HBM stack then in production exceeded it. A narrow license exception exists below 3.3 GB/s per square millimeter, for eligible suppliers shipping directly to a packaging site.[^S518]

The rule excludes co-packaged devices in which processing is the dominant function.[^S518] That exclusion has become a loophole. The Information described a dealer who ships Samsung and SK hynix HBM attached to cheap processors, after which the stacks are removed in Shenzhen and resold for about US$4,000 each.[^S650]

Memory bandwidth also sorts processors. Since January 2026, BIS has reviewed H200-class exports to China case by case if total processing performance is below 21,000 and total DRAM bandwidth is below 6,500 GB/s.[^S648] The new act uses similar thresholds to separate "restricted" chips, which could not be licensed for China, from "covered" chips, which could be licensed with notice to Congress.[^S291][^S290] A processor designer can therefore move a product between legal categories by changing its memory configuration.

## Status Of The Main Measures, 28 December 2026

| Measure | Legal status | What it means for memory |
|---|---|---|
| HBM export control (ECCN 3A090.c) | In force; compliance required since 31 December 2024[^S518] | Bars nearly all HBM sales to China |
| Validated End-User status for Samsung and SK hynix in China | Revoked effective 31 December 2025[^S658] | Replaced by annual licenses |
| 2026 annual tool licenses | Valid to 31 December 2026; no 2027 renewal reported[^S265][^S623] | Xi'an NAND, Wuxi DRAM, Dalian NAND |
| H200-class licensing policy | In force since 15 January 2026[^S648] | Indirect HBM3E demand; shipments have stopped |
| Remote-access and foundry rule | Interim final rule in force since 19 November 2026[^S516] | Cuts Chinese AI capacity and its memory orders |
| Affiliates (50%) Rule | Suspended by rule until 10 January 2027; the truce to July 2027 is expected to extend this, formal notice not seen[^S645][^S641] | Would reach subsidiaries of listed firms |
| Export Controls Modernization Act | Passed Congress; not law as of 28 December; expected around 1 January 2027[^S290][^S649] | Tools, servicing, HBM bonders, chip licensing |
| Section 232 semiconductor tariff | 25% on narrow advanced chips since 15 January 2026; second phase not proclaimed[^S517] | No memory-specific duty |
| Section 1260H list | CXMT removed 28 December 2026; YMTC on the June 2026 list[^S512][^S659] | Pentagon contracting only |
| Section 5949 procurement ban | Effective 23 December 2027; implementing rule proposed February 2026[^S513] | Names CXMT and YMTC |

## The Export Controls Modernization Act

The Senate passed the act by unanimous consent on 20 December and the House by 331–0 on 21 December. It combines the AI OVERWATCH Act, the Chip Security Act and the MATCH Act.[^S289] Mr Trump said on 24 December that he would sign it and on 27 December that he would not, while letting it become law.[^S290] Reports put the effective date at 1 January 2027.[^S649] Until that is confirmed, treat every provision below as pending.

| Provision | Content | Clock from enactment |
|---|---|---|
| MATCH Act tool controls | Countrywide controls on chokepoint tools: immersion DUV, thermocompression bonders, through-silicon-via etch and deposition, hybrid bonding. Cryogenic etch, cobalt deposition and electrostatic chucks identified for possible control[^S291] | Within 150 days |
| Servicing | Licenses needed for repair, software updates, remote support, training and process tuning[^S291] | Same |
| Extraterritorial fallback | Commerce must apply U.S. jurisdiction if delay by allies is a security risk; provisions expire after five years[^S289] | After assessment |
| Chip licensing | No licenses for "restricted" chips; volume to China and Macau capped at 50% of U.S. sales for others[^S289][^S291] | n/a |
| Remote access | License rules covering chips under U.S. jurisdiction, wider than the November rule[^S289] | 60 days |
| Penalties | Civil cap raised from US$300,000 to US$1.2 million per violation; ten-year limitation period for certain violations[^S289] | On enactment |

Three points matter most for memory. Thermocompression and hybrid bonders are named, so China's HBM effort is a direct target, and Korean suppliers such as Hanmi and Hanwha Semitech fall within the allied-alignment process.[^S291] Servicing is covered, which threatens installed capacity at CXMT and YMTC as well as new fabs. The existing-fab exemption covers exports, re-exports, in-country transfers and servicing, but it applies only to facilities that exist and stay under eligible ownership.[^S623][^S291]

## Remote Access And Foundry Rules

BIS changed the demand side in November. The interim final rule of 19 November requires licenses where a data center anywhere provides more than 12 million units of aggregate processing performance to companies headquartered in China or other listed countries. It also extends licensing to advanced chips bound for Indonesia, Malaysia, Singapore, Thailand and Brazil, with relief for U.S.-headquartered companies. It narrows the ways in which foundries and packagers can show that a Chinese design falls outside the rules.[^S516]

The memory effect came within weeks. TSMC and Samsung Foundry reportedly paused affected wafer starts and shipments for Chinese designers at 16/14nm and below.[^S515] NVIDIA stopped H200 shipments in November and in December halted at least four more models that were legal to sell: the L20, RTX Pro 5000, RTX Pro 5500 and RTX Pro 6000D.[^S515][^S642] With fewer accelerators coming, Chinese cloud companies needed less DRAM and flash. TrendForce lists GPU shortage as a main cause of the enterprise SSD cuts that turned its NAND forecast negative.[^S419] It also cut its 2027 AI server growth forecast to 28–29%, naming the remote-access rule.[^S296]

Export controls have thus begun to reduce memory demand as well as redirect supply. That hits Samsung, SK hynix, CXMT and YMTC harder than Micron, which has no strategic agreements with Chinese customers.[^S669]

## South Korean China Fabs

Samsung makes about 40% of its NAND in Xi'an. SK hynix makes 30–40% of its DRAM in Wuxi and runs about 100,000 NAND wafers per month in Dalian.[^S287] Both companies held open-ended authorizations until BIS removed them, effective 31 December 2025.[^S658] One-year licenses for 2026 followed, with quantity limits and annual equipment plans.[^S265][^S623]

BIS said when it withdrew the old status that it would license equipment to keep plants running and did not intend to approve capacity expansion or technology upgrades.[^S291] Both companies are nevertheless upgrading. Samsung is converting part of Xi'an to 286-layer NAND, from 5,000 wafers per month in December 2026 to 40,000 by December 2027. SK hynix is moving Dalian to 240 layers, the most it is authorized to make there.[^S287] Samsung says its work complies with U.S. rules.[^S287]

| Outcome for 2027 licenses | Probability view | Memory effect |
|---|---|---|
| Renewed on 2026 terms, possibly late | Most likely | Little change; upgrade plans stay contested |
| Renewed for maintenance only | Plausible | Xi'an V9 conversion slows; NAND bit growth trimmed |
| Lapse of weeks or longer | Low, high impact | Output risk at two of the largest NAND makers; supports NAND prices in a weak year |

The probability column is this database's judgment. The Solidigm episode shows how the issue is linked to U.S. investment. SK hynix's U.S. unit gave up its option on a New York site on 3 December after licenses for extra equipment at Dalian were not granted. It had planned US$45 billion for two NAND fabs. A softening NAND market was also cited.[^S643]

## Tariffs And Industrial Policy

The Section 232 proclamation of 14 January 2026 imposed a 25% duty from 15 January on certain advanced computing chips and derivative products. It exempts chips for U.S. data centers, research, repairs and several other uses.[^S517] It also described a second phase of broader, "significant" tariffs paired with an offset program for companies that invest in U.S. production. In September, Commerce Secretary Howard Lutnick said targeted tariffs were coming for those who do not build in the United States, and officials were reported to be considering laptops, consoles and servers.[^S647] The Federal Register index showed no second proclamation by 28 December.

Memory is exposed because U.S. wafer output is small. SK hynix's Indiana plant will package HBM from Korean wafers, and Samsung's Taylor site is a logic foundry.[^S647] Korea has a promise of treatment "no less favorable" than that given to economies with comparable chip trade.[^S647] Micron is the relative winner, with grants of up to US$6.4 billion and a 35% investment tax credit behind its Idaho, New York and Virginia projects.[^S272] SK hynix's Indiana project has up to US$458 million in grants and US$570 million in loans.[^S273]

The government has also taken equity in chip companies. Mr Lutnick confirmed in August 2025 that it was seeking a 10% non-voting stake in Intel, and Reuters reported that he was exploring similar stakes in other grant recipients, including Samsung and Micron.[^S660] Neither Micron's December 2026 filing nor SK hynix's registration documents, as reviewed for this file, describe a government equity stake. Micron does disclose that its grant agreements restrict share repurchases.[^S272]

## Chinese Substitution

Controls have created a protected market for CXMT and YMTC, and shortage prices have paid for their expansion. CXMT supplied 9.1% of world DRAM revenue in 3Q26, and YMTC ranked third in NAND bits.[^S275][^S302] CXMT is not on the Entity List, and the Pentagon removed it from the Section 1260H list on 28 December.[^S512] YMTC remains on the Entity List.[^S287] YMTC has been testing production with homegrown tools and plans mostly domestic equipment for its third fab.[^S187][^S188]

Two effects run in opposite directions. The lithography and servicing provisions threaten the pace of growth, and Chinese memory makers have stockpiled scanners in response.[^S530] Any lapse in Korean licenses would hand them share at home. Vendor detail, including the HBM effort, is in [06-competitive-landscape/05-chinese-vendors-cxmt-yangtze.md](../06-competitive-landscape/05-chinese-vendors-cxmt-yangtze.md).

## Materials Retaliation

China's leverage lies in materials and in market access. The position at the end of 2026 is as follows.

- **Rare earths.** Licenses are required for seven of 17 elements. Rules announced in October 2025 would have reached foreign-made goods with as little as 0.1% Chinese rare-earth content by value, including chipmaking tools. They are suspended.[^S640]
- **Gallium, germanium and antimony.** Beijing banned exports to the United States in December 2024.[^S266] Under the truce it agreed to issue general licenses for U.S. end users.[^S641]
- **The threat.** Reuters reported on 23 December that Beijing was considering curbs up to an outright ban and controls on foreign-made tools containing Chinese rare earths. It had also warned European toolmakers of consequences for complying with U.S. rules. No decision had been taken.[^S640]
- **The truce.** The same day, Washington announced a six-month extension to 10 July 2027.[^S641]
- **Technology exports.** A draft Chinese catalog would add 40 restricted technologies, reportedly including some memory-chip design.[^S287]
- **Market access.** Operators of critical infrastructure in China have been barred from buying Micron products since May 2023.[^S272]

One dispute shows how such measures spread. After the Dutch government intervened at Nexperia in September 2025, China restricted exports from its Chinese operations and later allowed exemptions. The company has since split operationally, and Dutch and Chinese courts have issued conflicting orders.[^S646] Nexperia makes no DRAM or NAND. The case matters as a precedent for foreign-owned sites in China.

Helium is a supply shock with a different cause. War damage and shipping disruption around the Strait of Hormuz took about a third of world output offline from March 2026. Korea had bought about two-thirds of its helium from Qatar the year before.[^S223] No memory maker has reported lost output from it in the sources reviewed here.

## Allied Chokepoints

```mermaid
flowchart LR
    US["United States"] -->|"150-day clock once law"| NL["Netherlands<br/>ASML immersion DUV"]
    US -->|"150-day clock once law"| JP["Japan<br/>etch, deposition, coater tools"]
    US -->|"possible inclusion"| KR["Korea<br/>HBM bonders"]
    US -->|"annual licenses"| KF["Samsung and SK hynix<br/>fabs in China"]
    China["China"] -->|"rare-earth and market threats"| NL
    China -->|"rare-earth and market threats"| JP
    China -->|"warnings to toolmakers"| EU["European suppliers"]
    NL --> CNF["Chinese-owned fabs"]
    JP --> CNF
    KR --> CNF
```

**Netherlands and the EU.** Dutch Prime Minister Rob Jetten called the act a "bad, bad bill". The European Commission objected to its extraterritorial reach.[^S640][^S644] ASML needs Dutch licenses for NXT:1970i and newer scanners, and older immersion models can generally ship without them. ASML warned that servicing limits could put its intellectual property at risk and speed up Chinese alternatives. It kept its plan to raise immersion capacity by 30% in 2027.[^S644]

**Japan.** The trade minister raised concerns about national control over export decisions.[^S640]

**Korea.** The trade ministry met chipmakers on 22 December to assess the impact and reviewed wider export controls under the Wassenaar Arrangement.[^S661] Korea has the most mixed position. Its chipmakers gain an exemption, its bonder makers face new limits, and its material suppliers could lose Chinese customers.[^S623]

These interests overlap only in part. Given the public objections, the U.S. fallback deserves more weight than smooth alignment within 150 days.

## Market Effects

The first effect is fragmentation. The same DRAM chip can be acceptable to a Chinese cloud company, uncomfortable for a multinational PC maker and unusable for a U.S. agency after December 2027. The second is a premium on location, since capacity in the United States, Korea, Japan, Taiwan and Singapore avoids license risk. The third is weaker Chinese demand, with NAND as the first casualty.

The fourth is adaptation. Academic work published in 2026 argues that controls raise Chinese development costs while encouraging self-reliance and open AI models.[^S267][^S268] The commercial evidence fits both claims: Chinese memory makers earned record profits in the same year that Chinese AI companies ran short of HBM.[^S287][^S514]

## What Controls Can And Cannot Do

Controls work best on concentrated inputs with long learning curves: HBM-class stacking, immersion lithography, high-aspect-ratio etch and process control. They work less well on DDR5, LPDDR5X and client SSDs, which China already makes in volume.

Servicing is the strongest untested lever. A fab can stockpile scanners, but it cannot easily stockpile field engineers. It is also the lever most likely to provoke retaliation and to train a Chinese service industry.

Durability is changing too. Reports say the act limits the government's ability to relax controls for at least 18 months.[^S649] That makes a quick reversal less likely and a long confrontation more likely.

## Implications For Memory Vendors

- **Samsung** carries the largest single exposure through Xi'an, plus Chinese cloud contracts that customers reportedly want to reduce. Its foundry has also paused some Chinese advanced-node work.[^S515]
- **SK hynix** has DRAM and NAND exposure in China and a U.S. unit that has lost its New York project. Its HBM business is little affected, because China was already closed to it.
- **Micron** has the least to lose in China and the most to gain from tariffs tied to U.S. wafers.
- **Kioxia and Sandisk** face the NAND price effect of Chinese order cuts and YMTC growth.
- **CXMT and YMTC** keep a protected home market and face the largest equipment risk.

## KPI Watchlist

| Date or trigger | What to watch | Why it matters |
|---|---|---|
| 31 December 2026 | 2027 licenses for Xi'an, Wuxi and Dalian | A lapse would be the largest near-term supply risk in NAND |
| Around 1 January 2027 | Confirmation that S. 6088 is law | Starts the 60-day and 150-day clocks |
| 10 January 2027 | Formal extension of the Affiliates Rule suspension | Lapse would extend controls to subsidiaries of listed companies |
| Early March 2027 | Commerce's remote-access rule under the act | Sets how much Chinese demand is lost for good |
| Late May to early June 2027 | Allied alignment assessment | Triggers extraterritorial tool and servicing controls |
| 10 July 2027 | Truce expiry | Rare-earth rules could return |
| Any time | Second-phase Section 232 proclamation | First tariff that could name memory or servers |
| 23 December 2027 | Section 5949 takes effect | Closes federal supply chains to CXMT and YMTC parts |

The dates that depend on enactment assume the act becomes law on 1 January 2027.

The base case is managed escalation: Korean licenses are renewed with tighter conditions, allies align only in part, and Beijing answers with targeted measures while the truce holds. Chinese-owned fabs then keep running on stockpiled tools through 2027, and memory prices feel the controls mainly through weaker Chinese demand. The bull case for incumbents is strict servicing limits combined with exempted Korean fabs, which would slow YMTC and CXMT while NAND supply growth is the industry's main problem. The bear case is a license lapse or a rare-earth ban that disrupts tools and materials everywhere, at a time when customers are already cutting orders.

## Sources

[^S186]: US expands list of Chinese technology companies under export controls, Associated Press, published 2024-12-03, https://apnews.com/article/8f8ab1ab49b5bb57e5a290a3937fa939
[^S187]: China's YMTC moves to break free of U.S. sanctions by building production line with homegrown tools, Tom's Hardware, published 2025-07-21, https://www.tomshardware.com/pc-components/ssds/chinas-ymtc-moves-to-break-free-of-u-s-sanctions-by-building-production-line-with-homegrown-tools-aims-to-capture-15-percent-of-nand-market-by-late-2026
[^S188]: China's premier memory-maker YMTC plans two additional Wuhan fabs using homegrown chipmaking tools, Tom's Hardware, published 2026-05, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/semiconductors/ymtc-planms-two-additional-wuhan-fabs
[^S223]: Air Liquide opens Taiwan factory as helium shortage tightens around chip makers, Tom's Hardware, published 2026-04, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/semiconductors/air-liquide-opens-taiwan-factory-as-helium-shortage-tightens-around-chip-makers
[^S265]: U.S. grants Samsung and SK hynix 2026 licenses for chipmaking tool shipments to China, Tom's Hardware, published 2025-12-30, https://www.tomshardware.com/tech-industry/us-grants-samsung-and-sk-hynix-2026-licenses-for-chipmaking-tool-shipments-to-china
[^S266]: China bans exports to US of gallium, germanium, antimony in response to chip sanctions, Associated Press, published 2024-12-03, https://apnews.com/article/6b4216551e200fb719caa6a6cc67e2a4
[^S267]: Strategic Stalemates: The Paradox of Export Controls in the U.S.-China AI Race, arXiv, published 2026-05-22, https://arxiv.org/abs/2605.23475
[^S268]: U.S. Policies Unintentionally Accelerated China's Open AI Ecosystems, arXiv, published 2026-06-14, https://arxiv.org/abs/2606.15999
[^S272]: Micron Technology Form 10-Q for the quarter ended December 3, 2026, U.S. SEC, dated 2026-12-17, https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000044/mu-20261203.htm
[^S273]: SK hynix draft registration statement (Form DRS/A), U.S. SEC, submitted 2026-06-11, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526266801/filename1.htm
[^S275]: SK hynix gains DRAM share as industry revenue jumps 24.5% to $192.6 billion (reproduces TrendForce ranking table), MLQ.ai, published 2026-12-01, https://mlq.ai/news/sk-hynix-gains-dram-share-as-industry-revenue-jumps-245-to-1926-billion/
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S289]: The Export Controls Modernization Act Passes Congress, Baker McKenzie, published 2026-12-24, https://sanctionsnews.bakermckenzie.com/the-export-controls-modernization-act-passes-congress-tighter-ai-chip-controls-chip-security-requirements-and-more/
[^S290]: Trump says he won't sign chip export control bill but will let it become law, ABC News, published 2026-12-28, https://abcnews.com/Politics/trump-sign-chip-export-control-bill-become-law/story?id=139199507
[^S291]: US Senate Passes Tighter Chip Equipment Export Controls on China, The Elec, published 2026-12-22, https://www.thelec.net/news/articleView.html?idxno=16622
[^S296]: 2027 AI Server Shipment Growth Forecast Cut to 28–29%, TrendForce, published 2026-12-23, https://www.trendforce.com/presscenter/news/20261223-13370.html
[^S302]: World NAND revenue of the top five listed suppliers rose 25.2% q/q (reproduces Counterpoint bit-shipment and LTA data), Custer Contexo Group, published 2026-12-03, https://custerconsulting.com/world-nand-flash-memory-revenue-of-the-top-five-listed-suppliers-rose-25-2-q-q-to-more-than-us-86-25-billion-in-the-third-quarter-of-2026-with-kioxia-up-40/
[^S419]: NAND Flash Prices Set to Decline in 2027 as Chinese CSP Order Cuts Outweigh North American Demand Growth, TrendForce, published 2026-11-19, https://www.trendforce.com/presscenter/news/20261119-13314.html
[^S512]: US removes ban from China's premiere memory chip maker to allow more DRAM to flow to federal contractors, Tom's Hardware, published 2026-12-28, https://www.tomshardware.com/pc-components/dram/us-removes-ban-from-chinas-premiere-memory-chip-maker-to-allow-more-dram-to-flow-to-federal-contractors-cxmt-removed-from-list-of-barred-chinese-military-companies
[^S513]: Federal Acquisition Regulation: Prohibition on Certain Semiconductor Products and Services (proposed rule, Section 5949), Federal Register, published 2026-02-17, https://www.federalregister.gov/documents/2026/02/17/2026-03065/federal-acquisition-regulation-prohibition-on-certain-semiconductor-products-and-services
[^S514]: China's Huawei asks customers to bring their own HBM memory as Nvidia pauses shipments, Tom's Hardware, published 2026-12-18, https://www.tomshardware.com/tech-industry/semiconductors/chinas-huawei-asks-customers-to-bring-their-own-hbm-memory-as-nvidia-pauses-shipments-targets-2-million-ai-chip-deliveries-but-chinas-homegrown-hbm3e-production-only-enough-for-800-000
[^S515]: Chinese AI hyperscalers seek to reduce memory purchases under long-term commitments, Tom's Hardware, published 2026-12-18, https://www.tomshardware.com/pc-components/dram/chinese-ai-hyperscalers-seek-to-reduce-memory-purchases-under-long-term-commitments-3d-nand-and-dram-demand-sinks-due-to-tight-us-chip-export-restrictions
[^S516]: Addressing Remote Access to Advanced Semiconductors (interim final rule), Bureau of Industry and Security, Federal Register, published 2026-11-19, https://www.federalregister.gov/documents/2026/11/19/2026-23529/addressing-remote-access-to-advanced-semiconductors
[^S517]: Adjusting Imports of Semiconductors, Semiconductor Manufacturing Equipment, and Their Derivative Products Into the United States (proclamation), Federal Register, published 2026-01-20, https://www.federalregister.gov/documents/2026/01/20/2026-01052/adjusting-imports-of-semiconductors-semiconductor-manufacturing-equipment-and-their-derivative
[^S518]: Foreign-Produced Direct Product Rule Additions, and Refinements to Controls for Advanced Computing and Semiconductor Manufacturing Items (interim final rule), Bureau of Industry and Security, Federal Register, published 2024-12-05, https://www.federalregister.gov/documents/2024/12/05/2024-28270/foreign-produced-direct-product-rule-additions-and-refinements-to-controls-for-advanced-computing
[^S530]: MATCH Act Puts China's DUV Access in Focus: How Well Stocked Are CXMT and YMTC?, TrendForce News, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/deep-dive-match-act-puts-chinas-duv-access-in-focus-how-well-stocked-are-cxmt-and-ymtc/
[^S623]: Samsung, SK hynix face tougher fight to sustain China operations, The Korea Times, published 2026-12-22, https://www.koreatimes.co.kr/business/tech-science/20261222/samsung-sk-hynix-face-tougher-fight-to-sustain-china-operations
[^S640]: China weighs broader rare earth export curbs in showdown over US chip bill, sources say, Reuters via American Journal of Transportation, published 2026-12-23, https://www.ajot.com/news/exclusive-china-weighs-broader-rare-earth-export-curbs-in-showdown-over-us-chip-bill-sources-say
[^S641]: US-China trade truce extension dispels fears of rare earth ban, Asia Times, published 2026-12-24, https://asiatimes.com/2026/12/us-china-trade-truce-extension-dispels-fears-of-rare-earth-ban/
[^S642]: Nvidia halts shipments of 4 AI chip models to China amid US export scrutiny: sources, South China Morning Post, published 2026-12-15, https://scmp.com/tech/tech-war/article/3378176/nvidia-halts-shipments-four-ai-chip-models-china-amid-us-export-scrutiny-sources
[^S643]: Solidigm has scrapped its $45 billion NAND plant in New York, TechSpot, published 2026-12-07, https://www.techspot.com/news/114852-sk-hynix-solidigm-scraps-45-billion-new-york.html
[^S644]: ASML and EU condemn new US bans on chipmaking equipment for China, Tom's Hardware, published 2026-12-22, https://www.tomshardware.com/tech-industry/semiconductors/asml-and-eu-condemn-new-us-bans-on-chipmaking-equipment-for-china-warn-servicing-curbs-could-worsen-chip-shortages-and-put-ip-at-risk
[^S645]: BIS Extends Suspension of the "Affiliates Rule" Through January 10, 2027, Baker McKenzie, published 2026-11-05, https://sanctionsnews.bakermckenzie.com/bis-extends-suspension-of-the-affiliates-rule-through-january-10-2027/
[^S646]: New Dutch court orders in the Nexperia dispute, Squire Patton Boggs, published 2026-11, exact day not listed, https://www.squirepattonboggs.com/insights/publications/new-dutch-court-orders-in-the-nexperia-dispute/
[^S647]: "Build in America or pay," Lutnick warns chipmakers again, Aju Press, published 2026-09-03, https://www.ajupress.com/view/20260903090448069
[^S648]: Revision to License Review Policy for Advanced Computing Commodities (final rule), Bureau of Industry and Security, Federal Register, published 2026-01-15, https://www.federalregister.gov/documents/2026/01/15/2026-00789/revision-to-license-review-policy-for-advanced-computing-commodities
[^S649]: Donald Trump says he won't sign or veto new AI chip restrictions on China, but it's set to become law anyway, Tom's Hardware, published 2026-12-28, https://www.tomshardware.com/tech-industry/artificial-intelligence/donald-trump-says-he-wont-sign-or-veto-new-ai-chip-restrictions-on-china-but-its-set-to-become-law-anyway-bundled-ai-legislation-will-pass-in-2027-with-veto-proof-majority
[^S650]: AI chip smugglers exploit trade control loophole to bring banned HBM from South Korea into China, Tom's Hardware, published 2026-11-03, https://www.tomshardware.com/tech-industry/semiconductors/ai-chip-smugglers-exploit-trade-control-loophole-to-bring-banned-hbm-from-south-korea-into-china-expensive-memory-chips-packaged-with-cheap-unsanctioned-processors-to-become-legal-exports
[^S658]: Revocation of Validated End-User Authorizations in the People's Republic of China, Bureau of Industry and Security, Federal Register, published 2025-09-02, https://www.federalregister.gov/documents/2025/09/02/2025-16735/revocation-of-validated-end-user-authorizations-in-the-peoples-republic-of-china
[^S659]: Notice of Availability of Designation of Chinese Military Companies, Department of Defense, Federal Register, published 2026-06-10, https://www.federalregister.gov/documents/2026/06/10/2026-11571/notice-of-availability-of-designation-of-chinese-military-companies
[^S660]: U.S. Reportedly Mulls Stakes in CHIPS Act Recipients after Intel, Raising Risks for TSMC, Samsung, TrendForce News, published 2025-08-20, https://www.trendforce.com/news/2025/08/20/news-u-s-reportedly-mulls-stakes-in-chips-act-recipients-after-intel-raising-risks-for-tsmc-samsung/
[^S661]: S. Korea, chipmakers weigh response to US export curbs, Aju Press, published 2026-12-22, https://www.ajupress.com/view/20261222145941566
[^S669]: Micron says it holds zero strategic agreements with Chinese firms, Tom's Hardware, published 2026-12-21, https://www.tomshardware.com/tech-industry/semiconductors/micron-says-it-holds-zero-strategic-agreements-with-chinese-firms-company-says-china-expected-to-account-for-less-than-10-percent-of-2027-revenue
