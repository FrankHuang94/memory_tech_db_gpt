# Micron Profile: U.S. Memory Leverage, HBM4 Execution, And AI Storage Breadth

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- **Contracted backlog now exceeds annual revenue.** Remaining performance obligations reached USD 172 billion at 3 December 2026, valued at minimum prices, against fiscal 2026 revenue of USD 133.2 billion. About a quarter falls due within twelve months.[^S272][^S368]
- **Record quarter, slower price growth.** Fiscal 1Q27 revenue was USD 63.6 billion with an 87.0% non-GAAP gross margin. DRAM prices rose about 10% sequentially, down from the high-teens in the prior quarter.[^S271][^S368]
- **HBM is sold out for 2027 at fixed price and volume**, and Micron is developing NVHBM with NVIDIA and a first custom HBM5 part for an unnamed large customer.[^S271]
- **New wafers arrive from mid-2027.** Idaho ID1 and Tongluo both start in that window. ID2 now has a cleanroom-ready target of late 2028, where September guidance had said wafer output.[^S272][^S368]
- **Taiwan is the concentration risk.** Most Micron DRAM is made there, and a labor dispute led the company to pause construction of its Taoyuan expansion in late 2026.[^S272][^S484]
- **Micron has left two consumer markets:** the Crucial retail brand and managed NAND for phones.[^S483]

Micron is the only U.S.-headquartered member of the DRAM big three and the vendor most directly tied to the case for domestic memory supply. In fiscal 3Q26, reported in June 2026, it earned USD 41.5 billion of revenue.[^S158] Two quarters later revenue was USD 63.6 billion, up 17% sequentially and 366% from a year earlier.[^S271] The larger change is contractual. Customers have placed deposits and signed take-or-pay agreements, several of which run past 2030, which shifts part of the price risk that memory makers used to carry alone.[^S271][^S272]

Product and site images in this profile use Micron's official HBM4, product, and locations galleries, which Micron explicitly makes available for publication under its image-gallery terms.[^S169][^S170]

![Micron HBM4 package front view](https://assets.micron.com/adobe/assets/urn%3Aaaid%3Aaem%3A41b03aac-62d2-4a2e-b43d-d6f0f2985d5f/renditions/original/as/product-hbm4-front-black.jpg)

![Micron HBM4 package side view](https://assets.micron.com/adobe/assets/urn%3Aaaid%3Aaem%3Ada3bb152-feb5-4331-a1b4-3e09687572f0/renditions/original/as/product-hbm4-left-black.jpg)

![Micron Boise, Idaho campus](https://www.micron.com/content/dam/micron/connectedassets/micron/global/locations/location-boise-idaho-site-03.jpg)

![Micron Hiroshima, Japan site](https://www.micron.com/content/dam/micron/connectedassets/micron/global/locations/location-hiroshima-japan-site-03.jpg)

![Micron 9650 PCIe Gen6 SSD product line](https://assets.micron.com/adobe/assets/urn%3Aaaid%3Aaem%3A8685fd91-07c8-4070-80ab-7e36f8bd2dff/renditions/original/as/product-9650-group-02-right-black.jpg)

[Micron HBM3E product video](https://www.youtube.com/watch?v=bzwPZD1w7UY) - Official Micron video explaining HBM3E for AI workloads.

[Micron Idaho fab construction videos](https://www.micron.com/us-expansion/id) - Official U.S. expansion page hosting Micron's Idaho construction update videos.

[Micron Technology YouTube channel](https://www.youtube.com/@MicronTechnology) - Official Micron channel for product, technology, and company videos.

```mermaid
flowchart TB
    AI["AI training and inference demand"] --> HBM["HBM4 now, HBM4E sampling<br/>NVHBM in development"]
    AI --> LP["SOCAMM2, 256GB RDIMM"]
    AI --> SSD["Data-center SSD<br/>USD 13B in FQ1-27"]
    HBM --> TW["Taiwan: Taichung, Taoyuan, Tongluo"]
    HBM --> JP["Hiroshima, Japan<br/>new cleanroom 2H28"]
    HBM --> SGP["Singapore HBM packaging<br/>early 2027"]
    LP --> ID["Boise: ID1 mid-2027<br/>ID2 cleanroom late 2028"]
    SSD --> SG["Singapore NAND<br/>new fab 2H28"]
    ID --> US["US supply assurance"]
    VA["Manassas, Virginia<br/>LPDDR5X for Apple from 2028"] --> US
    NY["Clay, NY wafers 2030<br/>Marcy, NY packaging 2031"] --> US
    US --> Customers["NVIDIA, hyperscalers, Apple, automotive"]
```

## Strategic Position

Micron's role is supply-chain diversification with contract cover. SK hynix sets the pace in HBM execution, Samsung brings memory and foundry together, and Micron offers U.S.-aligned supply across DRAM, HBM, NAND and SSD. AI customers want bandwidth per accelerator, memory capacity per rack, and a supplier outside Korea.

By revenue Micron was third in DRAM in 3Q26 with 20.6%, down from 23.3% in 2Q26, and fourth in NAND with 14.5%.[^S274][^S275][^S276] The DRAM share loss reflected slower growth than SK hynix in that quarter. In HBM it held 21%, unchanged from a year earlier, while Samsung gained 12 points from SK hynix.[^S277][^S474] TrendForce forecasts 23% for Micron in 2027.[^S295]

The company accepts a capped upside to get visibility. Management says most agreements with defined pricing have floors and ceilings, and that even floor prices would yield gross margins above any past-cycle peak.[^S272] Some ceilings are already below market prices.[^S300]

## Product Portfolio

| Product family | Position at end-2026 | Strategic read-through |
|---|---|---|
| HBM4 36GB 12H | In volume for NVIDIA Vera Rubin since 1Q26; bits to pass HBM3E in early 2027[^S159][^S271] | Above 2.8 TB/s per stack |
| HBM4 48GB 16H | Samples since March 2026[^S159] | Capacity option if stack-height demand returns |
| HBM4E | Sampling to multiple customers; 1γ, 32Gb dies, foundry logic base die, up to 16 Gbps[^S271] | Volume production planned for 2027[^S158] |
| NVHBM and custom HBM5 | In development with NVIDIA and an unnamed customer[^S271] | Higher switching cost, shared control of base-die IP |
| SOCAMM2, 256GB RDIMM | 1γ products for AI servers[^S158][^S162] | CPU-side capacity |
| Data-center SSD | Nearly USD 13B in fiscal 1Q27, over three-quarters of NAND revenue[^S271] | KV-cache offload and warm data |
| LPDDR5X for modems | Apple program on 1α in Manassas from 2028[^S271] | First U.S. LPDDR5X production |
| vHBM, vEIM | Announced; memory stacked on the processor or for edge inference[^S271] | Mehrotra indicated 2028–29 for vertical HBM[^S476] |

HBM4 specifications come from Micron. Its March 2026 release claimed more than 2.8 TB/s per stack, pin speeds above 11 Gb/s and over 20% better power efficiency than its 12-high HBM3E.[^S159] The HBM4E design targets pin speeds more than 45% above its HBM4 and 33% more capacity per die.[^S271]

### Exits

Micron announced in late 2025 that it would end Crucial consumer sales, and in August 2025 that it would stop developing mobile NAND, including UFS 5.0.[^S483] In December 2026 the CEO said the company was "pretty much out of mobile NAND".[^S483] It still sells mobile DRAM. The wafers move to data-center products with contract cover. The cost is a smaller base to fall back on when data-center demand slows, and plaintiffs in the DRAM antitrust case cite the Crucial closure as part of their argument.[^S314]

## HBM Execution

Micron's original HBM pitch was power efficiency plus a fast ramp. It still claims up to 30% lower power than competing HBM3E.[^S161] For HBM4 it moved to platform-ready volume, linked by name to Vera Rubin.[^S159]

Three disclosures from December 2026 matter most:

- **Volume is committed.** All calendar 2027 HBM is sold with price and volume final. Management expects industry HBM revenue to triple in 2027 to nearly USD 200 billion.[^S271]
- **Trade ratios rise.** Micron estimates that HBM3E uses about three times the wafers of standard DRAM per bit, HBM4E near four times, and HBM5 more than five.[^S271] HBM growth therefore removes conventional supply, which supports the price of everything else Micron sells.
- **Custom work starts with the largest customers.** NVHBM places NVIDIA's own memory controller in the base die.[^S298] Micron describes it as the first custom HBM4E, and has a first custom HBM5 program on its 1δ node.[^S271]

Scale is the limit. ETNews, cited by TrendForce, estimated Micron's HBM wafer capacity at 40,000–50,000 a month in 2025 and about 100,000 by the end of 2026, against 150,000–200,000 each at Samsung and SK hynix.[^S482] Packaging is the next constraint, which explains the Singapore and Marcy projects.

## Memory And Storage Across The AI Rack

Micron sells across the hierarchy: HBM for hot data, LPDDR and DDR for system memory, and SSDs for persistent KV cache and data lakes.[^S162] The storage part became significant in 2026. NAND revenue was USD 16.6 billion in fiscal 1Q27, and data-center SSD revenue rose about 30% sequentially.[^S271] The 9650 PCIe Gen6 drive, rated by Micron at up to 28 GB/s sequential read, is in volume production for NVIDIA's BlueField-4 storage architecture.[^S159]

The near-term NAND picture is weaker than DRAM. Micron says export licensing, data-center regulation and financing, and consumer weakness have a larger near-term effect on NAND demand, and it expects its own 2027 NAND bits to grow more slowly than the industry.[^S271] TrendForce goes further and forecasts falling NAND contract prices from 1Q27.[^S293]

## Technology Roadmap

| Node or product | Status | Source |
|---|---|---|
| 1γ DRAM (first EUV node) | More than two-thirds of DRAM bits | Micron[^S271] |
| 1δ DRAM | Ramp in 2H27, higher EUV use | Micron[^S271] |
| 1ε DRAM and beyond | Extended 6F² cell with wafer bonding, then 3D DRAM; skips 4F² | Futurum on Micron's October webinar[^S299] |
| G9 NAND, 276 layers | More than half of NAND bits | Micron[^S271] |
| G11 NAND, above 400 layers | Wafer-on-wafer bonding; ramp in 2H27; about twice the bit density of G9 | Micron[^S271] |

Skipping 4F² separates Micron from Samsung, SK hynix and CXMT, which are developing it.[^S299] If bonding works at DRAM volumes, Micron avoids one architecture change. If it slips, rivals gain a density step.

## Manufacturing Footprint

| Site | Role | Status and next milestone |
|---|---|---|
| Boise ID1 | Leading-edge DRAM | First tools moved in; first wafers mid-2027[^S271] |
| Boise ID2 | Leading-edge DRAM | Construction began 2026; cleanroom ready late 2028[^S272] |
| Clay, New York | Up to four DRAM fabs | Ground broken January 2026; first wafers 2030; two legal petitions pending[^S272] |
| Marcy, New York | HBM, vHBM and vEIM packaging, USD 25 billion | Leased Wolfspeed cleanroom from 2028; own facility about 2031[^S271] |
| Manassas, Virginia | 1α DDR4 and later LPDDR5X | DDR4 production started 2026; Apple LPDDR5X from 2028[^S272][^S271] |
| Taichung and Taoyuan, Taiwan | Main DRAM base and HBM | Taoyuan expansion paused in the labor dispute[^S484] |
| Tongluo, Taiwan | Acquired PSMC fab | Closed March 2026; shipments mid-2027; second cleanroom under construction[^S272] |
| Hiroshima, Japan | Advanced DRAM | New cleanroom, ground broken July 2026; output 2H28[^S272] |
| Singapore | NAND; HBM packaging | Packaging early 2027; new NAND fab 2H28[^S272] |
| Gujarat, India | Assembly and test | Commercial shipments started 2026[^S272] |

The US program totals USD 250 billion of announced manufacturing and R&D investment, with Marcy added on top.[^S271] CHIPS Act direct funding remains capped at USD 6.4 billion, supported by a 35% investment tax credit and up to USD 5.5 billion from New York State.[^S272] The Idaho page still describes two fabs and more than 17,000 jobs, and New York's long-run plan is four fabs over 20 years or more.[^S165][^S166] Bechtel is the construction partner at Clay.[^S164]

One milestone has softened. The September results deck said ID2 would begin wafer output in late 2028; the December filing says cleanroom readiness in late 2028, which normally precedes output by several quarters.[^S368][^S272] Hiroshima output is given as late 2028 in the September deck and as the second half of 2028 in the filing.[^S368][^S272] The Singapore NAND fab, a USD 24 billion ten-year program, is still on its original schedule.[^S167] The Tongluo site cost about USD 1.8 billion.[^S076]

The Herald Business puts Micron's 2026 DRAM capacity at about 370,000 wafers a month, against 595,000 at SK hynix and 720,000 at Samsung.[^S476] Site-by-site detail is in the [fab capacity and capex tracker](07-fab-capacity-capex-tracker.md).

## Customer Ecosystem

Micron had 29 strategic customer agreements by December 2026, up from 26 in late September.[^S300][^S368] The structure matters more than the count:

- **Terms.** Volumes are take-or-pay over several years. Most pricing sits between a minimum and a maximum.[^S272]
- **Security.** Customer financial commitments total about USD 41 billion, mostly cash deposits.[^S300] The balance sheet carried USD 26.7 billion of contract liabilities, plus USD 6.65 billion of letters of credit.[^S272]
- **Refundability.** Deposits are returned if customers meet minimum purchases, mostly between 2028 and 2033, so they are closer to collateral than to revenue.[^S272]
- **Coverage.** Management put the agreements at close to 40% of revenue through 2030, up from about 35% in September.[^S300][^S368]

The Apple agreement announced on 16 December adds about USD 8.5 billion of direct commitments for LPDDR5X used in Apple's modems.[^S271] Anthropic signed a supply and architecture agreement in June 2026 that included a Micron investment in its Series H round, and General Motors signed for automotive memory on 1 July.[^S163][^S171]

Concentration has fallen. No customer reached 10% of revenue in fiscal 1Q27, against one at 17% a year earlier.[^S272] The data-center end market was still about 60% of fiscal 2026 revenue.[^S272]

## Competitive Positioning Versus SK hynix And Samsung

Against SK hynix, Micron has the smaller HBM base and the more open pricing. TrendForce places its 2027 HBM quotes at the higher end of the market.[^S295] SK hynix started HBM4E mass production in December 2026 while Micron was sampling.[^S282][^S271]

Against Samsung, Micron cannot match an in-house foundry. It buys advanced logic base dies from a foundry partner, the same approach SK hynix uses.[^S271] Samsung's USD 133 billion Texas plan also narrows Micron's US advantage in logic and packaging, although Samsung is not planning US DRAM.[^S466]

Against CXMT, the pressure is in conventional DRAM and on capacity. Micron names both CXMT and YMTC as competitors in its filings.[^S272] CXMT's 3Q26 DRAM revenue share was 9.1%, less than half of Micron's.[^S275]

## Financial And Capital-Allocation Lens

| USD billion | FY2025 | FY2026 | FQ4-26 | FQ1-27 | FQ2-27 guide |
|---|---:|---:|---:|---:|---:|
| Revenue | 37.4 | 133.2 | 54.2 | 63.6 | 68.0 ± 1.5 |
| DRAM revenue | 28.6 | 100.7 | 39.8 | 46.5 | n/a |
| NAND revenue | 8.5 | 31.8 | 14.1 | 16.6 | n/a |
| Non-GAAP gross margin | 41% | 81% | 87% | 87.0% | ~87% |
| Capex, net | 13.8 | 27.4 | 10.8 | 11.7 | similar to FQ1 |

Sources: Micron results decks for fiscal 4Q26 and 1Q27.[^S368][^S271]

Business-unit margins show how unusual this cycle is.

| Business unit, FQ1-27 | Revenue (USD billion) | Sequential growth | Gross margin |
|---|---:|---:|---:|
| Cloud Memory, includes all HBM | 20.9 | 28% | 83% |
| Core Data Center | 20.9 | 16% | 90% |
| Mobile and Client | 13.5 | 3% | 90% |
| Automotive and Embedded | 8.3 | 22% | 85% |

Source: Micron fiscal 1Q27 results deck; segment scope from the 10-Q.[^S271][^S272]

The unit that contains HBM has the lowest gross margin, because annual HBM contracts did not follow conventional DRAM prices upward during 2026. New 2027 HBM prices should narrow that gap. It also means that falling conventional prices would hit the higher-margin units first. End demand there is already weak: Micron expects smartphone units to fall by a high-teens percentage in 2026 and PC units by a low-double-digit percentage in both 2026 and 2027.[^S271]

Capex is set to rise again. Micron expects about USD 24 billion in the first half of fiscal 2027 and more in the second half.[^S272] It had guided to about USD 25 billion for the first half in September.[^S368] The Herald Business reports a USD 55 billion plan for the full year, with construction near half of it.[^S476] The building share is important: shells are committed, while tool purchases can be paced to demand, as management says it intends.[^S271]

Cash returns started late and then moved fast. After no repurchases in fiscal 1Q27, Micron bought USD 19.1 billion of stock between 9 and 17 December and had USD 52.0 billion of authorization left.[^S272] Repurchases are subject to conditions in its CHIPS Act agreements.[^S272]

Margins should not be treated as normal. An 87% gross margin reflects scarcity. The contract floor gives a better downside reference than past cycles did, but the floor covers only contracted volume, and contracts can be renegotiated.

## KPI Dashboard

| KPI | Latest reading | Watchpoint |
|---|---|---|
| Remaining performance obligations | USD 172B[^S272] | Growth without lower floors |
| HBM4 crossover | Early calendar 2027[^S271] | Vera Rubin volume and further customer qualifications |
| HBM4E and NVHBM | Sampling and co-development[^S271] | First production dates |
| ID1 first wafers | Mid-2027[^S271] | A slip would move U.S. DRAM into 2028 |
| Data-center SSD revenue | ~USD 13B a quarter[^S271] | Effect of 2027 NAND price declines |
| Taiwan labor talks | Unresolved in the latest reports | Strike vote or settlement cost |
| Capex | ~USD 24B in 1H FY27[^S272] | Second-half step-up versus contracted demand |

## Operational Risk

**Taiwan.** Micron's 10-Q says a majority of its 2026 DRAM output came from Taiwan.[^S272] DatacenterDynamics, citing Bloomberg, reported in November that Micron had paused construction at Fab 11E in Taoyuan, a USD 4.5 billion project due in 2028, after almost 70% of union members there rejected a profit-sharing offer.[^S484] The pause affects future capacity; the reports did not describe a halt to existing output.

**Construction.** Micron has projects under way in five countries. It warns that tool lead times are lengthening and that some assembly materials are constrained, and it has prepaid ASML to secure DUV and EUV systems through the end of the decade.[^S271]

**Legal.** Community groups filed petitions in January and July 2026 to annul approvals for the Clay site.[^S272] A proposed US class action over DRAM supply survived a motion to dismiss in November; the court made no finding of wrongdoing.[^S314]

**Contract credit.** Deposits protect Micron if a customer walks away. They do not protect the price of uncontracted volume, which is where a downturn would show first.

## Semicap Read-Through

Micron touches front-end DRAM, 3D NAND, HBM packaging and greenfield construction. 1δ raises EUV use. G11 adds wafer-on-wafer bonding to NAND. HBM4E and custom HBM add base-die test, thinning, stacking and thermal materials demand. Marcy gives US packaging-equipment vendors a dated project, though volume is not due until about 2031.[^S271] For test implications see [07-semicap-ecosystem/03-testing-equipment.md](../07-semicap-ecosystem/03-testing-equipment.md).

## Investment Debate

The bull case: a USD 172 billion minimum-price backlog, sold-out HBM, falling customer concentration, and US capacity arriving while Korean rivals face political pressure to localize. Management sees DRAM tighter in 2027 and 2028 than in 2026.[^S271]

The bear case: TrendForce expects DRAM contract prices to flatten in 2H27 and fall in 2028, just as ID1, Tongluo, Hiroshima, Singapore and ID2 add supply across the industry's own expansion.[^S294] NAND is likely to turn first. Price ceilings mean Micron gives up some of the peak, while the protection from floors has not yet been tested in a downturn.

Micron is the test case for whether memory can be sold as contracted infrastructure. The evidence so far is strong on customer commitment and silent on behavior when prices fall.

## Sources

[^S158]: Micron Technology, Inc. Reports Record Results for the Third Quarter of Fiscal 2026, Micron Investor Relations, published 2026-06-24, https://investors.micron.com/news-releases/news-release-details/micron-technology-inc-reports-record-results-third-quarter
[^S159]: Micron in High-Volume Production of HBM4 Designed for NVIDIA Vera Rubin, PCIe Gen6 SSD and SOCAMM2, Micron Investor Relations, published 2026-03-16, https://investors.micron.com/news-releases/news-release-details/micron-high-volume-production-hbm4-designed-nvidia-vera-rubin
[^S161]: HBM3E product page, Micron Technology, Accessed 2026-07-06, no stable page publish date listed, https://www.micron.com/products/memory/hbm/hbm3e
[^S162]: Micron Powers AI Everywhere at COMPUTEX 2026, Micron Investor Relations, published 2026-06-01, https://investors.micron.com/news-releases/news-release-details/micron-powers-ai-everywhere-computex-2026
[^S163]: Micron and Anthropic Announce Strategic Agreement to Scale Next-Generation AI Infrastructure, Micron Investor Relations, published 2026-06-22, https://investors.micron.com/news-releases/news-release-details/micron-and-anthropic-announce-strategic-agreement-scale-next
[^S164]: Micron Selects Bechtel as Construction Partner for Historic New York Semiconductor Project, Micron Investor Relations, published 2026-06-10, https://investors.micron.com/news-releases/news-release-details/micron-selects-bechtel-construction-partner-historic-new-york
[^S165]: Micron Idaho expansion page, Micron Technology, Accessed 2026-07-06, no stable page publish date listed, https://www.micron.com/us-expansion/id
[^S166]: Micron New York expansion page, Micron Technology, Accessed 2026-07-06, no stable page publish date listed, https://www.micron.com/us-expansion/ny
[^S167]: Micron starts building new 3D NAND fab in Singapore, Tom's Hardware, published 2026-01-28, https://www.tomshardware.com/pc-components/ssds/micron-starts-building-new-3d-nand-fab-in-singapore-fab-10b-promises-to-more-than-double-the-companys-local-flash-production-capacity
[^S076]: Micron signs deal to acquire PSMC Tongluo foundry, PC Gamer, published 2026-01-19, https://www.pcgamer.com/hardware/memory/micron-signs-a-deal-to-acquire-a-chip-foundry-in-taiwan-for-usd1-8-billion-though-it-wont-make-a-dent-in-the-memory-supply-crisis-until-2027-at-the-earliest/
[^S169]: Micron HBM4 image gallery, Micron Technology, Accessed 2026-07-06, no stable page publish date listed, https://www.micron.com/about/press/image-gallery/products-technology/hbm/hbm4
[^S170]: Micron locations image gallery, Micron Technology, Accessed 2026-07-06, no stable page publish date listed, https://www.micron.com/about/press/image-gallery/locations
[^S171]: Micron and General Motors Sign Strategic Agreement to Secure Supply and Accelerate Innovation, Micron Investor Relations, published 2026-07-01, https://investors.micron.com/news-releases/news-release-details/micron-and-general-motors-sign-strategic-agreement-secure-supply
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S272]: Micron Technology Form 10-Q for the quarter ended December 3, 2026, U.S. SEC, dated 2026-12-17, https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000044/mu-20261203.htm
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S275]: SK hynix gains DRAM share as industry revenue jumps 24.5% to $192.6 billion (reproduces TrendForce ranking table), MLQ.ai, published 2026-12-01, https://mlq.ai/news/sk-hynix-gains-dram-share-as-industry-revenue-jumps-245-to-1926-billion/
[^S276]: Global Top Five NAND Flash Suppliers' Combined Revenue Rose by 25.2% QoQ in 3Q26, TrendForce, published 2026-12-02, https://www.trendforce.com/presscenter/news/20261202-13336.html
[^S277]: Gap between SK, Samsung in HBM market share narrows to single digits (Counterpoint data), The Korea Times, published 2026-12-13, https://www.koreatimes.co.kr/business/tech-science/20261213/gap-between-sk-samsung-in-hbm-market-share-narrows-to-single-digits
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S295]: Samsung Poised to Reclaim HBM Revenue Leadership in 2027, TrendForce, published 2026-12-24, https://www.trendforce.com/presscenter/news/20261224-13372.html
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S299]: Micron's Technology Webinar Routes DRAM Scaling to 3D, Futurum Group, published 2026-10-26, https://futurumgroup.com/insights/micron-accelerates-3d-dram-from-a-fifth-consecutive-node-of-process-leadership/
[^S300]: Micron Q1 FY 2027 Earnings: $172B Backlog, Futurum Group, published 2026-12-18, https://futurumgroup.com/insights/micron-q1-fy-2027-contracted-backlog-reaches-172-billion/
[^S466]: Samsung Electronics raises Texas chip investment to 180 trillion won, The Kyunghyang Shinmun, published 2026-12-17, https://www.khan.co.kr/en/article/202612171728027/
[^S314]: U.S. Judge Rejects Samsung, SK hynix, Micron's DRAM Price-Fixing Dismissal Bid, Citing Plausible Collusion, TrendForce News, published 2026-11-16, https://www.trendforce.com/news/2026/11/16/news-u-s-judge-rejects-samsung-sk-hynix-microns-dram-price-fixing-dismissal-bid-citing-plausible-collusion/
[^S474]: Global DRAM and HBM Market Share: Quarterly, Counterpoint Research, published 2026-12-10, https://counterpointresearch.com/en/insights/global-dram-and-hbm-market-share
[^S476]: Perennial No. 3 bets big on US chip revival to close gap with Samsung, SK hynix, The Herald Business, published 2026-12-02, https://biz.heraldcorp.com/article/10956983
[^S368]: Micron FQ4 2026 Financial Results presentation, Micron Technology, published 2026-09-30, https://s25.q4cdn.com/621799436/files/doc_financials/2026/q4/Q4-26-Earnings-Deck.pdf
[^S482]: Micron Reportedly to Add 60K HBM Wafers/M, Reaching 100K by Year-End, TrendForce News, published 2026-09-04, https://www.trendforce.com/news/2026/09/04/news-micron-reportedly-to-add-60k-hbm-wafersm-reaching-100k-by-year-end-to-narrow-gap-with-samsung-sk-hynix/
[^S483]: Micron "Pretty Much Out" of Mobile NAND, Pivots to AI Storage as Rivals Push Ahead, TrendForce News, published 2026-12-03, https://www.trendforce.com/news/2026/12/03/news-micron-pretty-much-out-of-mobile-nand-pivots-to-ai-storage
[^S484]: Ongoing labor dispute sees Micron pause construction at its $4.5bn memory fab in Taoyuan Taiwan, DatacenterDynamics, published 2026-11-06, https://www.datacenterdynamics.com/en/news/ongoing-labor-dispute-sees-micron-pause-construction-at-its-45bn-memory-fab-in-taoyuan-taiwan-report/
