# AI Datacenter Demand: How Compute Buildout Pulls HBM, DRAM, NAND, CXL, And Power

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- Five U.S. buyers (Amazon, Alphabet, Meta, Microsoft, SpaceX) spent about $227 billion on capex in the third quarter of 2026 and are heading for $803–828 billion in the year. All five indicated higher spending in 2027.[^S301]
- Forecasts for 2027 now span a wide range: about 40% growth at Bloomberg Intelligence, 44% at JPMorgan, and roughly 60% at Morgan Stanley and in TrendForce's October view.[^S396][^S395] The 2027 budgets due with results in late January and February will decide which is right.
- Unit growth is the weaker leg. TrendForce cut its 2027 AI server shipment forecast from about 36% in October to 28–29% in December and sees only about 8% in 2028.[^S395][^S296] On those numbers the added units in 2028 are about 64% fewer than in 2027 (derived).
- Memory suppliers still see shortage. Micron expects the HBM market to triple in 2027 to nearly $200 billion and says projected DRAM and NAND demand exceeds its supply in both 2027 and 2028.[^S271]
- Financing is the first visible crack. Bloomberg Intelligence cut its 2027–2030 forecast for neocloud and AI-landlord spending from $1.27 trillion to $754.8 billion, and Nscale paused a West Virginia site tied to a $45 billion Anthropic contract.[^S397]
- Inference now pulls every memory tier. One rack of NVIDIA's context-memory platform manages about 9,600 TB of flash to hold KV cache that no longer fits in HBM.[^S398]

AI datacenter demand is the macro driver behind the current memory cycle because it converts model scale, inference traffic, and cloud competition into a hard bill of materials. The unit of demand is a rack or campus that consumes accelerators, HBM, CPU memory, enterprise SSDs, networking, cooling, transformers, and power contracts as one system. The scale has changed quickly. In January 2025 Microsoft planned about $80 billion of AI datacenter investment for its fiscal year, and OpenAI and SoftBank announced Stargate with an intended $500 billion over four years.[^S260][^S263] By late 2026 Microsoft expected about $170 billion for the calendar year and Amazon about $220 billion.[^S301]

```mermaid
flowchart TD
    Models["Reasoning models and agentic inference"] --> Compute["GPU / TPU / ASIC clusters"]
    Compute --> HBM["HBM capacity and bandwidth per accelerator"]
    Compute --> SysDRAM["CPU memory, SOCAMM, DDR5, CXL memory"]
    Compute --> Storage["Enterprise SSDs, KV-cache flash tiers, checkpoints"]
    Compute --> Power["Power, cooling, grid interconnection"]
    HBM --> Supply["Memory allocation and multi-year contracts"]
    SysDRAM --> Supply
    Storage --> Supply
    Finance["Debt, leases, vendor guarantees"] --> Capex["Hyperscaler and neocloud capex"]
    Policy["Export controls, remote-access rules, state and federal power law"] --> Site["Campus siting and time-to-power"]
    Power --> Site
    Supply --> Capex
    Site --> Capex
    Capex --> Compute
```

The most important modeling point is that AI capex passes through several serial bottlenecks. If HBM is short, the accelerator cannot ship. If racks are ready but transformers or grid connections slip, the campus slips. If lenders withdraw, a campus with chips on order stops. In 2026 the binding constraint for most buyers was memory and packaging. For 2028 the evidence points toward power, policy, and credit.

## Capex And Server Growth In Late 2026

| Measure | 2026 | 2027 | 2028 | Source and date |
|---|---|---|---|---|
| Capex, five U.S. hyperscalers | $803–828B | "Increase" signaled by all | Not given | Company guidance compiled 2026-10-30[^S301] |
| Capex, nine global CSPs | $957B (+106%) | Above $1.5T (+60%) | Not given | TrendForce, 2026-10-14[^S395] |
| Hyperscaler capex, Morgan Stanley | About $1T | About $1.6T | Slows "more appreciably" | 2026-12-10[^S396] |
| Hyperscaler capex growth, other houses | Base year | 40% (Bloomberg Intelligence, incl. neoclouds); 44% (JPMorgan) | Not given | 2026-12[^S396] |
| AI server shipments | +32.2% | +28–29% (was nearly +36% in October) | About +8% | TrendForce[^S395][^S296] |
| AI server revenue | About $479B | Nearly $920B | Not given | TrendForce, 2026-10-14[^S395] |
| All server units | High-teens % growth | High-teens % growth | Not given | Micron, 2026-12-17[^S271] |

Three points follow from the table. The capex figures use different company lists, so they should not be mixed; TrendForce's nine include Oracle and four Chinese firms. Revenue is growing much faster than units: TrendForce's October numbers have AI server revenue rising by more than 90% in 2027 on a unit forecast of 36%, and it names memory as a main cause of higher rack prices.[^S395] And part of the capex increase is itself inflation and prepayment, since TrendForce attributed its October upgrade to higher system prices, higher component quotes, and advance payments to secure supply.[^S395]

Memory is taking an unusual share of this spending. WSTS put 2026 memory sales at $1.02 trillion, up about 345%, which is more than the combined 2026 capex of the five U.S. hyperscalers.[^S279][^S301] The scopes differ, because memory also goes into phones, PCs, and Chinese servers, but the comparison shows how much of the growth is price. A cost of that size gives buyers a strong reason to trim content, delay purchases, or lock in prices.

There were also early signs of caution in the third-quarter reports. Microsoft lowered its calendar-year outlook because third-party datacenter capacity arrived late, and Amazon's implied fourth-quarter spending was below its third quarter.[^S301]

## The Demand Stack

AI memory demand begins at the accelerator package. The Blackwell GB200 NVL72, launched in March 2024, combined 72 GPUs, 36 CPUs, and 30 TB of fast memory in one liquid-cooled rack.[^S058] Its successor, Vera Rubin NVL72, holds 20.7 TB of HBM4 alone, and AMD's Helios rack holds 31 TB.[^S351][^S385] Idle tensor cores are expensive, so customers pay for enough bandwidth and capacity to keep accelerators fed.

The next layer is the memory around the accelerator. Micron's March 2026 release tied three products to Vera Rubin: 36 GB 12-high HBM4, SOCAMM2 modules from 48 GB to 256 GB, and a PCIe Gen6 SSD.[^S159] That breadth has since become a constraint. NVIDIA halved the SOCAMM capacity of its Vera Rubin modules because it expects LPDDR5X supply to stay tight through 2027.[^S382]

HBM demand is nonlinear because stack count, capacity per stack, and launch volume multiply. A package that moves from eight placements to twelve lifts demand before any workload changes. The reverse now happens as well: NVIDIA is weighing lower stacks for Rubin Ultra, and several cloud providers are evaluating lower HBM capacity for in-house chips.[^S382] The [customer file](../03-hbm-deep-dive/05-hbm-customer-ecosystem.md) gives per-accelerator figures.

On the revenue side, HBM is still accelerating. Micron expects the industry HBM market to triple in calendar 2027 to nearly $200 billion.[^S271] TrendForce estimates HBM at about 23% of DRAM wafer input in 2026 and 30% in 2027 for roughly 13% of bits.[^S297] Every wafer moved to HBM removes conventional DRAM supply, which is how AI demand reaches the price of ordinary server and PC memory.

## Hyperscalers, Neoclouds, And Reservation Behavior

Hyperscalers treat AI infrastructure as a strategic input, and by the end of 2026 their reservations had become contracts. SK hynix has long-term agreements with 14 customers for more than half of 2027 and 2028 capacity, usually over five years with prices moving inside an agreed band.[^S269] Micron has 29 take-or-pay agreements and about $172 billion of remaining obligations at minimum prices.[^S300] NVIDIA's own supply commitments rose from $279 billion to $390 billion in one quarter, mainly for multi-year memory procurement.[^S394] As recently as April 2026 the same behavior was described only as customers reserving supply years ahead.[^S077]

Contracts reduce volume risk without removing it. They transfer the risk to the balance sheets of buyers and, through vendor support, to NVIDIA. The CFO commentary for the October 2026 quarter lists up to $32 billion of commitments to neoclouds that take effect once capacity is financed and accepted, $3.5 billion of land, power, and shell guarantees, $9.5 billion of power and systems credit support, and up to $105 billion for one OpenAI-leased campus in Ohio.[^S394] No payment had been made under the guarantees.

Neoclouds are where the strain shows. They buy GPUs to resell compute and fund the purchases with contract-backed debt, so their memory demand depends on credit conditions.

- Bloomberg Intelligence cut its 2027–2030 spending forecast for neoclouds and AI datacenter landlords by about $515 billion, citing higher financing costs and slower permits.[^S397]
- Nscale paused construction in West Virginia because project financing was not in place.[^S397]
- CoreWeave's third-quarter net interest expense was $846 million, about four times its operating income, against a revenue backlog of about $132.5 billion.[^S397]
- Lenders still fund leased capacity. CoreWeave closed a $4.3 billion investment-grade loan on December 14 at SOFR plus 300 basis points, backed by an investment-grade customer contract.[^S397]

Memory companies can already see the effect. Micron said export licensing, datacenter regulation and financing, and weak consumer markets had affected its demand outlook, with a stronger near-term effect on NAND than on DRAM. It added that its datacenter DRAM projection for 2027 and 2028 had still risen.[^S271] Chinese cloud providers cut server DRAM demand from early in the fourth quarter, and North American buyers absorbed most of the released supply.[^S294] So far, demand has moved between customers without shrinking in total.

## Inference Changes The Mix

Training explains the first wave of AI infrastructure. Inference now shapes the memory mix, because active sessions must keep state. TrendForce, using NVIDIA data, says average output per query has grown more than fivefold a year since the second half of 2024, to about 30,000–40,000 tokens.[^S398]

KV cache is the mechanism. Its size is two times layers, KV heads, head dimension, sequence length, batch, and bytes per value.[^S398] For an illustrative model with 80 layers, 8 KV heads of dimension 128, and 16-bit values, each token of context needs about 328 KB. One 128K-token session therefore needs about 43 GB, so a 288 GB Rubin GPU could hold fewer than seven such sessions even with no room for weights. A single one-million-token session would exceed the whole GPU (derived). Quantized caches, prefix sharing, and sparse attention lower these figures, which explains why software work on cache efficiency gets as much attention as hardware.

```mermaid
flowchart LR
    Token["User tokens / agent steps"] --> Fast["Fastest decode: on-chip SRAM"]
    Token --> Hot["Hot state: HBM"]
    Token --> Warm["Warm state: SOCAMM / DDR5 / CXL"]
    Token --> Context["Pod-level KV cache: flash context tier"]
    Token --> Cold["Cold state: eSSD / QLC NAND / object store"]
    Fast --> Metric["Latency and cost per token"]
    Hot --> Metric
    Warm --> Metric
    Context --> Metric
    Cold --> Metric
    Metric --> Revenue["AI revenue per rack"]
    Revenue --> Reorder["Accelerator and memory reorder cycle"]
```

The overflow creates demand in other tiers:

- **Flash.** NVIDIA's CMX platform uses 64 BlueField-4 DPUs per rack to manage about 9,600 TB as a pod-level cache between local SSD and shared storage.[^S398] Micron says industry datacenter NAND bit demand is on track to nearly double in 2026, and it names KV-cache offload as a long-term driver of SSD demand.[^S271]
- **CPU memory.** TrendForce expects agentic workloads to move the CPU-to-GPU ratio from 1:4 or 1:8 toward roughly 1:1.[^S398] That raises server DRAM and LPDDR content without adding any accelerator.
- **CXL and pooled memory.** ITME, a June 2026 research paper, used CXL-hybrid memory with NVMe SSDs as a shared context layer and reported up to 35.7% higher throughput in its setup.[^S246]
- **SRAM.** AWS introduced an SRAM-based decode system in December 2026 that works with HBM-based Trainium3 for prefill.[^S390] It takes some bandwidth-bound work away from HBM.

See [HBF vs HBM vs CXL](../04-hbf-emerging-tech/03-hbf-vs-hbm-vs-cxl.md) for the technology comparison. The macro point is that inference pulls all tiers at once, and spreads demand from HBM toward cheaper bits as it scales.

## Power, Policy, And Time-To-Capacity

Power decides when purchased memory becomes productive. The IEA's 2025 report estimated datacenter use at about 415 TWh in 2024, or 1.5% of world electricity, and projected about 945 TWh by 2030. It put around 20% of planned projects at risk of delay, with transmission lines taking four to eight years in advanced economies and waits for transformers and cables having doubled in three years.[^S261] McKinsey's 2024 analysis projected 171–219 GW of capacity demand by 2030 and noted that GB200-class racks need up to 120 kW each, against an average of 17 kW for racks at the time.[^S262]

Policy added new limits in late 2026.

- **Who pays for the grid.** The Bipartisan American Affordability and Jobs Act, signed on December 3, 2026, directs the federal energy regulator to charge datacenter customers embedded plus incremental transmission cost, and to propose a rule within 90 days. It bars utilities from passing the incremental retail cost of serving a datacenter to other customers, and lets states treat datacenters as a separate and less favorable rate class.[^S399] The Act raises the cost of a campus and offers cheaper service to loads that accept interruption.
- **Who may use the compute.** A November 2026 interim final rule on remote access restricts leasing of advanced compute to Chinese customers in four Southeast Asian countries and Brazil, and the administration has said it may extend the limits to U.S. sites.[^S296] The Export Controls Modernization Act passed Congress on December 21, and the president said on December 27 that he would let it become law without signing. As of December 28 that step was not confirmed.[^S289][^S290]
- **Where sites get approved.** TrendForce points to changes in political leadership in Texas, Georgia, and Wisconsin after the November midterms as a risk to 2028 deployments.[^S296]

Liquid cooling belongs in the same function. McKinsey described direct-to-chip cooling as the common choice for 60–120 kW racks.[^S262] Memory that saves watts frees power for compute inside a fixed site limit. That is why vendors quote HBM power savings, and why Micron paired HBM4 efficiency with SOCAMM2 and liquid-cooled SSDs in its Vera Rubin release.[^S159]

## Slowdown Scenarios For 2027–2028

| Scenario | What has to be true | AI server units | Memory read-through |
|---|---|---|---|
| Supply-bound | Hyperscaler budgets land near +60%; neocloud gaps are absorbed by larger buyers[^S396] | At or above TrendForce's October 36% for 2027[^S395] | DRAM tighter in 2027–2028 than in 2026, as Micron projects;[^S271] demand above supply through 2030, as SK hynix projects[^S269] |
| Base | Capex up 40–44%; unit growth slows as shown in the table above[^S396] | +28–29% in 2027, about +8% in 2028[^S296] | Conventional DRAM contract prices flatten in the second half of 2027 and fall across categories from 1Q28; NAND falls earlier[^S294][^S293] |
| Credit and policy shock | Neocloud investment falls or consolidates; tighter export rules; server makers cut inventory[^S294] | Slows from 2027[^S294] | Conventional DRAM contract prices start to fall in 4Q27 and declines widen in 2028[^S294] |

The base case deserves a closer look, because 8% growth sounds benign. If 2026 AI server shipments are set at 100, TrendForce's path gives about 128.5 in 2027 and 139 in 2028. The annual increment drops from 28.5 to about 10 (derived). For total AI memory bits to grow 20% in 2028 on that unit path, content per server would have to rise about 11% (derived). That is achievable when new platforms add HBM placements, and Micron does see more HBM4E placements per accelerator in 2028 plans.[^S271] It is harder if customers keep trimming stack height, SOCAMM capacity, and DIMM size to save money.

Supply arrives into the same window. TrendForce expects strong DRAM bit growth from 2026 through 2028, so new supply would meet slower server growth, and it dates broad contract-price declines to the first quarter of 2028.[^S294] The disagreement between suppliers and forecasters is therefore about 2028, and mostly about content per system and financing. The [supply-demand file](02-supply-demand-cycle.md) covers pricing.

## Market Implications

The first implication is mix. AI demand raises the share of revenue from HBM, high-capacity server DRAM, low-power modules, and enterprise SSDs. These need advanced dies, TSVs, stacking, controllers, firmware, and customer qualification, so a cycle can be tight in AI memory while consumer memory weakens. That divergence is visible at the end of 2026: the benchmark 16Gb DDR5 spot price fell 16% between early December and December 22, while Micron's 2027 HBM is sold out.[^S292][^S271]

The second is attach-rate leverage. A small change in HBM or CPU memory per accelerator can matter more than a large change in shipments of lower-value parts. The useful denominators are memory per rack and memory per megawatt, because power sets the size of a site.

The third is monetization risk. Contracts, guarantees, and leases have been signed before end-user revenue is proven, and NVIDIA appears as supplier, investor, guarantor, and future customer of the same neoclouds.[^S394] If model demand disappoints, the first effects would probably be canceled SSD orders, pressure on contract price floors, and slower qualification of new HBM parts. NAND is the most exposed, since TrendForce already expects its contract prices to slip in the first quarter of 2027.[^S293]

The counterweight is elasticity. Smaller models, quantization, and better scheduling cut memory per token, but cheaper tokens can expand usage faster. The indicators that matter are deployed accelerators, HBM per accelerator, SSD capacity per rack, sustained utilization, and the credit spread at which leased capacity can be financed.

## KPI Watchlist

| KPI | Why it matters | Current reading | Memory read-through |
|---|---|---|---|
| 2027 hyperscaler budgets | Tests the 40% versus 60% growth debate | Due late January to February 2027[^S396] | HBM, server DRAM, SSDs |
| AI server shipment forecasts | Unit leg of demand | 28–29% for 2027, about 8% for 2028[^S296] | Bits, before content changes |
| HBM stacks and height per accelerator | Converts roadmaps into die demand | Rubin Ultra undecided[^S382] | DRAM wafer allocation |
| Neocloud financing | Funds the marginal buyer | Forecast cut by about $515 billion[^S397] | NAND first, then server DRAM |
| NVIDIA supply commitments | A leading memory buyer's view of future need | $390 billion in October 2026[^S394] | Multi-year HBM and LPDDR volume |
| Grid cost and siting rules | Decide 2028 campus timing | Federal rule proposal due within 90 days of December 3[^S399] | Delays realized shipments |
| Long-term agreement coverage | Shows who holds the price risk | More than 50% of SK hynix 2027–2028 capacity[^S269] | Slows the pass-through of spot weakness |

AI datacenter demand remains the main support for memory going into 2027, and contracts make that year relatively predictable. The open question is 2028. It depends on whether content per system keeps rising while unit growth slows, whether credit stays available to buyers outside the largest five, and how quickly power can be connected.

## Sources

[^S058]: NVIDIA Blackwell Platform Arrives to Power a New Era of Computing, NVIDIA Newsroom, published 2024-03-18, https://nvidianews.nvidia.com/news/nvidia-blackwell-platform-arrives-to-power-a-new-era-of-computing
[^S077]: Samsung and SK hynix warn AI-driven memory shortages could last until 2027 and beyond, Tom's Hardware, published 2026-04-30, https://www.tomshardware.com/tech-industry/artificial-intelligence/samsung-and-sk-hynix-warn-ai-driven-memory-shortages-could-last-until-2027-and-beyond-as-hbm-demand-explodes-customers-already-reserving-supply-years-ahead-while-the-wider-dram-market-begins-to-tighten
[^S159]: Micron in High-Volume Production of HBM4 Designed for NVIDIA Vera Rubin, PCIe Gen6 SSD and SOCAMM2, Micron Investor Relations, published 2026-03-16, https://investors.micron.com/news-releases/news-release-details/micron-high-volume-production-hbm4-designed-nvidia-vera-rubin
[^S246]: ITME: Inference Tiered Memory Expansion with Disaggregated CXL-Hybrid Memories, arXiv, published 2026-06-10, https://arxiv.org/abs/2606.12556
[^S260]: The golden opportunity for American AI, Microsoft On the Issues, published 2025-01-03, https://blogs.microsoft.com/on-the-issues/2025/01/03/the-golden-opportunity-for-american-ai/
[^S261]: Energy and AI, International Energy Agency, published 2025, https://www.iea.org/reports/energy-and-ai/executive-summary
[^S262]: AI data center growth: Meeting the demand, McKinsey & Company, published 2024-10-29, https://www.mckinsey.com/industries/technology-media-and-telecommunications/our-insights/ai-power-expanding-data-center-capacity-to-meet-growing-demand
[^S263]: Announcing The Stargate Project, OpenAI, published 2025-01-21, https://openai.com/index/announcing-the-stargate-project/
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S279]: WSTS lifts its 2027 chip market forecast to $2.6 trillion as memory tops $1 trillion, MLQ.ai, published 2026-12-02, https://mlq.ai/news/wsts-lifts-its-2027-chip-market-forecast-to-26-trillion-as-memory-tops-1-trillion/
[^S289]: The Export Controls Modernization Act Passes Congress, Baker McKenzie, published 2026-12-24, https://sanctionsnews.bakermckenzie.com/the-export-controls-modernization-act-passes-congress-tighter-ai-chip-controls-chip-security-requirements-and-more/
[^S290]: Trump says he won't sign chip export control bill but will let it become law, ABC News, published 2026-12-28, https://abcnews.com/Politics/trump-sign-chip-export-control-bill-become-law/story?id=139199507
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S296]: 2027 AI Server Shipment Growth Forecast Cut to 28–29%, TrendForce, published 2026-12-23, https://www.trendforce.com/presscenter/news/20261223-13370.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S300]: Micron Q1 FY 2027 Earnings: $172B Backlog, Futurum Group, published 2026-12-18, https://futurumgroup.com/insights/micron-q1-fy-2027-contracted-backlog-reaches-172-billion/
[^S301]: AI hyperscalers are expected to finish the year spending $828 billion on capex, Business Insider via Yahoo Finance, published 2026-10-30, https://finance.yahoo.com/technology/ai/articles/ai-hyperscalers-expected-finish-spending-081101595.html
[^S382]: DRAM Supply to Remain Tight in 2027, Prompting NVIDIA to Lower HBM Configurations for Rubin Ultra, TrendForce, published 2026-08-04, https://www.trendforce.com/presscenter/news/20260804-13166.html
[^S351]: NVIDIA's Memory Shake-Up: Rubin Ultra Rethinks 12-Hi HBM4E for 8-Hi HBM4, Rubin GPU Bandwidth Cut 13%, TrendForce News, published 2026-10-27, https://www.trendforce.com/news/2026/10/27/news-nvidias-memory-shake-up-rubin-ultra-rethinks-12-hi-hbm4e-for-8-hi-hbm4-rubin-gpu-bandwidth-cut-13/
[^S385]: AMD Instinct MI400 Series GPUs product page, AMD, no publish date listed, accessed 2026-12-29, https://www.amd.com/en/products/accelerators/instinct/mi400.html
[^S390]: AWS Trainium product page, Amazon Web Services, no publish date listed, accessed 2026-12-29, https://aws.amazon.com/ai/machine-learning/trainium/
[^S394]: CFO Commentary on Third Quarter Fiscal 2027 Results, NVIDIA via 6ix, published 2026-11-17, https://6ix.com/news/nvidia-third-quarter-2027-cfo-commentary
[^S395]: CSP CapEx Projected to Exceed US$1.5 Trillion in 2027, with AI Server Revenue Growing Over 90% YoY, TrendForce, published 2026-10-14, https://www.trendforce.com/presscenter/news/20261014-13269.html
[^S396]: "$1.6 Trillion in Hyperscaler Capex" in 2027 per Morgan Stanley's Mike Gapen (also reports JPMorgan and Bloomberg Intelligence forecasts), TIKR via Yahoo Finance, published 2026-12-12, https://finance.yahoo.com/technology/ai/articles/1-6-trillion-hyperscaler-capex-142122704.html
[^S397]: Neocloud Capex Forecast Cut; CoreWeave's Landlords Feel It First (reports Bloomberg Intelligence forecast and CoreWeave filings), TIKR via Yahoo Finance, published 2026-12-16, https://finance.yahoo.com/markets/stocks/articles/neocloud-capex-forecast-cut-1-191725384.html
[^S398]: Why AI Inference Is Quietly Rewriting the Memory Market, TrendForce, published 2026-07-07, https://www.trendforce.com/insights/ai-inference-drives-memory-demand
[^S399]: Bipartisan American Affordability and Jobs Act of 2026: Key Data Center, Power, and Grid Implications, National Law Review, published 2026-12-08, https://natlawreview.com/article/bipartisan-american-affordability-and-jobs-act-2026-key-data-center-power-and-grid
