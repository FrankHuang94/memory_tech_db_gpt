# Chinese Memory Vendors: CXMT, YMTC, Export Controls, And Domestic Substitution

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

China's memory industry became a scale competitor in 2026. ChangXin Memory Technologies (CXMT) held 9.1% of world DRAM revenue in 3Q26, and Yangtze Memory Technologies Corp. (YMTC) ranked third in NAND bit shipments.[^S275][^S302] Both are highly profitable, both are adding fabs, and both now face the hardest version yet of U.S. equipment controls. High-bandwidth memory (HBM) remains the gap. CXMT was founded in 2016 and makes DRAM for phones, PCs, tablets, servers and consumer devices.[^S182] YMTC is the only Chinese company making NAND at commercial scale, built on its Xtacking wafer-bonding architecture.[^S288]

## Key Takeaways

- CXMT earned ¥132.0 billion on ¥269.0 billion of revenue in the first nine months of 2026, against a ¥5.28 billion loss a year earlier. Its DRAM share still slipped from 9.5% to 9.1% in 3Q26, a quarter driven by North American cloud orders that went mainly to its larger rivals.[^S287][^S275][^S274]
- CXMT's technology moved faster than expected. LPDDR6 entered mass production by September and the G5 node reached an 11.95nm active-area half-pitch without EUV lithography.[^S508][^S507]
- YMTC's ¥33 billion listing is on hold. Reuters sources expect it in the first half of 2027, which delays money for a fab plan aimed at about 500,000 wafers per month.[^S510][^S288]
- HBM3E is at low-yield early production. Reported yields run from 20–30% to 40%, and Morgan Stanley estimates domestic supply would support about 800,000 accelerators in 2027 against Huawei's target of 2 million.[^S287][^S530][^S514]
- The Pentagon removed CXMT from its Section 1260H list on 28 December 2026, but the Section 5949 federal procurement ban on CXMT and YMTC parts still starts on 23 December 2027.[^S512][^S513]
- The larger constraint is equipment servicing. CXMT holds an estimated 42 immersion scanners, and the pending Export Controls Modernization Act would require U.S. licenses to maintain such tools.[^S530]

![CXMT DDR5 product image](https://www.cxmt.com/uploadfile/2025/1125/20251125051001441.png)

![CXMT LPDDR5X product image](https://www.cxmt.com/uploadfile/2025/1028/20251028105342570.png)

![CXMT booth at IC China 2025](https://www.cxmt.com/uploadfile/2025/1123/20251123124815950.jpg)

[CXMT products page](https://www.cxmt.com/en/product.html) - Official CXMT product page for DDR5, LPDDR5/5X, DDR4, and LPDDR4X positioning.

[CXMT newsroom](https://www.cxmt.com/en/news.html) - Official CXMT page for DRAM product announcements and company updates.

[YMTC PCIe 5.0 SSD coverage](https://www.tomshardware.com/pc-components/ssds/chinese-ssd-maker-ymtc-lists-first-commercial-pcie-5-0-ssd-as-worldwide-shortage-intensifies-xtacking-4-0-nand-powers-speeds-of-up-to-10-500-mb-s) - Third-party report on YMTC's PC550 SSD and Xtacking 4.0 NAND.

```mermaid
flowchart TB
    Policy["Self-sufficiency policy<br/>and STAR Market capital"] --> CXMT["CXMT<br/>DRAM, 9.1% revenue share"]
    Policy --> YMTC["YMTC<br/>NAND, 13% revenue share"]
    CXMT --> DDR5["DDR5 up to 8000 MT/s<br/>4F² RDIMM planned"]
    CXMT --> LPDDR["LPDDR5X on G5<br/>LPDDR6 for Xiaomi"]
    CXMT --> HBM["HBM3E<br/>early production, low yield"]
    YMTC --> SSD["Client and enterprise SSD<br/>Xtacking 4.0"]
    YMTC --> YDRAM["LPDDR5 in R&D<br/>VCT 4F² cell for Fab 3"]
    Huawei["Huawei in-house HBM<br/>maker not disclosed"] --> Ascend["Ascend accelerators"]
    HBM --> Ascend
    Controls["U.S. tool, HBM and<br/>servicing controls"] --> CXMT
    Controls --> YMTC
    DDR5 --> Cloud["Chinese cloud contracts<br/>Tencent, ByteDance"]
    SSD --> Cloud
```

## Strategic Position

CXMT and YMTC are not symmetric. CXMT attacks DRAM, where Samsung, SK hynix and Micron still hold about 87% of revenue.[^S275] YMTC attacks NAND, where it already ranks third by bits behind Samsung and SK hynix but only fifth by revenue, at 13%. The difference reflects a product mix still weighted toward consumer flash and gaps in controller technology that have slowed its enterprise SSDs.[^S302]

Earlier editions of this chapter described the two as a threat to the base of the memory stack only. That needs revising in one respect. CXMT's fastest-growing segment is now server DRAM. TrendForce expects it to become the company's largest product line, and Tencent and ByteDance have reportedly signed multi-year contracts.[^S631][^S651] CXMT is therefore inside China's AI data centers, although it is absent from the accelerator package at volume and from Western cloud fleets.

The market effect depends on where demand clears. When North American cloud providers set the marginal price, Chinese supply has little influence. When Chinese buyers cut orders, as they did in 4Q26, CXMT and YMTC lose their main customers at the same time as their new capacity arrives.[^S294][^S419] The Information reported that Alibaba, ByteDance and Tencent have asked both companies, along with Samsung and SK hynix, for smaller commitments and in some cases lower prices. None of the companies has confirmed this.[^S515]

## CXMT: DRAM Scale-Up

### Listing And Results

CXMT listed on Shanghai's STAR Market on 27 July 2026 at ¥8.66 a share and raised at least ¥57.9 billion, rising to ¥66.6 billion if the over-allotment option was used in full. It was the largest listing in the market's history and made CXMT the most valuable company traded in mainland China on its first day.[^S631] First-half revenue was ¥150.3 billion with net profit of ¥77.6 billion and a main-business gross margin of 84.84%.[^S287] The nine-month figures imply 3Q26 revenue of about ¥118.7 billion and net profit of ¥54.4 billion, a net margin near 46%.[^S287]

### Nodes And Products

| Platform or product | Status | Evidence |
|---|---|---|
| G4 (16nm class) | Volume production; smallest active half-pitch measured at 14.8nm by TechInsights | Independent teardown[^S287] |
| G5 | Mass production announced in September 2026; 11.95nm half-pitch by quadruple patterning; at least 50% more dies per wafer than G4; high-k metal gate | Company claims; not yet analyzed by TechInsights[^S507][^S287] |
| Sixth-generation platform | Engineering-sample validation completed | Company statement[^S287] |
| LPDDR5X | 24Gb dies on G5 in mass production; earlier 12Gb and 16Gb dies at up to 10,667 MT/s | Company[^S507][^S184] |
| LPDDR6 | Mass production; 12,800 MT/s peak, 10,667 MT/s with the Xiaomi 18 Fold processor; 16GB package on 16Gb dies | Company, internal testing[^S508] |
| DDR5 | Up to 8,000 MT/s, 16Gb and 24Gb dies; RDIMM, MRDIMM and client modules | Company[^S183][^S185] |
| 4F² DRAM | First product, a server DDR5 RDIMM, planned by end-2026 | President's remarks; no speed, density or volume given[^S568] |

The 4F² plan is the least proven item. It would make CXMT the first supplier to sell a cell design that Samsung and SK hynix plan for later nodes and that Micron has decided to skip.[^S299] Korean reports say the first product may use 4F² only in part, and no launch had been confirmed in the sources reviewed by 28 December.[^S568]

The July 2025 picture of a delayed DDR5 ramp with yields below 50% is now history.[^S190] An 84.84% gross margin says more about 2026 prices than about cost, however. CXMT needs more patterning steps per layer than rivals that use EUV, and the test of its cost position will come when prices fall.

### Capacity

CXMT runs two fabs in Hefei and one in Beijing, each at around 100,000 wafers per month. It is building in Shanghai and Hefei and has discussed a second Beijing fab, which together could lift capacity above 600,000 wafers per month. The Shanghai site is expected to be two to three times the size of the Hefei base, with tools going in during 2H26 and volume in 2027.[^S287] Several estimates put exit-2026 capacity near 350,000 wafers per month, close to Micron's.[^S657] The second Beijing fab is also reported to include a 3D NAND research line, which would put CXMT into YMTC's market.[^S287]

## YMTC: NAND, Xtacking And A Move Into DRAM

YMTC reported 1Q26 revenue of ¥47.04 billion and net profit of ¥33.38 billion, with a NAND gross margin of 78.73%.[^S509] Counterpoint puts its share of NAND revenue at 9% in 1Q25, 14% in 1Q26 and 13% in 3Q26, with bit shipments up 49.8% year on year in 3Q26, against 1.5% for Samsung.[^S288][^S302]

The technology case rests on bonding. Xtacking builds the memory array and the logic on separate wafers and joins them, which lets YMTC add layers with mature lithography. Samsung licensed the bonding patents in February 2025.[^S288] The fifth-generation Xtacking 4.0 die has 294 gates, of which 267 are active word lines by TechInsights' count. Most of what YMTC ships is still 160- and 232-layer product.[^S287] Its first commercial PCIe 5.0 drive, the PC550, was listed in March 2026 with sequential reads of up to 10,500 MB/s.[^S189]

Three programs will define the next two years:

- **Fab 3 in Wuhan.** YMTC runs about 200,000 wafers per month across two fabs. Fab 3 is due to start in late 2026 or 2027, reach about 50,000 by 2027 and 100,000 at full capacity. Roughly half of its output is earmarked for DRAM.[^S287] May 2026 reporting said more than half of its equipment would be domestic and that two further 100,000-wafer fabs were planned.[^S188]
- **DRAM.** Fab 2 runs about 5,000 wafers per month of 16Gb LPDDR5 for research, with no plan for mass production. A 9,600 MT/s part on a vertical-channel 4F² cell is slated for Fab 3 if it qualifies.[^S288]
- **Enterprise SSD.** Counterpoint expects server revenue to rise from near zero in 2024 to about 39% of sales by 2028, helped by controller partners and Huawei.[^S288]

Funding has slipped. YMTC's parent filed on 21 August to raise ¥33 billion, of which ¥20.8 billion was for production-line upgrades and ¥12.2 billion for research.[^S287][^S509] Reuters reported on 4 November that the share placement had been put on hold as regulators slowed chip listings in a falling market. The application remained at the inquiry stage, with a listing likely in 1H27.[^S510]

## HBM: CXMT, Huawei And The Packaging Chain

U.S. rules have barred nearly all HBM sales to China since December 2024, and no domestic producer had proven volume supply by the end of 2026.[^S518][^S287] The evidence is a patchwork of company statements and unattributed reports.

| Actor | Reported position, December 2026 | Confidence |
|---|---|---|
| CXMT | HBM3 on G4 sampled to Huawei; HBM3E sampled to several designers. One report has limited production due by year-end at 20–30% yield, another has mass production from November at 40%. Tested performance was closer to SK hynix's HBM3 | Medium; the prospectus lists no HBM project[^S287][^S530] |
| CXMT packaging plant, Shanghai | At least ¥17.1 billion; targeted for year-end; about 30,000 units a month | Medium; press reports[^S287] |
| Huawei | HiBL 1.0 shipping since March 2026 in the Atlas 350 with 112GB; HiZQ 2.0 due in 4Q26 for the Ascend 950DT at 144GB and 4TB/s | Products confirmed; memory maker not disclosed[^S287] |
| XMC | 3,000-wafer-a-month HBM line under construction since February 2024. The company left YMTC's control in July 2026 | Production not confirmed[^S287] |
| Tongfu Microelectronics | HBM2 samples and work with CXMT reported | Low; filings mention only DRAM and flash packaging[^S287] |

The shortage is visible in customer behavior. Reuters reported in December that Huawei was asking some customers to supply their own HBM, and Huawei suggested older HBM2 or HBM2E for some products.[^S514] The Information described a trade in which Samsung and SK hynix HBM is shipped attached to cheap processors, then removed in Shenzhen workshops and resold at about US$4,000 a stack.[^S650]

The reasons are physical. HBM needs through-silicon vias, wafer thinning, stacking, thermal control, stack-level test and customer qualification on top of good DRAM dies. YMTC and CXMT were reported to be combining bonding and DRAM skills in September 2025, but no joint product has appeared.[^S255] The pending U.S. law also names thermocompression bonders, through-silicon-via etch and deposition tools and hybrid bonders, which are the tools this effort needs.[^S291] Volume HBM from a Chinese fab before 2028 looks unlikely at current yields.

## Other Fabs On Chinese Soil

Fujian Jinhua makes custom DDR4 on a 25nm process at 40,000–50,000 wafers per month, with about 90% reported to go to Huawei. SwaySure is building a 28nm DRAM line in Shenzhen.[^S287] The largest foreign plants matter more to world supply. Samsung's Xi'an site makes about 40% of its NAND and is converting to 286 layers. SK hynix's Wuxi site makes 30–40% of its DRAM, and its Dalian site is moving from 192 to 240 layers.[^S287] All three depend on annual U.S. tool licenses that expire on 31 December 2026, covered in [10-macro-drivers/03-geopolitics-export-controls.md](../10-macro-drivers/03-geopolitics-export-controls.md).

## Export Controls And Legal Status

| Company | BIS Entity List | Pentagon Section 1260H list | Section 5949 procurement ban |
|---|---|---|---|
| CXMT | Not listed[^S287] | Listed January 2025, kept on the June 2026 list, removed by a notice issued on 28 December 2026[^S512][^S659] | Named; effective 23 December 2027[^S513] |
| YMTC | Listed since December 2022[^S287] | On the June 2026 list[^S659] | Named; effective 23 December 2027[^S513] |
| Fujian Jinhua | Listed since 2018[^S287] | Not checked for this file | Not named |
| SwaySure | Listed since December 2024[^S287] | Not checked for this file | Not named |

The 1260H removal is narrower than the headlines. It followed an August court ruling in favor of the lidar maker Hesai, and the Pentagon can list CXMT again.[^S512] Section 5949 is a separate statute. It bars federal agencies from buying products or services that contain covered CXMT or YMTC chips, and the government proposed the implementing contract rule in February 2026.[^S513] The removal does take away one obstacle for multinational device makers that also sell to the Pentagon.

Equipment is the binding issue. A think-tank count cited by TrendForce puts CXMT at about 42 immersion scanners, including 33 NXT:1980i, and YMTC at seven NXT:2050i with the rest of its fleet unknown. Chinese memory makers were reported in September to hold enough ASML tools for three years of expansion. China's state planner called in both companies in December to review tool and spare-parts stocks.[^S530] Installed scanners need parts and engineers, so a servicing ban would bite sooner than a sales ban. How long their spares would last has not been disclosed.

## Domestic Substitution

Substitution has moved from module brands to contract supply. Chinese module makers were already using CXMT 24Gb DDR5 dies by mid-2026, and YMTC drives had reached retail Lenovo laptops.[^S191][^S193] Since then, HP, Asus and Acer have reportedly begun limited use of CXMT DRAM, at prices level with Samsung's.[^S657] The absence of a discount shows that CXMT was selling into shortage and had no need to buy share.

Contracts are the more durable change. Reuters reported a CXMT agreement worth more than ¥20 billion with Tencent and one worth more than US$7 billion over five years with ByteDance.[^S651][^S631]

The adoption ladder has four tiers. Domestic consumer devices come first, where price and availability outweigh global qualification. Chinese enterprise, cloud and government systems come second and are now the main growth tier. Multinational products assembled in China are third, where sanctions screening and warranty risk matter. Western hyperscale and regulated procurement are fourth and remain closed.

## Competitive Impact

For Samsung, SK hynix and Micron, the threat is to volume and price in the layers below HBM. NAND is the nearer risk. TrendForce expects Chinese suppliers to reach nearly 19% of global NAND bit output in 2027, a year in which it already forecasts falling prices.[^S668][^S419] DRAM is less exposed while North American buyers absorb whatever Chinese customers release.[^S274]

A downturn would sharpen the effect. CXMT and YMTC have policy goals, new public funding routes and local-government fab partners, so they are less likely than their rivals to cut output when margins fall. Foreign suppliers would then carry most of the adjustment.

The counterweight is qualification. Server buyers care about error behavior, lifecycle support and supply continuity. Enterprise SSD buyers care about endurance, firmware and latency. Micron disclosed in December that it has no strategic agreements with Chinese customers and expects a single-digit share of revenue from China, so its direct exposure is smaller than that of the Korean suppliers.[^S669]

## Technology Gaps

CXMT's most important gap is cost per good bit at yield without EUV. G5 narrows the density gap, but quadruple patterning adds steps, tool time and variation.[^S507] An analyst estimate that Micron's chief executive endorsed in December puts China two to three nodes behind in DRAM. Independent teardowns of G5 have yet to test that judgment.[^S664]

YMTC's gap is toolchain resilience. Higher layer counts raise etch, deposition, metrology and stress demands. Its domestic-tool trial line, reported in 2025, was a step toward independence, but yield on a fully local flow is unproven.[^S187] TechNews, cited by TrendForce, adds that critical patterning, the CMOS wafers used in Xtacking and any DRAM effort still depend on advanced lithography.[^S530]

HBM is the widest gap, for the process reasons set out above. There is also an ecosystem gap. Controller firmware, validation equipment, module partners, failure databases and field returns compound over years and cannot be bought quickly.

## Semicap Read-Through

Chinese fabs are both a large market and a policy risk for foreign toolmakers. They also give domestic equipment vendors their best training ground, with YMTC targeting majority-domestic tooling in Fab 3.[^S188] If servicing restrictions take effect, purchases may be pulled forward and then stop. Lower-precision steps are easier to localize than lithography, high-aspect-ratio etch, process control and inspection. Vendor detail is in [07-semicap-ecosystem/01-wafer-fab-equipment-vendors.md](../07-semicap-ecosystem/01-wafer-fab-equipment-vendors.md).

## KPI Dashboard

| KPI | Latest reading | Watchpoint |
|---|---|---|
| CXMT DRAM revenue share | 9.1% in 3Q26, from 9.5%[^S275] | Return to growth, or a second quarter of decline |
| CXMT wafer capacity | About 300,000 per month, estimates near 350,000 at year-end[^S657] | Shanghai tool-in and first wafers in 2027 |
| CXMT 4F² RDIMM | Planned by end-2026[^S568] | Launch, independent teardown, customer names |
| CXMT HBM3E yield | 20–40% by source[^S287][^S530] | Above 50% and a named accelerator customer |
| YMTC listing | On hold; 1H27 likely[^S510] | Approval, pricing and capital-spending disclosure |
| YMTC Fab 3 | Start in late 2026 or 2027[^S287] | DRAM versus NAND split, domestic-tool share |
| Scanner servicing | Permitted under current rules[^S644] | Commerce rules after the new act takes effect |
| Chinese cloud commitments | Reductions sought[^S515] | Any amended contract or lower price |

## Investment Debate

The bull case is scale, cash and policy. CXMT and YMTC reached earnings in 2026 that can fund several fabs. Domestic cloud companies have a security reason to sign long contracts. Both companies have shown process advances with older lithography, and the Pentagon delisting removes one obstacle to foreign device makers.

The bear case is timing. Capacity ordered at peak prices arrives in 2027, when NAND contract prices are forecast to fall and DRAM increases to fade. Chinese cloud demand weakened when accelerator supply was cut. Equipment servicing could be restricted within months of the new law, and YMTC has lost its listing window for now. HBM remains years behind.

This database's view is segmentation with rising weight. CXMT and YMTC will take most incremental Chinese DRAM and NAND demand outside HBM, will pressure global NAND pricing first, and will influence DRAM pricing mainly in a downturn. The evidence that would change this view is HBM3E at yields above 50%, or a sustained loss of tool servicing.

## Sources

[^S182]: About CXMT, ChangXin Memory Technologies, Accessed 2026-07-06, no stable page publish date listed, https://www.cxmt.com/en/about.html
[^S183]: Products and Services, ChangXin Memory Technologies, Accessed 2026-07-06, no stable page publish date listed, https://www.cxmt.com/en/product.html
[^S184]: CXMT Announces LPDDR5X Mass Production, ChangXin Memory Technologies, published 2025-10-28, https://www.cxmt.com/en/news/info_19.html
[^S185]: CXMT Debuts Latest DDR5 & LPDDR5X Portfolio at IC China, ChangXin Memory Technologies, published 2025-11-23, https://www.cxmt.com/en/news/info_20.html
[^S187]: China's YMTC moves to break free of U.S. sanctions by building production line with homegrown tools, Tom's Hardware, published 2025-07-21, https://www.tomshardware.com/pc-components/ssds/chinas-ymtc-moves-to-break-free-of-u-s-sanctions-by-building-production-line-with-homegrown-tools-aims-to-capture-15-percent-of-nand-market-by-late-2026
[^S188]: China's premier memory-maker YMTC plans two additional Wuhan fabs using homegrown chipmaking tools, Tom's Hardware, published 2026-05, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/semiconductors/ymtc-planms-two-additional-wuhan-fabs
[^S189]: Chinese SSD maker YMTC lists its first commercial PCIe 5.0 SSD, Tom's Hardware, published 2026-03-08, https://www.tomshardware.com/pc-components/ssds/chinese-ssd-maker-ymtc-lists-first-commercial-pcie-5-0-ssd-as-worldwide-shortage-intensifies-xtacking-4-0-nand-powers-speeds-of-up-to-10-500-mb-s
[^S190]: China's CXMT reportedly delays mass production of DDR5 chips to late 2025, Tom's Hardware, published 2025-07-23, https://www.tomshardware.com/pc-components/dram/chinas-cxmt-reportedly-delays-mass-production-of-ddr5-chips-to-late-2025-state-backed-manufacturer-could-still-be-disruptive-market-force
[^S191]: Chinese memory brands ditch Samsung and Micron for homegrown CXMT and YMTC silicon, Tom's Hardware, published 2026-06, exact day not captured in accessed search result, https://www.tomshardware.com/pc-components/ram/chinese-memory-vendors-snub-industry-giants-in-favor-of-homegrown-ram-chips-samsung-micron-and-sk-hynix-face-a-chinese-supply-chain-revolt
[^S193]: Chinese YMTC SSDs make their way into retail Lenovo laptops, Tom's Hardware, published 2026-07-05, https://www.tomshardware.com/pc-components/ssds/chinese-ymtc-ssds-make-their-way-into-retail-lenovo-laptops-media-outlet-slams-ymtc-pcie-4-0-drive-for-below-average-for-an-ssd-in-an-office-laptop-in-review
[^S255]: YMTC and CXMT team up to accelerate Chinese domestic HBM production, Tom's Hardware, published 2025-09, exact day not captured in accessed search result, https://www.tomshardware.com/pc-components/ram/ymtc-partners-with-cxmt-for-hbm
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S275]: SK hynix gains DRAM share as industry revenue jumps 24.5% to $192.6 billion (reproduces TrendForce ranking table), MLQ.ai, published 2026-12-01, https://mlq.ai/news/sk-hynix-gains-dram-share-as-industry-revenue-jumps-245-to-1926-billion/
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S288]: YMTC Files for Landmark IPO After Climbing to No. 3 in Global NAND Race, With DRAM Next, Counterpoint Research, published 2026-10-13, https://counterpointresearch.com/en/insights/ymtc-files-for-landmark-ipo-after-climbing-to-no-3-in-global-nand-race-with-dram-next
[^S291]: US Senate Passes Tighter Chip Equipment Export Controls on China, The Elec, published 2026-12-22, https://www.thelec.net/news/articleView.html?idxno=16622
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S299]: Micron's Technology Webinar Routes DRAM Scaling to 3D, Futurum Group, published 2026-10-26, https://futurumgroup.com/insights/micron-accelerates-3d-dram-from-a-fifth-consecutive-node-of-process-leadership/
[^S302]: World NAND revenue of the top five listed suppliers rose 25.2% q/q (reproduces Counterpoint bit-shipment and LTA data), Custer Contexo Group, published 2026-12-03, https://custerconsulting.com/world-nand-flash-memory-revenue-of-the-top-five-listed-suppliers-rose-25-2-q-q-to-more-than-us-86-25-billion-in-the-third-quarter-of-2026-with-kioxia-up-40/
[^S419]: NAND Flash Prices Set to Decline in 2027 as Chinese CSP Order Cuts Outweigh North American Demand Growth, TrendForce, published 2026-11-19, https://www.trendforce.com/presscenter/news/20261119-13314.html
[^S507]: CXMT G5 DRAM Enters Mass Production with 50%+ Higher Dies Per Wafer; SAQP Enables 11.95nm Half-Pitch, TrendForce News, published 2026-09-21, https://www.trendforce.com/news/2026/09/21/news-cxmt-g5-dram-enters-mass-production-with-50-higher-dies-per-wafer-saqp-enables-11-95nm-half-pitch/
[^S508]: CXMT Starts LPDDR6 Mass Production at 12,800Mbps; Open to Global Customers as Apple Ties Draw Attention, TrendForce News, published 2026-09-08, https://www.trendforce.com/news/2026/09/08/news-cxmt-starts-lpddr6-mass-production-at-12800mbps-open-to-global-customers-as-apple-ties-draw-attention/
[^S509]: YMTC Eyes Record RMB 33B STAR Market IPO Fundraising; 1Q26 NAND Gross Margin Surges to 78.73%, TrendForce News, published 2026-08-24, https://www.trendforce.com/news/2026/08/24/news-ymtc-eyes-record-rmb-33b-star-market-ipo-fundraising-1q26-nand-gross-margin-surges-to-78-73/
[^S510]: Chinese chipmaker YMTC puts IPO on hold as weaker markets weigh, sources say, Reuters via The Standard, published 2026-11-04, https://www.thestandard.com.hk/finance/article/347524/Chinese-chipmaker-YMTC-puts-IPO-on-hold-as-weaker-markets-weigh-sources-say
[^S512]: US removes ban from China's premiere memory chip maker to allow more DRAM to flow to federal contractors, Tom's Hardware, published 2026-12-28, https://www.tomshardware.com/pc-components/dram/us-removes-ban-from-chinas-premiere-memory-chip-maker-to-allow-more-dram-to-flow-to-federal-contractors-cxmt-removed-from-list-of-barred-chinese-military-companies
[^S513]: Federal Acquisition Regulation: Prohibition on Certain Semiconductor Products and Services (proposed rule, Section 5949), Federal Register, published 2026-02-17, https://www.federalregister.gov/documents/2026/02/17/2026-03065/federal-acquisition-regulation-prohibition-on-certain-semiconductor-products-and-services
[^S514]: China's Huawei asks customers to bring their own HBM memory as Nvidia pauses shipments, Tom's Hardware, published 2026-12-18, https://www.tomshardware.com/tech-industry/semiconductors/chinas-huawei-asks-customers-to-bring-their-own-hbm-memory-as-nvidia-pauses-shipments-targets-2-million-ai-chip-deliveries-but-chinas-homegrown-hbm3e-production-only-enough-for-800-000
[^S515]: Chinese AI hyperscalers seek to reduce memory purchases under long-term commitments, Tom's Hardware, published 2026-12-18, https://www.tomshardware.com/pc-components/dram/chinese-ai-hyperscalers-seek-to-reduce-memory-purchases-under-long-term-commitments-3d-nand-and-dram-demand-sinks-due-to-tight-us-chip-export-restrictions
[^S518]: Foreign-Produced Direct Product Rule Additions, and Refinements to Controls for Advanced Computing and Semiconductor Manufacturing Items (interim final rule), Bureau of Industry and Security, Federal Register, published 2024-12-05, https://www.federalregister.gov/documents/2024/12/05/2024-28270/foreign-produced-direct-product-rule-additions-and-refinements-to-controls-for-advanced-computing
[^S530]: MATCH Act Puts China's DUV Access in Focus: How Well Stocked Are CXMT and YMTC?, TrendForce News, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/deep-dive-match-act-puts-chinas-duv-access-in-focus-how-well-stocked-are-cxmt-and-ymtc/
[^S568]: CXMT president says company's first 4F² DRAM will be a server DDR5 RDIMM due by year-end, Tom's Hardware, published 2026-10-13, https://www.tomshardware.com/pc-components/dram/cxmt-president-says-companys-first-4f2-dram-will-be-a-server-ddr5-rdimm-due-by-year-end-vertical-transistors-cut-each-memory-cells-footprint-by-a-third-on-paper-but-no-speeds-or-capacities-yet
[^S631]: CXMT's 471% STAR Debut Makes It China's Top Listed Firm, TrendForce News, published 2026-07-27, https://www.trendforce.com/news/2026/07/27/news-cxmts-471-star-debut-makes-it-chinas-top-listed-firm-reshaping-global-memory-dynamics/
[^S644]: ASML and EU condemn new US bans on chipmaking equipment for China, Tom's Hardware, published 2026-12-22, https://www.tomshardware.com/tech-industry/semiconductors/asml-and-eu-condemn-new-us-bans-on-chipmaking-equipment-for-china-warn-servicing-curbs-could-worsen-chip-shortages-and-put-ip-at-risk
[^S650]: AI chip smugglers exploit trade control loophole to bring banned HBM from South Korea into China, Tom's Hardware, published 2026-11-03, https://www.tomshardware.com/tech-industry/semiconductors/ai-chip-smugglers-exploit-trade-control-loophole-to-bring-banned-hbm-from-south-korea-into-china-expensive-memory-chips-packaged-with-cheap-unsanctioned-processors-to-become-legal-exports
[^S651]: China's CXMT wins 20 billion yuan memory supply deal with Tencent, sources say, Reuters via The Standard, published 2026-06-29, https://www.thestandard.com.hk/innovation/article/335878/Chinas-CXMT-wins-20-billion-yuan-memory-supply-deal-with-Tencent-sources-say
[^S657]: CXMT Reportedly Eyes Second Beijing 12-inch DRAM Fab; HP, Asus, and Acer Said to Begin Limited Use, TrendForce News, published 2026-08-04, https://www.trendforce.com/news/2026/08/04/news-cxmt-reportedly-eyes-second-beijing-12-inch-dram-fab-hp-asus-and-acer-said-to-begin-limited-use/
[^S659]: Notice of Availability of Designation of Chinese Military Companies, Department of Defense, Federal Register, published 2026-06-10, https://www.federalregister.gov/documents/2026/06/10/2026-11571/notice-of-availability-of-designation-of-chinese-military-companies
[^S664]: Micron Echoes Analyst's View of 2–3-Node DRAM Lead Over China; Construction to Near Half of FY27 CapEx, TrendForce News, published 2026-12-02, https://www.trendforce.com/news/2026/12/02/news-micron-claims-2-3-node-dram-and-nand-lead-over-chinese-rivals-construction-to-near-half-of-fy27-capex/
[^S668]: NAND Flash Supply Growth to Outpace Demand in 2027, Easing Supply Constraints in 2H27, TrendForce, published 2026-07-21, https://www.trendforce.com/presscenter/news/20260721-13148.html
[^S669]: Micron says it holds zero strategic agreements with Chinese firms, Tom's Hardware, published 2026-12-21, https://www.tomshardware.com/tech-industry/semiconductors/micron-says-it-holds-zero-strategic-agreements-with-chinese-firms-company-says-china-expected-to-account-for-less-than-10-percent-of-2027-revenue
