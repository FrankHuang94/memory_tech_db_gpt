# LPDDR, GDDR and DDR Module Families

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- LPDDR has become a server memory. NVIDIA's Vera CPU takes up to 1.5TB of LPDDR5X on removable SOCAMM2 modules, SK hynix has mass-produced a 192GB module since April 2026, and JEDEC has published the module standard as JESD328.[^S322][^S323][^S321]
- Supply already constrains that market. TrendForce reported in June 2026 that early 2027 allocations covered only about 60% of NVIDIA's estimated LPDRAM needs and that NVIDIA had halved memory on the Vera Rubin superchip in response.[^S324]
- DDR6 exists only as a preview. JEDEC's 18 November 2026 outline starts RDIMMs at 12.8 GT/s on a 96-bit bus with no publication date; SK hynix and Samsung roadmaps point to about 2029–2030.[^S316][^S036][^S326]
- MRDIMM Gen2 fills the gap. AMD's EPYC 9006 supports 12,800 MT/s modules for up to 1.6 TB/s per 16-channel socket, against about 1.0 TB/s with DDR5-8000 RDIMMs.[^S319]
- GDDR7's largest announced AI design has been shelved. NVIDIA said in March 2026 that it had pulled Rubin CPX to focus on its LPU product and would consider the idea for a later generation.[^S329][^S339]
- These families draw on the same advanced DRAM wafers, so allocation follows margin: suppliers favored server DRAM through 4Q26, leaving mobile, PC and graphics DRAM short even as end demand weakened.[^S310]

## Why Product Family Matters

HBM receives most of the attention but supplies only about 13% of DRAM bits on TrendForce's 2027 estimate.[^S297] The rest reaches customers as DDR modules in servers and PCs, LPDDR in phones and increasingly in AI hosts, and GDDR beside graphics processors. All of them use the same one-transistor, one-capacitor cell and, at the leading edge, the same 1b/1c/1γ process capacity. They differ in interface width, signaling, voltage, packaging and qualification path, and those differences determine which customer pays most for a given wafer.

The families now overlap. LPDDR competes with RDIMMs for CPU memory and with HBM in inference accelerators, GDDR7 competes for the same accelerators, and multiplexed DIMMs deliver bandwidth once expected only from DDR6. Buyers can therefore substitute between families at the design stage, but not after a platform is fixed: a SOCAMM2 socket is incompatible with an RDIMM board, and GDDR7 is soldered.[^S319]

```mermaid
flowchart TB
    W["Advanced DRAM wafers<br/>1b, 1c, 1-gamma"] --> HBM["HBM stacks<br/>3x or more wafer area per bit"]
    W --> DDR["DDR5 die"]
    W --> LP["LPDDR5X and LPDDR6 die"]
    W --> GD["GDDR7 die"]
    DDR --> RD["RDIMM and 3DS RDIMM<br/>capacity per socket"]
    DDR --> MR["MRDIMM Gen1 and Gen2<br/>bandwidth per channel"]
    LP --> SO["SOCAMM2 modules<br/>AI host CPUs"]
    LP --> SD["Soldered LPDDR<br/>phones, PCs, inference cards"]
    GD --> GPU["Graphics and workstation GPUs"]
    HBM --> ACC["AI accelerators"]
    SO --> ACC
    RD --> SRV["General-purpose and agentic AI servers"]
    MR --> SRV
```

## Comparison Table

Peak bandwidth below is width multiplied by the data rate. System throughput is lower and depends on channel count, population and controller.

| Family | Interface width | Data rate, late 2026 | Peak bandwidth per unit | Capacity per unit | Power position | Main use | Volume suppliers |
|---|---|---|---|---|---|---|---|
| DDR5 RDIMM | 64-bit data (two 32-bit subchannels) plus ECC[^S016] | 6,400 mainstream; 8,000 on new platforms; 9,200 sampling[^S319][^S330] | 51 / 64 / 74 GB/s | Up to 256GB with 32Gb dies; 512GB sampling[^S320][^S330] | Baseline | Servers | Samsung, SK hynix, Micron; CXMT emerging |
| MRDIMM Gen1 | Same connector, two ranks multiplexed | 8,800[^S319] | 70 GB/s | Platform-specific | Above RDIMM[^S319] | Selected Xeon 6 systems | Intel's memory partners[^S319] |
| MRDIMM Gen2 | Same connector, two ranks multiplexed | 12,800[^S319] | 102 GB/s | Up to 128GB shown by Samsung[^S320] | Above RDIMM[^S319] | EPYC 9006, 2027 Xeon | Micron, Samsung, SK hynix |
| SOCAMM2 (LPDDR5X) | 128-bit (derived from Vera channel count) | 7,500–9,600[^S323] | 120–154 GB/s | 192GB in production; 256GB sampled[^S322][^S311] | About one third of RDIMM power (Micron claim)[^S311] | AI host CPUs | SK hynix, Samsung, Micron |
| LPDDR6 | Two 12-bit sub-channels per die[^S317] | 10,667–12,800 in products; 14,400 in the standard[^S001][^S326] | 32–43 GB/s raw per 24-bit die interface | 16GB phone package[^S326] | 20–21% better than LPDDR5X (SK hynix, Samsung claims)[^S147][^S326] | Phones, then servers | CXMT, SK hynix, Samsung; Micron sampling |
| GDDR7 | 32-bit device, four channels[^S327] | 28–32 in volume; suppliers list parts up to 42.5 Gb/s[^S328] | 112–128 GB/s; up to 192 GB/s in the standard[^S327] | 16Gb and 24Gb dies; standard allows 32Gb[^S327][^S328] | No like-for-like figure | Graphics, workstation, some inference | Samsung, SK hynix, Micron |
| DDR6 (preview) | 96-bit[^S316] | 12,800 start; 14,400 and beyond[^S316] | About 154 GB/s raw | Up to 128Gb dies[^S316] | Better than DDR5 (target)[^S316] | Servers, then clients | None |
| HBM4 (reference) | 2,048-bit[^S002] | 8 Gb/s in the standard; >11 Gb/s shipped[^S002][^S159] | 2.0–2.8+ TB/s[^S002][^S159] | 36GB in volume; 48GB sampled[^S159] | Best energy per bit at this bandwidth | AI accelerators | SK hynix, Samsung, Micron |

## DDR5: RDIMMs And Multiplexed DIMMs

### RDIMM speed and density

Six years after its standard was published, DDR5 still has no commercial successor, and suppliers are extending both its speed and its density. The leading server grade moved from 6,400 to 8,000 MT/s with AMD's EPYC 9006 in 2026, whose 16-channel platform reaches about 1.0 TB/s per socket with ordinary RDIMMs.[^S319] JEDEC now describes DDR5's ceiling as 9.2 GT/s.[^S316]

Capacity has moved faster. Micron showed 3D-stacked 256GB RDIMMs using 32Gb dies at 8,000 MT/s in mid-2026.[^S320] SK hynix validated a 256GB RDIMM built from 32Gb dies on Intel's Xeon 6 platform in December 2025.[^S337] Micron reported in September 2026 that it had begun sampling a 512GB module at up to 9,200 MT/s, and it plans a 1TB version.[^S330][^S331] These parts matter commercially because high-density modules absorb the largest dies and carry stacked-package premiums, although TrendForce observed suppliers shifting mix toward lower-capacity RDIMMs in 4Q26 to serve general-purpose servers running agentic workloads.[^S310]

### MRDIMM

A multiplexed-rank DIMM reads two ranks at once and merges them through data buffers, so the host sees twice the DRAM's native rate. At 12,800 MT/s the DRAM itself runs at about 6,400 MT/s, which keeps device timing within reach of mature bins.[^S319]

The two generations differ in standing. The 8,800 MT/s modules sold for selected Xeon 6 processors were, in AMD's description, a pre-standard first generation offered by Intel and a few memory partners. Gen2 is a JEDEC module class with standardized buffer and clock-driver logic and three memory suppliers.[^S319] JEDEC published the Gen2 data buffer standard, JESD82-552, in April 2026, described the module standard as nearing completion, and has begun work on Gen3.[^S318]

The trade-offs are cost, power and capacity. MRDIMMs carry more components, draw somewhat more power than comparable RDIMMs and reach lower maximum capacities; Samsung was promoting Gen2 modules up to 128GB, half the size of the largest stacked RDIMMs.[^S319][^S320] AMD positions RDIMM as the default and MRDIMM for bandwidth-bound HPC, analytics and AI host nodes. Intel's equivalent 16-channel platform, Diamond Rapids, is due in 2027.[^S319][^S320] MRDIMM adoption should therefore track high-core-count sockets rather than the whole server market.

## DDR6: What Is Known

JEDEC's November 2026 preview is the first official description of DDR6, and JEDEC states that it reflects development plans that may still change.[^S316] The points that matter for suppliers and platform makers are:

- **Bandwidth.** RDIMMs start at 12.8 GT/s with a roadmap to 14.4 GT/s and beyond, and the data bus widens from 64 to 96 DQ. JEDEC targets more than 50% higher bandwidth at introduction.[^S316]
- **Density.** Dies of up to 128Gb are supported, with optimizations for stacking inside the package.[^S316]
- **Form factor.** Module length falls to 74mm from 133mm, so DDR6 needs new sockets and boards. RDIMM, UDIMM and CAMM versions are possible.[^S316]
- **Reliability and power.** The plan includes selectable system ECC schemes, twice the bank count, VSS-terminated I/O and data-center low-power modes.[^S316]

No publication date was given.[^S316] SK hynix's 2025 roadmap placed DDR6 in the 2029–2030 window, and Samsung said in December 2026 that it expects general-purpose DRAM to move to DDR6 and LPDDR7 by 2030.[^S036][^S326] Micron has tied its DDR6 parts to the 1δ node, which ramps in the second half of 2027.[^S331] Forecasts that assume DDR6 revenue before 2028 have no standard, platform or supplier commitment behind them. The starting speed also equals MRDIMM Gen2's, so the first DDR6 systems will have to justify a platform change on bus width, density and power.

## LPDDR5X, SOCAMM2 And The AI Host

### From soldered to serviceable

LPDDR offers the lowest energy per bit of the mainstream families because it was designed for batteries, with short traces and aggressive power states. Its weakness in servers was that it had to be soldered, which made capacity fixed and repairs expensive. SOCAMM2 addresses that with a compression-attached module that lies flat beside the processor. JESD328 defines the electrical and mechanical requirements for LPDDR5 and LPDDR5X versions intended for data-center and AI servers; the undated JEDEC page lists it as available for download.[^S321] The first-generation SOCAMM was NVIDIA's own design, and standardization opens the module to other platforms.[^S311]

NVIDIA's Vera is the volume customer. Its tuning guide, updated in November 2026, lists the supported configurations and shows a clear trade between speed and capacity.[^S323]

| Vera configuration | Module speed | Peak bandwidth | Capacity |
|---|---:|---:|---:|
| Standalone, 24Gb dies, two ranks | 9,600 MT/s | 1,229 GB/s | 384GB or 768GB |
| Standalone, 16Gb dies, two ranks | 8,533 MT/s | 1,092 GB/s | 512GB |
| Standalone, 24Gb dies, four ranks | 7,500 MT/s | 960 GB/s | 1,536GB |
| Vera Rubin superchip, 24Gb dies, 30 channels instead of 32 | 7,500 MT/s | 900 GB/s | 768GB raw, 720GB usable |

Source: NVIDIA Vera Performance Tuning Guide.[^S323]

The 768GB superchip configuration is consistent with TrendForce's June report that NVIDIA halved SOCAMM capacity per Vera Rubin module. TrendForce attributed the cut to supply and said NVIDIA would use the freed memory to ship more Vera CPUs, including standalone CPU racks.[^S324]

### Supplier position

SK hynix began mass production of a 192GB SOCAMM2 on its 1c process in April 2026, claiming more than twice the bandwidth and over 75% better power efficiency than a conventional RDIMM.[^S322] Micron had 192GB modules in high-volume production in March 2026 and sampled a 256GB version based on a monolithic 32Gb LPDDR5X die, which allows 2TB on an eight-module CPU.[^S159][^S311] Micron said SOCAMM revenue more than doubled sequentially in its fiscal fourth quarter of 2026.[^S330] Samsung supplies SOCAMM2 for Vera and has been reported as the largest prospective recipient of NVIDIA's orders.[^S326][^S311]

Adoption beyond NVIDIA has begun but remains small. AMD says SOCAMM2 is not yet widely used in mainstream servers and that selected EPYC 9006 LP models will support LPDDR5X in 2027.[^S319] TrendForce expects AI servers to overtake smartphones as the largest LPDRAM market at some point between 2028 and 2030.[^S324]

## LPDDR6: Mobile Standard, Server Destination

JEDEC published LPDDR6 as JESD209-6 in July 2025. Each die has two sub-channels of 12 data lines, giving a 24-bit die interface in place of LPDDR5X's 16 bits, with 32-byte access granularity and data rates defined from 10,667 to 14,400 MT/s.[^S317][^S001] Early press descriptions of "four 24-bit subchannels" do not match the JEDEC text.[^S317] Per-row activation counting and on-die ECC are part of the standard, which reflects its intended use beyond phones.[^S317]

The earliest commercial design found in this review came from China. CXMT started mass production for Xiaomi's 18 Fold, which reached the market in September 2026.[^S287][^S326] SK hynix announced a 1c LPDDR6 in March, 33% faster and more than 20% more power-efficient than LPDDR5X on its own figures.[^S147] Micron is sampling 1γ LPDDR6 to customers in several physical-AI markets.[^S330]

High memory prices have reversed the normal adoption order. Samsung expects several GPU and CPU vendors to adopt LPDDR6 SOCAMM modules from 2027, at 12.8 Gb/s rising to 14.4 Gb/s in 2028, while its mobile parts arrive in late 2027 and ramp between late 2028 and late 2029.[^S326] JEDEC is developing the server pieces: a narrower x6 sub-channel mode to raise die count per channel, an LPDDR6 SOCAMM2 module standard, and a processing-in-memory variant.[^S325] The dates for these are plans, and the module standard had not been announced as published by the evidence cut-off.

## GDDR7: Capable, Supply-Limited, Without Its AI Anchor

GDDR7 was standardized in March 2024 as JESD239. It uses three-level PAM3 signaling, doubles the independent channels per device to four, allows 16Gb to 32Gb densities and tops out at 192 GB/s per device.[^S327] All three major suppliers now sell 24Gb (3GB) parts. As of April 2026 Micron was in production at 28 Gb/s and sampling 32 Gb/s, Samsung offered up to 42.5 Gb/s and SK hynix 40 Gb/s with 48 Gb/s in development, while NVIDIA's fastest consumer card ran its memory at about 30 Gb/s.[^S328] A 32Gb die is permitted by the standard, but the supplier listings reviewed here stop at 24Gb.

The AI case weakened in 2026. NVIDIA announced Rubin CPX in September 2025 as a GDDR7-based processor for long-context inference. It was absent from the March 2026 GTC keynote, and Ian Buck, who runs NVIDIA's hyperscale business, said the company had "pulled CPX" to concentrate on shipping LPU-based decode with Vera Rubin, while calling it a good idea for the next generation.[^S339][^S329] The LPU that replaced it relies on on-chip SRAM and needs little external memory.[^S339] No later confirmation of a relaunch from NVIDIA was found, so GDDR7 forecasts should carry no CPX volume for 2026–2027.

GDDR7 is nevertheless short. TrendForce reported in September 2026 that demand came mainly from AI chips, that output was limited because advanced capacity was going to server DRAM, and that suppliers were winding down GDDR6 even as some PC brands reconsidered it to save cost.[^S310]

## LPDDR In Accelerators

HBM scarcity and price have made LPDDR an option for inference devices that need capacity more than bandwidth. Intel's D-series GPU, formerly Crescent Island, was sampling in October 2026 with 160GB of LPDDR5X on Intel's own card and up to 480GB in partner designs, at 1.5 TB/s and 350W.[^S338] That is roughly half the bandwidth of one 36GB HBM4 stack, for up to 13 times its capacity.[^S338][^S159] Chinese inference designs have taken the same route because U.S. rules bar HBM exports to China.[^S287]

The limits are physical. Reaching 1.5 TB/s with LPDDR5X takes a very wide interface and many packages around the processor, so the approach suits single-card inference and prefill rather than training. Its supply also comes from the pool that serves phones and Vera, which means that success in accelerators would tighten LPDDR rather than relieve HBM.

## Adoption Timeline

```mermaid
timeline
    title Mainstream DRAM family milestones
    2024 : GDDR7 standard published
         : First-generation 8800 MT/s MRDIMMs reach Xeon 6
    2025 : LPDDR6 standard published in July
    1H 2026 : 192GB SOCAMM2 enters mass production
            : NVIDIA shelves Rubin CPX
            : JEDEC publishes Gen2 MRDIMM data buffer standard
    2H 2026 : CXMT ships LPDDR6 in a Xiaomi phone
            : EPYC 9006 brings DDR5-8000 and MRDIMM-12800
            : JEDEC previews DDR6
    2027 : LPDDR6 server modules expected by Samsung
         : EPYC LP models and Diamond Rapids planned
    2028 to 2030 : LPDDR6 mobile ramp, first DDR6 platforms expected
```

## Supplier Status

| Supplier | DDR5 | LPDDR | GDDR7 | Position |
|---|---|---|---|---|
| Samsung | MRDIMM Gen2 up to 128GB shown[^S320] | SOCAMM2 supply; LPDDR6 at 12.8 Gb/s in 2027[^S326] | 24Gb, up to 42.5 Gb/s[^S328] | Largest DRAM supplier in 3Q26[^S274] |
| SK hynix | 256GB RDIMM validated on Xeon 6[^S337] | 1c SOCAMM2 192GB in production; 1c LPDDR6[^S322][^S147] | 24Gb, 40 Gb/s; 48 Gb/s in development[^S328] | Plans to expand DDR5 and LPDDR5 SOCAMM sales as 1c ramps[^S269] |
| Micron | 512GB RDIMM sampling at 9,200 MT/s[^S330] | 192GB in production, 256GB sampled; LPDDR6 sampling[^S159][^S311][^S330] | 24Gb, 28 Gb/s in production[^S328] | First U.S. LPDDR5X output planned at Manassas from 2028 for Apple[^S271] |
| CXMT | Up to 8,000 MT/s, 24Gb dies; 4F² RDIMM targeted for end-2026[^S287][^S337] | LPDDR5X to 10,667 MT/s; LPDDR6 in production[^S287] | None listed[^S287] | 9.1% of 3Q26 DRAM revenue; largely domestic[^S275] |
| Nanya | Mostly DDR4 and DDR3[^S312] | Limited | None | 3Q26 revenue up 59.9% QoQ to $4.18B on legacy scarcity[^S274] |

CXMT's president said its first 4F² product, a server DDR5 RDIMM, would launch by year-end 2026. No launch confirmation was found by the evidence cut-off, and TrendForce cautioned that availability would not equal volume readiness.[^S337]

## Pricing And Allocation Pressure

The same wafers can become any of these products, so supply moves to the highest margin. In 4Q26 that was server DRAM. Conventional DRAM contract prices were forecast to rise 10–15% in the quarter, with server products undersupplied and mobile allocations tight because suppliers were moving capacity to AI-related parts.[^S310] The effects differ by family:

- **RDIMM** benefits first and is most exposed later. North American cloud providers drove 3Q26 price gains, and Chinese providers have already cut orders.[^S274][^S294]
- **LPDDR** faces competing pulls from AI servers, where supply is short, and phones, where IDC expects units to fall 14.0% in 2026 and 12.6% in 2027.[^S324][^S313]
- **GDDR** buyers have little leverage: GDDR7 output is limited, and GDDR6 is being wound down before demand has disappeared.[^S310]
- **Legacy DDR4 and DDR3** depend increasingly on Taiwanese suppliers after cuts by the largest vendors.[^S310]

Spot weakness reached DDR5 in December, when 16Gb chips fell 16% in about three weeks.[^S292] Module makers and distributors feel that first. Contracted server and SOCAMM2 volumes are priced under agreements with ceilings and floors and will react later.[^S274]

## Watch Items

| Indicator | Why it matters | Current state |
|---|---|---|
| Final DDR6 publication | Starts the two- to three-year platform clock | Preview only[^S316] |
| LPDDR6 SOCAMM2 module standard | Gates multi-vendor server adoption | In development[^S325] |
| LPDRAM allocation to NVIDIA for 2027–2028 | Determines whether Vera returns to larger configurations | About 60% of need in June 2026[^S324] |
| MRDIMM Gen2 share of EPYC 9006 shipments | Shows whether buyers pay for bandwidth | No public data yet |
| Second LPDDR host platform | Tests SOCAMM2 outside NVIDIA | EPYC LP planned for 2027[^S319] |
| CXMT server RDIMM qualification | Would add a fourth supplier outside China's consumer market | Targeted, unconfirmed[^S337] |
| A GDDR7 inference product at scale | Would replace the lost CPX demand | None confirmed[^S329] |

The practical modeling rule is to forecast by attach point. Sockets, superchips, phones and cards each have a unit forecast and a content per unit; the family that supplies them, and its price, follow from allocation decisions that suppliers now revisit every quarter.

## Sources

[^S001]: JEDEC publishes first LPDDR6 standard, Tom's Hardware, published 2025-07-10, https://www.tomshardware.com/pc-components/dram/jedec-publishes-first-lpddr6-standard-new-interface-promises-double-the-effective-bandwidth-of-current-gen
[^S002]: Micron takes the HBM lead with fastest ever HBM4 memory with a 2.8TB/s bandwidth, TechRadar, published 2025-10-02, https://www.techradar.com/pro/micron-takes-the-hbm-lead-with-fastest-ever-hbm4-memory-with-a-2-8tb-s-bandwidth-putting-it-ahead-of-samsung-and-sk-hynix
[^S016]: DDR5 SDRAM overview, Wikipedia, crawled 2026-06, no stable page publish date listed, https://en.wikipedia.org/wiki/DDR5_SDRAM
[^S036]: SK hynix reveals DRAM development roadmap through 2031, Tom's Hardware, published 2025-11-01, https://www.tomshardware.com/pc-components/dram/sk-hynix-reveals-dram-development-roadmap-through-2031-ddr6-gddr8-lpddr6-and-3d-dram-incoming
[^S147]: SK hynix Develops 1c LPDDR6, 6th-Generation 10nm-Class DRAM, SK hynix Newsroom, published 2026-03-10, https://news.skhynix.com/1c-lpddr6-development-2026/
[^S159]: Micron in High-Volume Production of HBM4 Designed for NVIDIA Vera Rubin, PCIe Gen6 SSD and SOCAMM2, Micron Investor Relations, published 2026-03-16, https://investors.micron.com/news-releases/news-release-details/micron-high-volume-production-hbm4-designed-nvidia-vera-rubin
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S275]: SK hynix gains DRAM share as industry revenue jumps 24.5% to $192.6 billion (reproduces TrendForce ranking table), MLQ.ai, published 2026-12-01, https://mlq.ai/news/sk-hynix-gains-dram-share-as-industry-revenue-jumps-245-to-1926-billion/
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S310]: AI Server Demand Sustains Memory Contract Price Increases in 4Q26, While Consumer-Side Pressure Persists, TrendForce, published 2026-09-30, https://www.trendforce.com/presscenter/news/20260930-13258.html
[^S311]: SOCAMM War Heats up: Micron Ships 256GB SOCAMM2 Samples, TrendForce News, published 2026-03-04, https://www.trendforce.com/news/2026/03/04/news-socamm-war-heats-up-micron-ships-256gb-socamm2-samples-topping-industry-capacity/
[^S312]: Rapid Contract Price Surge Drives 1Q26 DRAM Industry Up 81% QoQ, TrendForce, published 2026-06-01, https://www.trendforce.com/presscenter/news/20260601-13070.html
[^S313]: Smartphones and PCs Forecast to Drop by Double Digits in 2027 as Memory Crisis Deepens, IDC, published 2026-12-02, https://www.idc.com/resource-center/blog/smartphones-and-pcs-forecast-to-drop-by-double-digits-in-2027/
[^S316]: JEDEC Previews Next-Generation DDR6 DRAM, JEDEC, published 2026-11-18, https://www.jedec.org/news/pressreleases/jedec%C2%AE-previews-next-generation-ddr6-dram-higher-performance-greater-capacity
[^S317]: JEDEC Releases New LPDDR6 Standard to Enhance Mobile and AI Memory Performance, JEDEC, published 2025-07-09, https://www.jedec.org/news/pressreleases/jedec%C2%AE-releases-new-lpddr6-standard-enhance-mobile-and-ai-memory-performance
[^S318]: JEDEC Advances DDR5 MRDIMM Ecosystem with New Memory Interface Logic and Expanded MRDIMM Roadmap, JEDEC, published 2026-04-30, https://www.jedec.org/news/pressreleases/jedec%C2%AE-advances-ddr5-mrdimm-ecosystem-new-memory-interface-logic-and-expanded
[^S319]: Scaling Memory Bandwidth on AMD EPYC 9006 Server CPUs (white paper), AMD, dated 2026-11-09 (PDF creation date), https://www.amd.com/content/dam/amd/en/documents/epyc-technical-docs/white-papers/scaling-memory-bandwidth-on-amd-epyc-9006-server-cpus.pdf
[^S320]: Next Gen Server Memory On Display: DDR5-8000 RDIMMs and MRDIMM Gen2 Hits DDR5-12800, ServeTheHome, published 2026-07-18, https://www.servethehome.com/next-gen-server-memory-on-display-ddr5-8000-rdimms-and-mrdimm-gen2-hits-ddr5-12800/
[^S321]: JESD328: LPDDR5/5X Small Outline Compression Attached Memory Module (SOCAMM2) Common Standard, JEDEC, accessed 2026-12-29, no publish date shown on page, https://www.jedec.org/standards-documents/docs/jesd328
[^S322]: SK hynix Begins Mass Production of 192GB SOCAMM2, SK hynix via PR Newswire APAC, published 2026-04-20, https://en.prnasia.com/releases/global/sk-hynix-begins-mass-production-of-192gb-socamm2-setting-a-new-standard-for-ai-server-memory-performance--529653.shtml
[^S323]: The NVIDIA Vera CPU and NVIDIA Vera Rubin (Vera Performance Tuning Guide), NVIDIA, last updated 2026-11-13, https://docs.nvidia.com/dccpu/vera-perf-tuning-guide/vera-cpu-and-superchip.html
[^S324]: NVIDIA Cuts Vera CPU Memory Configuration, Highlighting Persistent LPDRAM Supply Constraints, TrendForce, published 2026-06-10, https://www.trendforce.com/presscenter/news/20260610-13090.html
[^S325]: JEDEC Previews LPDDR6 Roadmap Expanding LPDDR into Data Centers and Processing-in-Memory, JEDEC, published 2026-04-22, https://www.jedec.org/news/pressreleases/jedec%C2%AE-previews-lpddr6-roadmap-expanding-lpddr-data-centers-and-processing-memory
[^S326]: Samsung Expects AI Servers to Lead LPDDR6 Adoption in 2027 as High Costs Slow Mobile Transition, TrendForce News, published 2026-12-17, https://www.trendforce.com/news/2026/12/17/news-samsung-expects-ai-servers-to-lead-lpddr6-adoption-in-2027-as-high-costs-slow-mobile-transition
[^S327]: JEDEC Publishes GDDR7 Graphics Memory Standard, JEDEC, published 2024-03-05, https://www.jedec.org/news/pressreleases/jedec-publishes-gddr7-graphics-memory-standard
[^S328]: Micron Enters 3GB GDDR7 Race, With Production Underway but Still Trails in Speed, TrendForce News, published 2026-04-21, https://www.trendforce.com/news/2026/04/21/news-micron-enters-3gb-gddr7-race-with-production-underway-but-still-trails-in-speed/
[^S329]: GTC 2026: Ian Buck press Q&A transcript on shelving CPX and shipping LPU decode this year, Tom's Hardware, published 2026-03-23, https://www.tomshardware.com/tech-industry/gc-2026-press-q-and-a-transcript
[^S330]: Micron Technology, Inc. Reports Record Fiscal Fourth-Quarter and Full-Year 2026 Results, Micron Investor Relations, published 2026-09-30, https://investors.micron.com/news/press-release/2026/Micron-Technology-Inc--Reports-Record-Fiscal-Fourth-Quarter-and-Full-Year-2026-Results/default.aspx
[^S331]: Micron Reportedly Rules Out 4F² DRAM Scaling, Backs 6F² and 3D DRAM in Next-Gen Memory Roadmap, TrendForce News, published 2026-10-22, https://www.trendforce.com/news/2026/10/22/news-micron-reportedly-rules-out-4f%C2%B2-dram-scaling-backs-6f%C2%B2-and-3d-dram-in-next-gen-memory-roadmap/
[^S337]: CXMT Accelerates 4F² DRAM Push, Eyes Year-End Server DDR5 RDIMM Launch, TrendForce News, published 2026-10-12, https://www.trendforce.com/news/2026/10/12/news-cxmt-accelerates-4f%C2%B2-dram-push-eyes-year-end-server-ddr5-rdimm-launch/
[^S338]: Intel D-Series GPUs Make HBM Optional for AI Inference, Futurum Group, published 2026-10-19, https://futurumgroup.com/insights/intel-d-series-gpus-make-hbm-optional-for-agentic-inference/
[^S339]: How Nvidia's $20 billion Groq 3 LPU deal reshapes the Nvidia Vera Rubin Platform, Tom's Hardware, published 2026-03-19, https://www.tomshardware.com/tech-industry/semiconductors/nvidias-20-billion-groq-deal-produces-its-first-chip
