# Materials And Chemicals: Photoresists, Slurries, Gases, Precursors, Cleans, And Packaging Materials

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- Helium is contained but unresolved. Samsung and SK hynix signed extra long-term U.S. supply in April, while Linde says Qatar can reach about 75% of output and still lacks routes and containers to ship it.[^S673][^S674]
- Tungsten is the tighter memory-specific risk. Two Japanese suppliers with roughly a quarter of global WF6 were reported to be exiting from July, and Korean producers raised 2026 prices 70–90%.[^S676]
- China's pause on its U.S. ban for gallium, germanium and antimony runs only to 27 January 2027. Export licenses are still required.[^S677]
- Photoresist suppliers have pricing power. JSR, TOK and Shin-Etsu applied new prices on 1 October, with base prices up 15% and high-end ArF contracts up 16–22%, according to Chinese press.[^S678]
- 300 mm wafer pricing is turning. Shin-Etsu began increases in October on volumes outside existing contracts, and 2027 contract increases of 15% to more than 40% are being discussed.[^S681][^S680]
- Low-expansion glass cloth and ABF film now limit AI package output. Nittobo says tripling T-glass capacity by the year ending March 2029 will still not be enough.[^S546]

A fab can have scanners, etchers, deposition tools, inspection and packaging capacity and still stop for want of ultra-pure gases, photoresists, slurry, precursors, cleans, filtration, underfill or substrate materials. In 2026 three things changed. Conflict in the Gulf disrupted helium and petrochemical feedstocks, Chinese controls repriced tungsten and minor metals, and AI packages consumed glass cloth and resin film faster than suppliers could add lines.[^S673][^S676][^S546]

```mermaid
flowchart TB
    Gulf["Gulf conflict<br/>helium, CO2 and solvent feedstocks"] --> Gas["Bulk and specialty gases"]
    China["China export controls<br/>tungsten, gallium, germanium, rare earths"] --> Metals["WF6, targets, optics, magnets"]
    AI["AI package growth"] --> PackMat["T-glass, ABF, underfill, thermal materials"]
    Gas --> Fab["Memory fab"]
    Metals --> Fab
    Resist["Photoresist, developer, mask materials"] --> Fab
    CMP["CMP, cleans, precursors"] --> Fab
    Wafers["300 mm polished and epi wafers"] --> Fab
    PackMat --> Pack["HBM stack and accelerator package"]
    Fab --> Pack
    Pack --> Ship["Qualified HBM and AI modules"]
```

## Materials Map And 2026 Status

| Materials bucket | Representative suppliers | Memory linkage | Status, December 2026 |
|---|---|---|---|
| Photoresists and developers | JSR, TOK, Shin-Etsu, Fujifilm, DuPont/Qnity | EUV and DUV patterning for DRAM and base dies | Lead times and prices rising |
| CMP slurry, pads, cleans | Entegris, Fujifilm, DuPont/Qnity | Contacts, NAND stacks, bonding surfaces | Strong volume, new memory qualifications |
| Metal precursors | WF6 and molybdenum suppliers, Entegris, Merck, Air Liquide | Word lines, contacts, high-k, barriers | WF6 tight; molybdenum entering NAND |
| Bulk and specialty gases | Linde, Air Products, Air Liquide, Taiyo Nippon Sanso | Etch, deposition, EUV cooling, wafer backside cooling | Helium rerouted at higher cost |
| Silicon wafers | Shin-Etsu, SUMCO, GlobalWafers | Every DRAM and NAND start | 300 mm tight, repricing under way |
| Packaging materials | Namics, Resonac, Henkel, Ajinomoto, Nittobo | Underfill, film, ABF, glass cloth | T-glass and ABF short |

## Helium After The Gulf Disruption

Helium cools wafers, scanners and process chambers and has no effective substitute in many chip steps.[^S223] Qatar supplied roughly a third of the world's helium before Iranian attacks on the Ras Laffan complex in 2026.[^S673] In April, about 200 specialized containers were reported stranded near the Strait of Hormuz, and fabs could store only about six weeks of helium.[^S223]

The worst case for Korea was avoided. By 8 April, Linde and Air Products had signed additional long-term agreements with Samsung and SK hynix for U.S.-sourced helium, and the presidential office said the country had about four months of supply. Air Liquide and Iwatani, which rely more on Qatar, were hit harder.[^S673] No memory output cut attributed to helium appears in the sources reviewed.

The disruption has not ended. On its October call Linde said helium prices are up in every region, that about half of its Asia-Pacific price increase is helium, and that contracts now carry recovery of rerouting costs. It expects Qatar to reach about 75% of previous production, but the limit is transport: land routes to distant ports tie up containers, and there are too few to sustain the detour.[^S674] Linde also expects the market to be long again eventually, which argues against extrapolating today's price.[^S674] China added a temporary helium export restriction on 10 July. It produces only about 1.6% of world supply, so the effect is mostly to protect its own fabs.[^S675]

Related feedstocks followed. Korean inventory of high-purity CO2, used for supercritical cleaning of fine DRAM structures, was reported below one month's use in June as refinery and petrochemical runs fell. Samsung is estimated to use 1,800–2,000 metric tons a month and SK hynix 600–700. Production was not affected at that time.[^S683]

## Tungsten, Molybdenum And NAND Word Lines

Tungsten hexafluoride (WF6) deposits the tungsten films in contacts and word lines. Demand is highest in 3D NAND because each layer needs repeated deposition.[^S676] Chinese controls on tungsten lifted feedstock costs, and tungsten powder is 60–70% of WF6 production cost. China's average WF6 export price reached $149.79 per kilogram in April 2026, up 204% from March.[^S676]

Supply then narrowed outside China. Kanto Denka and Central Glass, with about 2,000–2,200 tons of a global 8,000–9,000 tons, were reported to be ending production from July 2026. SK Specialty and Foosung were reported to be raising 2026 prices by 70–90%. Chinese producers, at around 4,500 tons and nearly half of world capacity, are the alternative, which deepens dependence on the country that controls the ore.[^S676]

Molybdenum is a partial hedge that was coming anyway. SK hynix is replacing part of the tungsten in word lines with molybdenum in its 375-layer NAND because tungsten's resistance rises as lines narrow.[^S580] The switch lowers resistance and WF6 use per bit but requires new solid or chloride precursors, delivery hardware and etch chemistry, so it shifts qualification work to precursor suppliers and does not remove tungsten soon.

## Gallium, Germanium And Rare Earths

China makes about 99% of primary gallium. Its Commerce Ministry said on 24 November 2026 that the U.S.-specific ban on gallium, germanium, antimony and superhard materials will stay suspended until 27 January 2027, a two-month extension. The ban on U.S. military users was never suspended, and all exports still need licenses.[^S677] The original ban dates from December 2024.[^S266]

Silicon DRAM and NAND use little gallium or germanium directly, so the first-order risk sits in RF, optics, power devices and tool components. Rare earths matter more for equipment. The U.S.–China trade truce was extended to 10 July 2027, but Reuters reported that Beijing was weighing wider rare-earth restrictions, including on foreign chip tools that contain Chinese rare earths, if the U.S. chip-equipment bill becomes law.[^S698] That bill had passed Congress and was not confirmed as law on 28 December.[^S290]

## Photoresist And EUV Materials

Photoresist couples directly to scanner throughput, pattern collapse, stochastic defects and line-edge roughness. Japanese companies hold around 80% of the global market and almost all high-end EUV resist.[^S220] That concentration is now being priced. STAR Market Daily reported that JSR, TOK and Shin-Etsu introduced new global pricing on 1 October 2026, and industry sources put JSR lead times at up to four months with further delay possible in 2027.[^S678] Chinese fabs are most exposed: localization is about 3% for KrF resist and below 1% for ArF.[^S678] Industry sources say Chinese fabs use several times more resist than overseas peers at 14 nm and below because of multiple patterning, and CXMT's EUV-free DRAM faces the same arithmetic.[^S678]

Metal-oxide resist (MOR) is the frontier for DRAM. JSR's Korean MOR plant, built to supply Samsung and SK hynix, is now due to reach full operation in early 2027, later than the 2026 mass production reported in May.[^S678][^S220] Lam's competing dry resist, a vapor-deposited alternative, is already ramping in HBM volume manufacturing with low-NA EUV.[^S521] Imec showed in February that raising oxygen in the post-exposure bake improved MOR photo-speed by 15–20%.[^S221] With ASML unable to meet scanner demand through 2028, faster resist works like extra scanner capacity.[^S574]

Ownership may change too. Mitsui Chemicals confirmed in November that it is exploring options that include acquiring JSR from Japan Investment Corp., in a deal Nikkei valued at more than ¥1.3 trillion. No decision has been announced.[^S679] JSR is separately planning a Taiwan resist plant for as early as 2028.[^S220]

```mermaid
flowchart LR
    EUV["EUV scanner, supply short to 2028"] --> CAR["Chemically amplified resist"]
    EUV --> MOR["Metal-oxide resist<br/>JSR Korea plant early 2027"]
    EUV --> Dry["Dry resist<br/>Lam Aether, in HBM production"]
    CAR --> Dose["Dose, defects, line roughness"]
    MOR --> Dose
    Dry --> Dose
    Dose --> DRAM["1c and 1d DRAM, HBM die yield and throughput"]
```

## CMP, Cleans And Process Materials

Entegris is the best public proxy because it sells post-CMP and post-etch cleans, ALD/CVD precursors, slurries, specialty gases, filtration, fluid handling and wafer carriers.[^S216] Third-quarter 2026 sales were a record $1,005.7 million, up 25%, against $811.9 million in the first quarter.[^S682][^S217] Unit-driven revenue grew 20%, more than twice the roughly 8% growth in wafer starts it expects for 2026, which is direct evidence of rising content per wafer.[^S682] It won several CMP process-of-record positions at leading memory makers and guided the fourth quarter to $1,025–1,055 million.[^S682]

CMP matters more as bonding spreads. DRAM contacts, NAND stacks and wafer bonding all depend on flatness, dishing control, defect removal and post-CMP cleans. Surface particles, copper dishing, dielectric erosion and wafer bow become bonding defects or latent failures. Slurry, pad, clean and filtration are therefore tuned as one process stack.[^S218]

Materials companies do not escape memory cycles: if wafer starts fall, consumable demand falls. Their offsets are content per wafer and qualification stickiness, which is why proximity to TSMC, Samsung and SK hynix is as valuable as nominal capacity.[^S219][^S220]

## Silicon Wafers

Wafers were the last large input to recover. Shin-Etsu said the 300 mm market grew by a mid-single-digit percentage in the September quarter and just over 10% on the year. From October it began price increases on volumes beyond existing commitments and for customers without long-term agreements, and customers are opening talks on their next contracts early.[^S681] New capacity in the first half of 2027 will be limited brownfield expansion.[^S681]

Commercial Times reported that new 2027 contracts could rise 15–25% for epitaxial wafers and more than 40% for polished wafers, the type memory uses most.[^S680] SUMCO's president has said that increases of 5–10% would fall far short of the cost of new plants and ruled out near-term greenfield expansion.[^S680] HBM adds to the load: Micron's trade ratio of HBM to standard DRAM wafers rises from about 3:1 at HBM3E to about 4:1 at HBM4E.[^S271] With SK hynix's operating margin at 80%, wafer inflation is affordable for memory makers;[^S269] the risk is availability in 2028.

## Bulk Gas Plants, Purity And Water

A gas supplier's role includes onsite plants, purification, cylinder logistics, safety and analytics. Air Liquide agreed in June 2026 to invest nearly €200 million in Korea for SK hynix's Cheongju packaging and test facility, with a nitrogen unit due in late 2027, which ties industrial gas directly to HBM back-end capacity.[^S222]

The usual constraint is purity before volume. Parts-per-trillion contamination, metal ions, particles or moisture can change yield, so suppliers sell a system of chemical, purifier, filter, valve, container and field support.[^S216] Ultrapure water, exhaust and abatement gate greenfield sites in the same way. A tool order is not productive until gases, chemicals, water and waste streams are qualified.

## Packaging Materials: T-Glass, ABF And HBM Encapsulation

**Glass cloth.** T-glass is the low-expansion fiber cloth that keeps large substrates flat. Nittobo is the main supplier. It has committed ¥80 billion to semiconductor materials in Japan and Taiwan and targets three times its March 2026 capacity by March 2029. Its president said the expansion will not be enough.[^S546] Nikkei reported that NVIDIA, Microsoft, Google and Amazon had booked most of its premium cloth for the year.[^S546] Nittobo completed planned price increases and had no more scheduled as of August.[^S546]

**ABF film.** Ajinomoto holds a reported 95% or more of build-up film. Substrates are growing from about 90 × 90 mm in 2026 to 110 × 110 mm in 2028 on Ibiden's roadmap, with more layers, so film demand rises faster than package units.[^S684] Unimicron's chairman projects a 20% shortfall in critical materials in 2027, naming low-expansion glass cloth, copper-clad laminate and ABF.[^S539] Substrate consequences are in [02-substrate-interposer-osat.md](02-substrate-interposer-osat.md).

**HBM encapsulation.** Two material systems compete. SK hynix's Advanced MR-MUF reflows all bumps together and fills the gaps with liquid molding compound; it is used in the HBM4E product that entered mass production in December.[^S282] Samsung uses thermocompression with non-conductive film (TC-NCF).[^S347] SK hynix told Hot Chips that filling gaps half as wide in 16-high stacks while controlling warpage on dies below 50 microns is the main manufacturing challenge, and that thinner dies leave more oxide, which conducts heat poorly.[^S336] Encapsulant viscosity, filler size and thermal conductivity are therefore yield variables. The shift toward 8-high HBM4E relaxes gap-fill difficulty but uses more encapsulant, base dies and bonding steps per bit.

**Non-conductive film also appears in EMIB-T.** Film under the bridge can trap air bubbles during bonding, one of two problems cited for low substrate yields.[^S542] Materials know-how from HBM is moving into the substrate.

## Bonder Suppliers

TC-bonder and hybrid-bonder suppliers (Hanmi, ASMPT, Hanwha Semitech, SEMES and Besi) are covered in [02-substrate-interposer-osat.md](02-substrate-interposer-osat.md). The materials point is that hybrid bonding removes bumps, underfill and film from the HBM stack and replaces them with CMP slurry, plasma activation, cleans and dielectric films. Each delay to hybrid bonding preserves the market for encapsulants and film, and each adoption step moves spending to front-end materials.

## Supply Chain And Geopolitics

Materials supply is regionally concentrated and the concentration differs by input: Japan for resist, glass cloth, build-up film and wafers; the United States and Qatar for helium; China for tungsten, gallium and rare earths; Europe and the United States for industrial gases and purity systems. The 2026 shocks hit each region in turn, and Korea, which hosts most HBM output, sits downstream of all of them.

Qualification is the second barrier. A customer cannot swap a slurry, resist, gas or underfill casually. A new material must pass tool compatibility, defectivity, electrical, reliability, storage, safety and environmental gates. That protects incumbents, and it also means a sudden loss of supply cannot be repaired quickly. Memory makers responded in 2026 as they did in equipment: longer contracts, second sources and higher accepted prices.

## KPI Watchlist

- 27 January 2027: expiry of China's gallium, germanium and antimony pause, and any rare-earth response to the U.S. equipment bill.
- Helium container availability and transit through Hormuz.
- WF6 contract prices, share of Chinese supply at Korean fabs, and the pace of molybdenum adoption at Samsung, SK hynix and Kioxia.
- 2027 wafer contract prices and any greenfield announcement by SUMCO or Shin-Etsu.
- JSR's Korean MOR plant ramp and its ownership.
- Entegris unit-driven growth against wafer starts as a gauge of content per wafer.
- T-glass and ABF allocation, plus the second supplier for each.
- Encapsulant and film choices for HBM4E 12-high and HBM5.

Materials intensity rises when process windows narrow, and DRAM, NAND, HBM and package scaling are narrowing them together. In 2026 suppliers gained pricing power from scarcity as well as from performance, and the scarcity premium in helium, tungsten and glass cloth should be expected to fade as capacity arrives.

## Database Links

Read this file with [01-wafer-fab-equipment-vendors.md](01-wafer-fab-equipment-vendors.md) for tool context, [02-substrate-interposer-osat.md](02-substrate-interposer-osat.md) for substrates and bonders, [08-manufacturing-process/01-dram-process-flow.md](../08-manufacturing-process/01-dram-process-flow.md) and [08-manufacturing-process/02-3d-nand-process-flow.md](../08-manufacturing-process/02-3d-nand-process-flow.md) for process modules, [08-manufacturing-process/03-hbm-packaging-process-flow.md](../08-manufacturing-process/03-hbm-packaging-process-flow.md) for underfill and thermal materials, and [10-macro-drivers/03-geopolitics-export-controls.md](../10-macro-drivers/03-geopolitics-export-controls.md) for trade controls.

## Sources

[^S216]: Product Catalog, Entegris, accessed 2026-07-06, no stable page publish date listed, https://www.entegris.com/en/home/products.html
[^S217]: Chip Gear Firm Entegris Tops Targets On AI-Fueled Demand, Investor's Business Daily, published 2026-04-30, https://www.investors.com/news/technology/entegris-stock-entg-q1-2026-earnings/
[^S218]: Entegris Stock Rises After Chip-Gear Maker's Q4 Beat, Guidance, Investor's Business Daily, published 2026-02-10, https://www.investors.com/news/technology/entegris-stock-entg-q4-2025-earnings/
[^S219]: These overlooked stocks are a backdoor way to play the AI chip boom, MarketWatch, published 2026-01-31, https://www.marketwatch.com/story/these-overlooked-stocks-are-a-backdoor-way-to-play-the-ai-chip-boom-7157eab9
[^S220]: JSR to build first Taiwan photoresist plant to co-develop advanced resists with TSMC, Tom's Hardware, published 2026-05-05, https://www.tomshardware.com/tech-industry/jsr-to-build-first-taiwan-photoresist-plant-to-co-develop-advanced-resists-with-tsmc
[^S221]: Imec's new post-exposure bake method speeds up EUV chipmaking tools, Tom's Hardware, published 2026-02-27, https://www.tomshardware.com/tech-industry/semiconductors/imecs-new-post-exposure-bake-method-speeds-up-euv-chipmaking-tools-boosting-production-for-the-most-advanced-chips-20-percent-gain-in-photoresist-improvement-from-increased-oxygen-concentration
[^S222]: Air Liquide Invests $233 Million in South Korea to Back SK Hynix's AI Chips Production, Wall Street Journal, published 2026-06, exact day not captured in accessed search result, https://www.wsj.com/tech/air-liquide-invests-233-million-in-south-korea-to-back-sk-hynixs-ai-chips-production-92fde1f1
[^S223]: Air Liquide opens Taiwan factory as helium shortage tightens around chip makers, Tom's Hardware, published 2026-04, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/semiconductors/air-liquide-opens-taiwan-factory-as-helium-shortage-tightens-around-chip-makers
[^S266]: China bans exports to US of gallium, germanium, antimony in response to chip sanctions, Associated Press, published 2024-12-03, https://apnews.com/article/6b4216551e200fb719caa6a6cc67e2a4
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S290]: Trump says he won't sign chip export control bill but will let it become law, ABC News, published 2026-12-28, https://abcnews.com/Politics/trump-sign-chip-export-control-bill-become-law/story?id=139199507
[^S347]: SK hynix Hits HBM4E Mass Production Milestone, Betting on 8-High over 12-High as NVIDIA Demand Reportedly Shifts, TrendForce News, published 2026-12-28, https://www.trendforce.com/news/2026/12/28/news-sk-hynix-hits-hbm4e-mass-production-milestone-betting-on-8-high-over-12-high-as-nvidia-demand-reportedly-shifts/
[^S521]: Q1 FY2027 Lam Research Earnings Call Transcript, LSEG via Lam Research Investor Relations, published 2026-10-21, https://filecache.investorroom.com/mr5ir_lamresearch2/1525/LRCX-USQ_Transcript_2026-10-21.pdf
[^S539]: Unimicron Warns of IC Substrate Crunch: Up to 30-Month Equipment Lead Times, 20% Material Gap in 2027, TrendForce News, published 2026-10-20, https://www.trendforce.com/news/2026/10/20/news-unimicron-warns-of-ic-substrate-crunch-up-to-30-month-equipment-lead-times-20-material-gap-in-2027/
[^S542]: Google Reportedly Sticks With Intel EMIB-T Despite 35% Substrate Yields as HumuFish Schedule Tightens, TrendForce News, published 2026-10-22, https://www.trendforce.com/news/2026/10/22/breaking-google-reportedly-sticks-with-intel-emib-t-despite-35-substrate-yields-as-humufish-schedule-tightens/
[^S546]: Nittobo Raises FY2027 Net Profit Forecast by JPY 3B; No Further T-Glass Price Hikes Planned, TrendForce News, published 2026-08-06, https://www.trendforce.com/news/2026/08/06/news-nittobo-raises-fy2027-net-profit-forecast-by-jpy-3b-no-further-t-glass-price-hikes-planned/
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
[^S574]: ASML Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-14, https://www.fool.com/earnings/call-transcripts/2026/10/14/asml-asml-q3-2026-earnings-call-transcript/
[^S580]: SK hynix to Mass Produce 375-Layer NAND by Year-End, Introduce Molybdenum, The Elec, published 2026-06-11, https://www.thelec.net/news/articleView.html?idxno=11210
[^S673]: Samsung, SK hynix Secure Long-Term U.S. Helium Supply Deals, The Elec, published 2026-04-08, https://www.thelec.net/news/articleView.html?idxno=6422
[^S674]: Linde Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-29, https://www.fool.com/earnings/call-transcripts/2026/10/29/linde-lin-q3-2026-earnings-call-transcript/
[^S675]: China Curbs Helium Exports Amid Global Supply Risks; Critical for EUV and Advanced Chipmaking, TrendForce News, published 2026-07-13, https://www.trendforce.com/news/2026/07/13/news-china-curbs-helium-exports-amid-global-supply-risks-critical-for-euv-and-advanced-chipmaking/
[^S676]: Key Semiconductor Gas WF6 Prices Reportedly Surge Over 200% as Supply Tightens Ahead of Japan Output Cuts, TrendForce News, published 2026-06-12, https://www.trendforce.com/news/2026/06/12/news-key-semiconductor-gas-wf%E2%82%86-prices-reportedly-surge-over-200-in-china-as-supply-tightens-ahead-of-japan-output-cuts/
[^S677]: China Extends Gallium, Germanium, Antimony Export Ban Pause to January 27; Licenses Still Required, Tech Times, published 2026-11-25, https://www.techtimes.com/articles/331482/20261125/china-extends-gallium-germanium-antimony-export-ban-pause-january-27-licenses-still-required.htm
[^S678]: Photoresist Squeeze Threatens China's Advanced-Node Push as JSR Lead Times Reportedly Hit 4 Months, TrendForce News, published 2026-12-01, https://www.trendforce.com/news/2026/12/01/breaking-photoresist-supply-squeeze-threatens-chinas-advanced-node-push-as-jsr-lead-times-reportedly-hit-4-months/
[^S679]: Mitsui Chemicals Eyes Record $8.2B JSR Acquisition to Expand EUV Materials Business, TrendForce News, published 2026-11-05, https://www.trendforce.com/news/2026/11/05/news-mitsui-chemicals-eyes-record-8-2b-jsr-acquisition-to-expand-euv-materials-business/
[^S680]: 12-inch Wafer Price Hikes Loom for 2027 as AI Demand Tightens Supply, with LTAs Reportedly Up 15-40%+, TrendForce News, published 2026-09-25, https://www.trendforce.com/news/2026/09/25/news-12-inch-wafer-price-hikes-loom-for-2027-as-ai-demand-tightens-supply-with-ltas-reportedly-up-15-40/
[^S681]: Summary of Telephone Conference on Financial Results for the First Half Ended September 30, 2026, Shin-Etsu Chemical, published 2026-10-27, https://www.shinetsu.co.jp/wp-content/uploads/2026/08/20261027_summary_E.pdf
[^S682]: Entegris Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-29, https://www.fool.com/earnings/call-transcripts/2026/10/29/entegris-entg-q3-2026-earnings-call-transcript/
[^S683]: Korea's High-Purity CO2 Inventory Reportedly Falls Below One Month; Samsung, SK hynix Under Pressure, TrendForce News, published 2026-06-29, https://www.trendforce.com/news/2026/06/29/news-koreas-high-purity-co%e2%82%82-inventory-reportedly-falls-below-one-month-samsung-sk-hynix-under-pressure/
[^S684]: The state of ABF substrates in data center silicon in 2026, Tom's Hardware, published 2026-09-10, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-abf-substrates-in-data-center-silicon-in-2026-solving-the-supply-crunch-and-material-wall-beneath-every-ai-accelerator
[^S698]: U.S., China Extend Trade Truce to July 2027, but Chip Export Bill Could Reignite Trade Tensions, TrendForce News, published 2026-12-24, https://www.trendforce.com/news/2026/12/24/news-u-s-china-extend-trade-truce-to-july-2027-but-chip-export-bill-could-reignite-trade-tensions/
