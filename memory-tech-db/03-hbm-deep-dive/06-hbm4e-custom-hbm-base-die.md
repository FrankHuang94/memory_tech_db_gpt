# HBM4E, Custom HBM, And The Base Die As Control Point

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- HBM4E entered production 8-high first. On December 27, 2026 SK hynix announced mass production of a 32 GB cube at more than 16 Gb/s per pin, after sampling the 12-high 48 GB part in June.[^S282]
- The move to 8-high is a response to scarcity. The same number of DRAM dies yields 50% more cubes, and SK hynix told investors that customers are lowering stacks to build more accelerators from a fixed allocation.[^S345] TrendForce expects 8-high to carry a 10–20% per-gigabit premium in 2027 because one base die is spread over fewer DRAM dies.[^S297]
- NVIDIA's NVHBM, announced August 26, 2026, moves the memory controller from the accelerator into the HBM base die and will be offered through NVLink Fusion, with Amazon's Annapurna Labs first.[^S352] It turns the base die from a memory-vendor component into a layer that a platform owner can specify.
- Base-die sourcing has split. SK hynix ships standard HBM4E on a proven 12nm process, Samsung uses its own 4nm, and Micron leaves its in-house base die for an outside foundry at HBM4E.[^S282][^S344][^S353] NVIDIA has reportedly asked all three to use TSMC 3nm for NVHBM.[^S365]
- HBM was a minor profit contributor in 2026 because conventional DRAM prices rose faster. A brokerage estimate cited by TrendForce puts it at 8.4% of SK hynix's 2026 operating profit, down from 37.3% in 2025.[^S360] Contracted 2027 prices are set to reverse part of that.[^S345]
- Rubin Ultra's memory configuration remains publicly undecided as of late December 2026.[^S349][^S351]

## From HBM4 To HBM4E

HBM4E is a vendor speed and density extension of HBM4. It keeps the 2,048-bit interface defined in JESD270-4, whose published baseline is 8 Gb/s per pin and 2 TB/s per stack with 24 Gb or 32 Gb dies.[^S340] Three things change: the DRAM die moves to 32 Gb on a newer node, the pin rate rises to 14–16 Gb/s, and the base die takes on more logic. Generation-by-generation specifications are in [02-hbm-generations.md](02-hbm-generations.md).

| Item | SK hynix | Samsung | Micron |
|---|---|---|---|
| HBM4 reference point | 12-high 36 GB in mass production; 16-high 48 GB in customer qualification as of August 2026.[^S336] | 11.7 Gb/s, up to 13 Gb/s; up to 3.3 TB/s; 1c DRAM.[^S152] | >11 Gb/s, >2.8 TB/s, 36 GB 12-high; 1-beta DRAM.[^S159][^S158] |
| HBM4E DRAM | 1c, 32 Gb.[^S282] | 1c.[^S344] | 1-gamma, 32 Gb.[^S271] |
| HBM4E pin rate (vendor claims) | >16 Gb/s.[^S282] | 14 Gb/s stable, scalable to 16 Gb/s; up to 3.6 TB/s.[^S344] | Up to 16 Gb/s.[^S271] |
| HBM4E configurations | 8-high 32 GB in production; 12-high 48 GB sampled June 2026.[^S282] | 12-high 48 GB sampled May 2026; 8-high 32 GB and 16-high 64 GB planned.[^S344] | Sampling to multiple customers; heights not disclosed.[^S271] |
| Base die, standard HBM4E | 12nm.[^S282] | Samsung Foundry 4nm.[^S344] | Outside foundry; TSMC expected.[^S353] |
| Stack bonding | Advanced MR-MUF.[^S282] | TC-NCF.[^S347] | Not disclosed for HBM4E. |
| Status, late December 2026 | Mass production announced December 27; The Elec reads the output as customer samples ahead of volume shipments.[^S282][^S347] | Mass production guided for 1H27, volume ramp in 2H27.[^S346] | Volume production expected in calendar 2027.[^S158] |

JEDEC has not published a separate HBM4E standard. Tom's Hardware reports that the official JEDEC rate for the generation will be around 12 GT/s, which means the 14–16 Gb/s figures are vendor and controller-IP headroom rather than a common interoperability point.[^S359]

## Why Customers Moved To 8-High

SK hynix explained the mechanism on its October 2026 call: HBM supply is constrained, customers need to build more accelerators from limited quantity, and a lower stack raises the number of cubes available from the same capacity. It added that customer volume requests were more than double what it could supply, and that moving from 12-high HBM4 to 8-high HBM4E recovers a substantial part of the lost capacity because each die is denser.[^S345] The arithmetic supports that. A 12-high HBM4 stack of 24 Gb dies holds 36 GB, and an 8-high HBM4E stack of 32 Gb dies holds 32 GB, only 11% less, with one-third fewer dies.

Bandwidth is the second half of the argument. Stack bandwidth is set by the interface, not by height, so an 8-high HBM4E cube at 16 Gb/s delivers about 4.1 TB/s across 2,048 bits, the same as a 12-high cube at that speed. The table shows the effect for a hypothetical accelerator with eight stacks. The figures are this chapter's arithmetic from die density, stack height and pin rate; they are not NVIDIA specifications. Die counts compare directly within a generation only, because a 32 Gb die uses more wafer area than a 24 Gb one.

| Eight-stack configuration | Capacity | Aggregate bandwidth | DRAM dies per accelerator | Accelerators per 960 dies |
|---|---:|---:|---:|---:|
| 12-high HBM4E (48 GB, 14–16 Gb/s) | 384 GB | 28.7–32.8 TB/s | 96 | 10 |
| 8-high HBM4E (32 GB, 14–16 Gb/s) | 256 GB | 28.7–32.8 TB/s | 64 | 15 |
| 12-high HBM4 (36 GB, 11–12 Gb/s) | 288 GB | 22.5–24.6 TB/s | 96 | 10 |
| 8-high HBM4 (24 GB, 11–12 Gb/s) | 192 GB | 22.5–24.6 TB/s | 64 | 15 |

Two consequences follow. First, 8-high suits workloads short of bandwidth more than capacity, and pushes capacity demand toward LPDDR and flash context tiers. Second, it moves the bottleneck. For the same DRAM output, 8-high needs 50% more base dies, stacking passes and package sites. SK hynix said it had already built that extra base-die and back-end load into its supply plan.[^S345] The shorter stack relieves DRAM wafers and loads logic wafers, bonders, testers and interposer area.

The trend may go further. An industry source cited by Hankyung says NVIDIA has asked for 4-high products and that large cloud companies are studying eight layers or fewer for their own chips.[^S347] That is unconfirmed; TrendForce does expect 8-high to be a priority evaluation item for many GPU and ASIC vendors in 2027.[^S351]

## Supplier Status

**SK hynix** used the 8-high part to reach a mass-production announcement first. The caveat is what "mass production" means. The Elec, cited by TrendForce, reads the milestone as a move from engineering samples to volume production of customer samples; HBM4 followed the same path, with development completed in September 2025 and commercial shipments to major customers starting in 2Q26.[^S347] The company itself says early production lets it supply production-grade units for qualification.[^S282] It confirmed custom HBM work with major customers without naming them.[^S345] A multi-year supply and co-development agreement with NVIDIA sits inside the July 2026 letters of intent between NVIDIA and SK Group; their headline value of more than $500 billion also covers AI data centers and is not a binding HBM order.[^S366]

**Samsung** was first to sample 12-high HBM4E, in May 2026.[^S344] Hankyung reported in October that the part had passed NVIDIA's qualification at the end of September; Samsung declined to confirm.[^S348] Official guidance is mass production in the first half of 2027 with volume in the second half.[^S346] Seoul Economic Daily reported in December that partners had been told to expect March 2027.[^S348] Samsung also says its 2027 HBM volume is sold out.[^S346]

**Micron** began sampling HBM4E to multiple customers by its December 2026 report. It says 2027 HBM is sold out with price and volume fixed, that accelerators planned for 2028 use more HBM4E placements per package, and that NVHBM, developed with NVIDIA, is the industry's first custom HBM4E.[^S271] In September it said NVHBM would be adopted on NVIDIA's next GPU generation as well as on NVLink Fusion platforms.[^S368] It has also announced a first custom HBM5 program with an unnamed large customer.[^S271]

## Rubin Ultra: The Memory Specification Is Still Open

Rubin Ultra is due in 2027, and its configuration is the main swing factor for HBM4E volume.[^S348] The public record moved four times in 2026:

1. In March NVIDIA showed a Rubin Ultra tray with 1 TB of HBM4E across 16 stacks.[^S348]
2. In June SemiAnalysis reported that the four-die design had been dropped for a two-die version with eight HBM4E stacks. The report is unofficial.[^S089]
3. In August TrendForce said NVIDIA was evaluating 8-high HBM4E, 12-high HBM4 and 8-high HBM4 alongside the original 12-high HBM4E, citing 2027 DRAM tightness and uncertain HBM4E validation and yield. It framed the decision as whether pin rates reach 14–16 Gb/s with HBM4E or only 11–12 Gb/s with optimized HBM4.[^S349]
4. In October ZDNet Korea reported that Samsung and SK hynix were preparing 8-high HBM4 shipments for Rubin Ultra in 2Q27, with 8-high HBM4 and 8-high HBM4E possibly used in different rack configurations. The 8-high parts need their own qualification.[^S351]

NVIDIA has also lowered the shipping Rubin specification. Per-GPU HBM4 bandwidth went from 22 TB/s to 19.2 TB/s, equivalent to about 9.4 Gb/s per pin, well below the 11 Gb/s or more that all three vendors advertise.[^S351] The lower bar widens the pool of qualifying parts, and it shows that the platform requirement, not the vendor's top bin, sets the market. No final Rubin Ultra configuration should be entered in a model as fact.

## The Base Die As Control Point

In conventional HBM the memory vendor owns the stack and base die, the accelerator designer owns the controller and PHY, and JEDEC standardizes the seam between them. Custom HBM moves that seam. Once the base die is made in an advanced logic process, functions that used to occupy the accelerator can sit under the DRAM.

Samsung's Hot Chips 2026 disclosure gives the clearest sizing. Memory controllers take roughly 5–10% of an accelerator's area, and refilling that space with compute could add 10–20% performance. On an 11 × 12.8 mm HBM4 base die the conventional PHY occupies more than 8 × 4 mm, against about 8.5 × 1.5 mm for a die-to-die link.[^S358] These are Samsung projections. They explain why accelerator designers want the change: it returns leading-edge silicon and die edge to compute.

```mermaid
flowchart LR
    DRAM["DRAM core dies<br/>common across customers"] --> Base["HBM base die"]
    subgraph Std["Standard HBM4 / HBM4E"]
        S1["JEDEC 2,048-bit PHY, test, repair"]
        S2["Controller stays on accelerator"]
    end
    subgraph Cust["Custom HBM"]
        C1["Memory controller in base die"]
        C2["Narrow die-to-die link"]
        C3["Customer IP: repair, telemetry, compute"]
    end
    Base --> Std
    Base --> Cust
    Cust --> N["NVHBM<br/>NVIDIA specifies, memory makers build"]
    Cust --> H["Direct custom programs<br/>hyperscaler, AMD, Marvell-style"]
    Cust --> U["Open route<br/>UCIe.mem link to memory logic die"]
    Std --> G["Any JEDEC-compliant accelerator"]
```

### NVHBM

NVIDIA's claims against standard HBM4E are up to 30% more bandwidth, 15% lower HBM power and up to 25% more compute area freed on the accelerator die. It will define one implementation, validated and offered by several memory suppliers, built on technology planned for its own future GPUs.[^S352] NVIDIA disclosed no third-party verification.[^S298] Counterpoint notes that the comparison baseline was not disclosed, and that only the 67% PHY-area reduction can be checked from pin count.[^S354]

The strategic content is in who defines the interface. NVHBM replaces the JEDEC bus with a private die-to-die link, NVIDIA designs the layer, and memory makers build to order. Five days after the launch MediaTek adopted NVLink Fusion and will offer it to its own custom-chip customers, which gives NVHBM a sales channel beyond Annapurna.[^S354] A hyperscaler that adopts it gains a pre-validated, multi-source memory subsystem and accepts NVIDIA's control of that layer. For memory makers a common design protects volume and reduces the lock-in each might have earned alone.

### Other Custom Programs

| Program | What is public | Confidence |
|---|---|---|
| Marvell custom HBM | Announced December 2024 with Micron, Samsung and SK hynix: serialized I/O, up to 25% area saving, 33% more stacks and 70% lower interface power.[^S356] | Company-announced architecture; no named customer disclosed. |
| Amazon / Annapurna | First to work with NVIDIA on NVHBM; NVLink Fusion support starts with Trainium4.[^S352] | Company-announced; the first chip to carry NVHBM is not stated. |
| Meta | Samsung reportedly developing custom HBM4E with Meta functions in a 2nm base die.[^S365] | Press report, unconfirmed. |
| AMD | Expected to take HBM base dies from Samsung's second Taylor fab, tentatively earmarked for HBM5.[^S365] | Press report, unconfirmed. |
| Google | Reportedly considering MediaTek to design the base die for custom HBM5 in its tenth-generation TPU.[^S357] SK hynix has reportedly proposed a joint custom-HBM effort.[^S355] | Press reports, unconfirmed. |
| Broadcom | No announced custom base-die answer to NVHBM, according to Counterpoint.[^S354] | Analyst view. |
| Micron HBM5 customer | First custom HBM5 program, customer not named.[^S271] | Company-announced. |

### The Open Route: UCIe.mem

The UCIe 4.0 specification, released November 12, 2026, adds UCIe.mem, a standardized on-package link between a compute die and a memory logic chiplet. The consortium cites data efficiency up to 93.75% and die-edge bandwidth density of about 2.5 TB/s per millimeter.[^S363] It addresses the same architectural move as NVHBM through an open interface. It is a specification with no announced HBM product behind it, whereas NVHBM has a named customer and memory partners in development.

## Base-Die Foundry Choices

| Supplier | HBM4 | Standard HBM4E | Custom HBM and NVHBM | HBM5 direction |
|---|---|---|---|---|
| SK hynix | TSMC 12nm.[^S353] | TSMC 12nm, chosen for performance, quality and supply stability.[^S282][^S347] | TSMC 3nm reportedly prioritized.[^S353] | Not disclosed. |
| Samsung | Samsung 4nm.[^S152] | Samsung 4nm.[^S344] | Reported dual track: Samsung Foundry or TSMC depending on customer; own 2nm being validated as NVHBM fallback.[^S353][^S365] | Samsung 2nm.[^S062] |
| Micron | In-house.[^S353] | Outside foundry; TSMC expected.[^S353] | NVHBM base die also from an outside foundry.[^S353] | Custom program announced; node not disclosed.[^S271] |

SK hynix's December announcement corrects a common assumption. Press reports as late as October 2026 had pointed to TSMC 3nm for its HBM4E base die.[^S353] The production part uses 12nm.[^S282] More than 16 Gb/s on a mature node suggests that standard HBM4E does not need leading-edge logic, and that 3nm is the price of putting a controller and customer IP in the base die.

Foundry capacity is now an HBM constraint. Industry sources cited by TrendForce expect Samsung's memory division to need about 30,000 4nm-equivalent base-die wafers per month in 2027, double the 2026 level, and describe a severe shortage that Samsung is addressing at Giheung, Pyeongtaek P5 and Taylor.[^S365] TSMC gains content in every NVHBM stack if the 3nm request holds. Samsung Foundry's third-quarter revenue growth already came partly from 4nm HBM base dies.[^S346]

## Wafer Economics And Pricing

Micron defines trade ratio as the wafers needed for HBM relative to standard DRAM for the same bit output, and puts it at about 3:1 for HBM3E, near 4:1 for HBM4E and above 5:1 for HBM5.[^S271] The ratio sets a simple break-even: HBM matches conventional DRAM revenue per wafer only when its price per gigabit exceeds the conventional price multiplied by the ratio.

| Product | TrendForce price view | Implied price per stack | Break-even conventional DRAM price |
|---|---|---:|---|
| HBM4, 2026 | $2.05/Gb.[^S297] | About $590 (12-high, 288 Gb) | $0.51–0.68/Gb at 3–4:1 |
| HBM4, 2027 | $3.00–5.50/Gb.[^S297] | $864–1,584 (12-high) | $0.75–1.83/Gb at 3–4:1 |
| HBM4E, 2027 | Above $5/Gb, terms expected around 1H27.[^S297] | Above $1,280 (8-high, 256 Gb); above $1,920 (12-high, 384 Gb) | Above $1.25/Gb at 4:1 |

The stack and break-even columns are arithmetic on TrendForce's per-gigabit prices and Micron's ratios, with HBM4 assumed to fall between HBM3E and HBM4E. They ignore packaging cost. For comparison, mainstream DDR4 8 Gb chips averaged $38.56 in the spot market on December 22, 2026, or $4.82/Gb.[^S292] Spot trading is thin, but a gap that wide shows why HBM lagged conventional DRAM on profitability in 2026.

Reported results agree. HBM takes about 23% of DRAM wafer input in 2026 and about 30% in 2027, when it supplies roughly 13% of bits.[^S297] Micron's expectation that the HBM market triples to nearly $200 billion in 2027 implies about $65 billion for 2026, compared with $192.6 billion of industry DRAM revenue in the third quarter alone.[^S271][^S274] Micron's business unit that houses HBM earned a 78% operating margin in its latest quarter, below its other data-center and mobile units.[^S360]

The contracts for 2027 were struck to narrow that gap. SK hynix expects the profitability difference between HBM and conventional DRAM to narrow meaningfully, and Micron says the same of its gross margins.[^S345][^S368] If conventional DRAM contract prices flatten in 2H27 as TrendForce's base case assumes, HBM's fixed prices would steady supplier margins.[^S294]

## Bonding And The Height Limit

SK hynix and Samsung are extending mass-reflow and thermocompression bonding further than equipment investors expected. At Hot Chips in August 2026 an SK hynix packaging executive said hybrid bonding will not be ready for HBM4E, which leaves HBM5 as the earliest slot. JEDEC raised the package ceiling from 720 µm to 775 µm for HBM4, and discussions now cover 825–900 µm for 20-high.[^S336] The 775 µm figure matches a standard logic wafer, so a taller cube would stand above the processor when both are ground flat for a cold plate; relaxation is therefore a system-cooling decision as well as a memory one.[^S336]

The case returns at 20-high, where SK hynix's slides put hybrid bonding's thermal resistance about 35% below TC-NCF and about 25% below MR-MUF.[^S572] Samsung is preparing a line of about 50 die-to-wafer hybrid bonders at Pyeongtaek; one report says it expects large-scale production around 2030, another says 2029.[^S364] The shift to 8-high weakens the near-term case again, because shorter stacks have the most thickness margin. Process detail is in [../09-research-frontier/02-hybrid-bonding-advanced-packaging.md](../09-research-frontier/02-hybrid-bonding-advanced-packaging.md).

## HBM5 And Memory Stacked On The Processor

No HBM5 standard has been published. Samsung's stated goal is twice HBM4E performance and 20% better performance per watt; a 4,096-bit interface is one way to get there, but nothing official confirms it.[^S359] Samsung plans a 2nm base die, and neither Korean supplier expected mass production before 2028.[^S062] Micron is developing HBM5 on 1-delta DRAM.[^S271]

Beyond HBM5 the suppliers converge on removing the interposer. Samsung's zHBM places the processor beneath the DRAM stack; it projects about 70% lower I/O power than HBM5, targets only about four layers for thermal reasons, and gave no launch date.[^S358] Micron's vHBM applies the same idea.[^S271] SK hynix is reported, without company confirmation, to be targeting a 2027 prototype of DRAM stacked directly on an AI processor.[^S367] All three would make memory a co-designed part of one customer's logic die.

## Investment Implications

- **Memory makers.** Custom HBM raises engagement length and switching cost, and Micron expects NVHBM to earn a higher price and margin.[^S353] A common NVIDIA design limits how much of that premium one supplier can keep. Samsung's in-house foundry is an advantage in standard and non-NVIDIA custom HBM and a weaker one if NVHBM stays at TSMC.
- **Foundry.** Base dies are becoming a volume logic product. TSMC is positioned in SK hynix, Micron and reported NVHBM base dies; Samsung Foundry gains a captive load.
- **Equipment.** Eight-high favors thermocompression and mass-reflow bonders, base-die test and die-stack inspection, and defers hybrid bonding volume toward the end of the decade.
- **Custom-silicon houses.** NVHBM competes for the memory-subsystem content that Marvell pioneered.[^S354]
- **Conventional DRAM.** Higher trade ratios restrain bit supply growth. Micron calls HBM a headwind to DRAM bit supply in both 2027 and 2028.[^S271]

## Risks

- **Specification risk.** A Rubin Ultra decision for HBM4 would push HBM4E revenue into 2028, although the DRAM wafers would still be used.[^S349]
- **Demand risk.** TrendForce cut its 2027 AI server shipment growth forecast to 28–29%.[^S296] Lower stack heights raise accelerator count only if packages, power and orders are available.
- **Price-reset risk.** 2027 HBM contracts were set near peak tightness. Conventional DRAM contract prices are forecast to fall from 1Q28 in TrendForce's base case and from 4Q27 in its bear case, just as 2028 HBM terms are negotiated.[^S294]
- **Foundry concentration.** If all NVHBM base dies sit on TSMC 3nm, one node becomes a single point of failure for three memory suppliers.
- **Customer concentration.** Omdia estimates NVIDIA's share of HBM demand at 57% in 2026 and 43% in 2027; the decline spreads risk but adds custom variants to qualify.[^S362]

## Watchlist

| Signal | Why it matters | Expected timing |
|---|---|---|
| Rubin Ultra memory configuration | Fixes the HBM4 / HBM4E and 8-high / 12-high mix. | 1H27 |
| Samsung HBM4E mass production | Tests the reported March date against 1H27 guidance. | March–June 2027 |
| SK hynix commercial HBM4E shipments | Separates samples from revenue. | 2027 |
| NVHBM second customer and memory partners by name | Shows whether NVIDIA's interface becomes a de facto standard. | 2027 |
| UCIe.mem base-die commitment | Tests an open alternative. | 2027–2028 |
| JEDEC thickness decision and HBM5 publication | Resets hybrid-bonding timing. | Not scheduled publicly |
| HBM4E contract terms | Tests the above-$5/Gb view. | Around 1H27 |

## Sources

[^S062]: Samsung shows first HBM5 mockup with Heat Path Block cooling, Tom's Hardware, published 2026-06-03, https://www.tomshardware.com/tech-industry/semiconductors/samsung-shows-first-hbm5-mockup-at-computex-with-heat-path-block-cooling
[^S089]: Nvidia reportedly cancels quad-die Rubin Ultra GPU in favor of dual-GPU design, Tom's Hardware, published 2026-06-30, exact day inferred from relative publication age, https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-reportedly-cancels-quad-die-rubin-ultra-gpu-in-favor-of-dual-gpu-design-report-claims-complex-design-purportedly-scrapped-over-manufacturing-execution-concerns
[^S152]: Samsung Electronics begins mass production and shipment of HBM4, Samsung Newsroom Korea, published 2026-02-12, https://news.samsung.com/kr/%EC%82%BC%EC%84%B1%EC%A0%84%EC%9E%90-%EC%84%B8%EA%B3%84-%EC%B5%9C%EC%B4%88-%EC%97%85%EA%B3%84-%EC%B5%9C%EA%B3%A0-%EC%84%B1%EB%8A%A5%EC%9D%98-hbm4-%EC%96%91%EC%82%B0-%EC%B6%9C%ED%95%98
[^S158]: Micron Technology, Inc. Reports Record Results for the Third Quarter of Fiscal 2026, Micron Investor Relations, published 2026-06-24, https://investors.micron.com/news-releases/news-release-details/micron-technology-inc-reports-record-results-third-quarter
[^S159]: Micron in High-Volume Production of HBM4 Designed for NVIDIA Vera Rubin, PCIe Gen6 SSD and SOCAMM2, Micron Investor Relations, published 2026-03-16, https://investors.micron.com/news-releases/news-release-details/micron-high-volume-production-hbm4-designed-nvidia-vera-rubin
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S296]: 2027 AI Server Shipment Growth Forecast Cut to 28–29%, TrendForce, published 2026-12-23, https://www.trendforce.com/presscenter/news/20261223-13370.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S340]: JEDEC and Industry Leaders Collaborate to Release JESD270-4 HBM4 Standard, JEDEC, published 2025-04-16, https://www.jedec.org/news/pressreleases/jedec%C2%AE-and-industry-leaders-collaborate-release-jesd270-4-hbm4-standard-advancing
[^S344]: Samsung Electronics Begins Shipment of Industry-First HBM4E Samples, Samsung Global Newsroom, published 2026-05-29, https://news.samsung.com/global/samsung-electronics-begins-shipment-of-industry-first-hbm4e-samples
[^S345]: SK hynix Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-28, https://www.fool.com/earnings/call-transcripts/2026/10/28/sk-hynix-skhy-q3-2026-earnings-call-transcript/
[^S346]: Samsung Electronics Q3 2026 Earnings Call Transcript, ROIC AI, published 2026-10-29, https://www.roic.ai/quote/KRX-005930/transcripts/2026-year/3-quarter
[^S347]: SK hynix Hits HBM4E Mass Production Milestone, Betting on 8-High over 12-High as NVIDIA Demand Reportedly Shifts, TrendForce News, published 2026-12-28, https://www.trendforce.com/news/2026/12/28/news-sk-hynix-hits-hbm4e-mass-production-milestone-betting-on-8-high-over-12-high-as-nvidia-demand-reportedly-shifts/
[^S348]: Samsung reportedly fast-tracks 48GB HBM4E to March 2027, Tom's Hardware, published 2026-12-15, https://www.tomshardware.com/pc-components/dram/samsung-reportedly-fast-tracks-48gb-hbm4e-to-march-2027-second-straight-head-start-over-sk-hynix-despite-nvidias-reported-rubin-ultra-cuts
[^S349]: DRAM Supply to Remain Tight in 2027, Prompting NVIDIA to Lower HBM Configurations for Rubin Ultra, TrendForce via DRAMeXchange, published 2026-08-04, https://www.dramexchange.com/WeeklyResearch/Post/2/12789.html
[^S351]: NVIDIA's Memory Shake-Up: Rubin Ultra Rethinks 12-Hi HBM4E for 8-Hi HBM4, Rubin GPU Bandwidth Cut 13%, TrendForce News, published 2026-10-27, https://www.trendforce.com/news/2026/10/27/news-nvidias-memory-shake-up-rubin-ultra-rethinks-12-hi-hbm4e-for-8-hi-hbm4-rubin-gpu-bandwidth-cut-13/
[^S352]: NVIDIA NVLink Fusion Expands With NVHBM Custom High-Bandwidth Memory, NVIDIA Blog, published 2026-08-26, https://blogs.nvidia.com/blog/nvlink-fusion-nvhbm/
[^S353]: NVIDIA's NVHBM Reshapes Base Die Strategies: How Micron, Samsung Are Bringing TSMC Into the Fold, TrendForce News, published 2026-10-09, https://www.trendforce.com/news/2026/10/09/news-nvidias-nvhbm-reshapes-memory-makers-base-die-strategies-as-micron-samsung-turn-to-external-foundries/
[^S354]: The Trillion Bottleneck: Memory Wall - NVIDIA's NVHBM and the Fight for the Base Die, Counterpoint Research, published 2026-08-31, https://counterpointresearch.com/en/insights/the-trillion-dollar-bottleneck-nvidias-nvhbm-fight-for-base-die-blog
[^S355]: SK hynix Reportedly Plans New HBM4 Equipment Orders, with P&T6 in Focus Despite NVIDIA Uncertainty, TrendForce News, published 2026-11-16, https://www.trendforce.com/news/2026/11/16/news-sk-hynix-reportedly-plans-new-hbm4-equipment-orders-with-pt6-in-focus-despite-nvidia-uncertainty/
[^S356]: Marvell Announces Breakthrough Custom HBM Compute Architecture to Optimize Cloud AI Accelerators, Marvell, published 2024-12-10, https://www.marvell.com/company/newsroom/marvell-announces-breakthrough-custom-hbm-compute-architecture.html
[^S357]: Google could tap MediaTek for custom HBM5 design, DIGITIMES, published 2026-11-30, https://www.digitimes.com/news/a20261130VL209/google-design-mediatek-hbm-accelerator.html
[^S358]: Hot Chips 2026: Samsung reveals a three-phase HBM roadmap that puts logic and compute inside memory, Tom's Hardware, published 2026-09-01, https://www.tomshardware.com/tech-industry/semiconductors/hot-chips-2026-samsung-reveals-a-three-phase-hbm-roadmap-that-puts-logic-and-compute-inside-memory-zhbm-ultimately-stacks-dram-directly-on-top-of-the-processor
[^S359]: Samsung teases new HBM5 with twice the performance of HBM4E, Tom's Hardware, published 2026-09-02, https://www.tomshardware.com/pc-components/dram/samsung-teases-new-hbm5-with-twice-the-performance-of-hbm4e-ambitious-data-transfer-rates-could-hint-at-4-096-bit-interface
[^S360]: HBM Profit Share at Samsung, SK hynix Reportedly to Fall Below 10% in 2026: Will 2027 Mark a Turning Point?, TrendForce News, published 2026-12-22, https://www.trendforce.com/news/2026/12/22/news-hbm-profit-share-at-samsung-and-sk-hynix-reportedly-to-fall-below-10-in-2026-will-2027-mark-a-turning-point
[^S362]: Nvidia's Grip on AI Memory Is Set to Slip From 71% to 43% (Omdia data), 24/7 Wall St. via Yahoo Finance, published 2026-12-28, https://finance.yahoo.com/technology/ai/articles/nvidia-grip-ai-memory-set-130304358.html
[^S363]: UCIe Consortium Advances from Chiplet Connectivity to System-Level Integration with UCIe 4.0 Specification, UCIe Consortium via Business Wire/Yahoo Finance, published 2026-11-12, https://finance.yahoo.com/technology/articles/ucie-consortium-advances-chiplet-connectivity-130000549.html
[^S364]: Samsung Reportedly Builds Hybrid Bonding Mass Production Line; Full-Scale Deployment Seen in 2029–2030, TrendForce News, published 2026-07-22, https://www.trendforce.com/news/2026/07/22/news-samsung-reportedly-builds-hybrid-bonding-mass-production-line-full-scale-deployment-seen-in-2029-2030/
[^S365]: Samsung Grapples with HBM Base Die Crunch as Internal Demand Seen Doubling to 30K per Month in 2027, TrendForce News, published 2026-11-25, https://www.trendforce.com/news/2026/11/25/breaking-samsung-grapples-with-hbm-base-die-crunch-as-internal-wafer-demand-seen-doubling-to-30k-per-month-in-2027/
[^S366]: Nvidia and SK Group enter $500 billion AI partnership, Tom's Hardware, published 2026-07-25, https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-and-sk-group-enter-usd500-billion-ai-partnership-plan-to-supercharge-ai-infrastructure-with-next-gen-memory-and-massive-ai-factories
[^S367]: SK Hynix eyes 2027 prototype for DRAM stacked on AI chips, DIGITIMES, published 2026-12-29, https://www.digitimes.com/news/a20261229VL206/sk-hynix-dram-2027-chips-hbm.html
[^S368]: Micron FQ4 2026 Financial Results presentation, Micron Technology, published 2026-09-30, https://s25.q4cdn.com/621799436/files/doc_financials/2026/q4/Q4-26-Earnings-Deck.pdf
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
[^S572]: SK hynix HBM Packaging at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/sk-hynix-hbm-packaging-at-hot-chips-2026/
