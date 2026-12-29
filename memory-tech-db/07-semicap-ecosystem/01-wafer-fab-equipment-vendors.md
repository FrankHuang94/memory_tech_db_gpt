# Wafer Fab Equipment Vendors: ASML, Applied Materials, Lam Research, Tokyo Electron, And KLA

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- DRAM is the fastest-growing equipment segment. SEMI's December forecast puts DRAM tool sales at $46.1 billion in 2026 (+65%), a further 43.2% higher in 2027 and $78.8 billion in 2028; NAND tools reach $16.6 billion in 2026 (+56.3%) and then slow.[^S280]
- ASML cannot build enough scanners. It expects about 65 low-NA EUV systems in 2026, plans 30% more capacity in 2027, and says planned output for both 2027 and 2028 will not fully meet customer demand.[^S574]
- Memory is now 46% of ASML's net system sales, 46% of Lam's systems revenue, 44% of Tokyo Electron's new-equipment sales and 42% of Applied's semiconductor systems sales. KLA is the laggard at 28% but guides to about 40% for the December quarter.[^S574][^S521][^S522][^S520][^S524]
- China was still 25–36% of September-quarter sales at Applied, Lam, KLA and Tokyo Electron, just as Congress passed the MATCH Act provisions on allied tools and servicing. The bill was not confirmed as law on 28 December.[^S520][^S521][^S524][^S522][^S290]
- The binding constraint has moved into components. Samsung and SK hynix are reported to be sourcing mass flow controllers directly because shortages at HORIBA threaten tool deliveries from January 2027.[^S529]
- High-NA EUV has a memory date: Samsung plans to use it in DRAM volume manufacturing by 2028.[^S588]

Wafer fab equipment is the memory industry's leading capacity indicator. A vendor can announce a fab shell or a cleanroom, but useful output depends on whether scanners, deposition chambers, etchers, cleaners, process-control tools, spares, field-service teams and trained process engineers arrive on schedule. HBM, advanced DRAM, high-layer NAND, wafer bonding and advanced packaging load the tool families differently: ASML holds the lithography bottleneck; Applied Materials spans deposition, etch, CMP and process integration; Lam Research has the highest etch and deposition intensity in memory; Tokyo Electron covers tracks, etch, deposition, cleaning, probe and bonding; and KLA sells yield learning through inspection and metrology.[^S196][^S199][^S201][^S202][^S203]

```mermaid
flowchart TB
    Memory["AI memory capex<br/>DRAM, HBM, NAND"] --> Litho["Lithography<br/>ASML EUV and DUV, TEL tracks"]
    Memory --> Films["Deposition and materials<br/>Applied, Lam, TEL, ASM, Kokusai"]
    Memory --> Etch["Etch, strip, clean<br/>Lam, TEL, Applied"]
    Memory --> Control["Inspection and metrology<br/>KLA, ASML, Applied"]
    Parts["Component limits<br/>mass flow controllers, sensors, specialty steel"] --> Litho
    Parts --> Films
    Parts --> Etch
    Litho --> DRAM["1c and 1d DRAM, HBM die"]
    Films --> NAND["3D NAND stacks, capacitors, interconnect"]
    Etch --> NAND
    Control --> Yield["Yield ramp, overlay, defect density"]
    DRAM --> Yield
    NAND --> Yield
    Yield --> Output["Sellable memory bits and qualified HBM stacks"]
```

## Market Size And Forecast

SEMI's year-end forecast raised 2026 total equipment sales to $182 billion (+35.1% from $134.7 billion), with $240 billion in 2027 and $279 billion in 2028.[^S280][^S281] In July the same association had projected $165.9 billion, $201.2 billion and $229.5 billion.[^S281] For comparison, the forecast in circulation at the start of 2026 was $145 billion for 2026 and $156 billion for 2027.[^S215] Each revision has been driven by DRAM and leading-edge logic.

| SEMI, December 2026 | 2026 | 2027 | 2028 |
|---|---|---|---|
| Total equipment | $182B (+35.1%) | $240B | $279B |
| Wafer fab equipment | $156.7B (+34.1%) | $206.9B (+32%) | $239.6B (+15.8%) |
| DRAM equipment | $46.1B (+65%) | about $66B (+43.2%, derived) | $78.8B (+19.5%) |
| NAND equipment | $16.6B (+56.3%) | about $20B (+20.2%, derived) | $20.8B (+4.3%) |
| Foundry and logic | $80.4B (+22.6%) | +29% | $123.4B (+19%) |

Source: SEMI data as reported by The Elec and IN Electronics & Design.[^S280][^S281] DRAM tools rise from 23.9% of WFE in 2025 to 32.9% in 2028 on these numbers.[^S280]

Vendors describe the same market. Lam and KLA put 2026 WFE in the mid-$150 billion range and 2027 above $200 billion; Lam expects DRAM to lead percentage growth in 2027, ahead of leading-edge foundry/logic and NAND.[^S521][^S524] Tokyo Electron is slightly higher, at about $160 billion and more than $210 billion, and sizes DRAM at the high-$40 billion range in 2026 and the low-$70 billion range in 2027.[^S523] Kokusai Electric expects 2027 WFE to grow about 35% for customers outside China and about 10% for local Chinese customers.[^S526]

The orders run ahead of the memory price cycle. NAND contract prices are forecast to fall from 1Q27 and conventional DRAM contract prices from 1Q28 in TrendForce's base case, with 4Q27 as the bear case.[^S293][^S294] Tools ordered for 2028 will therefore be installed into a softer price environment if that forecast holds. Kokusai gave an early sign that order intake may be peaking: it said first-half orders contained special factors and are unlikely to rise significantly from this level.[^S526]

## Why WFE Matters For Memory

Leading-edge DRAM uses EUV and DUV lithography, capacitor modules, high-k dielectrics, metal contacts, tight overlay and aggressive defect control. HBM starts with advanced DRAM wafers and then adds TSV, thinning, stacking and package-level test. 3D NAND is less lithography-led than logic but exceptionally etch- and deposition-led, because every layer increase requires taller film stacks, deeper channel holes, staircase contacts, cleaning, inspection and stress control.

The ramp phase determines which tool is scarce. During construction, power, water, gas, exhaust and tool-install labor gate the schedule. During first silicon the constraint shifts to chamber matching, overlay calibration, particles and etch profile. During volume ramp it becomes uptime, spares, field-service response and excursion containment. Lam says cleanroom space and component supply will both keep chipmakers and equipment companies from meeting demand in full during 2027.[^S521] SK hynix is reported to have pulled forward the opening of its first Yongin cleanroom by three months, to February 2027, which turns tool delivery into the next gate.[^S529]

WFE orders are therefore a leading indicator and an imperfect output metric. SK hynix's ASML order signals advanced DRAM wafer capacity, while the Applied collaborations with SK hynix and Micron show process integration moving upstream into the tool vendor relationship.[^S197][^S198]

## Vendor Map

| Vendor | Core WFE role | Memory exposure, latest quarter | China share | Main constraint |
|---|---|---|---|---|
| ASML | EUV, DUV, computational lithography, metrology | 46% of net system sales, 3Q26; memory system sales guided to grow about 75% in 2026 | About 20% of 2026 sales | EUV and immersion output through 2028 |
| Applied Materials | Deposition, etch, CMP, implant, metrology, bonding, integration | DRAM 33% and flash 9% of semiconductor systems, quarter ended 25 October | 25% | Module attach, fab readiness |
| Lam Research | Etch, deposition, strip/clean, plating, dry resist | Memory 46% of systems: non-volatile 26%, DRAM 20%, quarter ended 27 September | 35% | Components, NAND upgrade scheduling |
| Tokyo Electron | Tracks, etch, deposition, cleaning, probers, bonding | DRAM 34% and non-volatile 10% of new-equipment sales, July–September | 36.4% | Components, cost of expedited delivery |
| KLA | Inspection, metrology, process-control software | Memory 28% of process-control systems; about 40% guided for December, DRAM 84% of that | 34% | Long-lead supply chain, memory cost inside its own tools |
| ASM International | ALD, epitaxy, PECVD | Memory growing strongly, led by HBM-related DRAM; share not disclosed | Not disclosed; China drives its mature logic sales | Supply chain tightness |
| Kokusai Electric | Batch deposition and treatment | DRAM strong, NAND capacity investment returning | Local Chinese orders extend into the year to March 2029 | Capacity near ¥500 billion of sales |

Sources: company releases, briefings and calls.[^S574][^S520][^S521][^S522][^S524][^S525][^S526]

## ASML: Lithography Scarcity

ASML's EUV systems are the only production path for the most advanced lithography layers, and its DUV systems remain necessary for other layers inside EUV-enabled fabs.[^S196] Its NXE systems print features with 13 nm resolution; the EXE High-NA systems, at 0.55 numerical aperture, reach 8 nm.[^S196]

Third-quarter 2026 sales were a record €11.7 billion. Net system sales of €8.4 billion included €4.1 billion of EUV and one High-NA system, and split 54% logic to 46% memory. ASML guides 2026 sales to €44–45 billion, about 36% above the €32.7 billion of 2025, with logic system sales up about 10% and memory system sales up about 75%.[^S574][^S195] Management attributes the memory growth to customer capacity expansion plus rising EUV adoption on advanced DRAM nodes.[^S574]

Capacity limits 2027 and 2028. ASML expects about 65 low-NA EUV systems in 2026 against 44 in 2025, plans 30% more low-NA EUV and immersion capacity in 2027, and is studying growth above 30% for 2028. It is taking orders for 2028 and hearing interest for 2029 and 2030.[^S574] Two offsets help memory customers. Productivity upgrades raise output on installed scanners, and the NXE:3800F, specified at 260 wafers per hour, ships in small quantities from early 2027. Price increases on the most critical products have been agreed; they affect 2027 partly and 2028 fully.[^S574]

SK hynix's March 2026 purchase of 11.9 trillion won of EUV equipment, deliverable by the end of 2027, was the first public evidence of this race; reporting at the time estimated about 30 machines.[^S197] Korean press now reports that Samsung and SK hynix are each committing between 10 trillion and 20 trillion won. That is unconfirmed by the companies.[^S486]

High-NA has moved from evaluation to a dated plan. Samsung and ASML said on 8 September 2026 that Samsung intends to introduce High-NA into DRAM high-volume manufacturing by 2028, which the companies call an industry first.[^S588] Reporting places first use at the sub-10 nm "0a" generation after 1d, on one or two layers.[^S486] The 2025–2026 volume window ASML once attached to the EXE platform therefore did not extend to DRAM.[^S196]

China is the inverse case. ASML expects the region at about 20% of 2026 sales.[^S574] A think-tank estimate credits CXMT with about 42 immersion scanners and YMTC with at least seven NXT:2050i systems, and the Financial Times reported in September that Chinese memory makers held enough lithography tools for three years of expansion.[^S530] Those tools need parts and service, which is the exposure the MATCH Act targets.

## Applied Materials: Materials Engineering Breadth

Applied has the broadest process portfolio in the group, spanning ALD, CVD, CMP, ECD, epitaxy, etch, hybrid bonding, implant, metrology, PVD and thermal processing.[^S199] DRAM needs capacitor and contact engineering, NAND needs films, etch, CMP and bonding, and HBM needs front-end DRAM plus TSV and package-adjacent modules.

The fiscal fourth quarter, ended 25 October 2026, set a record at $10.41 billion of revenue, up 53%. Semiconductor Systems contributed $8.0 billion, with DRAM at 33% (26% a quarter earlier), flash at 9% and foundry/logic at 58%. Applied guided the next quarter to $11.1 billion ±$0.5 billion and expects its systems business to grow more than 40% in calendar 2026, up from the "more than 30%" it gave in May.[^S520][^S198] In June it introduced an epitaxy system that brings logic-style source/drain growth into DRAM peripheral transistors, along with CMP, deposition and eBeam tools for HBM and logic stacking.[^S589]

Applied is also buying into the package boundary. It announced the NEXX panel-deposition acquisition in May and in October agreed to lift its stake in hybrid-bonder maker Besi to about 20%, subject to U.S. antitrust review.[^S198][^S699] Kioxia, Intel, Besi and UCLA joined SK hynix, Micron, TSMC and others at its EPIC research center, which now has 15 partners.[^S520] The test for investors is whether those collaborations convert into process-of-record wins at 1d DRAM and beyond.

## Lam Research: Memory Etch And Deposition Leverage

Lam has the largest installed base of NAND systems by its own account and the clearest memory-process leverage among the U.S. vendors.[^S521] September-quarter revenue was $8.22 billion, up 22% sequentially, against $5.84 billion in the March quarter.[^S521][^S200] Memory systems revenue rose 120% year on year to a record. Within it, NAND grew about 40% sequentially on conversions to 256-layer-class and higher devices, with first spending on 384-layer-class devices; DRAM spending went to 1α, 1β and 1γ upgrades.[^S521] Guidance for December is $8.6 billion ±$0.4 billion, which Lam says would have been higher without supply constraints.[^S521]

Three product points matter for memory. Aether dry resist is already ramping in HBM volume manufacturing with low-NA EUV, and Lam raised its cumulative revenue expectation for the product to about $2.5 billion by the end of the decade. Akara conductor etch is being adopted for high-aspect-ratio DRAM and logic features. Syndion TSV etch and Striker ALD liners have won further HBM positions.[^S521]

Lam also argues that storage tiers will drive NAND tool demand alongside layer counts. It calculates that SLC-class NAND for low-latency AI tiers cuts bits per device by roughly two thirds relative to TLC, so each percentage point of bits that moves to SLC needs about 2% more wafer capacity.[^S521] This depends on customers adopting the tier. On DRAM, Micron's decision to skip 4F² and go to 3D DRAM would raise etch and deposition intensity sooner, in Lam's view; Samsung, SK hynix and CXMT are still pursuing 4F².[^S521][^S299]

The competitive risk is specific. Tokyo Electron reports its first DRAM conductor-etch process of record, in capacitor mask etch, and production orders for cryogenic NAND channel-hole etch.[^S522] Both overlap Lam's core memory positions.

## Tokyo Electron: Tracks, Etch, Cleaning, Bonding

Tokyo Electron holds more than 90% of the coater/developer market and almost all of the High-NA track position, so it gates EUV layers alongside ASML.[^S523][^S202] It also sells deposition, dry etch, wafer cleaning, probers and bonding/debonding, and it describes itself as number two in dry etch and cleaning.[^S202]

July–September 2026 sales were ¥935.0 billion. DRAM customers took 34% of new-equipment sales, up 45% sequentially, and non-volatile memory took 10%.[^S522] The company guides the year to March 2027 to ¥3.7 trillion of sales (+51.4%) and ¥1.169 trillion of operating income.[^S522] Prober shipments are expected to rise about 60% as test insertions multiply, and customers are already inquiring for 2027 and 2028.[^S522][^S523] A July 2026 earthquake hit the Kumamoto plant that builds its tracks and cleaning systems; the company says recovery was swift, but the event shows how concentrated track supply is.[^S522]

China rose to 36.4% of quarterly sales, with a low-30s share expected for the full year.[^S522] Management sees no sign in customer discussions of a slowdown in 2028.[^S523]

## KLA: Yield, Inspection, And Process Control

KLA sells process control across wafers, reticles, packages and substrates, plus software.[^S203] September-quarter revenue was $4.14 billion, up 29% year on year. Memory was only 28% of process-control systems revenue, but December guidance of $4.7 billion ±$0.2 billion assumes about 40%, of which DRAM is 84%.[^S524] That swing is consistent with a late-arriving yield phase: process control spending rises once enough DRAM tools are installed and the customer is fighting overlay, variability and excursions.

Advanced packaging is the second driver. KLA expects about $1.1 billion of packaging process-control systems revenue in 2026, up more than 70%.[^S524] HBM raises the cost of a bad die because one failing layer can scrap a stack, and hybrid-bonded interfaces, interposers and substrates add inspection surfaces. KLA also reports a cost the rest of the chain shares: high memory prices for the image-processing computers in its tools are offsetting operating leverage.[^S524]

## ASM International And Kokusai Electric

The deposition specialists are gaining from both logic and DRAM. ASM International reported record third-quarter revenue of €1,159 million, up 44% at constant currency, with memory sales growing strongly in HBM-related DRAM, and projects more than €5.7 billion for 2027, its former 2030 target.[^S525] Kokusai Electric, a batch-deposition supplier to DRAM and NAND makers, expects NAND and DRAM equipment spending each to rise about 30% in 2027 and sales in its next fiscal year to increase about 40%. Some of its orders, mainly from local Chinese DRAM and logic customers, are for revenue in the year to March 2029.[^S526]

## Toolchain Linkages By Memory Product

```mermaid
flowchart LR
    DRAM["Advanced DRAM and HBM die"] --> EUV["ASML EUV, TEL tracks, Lam dry resist"]
    DRAM --> Mat["Applied, ASM, Kokusai films and epitaxy"]
    DRAM --> EtchLam["Lam and TEL capacitor and conductor etch"]
    NAND["3D NAND"] --> Dep["Lam, TEL, Applied, Kokusai deposition"]
    NAND --> HAR["Lam and TEL cryogenic channel etch"]
    NAND --> Bond["Wafer-to-wafer bonding"]
    HBM["HBM stack"] --> Thin["TSV etch, liner, plating, thinning"]
    HBM --> Stack["TC or hybrid bonders, see file 02"]
    EUV --> KLA["KLA and ASML inspection and metrology"]
    Mat --> KLA
    HAR --> KLA
    Thin --> KLA
    KLA --> Yield["Known-good die and stack yield"]
```

For advanced DRAM and HBM die, the highest-value buckets are lithography, tracks, deposition, etch, CMP, cleaning and process control. For 3D NAND, value shifts toward deposition and high-aspect-ratio etch because higher layer counts and bonded-array strategies make film uniformity, channel etch, staircase contacts and bonding yield central to bit cost.[^S005] Molybdenum word lines, now entering SK hynix's 375-layer NAND, add a deposition-tool change on top of the materials change.[^S580] TC bonders and hybrid bonders are covered in [02-substrate-interposer-osat.md](02-substrate-interposer-osat.md).

## Lead Times And The Component Bottleneck

Tool lead times have lengthened and the cause sits one tier down. Mass flow controllers, which meter gas in etch and deposition chambers, account for about 2% of equipment value. HORIBA holds roughly 60% of the market and MKS about 20%; lead times on certain HORIBA models have reached 100 weeks.[^S528] The Elec reports that Samsung is evaluating alternatives to HORIBA across all processes and that SK hynix has sent procurement staff to Japan after suppliers warned they could miss delivery dates, with disruption possible from January 2027.[^S529] Applied, Lam and Tokyo Electron are reported to have secured much of the available output, which leaves Korean and Chinese tool makers shortest.[^S529]

This changes how to read guidance. When Lam and Tokyo Electron miss or trim a quarter, parts and customer cleanroom readiness are now more likely causes than demand. It also means that memory suppliers with weaker component access, including those relying on Korean second-source tools, face delays that do not show in headline capex.

## Competitive And Geopolitical Issues

**Concentration.** No single vendor can equip a memory fab, but each leader can be sole or near-sole source in a critical module: ASML in EUV, Tokyo Electron in tracks, KLA where defect discovery defines yield learning.

**Export controls.** The Export Controls Modernization Act (S. 6088) passed the Senate on 20 December and the House on 21 December 2026. It includes the MATCH Act, which directs Commerce to identify chokepoint equipment, gives allied countries 150 days to align, and allows U.S. jurisdiction to be asserted over foreign tools and their servicing if they do not.[^S289][^S291] The named tools include immersion DUV, TC bonders, hybrid bonders and TSV etch and deposition; cryogenic etch and electrostatic chucks are flagged for possible control.[^S291] President Trump said on 27 December that he would not sign the bill but would let it become law. As of 28 December it was not confirmed as law.[^S290] Fabs in China already owned by companies headquartered outside China are excluded from the countrywide controls, which could cover Samsung in Xi'an and SK hynix in Wuxi and Dalian.[^S289][^S291] ASML has said the measure would weaken its ability to service tools in China.[^S530]

**Exposure.** Dollar exposure is large even as shares fall. Applied sold $2.64 billion into China in the quarter, 35% more than a year earlier, while the share dropped to 25% from 29%.[^S520] Lam's China share jumped to 35% from 26% in June and is guided significantly lower for December; KLA expects a high-20s share for calendar 2026.[^S521][^S524] Lam's figure includes multinational customers' fabs in China, so country totals overstate what the bill would remove.

**Chinese toolmakers.** Domestic suppliers have demand they cannot yet ship. Third-quarter revenue at NAURA rose only 1.31% to RMB 11.31 billion, while its backlog is put at about RMB 85 billion.[^S527][^S528] AMEC's nine-month revenue rose 28% to RMB 10.33 billion. Piotech's quarterly net profit rose 135%, and it has qualified a wafer-to-wafer hybrid bonder with a customer.[^S527] Memory is about 60% of AMEC's business and more than 70% of Piotech's orders, reflecting YMTC and CXMT expansion.[^S528] Lithography remains the gap: SMEE's spin-off AMIES leads China's advanced-packaging steppers, but its proven systems are believed limited to about 90 nm and above.[^S531] YMTC's homegrown-tool line shows the direction of travel; the near-term result is bifurcation, with Chinese tools gaining in etch, deposition and cleaning and foreign tools retained in lithography and process control.[^S187][^S188]

## KPI Watchlist

- ASML low-NA EUV shipments against the 65-system 2026 plan, the 2028 capacity decision, and any DRAM customer that dates High-NA after Samsung.
- DRAM share of Applied and Tokyo Electron systems sales, and whether KLA's memory mix reaches the guided 40%.
- Lam's NAND revenue once 200-layer-class conversions finish, which management expects in 2027, and whether SLC tiers appear in customer capacity plans.
- Mass flow controller lead times and any first-quarter 2027 delivery slip at SK hynix Yongin or Samsung Pyeongtaek.
- Allied responses to the MATCH Act, especially on servicing installed immersion scanners.
- Order cancellations or push-outs for 2028. They would be the first equipment signal that falling NAND and DRAM contract prices are reaching capex.

The key cross-vendor metric is tool-to-output conversion. If tool deliveries rise and HBM or DRAM output stays tight, the bottleneck has moved to installation, utilities, recipes, yield, packaging or test. If deliveries rise while contract prices fall, the industry has entered the digestion phase that WFE forecasts do not yet show.

## Database Links

Read this file with [03-hbm-deep-dive/03-hbm-vendor-roadmaps.md](../03-hbm-deep-dive/03-hbm-vendor-roadmaps.md) for fab timing, [06-competitive-landscape/05-chinese-vendors-cxmt-yangtze.md](../06-competitive-landscape/05-chinese-vendors-cxmt-yangtze.md) for China tool substitution, [08-manufacturing-process/01-dram-process-flow.md](../08-manufacturing-process/01-dram-process-flow.md) for DRAM process detail, [08-manufacturing-process/02-3d-nand-process-flow.md](../08-manufacturing-process/02-3d-nand-process-flow.md) for NAND tool intensity, [08-manufacturing-process/03-hbm-packaging-process-flow.md](../08-manufacturing-process/03-hbm-packaging-process-flow.md) for TSV, stack and package steps, and [10-macro-drivers/03-geopolitics-export-controls.md](../10-macro-drivers/03-geopolitics-export-controls.md) for the legislation.

## Sources

[^S005]: Kioxia and SanDisk start shipping BiCS9 3D NAND samples, Tom's Hardware, published 2025-07-27, https://www.tomshardware.com/pc-components/storage/kioxia-and-sandisk-start-shipping-bics9-3d-nand-samples-hybrid-design-combining-112-layer-bics5-with-modern-cba-and-ddr6-0-interface-for-higher-performance-and-cost-efficiency
[^S187]: China's YMTC moves to break free of U.S. sanctions by building production line with homegrown tools, Tom's Hardware, published 2025-07-21, https://www.tomshardware.com/pc-components/ssds/chinas-ymtc-moves-to-break-free-of-u-s-sanctions-by-building-production-line-with-homegrown-tools-aims-to-capture-15-percent-of-nand-market-by-late-2026
[^S188]: China's premier memory-maker YMTC plans two additional Wuhan fabs using homegrown chipmaking tools, Tom's Hardware, published 2026-05, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/semiconductors/ymtc-planms-two-additional-wuhan-fabs
[^S195]: Q4 2025 and full-year financial results, ASML, published 2026-01-28, https://www.asml.com/en/investors/financial-results/q4-2025
[^S196]: EUV lithography systems, ASML, accessed 2026-07-06, no stable page publish date listed, https://www.asml.com/en/products/euv-lithography-systems
[^S197]: SK hynix places record $8 billion order for ASML EUV lithography machines, Tom's Hardware, published 2026-03-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-places-record-8-billion-order-for-asml-euv-lithography-machines
[^S198]: Applied Materials Announces Second Quarter 2026 Results, Applied Materials, published 2026-05-14, https://ir.appliedmaterials.com/news-releases/news-release-details/applied-materials-announces-second-quarter-2026-results
[^S199]: Product Library, Applied Materials, accessed 2026-07-06, no stable page publish date listed, https://www.appliedmaterials.com/us/en/product-library.html
[^S200]: Lam Research Ends March Quarter Like A Lion, Investor's Business Daily, published 2026-04-22, https://www.investors.com/news/technology/lrcx-stock-lam-research-fiscal-q3-2026-earnings/
[^S201]: Products, Lam Research, accessed 2026-07-06, no stable page publish date listed, https://www.lamresearch.com/products/
[^S202]: Products and Services, Tokyo Electron, accessed 2026-07-06, no stable page publish date listed, https://www.tel.com/product/
[^S203]: Products, KLA, accessed 2026-07-06, no stable page publish date listed, https://www.kla.com/products
[^S215]: Sales of chip production equipment to reach $156 billion by 2027, Tom's Hardware, published 2026-01, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/semiconductors/sales-of-chip-production-equipment-to-reach-usd156-billion-by-2027-china-taiwan-and-korea-lead-intense-demand
[^S280]: SEMI Forecasts 35.1% Growth in Global Chip Equipment Market This Year, DRAM Tools Up 65%, The Elec, published 2026-12-16, https://www.thelec.net/news/articleView.html?idxno=16486
[^S281]: SEMI raises semiconductor equipment forecast to $279bn, IN Electronics & Design, published 2026-12-10, https://www.inelectronics.co.uk/semi-raises-semiconductor-equipment-forecast-to-279bn/
[^S289]: The Export Controls Modernization Act Passes Congress, Baker McKenzie, published 2026-12-24, https://sanctionsnews.bakermckenzie.com/the-export-controls-modernization-act-passes-congress-tighter-ai-chip-controls-chip-security-requirements-and-more/
[^S290]: Trump says he won't sign chip export control bill but will let it become law, ABC News, published 2026-12-28, https://abcnews.com/Politics/trump-sign-chip-export-control-bill-become-law/story?id=139199507
[^S291]: US Senate Passes Tighter Chip Equipment Export Controls on China, The Elec, published 2026-12-22, https://www.thelec.net/news/articleView.html?idxno=16622
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S299]: Micron's Technology Webinar Routes DRAM Scaling to 3D, Futurum Group, published 2026-10-26, https://futurumgroup.com/insights/micron-accelerates-3d-dram-from-a-fifth-consecutive-node-of-process-leadership/
[^S486]: Samsung, SK hynix Reportedly Race for ASML EUV Amid 2027–2028 Shortages, TrendForce News, published 2026-11-10, https://www.trendforce.com/news/2026/11/10/news-samsung-sk-hynix-reportedly-race-for-asml-euv-amid-2027-2028-shortages-orders-worth-up-to-krw-20t-each/
[^S520]: Applied Materials' revenue jumps 53% to a record $10.4 billion as DRAM tools climb to a third of chip equipment sales, MLQ.ai, published 2026-11-12, https://mlq.ai/news/applied-materials-revenue-jumps-53-to-a-record-104-billion-as-dram-tools-climb-to-a-third-of-chip-equipment-sales/
[^S521]: Q1 FY2027 Lam Research Earnings Call Transcript, LSEG via Lam Research Investor Relations, published 2026-10-21, https://filecache.investorroom.com/mr5ir_lamresearch2/1525/LRCX-USQ_Transcript_2026-10-21.pdf
[^S522]: FY2027 Q2 Earnings Briefing presentation transcript, Tokyo Electron, published 2026-10-30, https://www.tel.com/ir/library/report/i61j9u00000000gf-att/fy27q2transcript-e.pdf
[^S523]: Q2 FY2027 Earnings Briefing Q&A, Tokyo Electron, published 2026-11-04, https://www.tel.com/ir/library/report/i61j9u00000000gf-att/FY27Q2_EarningCall_QA_E.pdf
[^S524]: Letter to Shareholders Q1 Fiscal 2027, KLA, published 2026-10-28, https://d1io3yog0oux5.cloudfront.net/_3a034dffd9dd75e789bd5c0c859681ae/klatencor/db/1117/10679/letter_to_shareholders/KLA_Earnings_Shareholder_Letter_-_Q1_FY27.pdf
[^S525]: ASM reports third quarter 2026 results, ASM International, published 2026-10-27, https://www.asm.com/media/bebbzlnv/20261027-asm-reports-third-quarter-2026-results.pdf
[^S526]: FY2027/3 2Q Financial Briefings Q&A, Kokusai Electric, published 2026-11, exact day not listed on document, https://ssl4.eir-parts.net/doc/6525/ir_material_for_fiscal_ym8/217729/00.pdf
[^S527]: China's Chip Tool 3Q26 Earnings Diverge: NAURA Sales Up Just 1%, ACM Profit Sinks 86%, TrendForce News, published 2026-11-04, https://www.trendforce.com/news/2026/11/04/news-chinas-chip-tool-3q26-earnings-diverge-naura-sales-up-just-1-acm-profit-sinks-86-whats-behind-the-divide/
[^S528]: Chinese Chip Tool Makers' Order Visibility Reportedly Tops 80 Weeks, but Parts Shortages Stall Deliveries, TrendForce News, published 2026-12-04, https://www.trendforce.com/news/2026/12/04/news-chinese-chip-tool-makers-order-visibility-reportedly-tops-80-weeks-but-parts-shortages-stall-deliveries/
[^S529]: Samsung, SK hynix Reportedly Step In to Source MFCs as Shortages Threaten 2027 Chip Tool Deliveries, TrendForce News, published 2026-12-21, https://www.trendforce.com/news/2026/12/21/news-samsung-sk-hynix-reportedly-step-in-to-source-mfcs-as-component-shortages-may-delay-chip-tool-deliveries-in-2027/
[^S530]: MATCH Act Puts China's DUV Access in Focus: How Well Stocked Are CXMT and YMTC?, TrendForce News, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/deep-dive-match-act-puts-chinas-duv-access-in-focus-how-well-stocked-are-cxmt-and-ymtc/
[^S531]: AMIES Eyes 100 Lithography Shipments in 2026; Reported 90% Share in China's Advanced Packaging Steppers, TrendForce News, published 2026-12-02, https://www.trendforce.com/news/2026/12/02/news-amies-eyes-100-lithography-tool-deliveries-in-2026-reportedly-holds-90-of-chinas-advanced-packaging-stepper-market/
[^S574]: ASML Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-14, https://www.fool.com/earnings/call-transcripts/2026/10/14/asml-asml-q3-2026-earnings-call-transcript/
[^S580]: SK hynix to Mass Produce 375-Layer NAND by Year-End, Introduce Molybdenum, The Elec, published 2026-06-11, https://www.thelec.net/news/articleView.html?idxno=11210
[^S588]: Samsung Electronics and ASML Expand Strategic Collaboration for Next-Generation Semiconductor Manufacturing, Samsung Global Newsroom, published 2026-09-08, https://news.samsung.com/global/samsung-electronics-and-asml-expand-strategic-collaboration-for-next-generation-semiconductor-manufacturing
[^S589]: Applied Materials Introduces New Systems to Accelerate DRAM and Advanced Packaging for AI Chips, Applied Materials via Yahoo Finance, published 2026-06-25, https://finance.yahoo.com/technology/ai/articles/applied-materials-introduces-systems-accelerate-130000832.html
[^S699]: Applied Materials to Double BESI Stake to 20% on Hybrid Bonding Demand, Pending U.S. Antitrust Review, TrendForce News, published 2026-10-27, https://www.trendforce.com/news/2026/10/27/news-applied-materials-to-double-besi-stake-to-20-on-hybrid-bonding-demand-pending-u-s-antitrust-review/
