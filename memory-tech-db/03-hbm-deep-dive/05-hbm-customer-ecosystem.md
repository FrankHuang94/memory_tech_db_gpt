# HBM Customer Ecosystem: NVIDIA, AMD, Google, And Custom Memory Platforms

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- HBM4 is now in shipping systems from two merchant vendors. NVIDIA ramped Rubin infrastructure in its quarter ended October 25, 2026, and AMD shipped MI455X and Helios racks for revenue for the first time in the third quarter.[^S394][^S386]
- NVIDIA cut Rubin's published HBM4 bandwidth from 22 TB/s to 19.2 TB/s per GPU after September 1, while leaving capacity at 288 GB. The lower target needs about 9.4 Gbps per pin instead of 10.7 Gbps and widens the pool of HBM4 that can qualify.[^S351]
- Rubin Ultra has no public final memory specification. The baseline was 12-high HBM4E; TrendForce says NVIDIA is also evaluating 8-high HBM4E, 12-high HBM4, and 8-high HBM4, and that HBM supply is the reason.[^S382]
- NVIDIA's supply commitments rose from $279 billion to $390 billion in one quarter, mainly for multi-year memory purchases.[^S394] Rival accelerator buyers are competing for what is left.
- Supplier shares are shifting by customer. Samsung is AMD's primary HBM4 partner and is gaining at Google, while SK hynix's heavy NVIDIA exposure comes with slightly lower HBM4 prices. TrendForce expects Samsung to lead HBM revenue in 2027 with 40%.[^S387][^S389][^S295]
- Some inference work is leaving HBM. AWS introduced Trainium3SR, an SRAM-based decode system, in December 2026, and NVIDIA sells Groq LPU racks alongside Rubin.[^S390][^S384] These systems complement HBM accelerators today, but they cap how much decode bandwidth customers will buy as HBM.

HBM demand is created by accelerator platforms that convert bandwidth into model throughput, time-to-token, training step rate, and datacenter revenue. The customer ecosystem therefore matters as much as the vendor roadmap. NVIDIA, AMD, Google, and custom ASIC builders set stack count, capacity per stack, base-die requirements, thermal envelope, qualification schedule, and reservation behavior years before volume shipment. In late 2026 the named platforms are Blackwell Ultra, Rubin, MI350, MI455X, Ironwood and TPU 8, Trainium3, Maia 200, MTIA, OpenAI's Jalapeño, and Huawei's Ascend 950.

```mermaid
flowchart LR
    SKH["SK hynix<br/>44% of 3Q26 HBM revenue"] --> NV["NVIDIA<br/>Blackwell Ultra, Rubin"]
    SKH --> MS["Microsoft Maia 200<br/>reported sole supplier"]
    SKH --> GG["Google TPU<br/>v7, 8t, 8i"]
    SS["Samsung<br/>35%"] --> AMD["AMD<br/>MI350, MI455X"]
    SS --> GG
    SS --> NV
    MU["Micron<br/>21%"] --> NV
    MU --> AS["Other AI ASIC customers"]
    UN["Supplier undisclosed"] -.-> META["Meta MTIA"]
    UN -.-> AWS["AWS Trainium3"]
    UN -.-> OAI["OpenAI Jalapeño"]
    UN -.-> HW["Huawei Ascend 950<br/>HiBL, HiZQ"]
```

Shares are Counterpoint's third-quarter 2026 revenue estimates.[^S277] Solid arrows show links named by a company or by press reports cited below. Dotted arrows mark customers whose supplier is not public.

## Why Customers Control The HBM Cycle

The HBM cycle is customer-led because memory attach is designed into the accelerator package. A GPU with eight HBM stacks or a custom ASIC with a semi-custom base die cannot swap memory late in the launch schedule the way a server can swap DIMMs. The package floorplan, interposer routing, memory controller, thermal solution, and firmware all assume specific HBM behavior. This creates long qualification cycles.

The result is a reservation market that has become more formal during 2026. In April, Samsung and SK hynix warned that shortages could last into 2027 with customers reserving supply years ahead, and in June Micron said it could satisfy only about 50% to 66% of demand.[^S077][^S071] By December, Micron had sold out calendar 2027 HBM with price and volume fixed, and SK hynix had signed long-term agreements with 14 customers covering more than half of its 2027 and 2028 capacity across products.[^S271][^S269] Buyers reserve scarce stacks before the final product launches because missing HBM means missing revenue on a much more expensive compute platform.

Allocation has an engineering component as well. A purchase commitment is not enough if the HBM has not passed the platform's electrical, thermal, firmware, and reliability qualification.[^S059][^S023] The Rubin case shows that the bar can move in both directions: when supply is short, a customer can relax the specification to admit more parts.

Customers also trade stack height against unit volume. TrendForce notes that within a given generation the number of DRAM layers sets the balance between capacity per GPU and the number of GPUs that can ship.[^S382] SK hynix gave the same reason for putting 8-high, 32 GB HBM4E into mass production on December 27, 2026: customers want more cubes with fewer layers.[^S282] The preference for ever-taller stacks that shaped 2025 roadmaps no longer holds for 2027.

## Accelerator HBM Table

| Accelerator | Status, late December 2026 | HBM per package | Bandwidth per package | HBM supplier (basis) |
|---|---|---|---|---|
| NVIDIA Rubin | Ramping since the August–October 2026 quarter[^S394] | 288 GB HBM4, eight 36 GB stacks[^S351] | 19.2 TB/s, first published as 22 TB/s[^S351] | All three qualified (NVIDIA CEO, via press)[^S023] |
| NVIDIA Rubin Ultra | 2027; memory not finalized[^S382] | 1 TB HBM4E announced in March 2026; lower options under study[^S384][^S382] | Not published | Samsung and SK hynix reported preparing 8-high HBM4[^S351] |
| NVIDIA Feynman | 2028 roadmap[^S384] | Custom HBM; capacity not published[^S384] | Not published | Not disclosed |
| AMD MI350X / MI355X | Shipping | 288 GB HBM3E[^S090] | 8 TB/s[^S090] | Samsung primary (Samsung statement)[^S387] |
| AMD MI455X | Volume shipments since 3Q26[^S386] | 432 GB HBM4, 12 stacks[^S385] | 23.3 TB/s peak[^S385] | Samsung primary (MOU)[^S387] |
| AMD MI500 | Customer engagements; TrendForce expects a 2027 ramp[^S386][^S295] | Not published | Not published | Samsung expected to benefit (TrendForce)[^S295] |
| Google Ironwood (v7) | Shipping | 192 GB HBM3E[^S095] | 7.37 TB/s[^S095] | Samsung and SK hynix (press)[^S389] |
| Google TPU 8t | Announced April 2026[^S388] | 216 GB[^S388] | 6.5 TB/s[^S388] | Samsung and SK hynix, near-even split reported[^S389] |
| Google TPU 8i | Announced April 2026[^S388] | 288 GB HBM3E[^S388][^S389] | 8.6 TB/s[^S388] | As above |
| Google TPU 8i Max | Announced 2026-11-09[^S389] | 384 GB reported, not confirmed by Google[^S389] | 17.2 TB/s[^S389] | As above |
| AWS Trainium3 | Shipping | 144 GB HBM3E[^S390] | 4.9 TB/s[^S390] | Not disclosed |
| AWS Trainium4 | In development | 2x Trainium3 (AWS claim)[^S390] | 5x Trainium3 (AWS claim)[^S390] | Annapurna Labs is first NVHBM partner[^S298] |
| Microsoft Maia 200 | Announced January 2026[^S391] | 216 GB HBM3E[^S391] | 7 TB/s[^S391] | SK hynix sole supplier (Korean press)[^S391] |
| Meta MTIA 400 / 450 / 500 | 400 cleared testing in March 2026; roadmap runs to 2027[^S392] | 288 / 288 / 384–512 GB[^S392] | Not cited here | Not disclosed |
| OpenAI Jalapeño | Silicon running in labs in August 2026[^S393] | 216 GB HBM4[^S393] | Up to 15.4 TB/s[^S393] | Not disclosed |
| Huawei Ascend 950PR | Launched in the Atlas 350 card in March 2026[^S287] | 112 GB on the card; roadmap said 128 GB HiBL 1.0[^S287] | 1.6 TB/s on the roadmap[^S287] | Not disclosed by Huawei[^S287] |
| Huawei Ascend 950DT | Due 4Q26[^S287] | 144 GB HiZQ 2.0[^S287] | 4 TB/s[^S287] | Not disclosed by Huawei[^S287] |

Rack arithmetic shows where the stacks go. A Vera Rubin NVL72 holds 576 HBM4 stacks and 20.7 TB; a Helios rack with 72 MI455X GPUs holds 864 stacks and 31 TB (stack counts derived).[^S351][^S385] At TrendForce's estimates of $2.05 per Gb for HBM4 in 2026 and $3.00–5.50 in 2027, the HBM on one Rubin GPU costs roughly $4,700 now and $6,900–12,700 next year, and the HBM on one MI455X roughly $7,100 now and $10,400–19,000 next year (derived, ignoring stack-height premiums).[^S297] Memory price is now a first-order input to accelerator margins.

## NVIDIA: The Platform Setter

NVIDIA is the platform setter because it converts HBM into complete systems: GPUs, CPUs, switches, DPUs, NICs, rack-scale fabrics, and software. The March 2024 Blackwell announcement described the GB200 NVL72 as a rack with 72 GPUs, 36 Grace CPUs, liquid cooling, NVLink, and 30 TB of fast memory.[^S058] HBM is therefore procured by the rack.

Rubin is now that rack. NVIDIA reported data-center revenue of $107.6 billion for the quarter ended October 25, 2026 and called Rubin its fastest architecture ramp.[^S394] Inventory rose to $39.7 billion to support it, and supply commitments reached $390 billion, "primarily related to the multi-year procurement of memory supply".[^S394] The September specification change is the other notable fact. Archived pages show Rubin at 22 TB/s and the NVL72 rack at 1,580 TB/s on September 1; the current figure is 19.2 TB/s per GPU. All three memory makers had published HBM4 speeds high enough for the original target, so the change reads as a yield and volume decision.[^S351]

The supplier base is broad on paper. In June 2026 Jensen Huang confirmed that Samsung, SK hynix, and Micron had all passed HBM4 certification for Vera Rubin.[^S023] Micron had entered volume production of its 36 GB 12-high part in March at more than 2.8 TB/s per stack, and Counterpoint says Samsung expanded HBM4 shipments to NVIDIA significantly during the year.[^S059][^S277] SK hynix disclosed a June technology partnership with NVIDIA that also includes the supply of memory semiconductors, and it told prospective investors that one customer accounted for 23.9% of its 2025 revenue.[^S273] NVIDIA does not publish allocations. Percentage splits in circulation are analyst estimates and should be treated as such.

SK hynix's relationship has a price. TrendForce says its long partnership with NVIDIA has left its HBM4 pricing slightly below other suppliers', which limits its 2027 blended price growth, while Samsung and Micron quote at the higher end of the range.[^S295]

Rubin Ultra is the largest open question for 2027 HBM demand. In March 2026 NVIDIA showed it with four compute chiplets, 1 TB of HBM4E, and a Kyber rack of 144 packages.[^S384] In June, press reports said the quad-die design had been dropped for a dual-GPU design.[^S089] On August 4, TrendForce reported that NVIDIA was evaluating three lower configurations and that the final specification was undecided.[^S382] In October, ZDNet Korea reported that Samsung and SK hynix were preparing 8-high HBM4 for shipment in the second quarter of 2027, with a mix of 8-high HBM4 and HBM4E depending on rack type.[^S351] The I/O speed depends on the outcome: 14–16 Gbps if HBM4E validates on time, 11–12 Gbps if NVIDIA relies on optimized HBM4.[^S382]

Beyond that, Feynman is scheduled for 2028 with die stacking and custom HBM.[^S384] NVIDIA has started to define what custom means. NVHBM moves the memory controller into the HBM base die, to one NVIDIA specification that several memory suppliers will build, and it rests on the same technology NVIDIA plans for its own later GPUs.[^S298] Micron describes its NVHBM work as the industry's first custom HBM4E implementation.[^S271] For suppliers this reduces differentiation at the base die and makes multi-sourcing easier for NVIDIA.

NVIDIA demand is both the largest prize and a concentration risk. Package changes, launch cadence, and procurement leverage can alter HBM volume while NVIDIA's own revenue stays strong. The same applies to the systems around it: TrendForce reported that NVIDIA halved SOCAMM capacity on Vera Rubin superchip modules because LPDDR5X supply will stay constrained through 2027.[^S382]

## AMD: Instinct As The Second Large GPU Pull

AMD is the most important merchant alternative for HBM suppliers, and its HBM content per GPU is the highest of any shipping accelerator listed above. Capacity moved from 192 GB of HBM3 on MI300X to 256 GB of HBM3E on MI325X, 288 GB on MI350X and MI355X, and 432 GB of HBM4 on MI455X.[^S090][^S385] The January 2026 roadmap had described MI455X racks with 72 GPUs and 31 TB of HBM4.[^S091] The shipping product keeps that capacity and lists 23.3 TB/s per GPU, about 21% above Rubin's revised figure (derived).[^S385][^S351]

The ramp is real but young. AMD began volume shipments of MI455X in the third quarter of 2026, and Anthropic, Meta, Microsoft, OpenAI, and Oracle brought up first Helios racks.[^S386] Management expected deployments to increase substantially in the fourth quarter as server makers begin shipping. On HBM cost, Lisa Su said AMD has long-term agreements with some suppliers and is working with customers so that higher memory costs are shared.[^S386] For memory investors, the signal is that AMD is passing part of the price through while keeping content per GPU at 432 GB.

Samsung is the main beneficiary. The March 18, 2026 memorandum of understanding aligned the two companies on primary HBM4 supply for MI455X, and it says Samsung was already AMD's primary HBM3E partner for MI350X and MI355X.[^S387] It is an MOU and not a disclosed volume contract.

Software still decides realized throughput. A February 2026 benchmarking study of an eight-GPU MI325X cluster with 2 TB of aggregate HBM3E found that all tested models hit a saturation point consistent with a memory-bandwidth limit, at roughly 500 concurrent users for short sequences and about 100–200 for longer ones. It also found that architecture-aware tuning was essential.[^S094] Capacity and bandwidth are necessary, and software determines how much of them customers can use.

## Google TPU: HBM As Cloud-Owned Infrastructure

Google designs the accelerator, interconnect, compiler, datacenter cooling, and workload mix together, and TPUs are mostly consumed inside its own cloud. That is changing at the edges: Reuters, as cited by TrendForce, said TPU sales made a meaningful contribution to Alphabet's third-quarter 2026 results.[^S389]

Ironwood set the scale. It pairs 192 GB of HBM3E with 7.37 TB/s per chip and scales to 9,216 chips, or 1.77 PB of HBM in one pod.[^S095][^S096] The eighth generation, announced in April 2026, splits by workload. TPU 8t for training carries 216 GB at 6.5 TB/s and scales to 9,600 chips; TPU 8i for inference carries 288 GB at 8.6 TB/s and triples on-chip SRAM to 384 MB to hold more KV cache on the die.[^S388] In November Google added 8tx and 8i Max. The latter combines two 8i chips in one package, and Korean press puts it at 384 GB and 17.2 TB/s, although Google has not confirmed the capacity.[^S389]

Two conclusions follow for HBM. First, Google stayed on HBM3E in 2026 while NVIDIA and AMD moved to HBM4, which keeps an older product in demand. Second, Google gave its inference chip more HBM capacity and more bandwidth than its training chip, so serving now sets the memory ceiling in this family.

Supplier reports conflict. In January 2026 Maeil Business Newspaper said Samsung was believed to hold the larger share of Google's HBM; by November Newsis put Samsung and SK hynix at roughly 50% each, with Samsung's shipments to Google expected to double during the year.[^S391][^S389] TrendForce's December note names Google's ASIC demand as support for HBM3E shipments at both companies.[^S295] SK hynix is also reported to be working on custom HBM for TPUs.[^S389]

Google's engineering papers explain why capacity is sticky once qualified. A June 2026 paper covering TPU v2 to Ironwood reported a 10x increase in HBM capacity and bandwidth per node and a 3,600x increase in supercomputer performance, and it stressed optical switching, built-in self test, hardware replay, and resilience.[^S097] HBM is one part of a system tuned for known workloads, so replacing a qualified stack is costly.

## Other Custom Silicon: AWS, Microsoft, Meta, OpenAI

AWS shows both sides of the custom-silicon story. Trainium3 carries 144 GB of HBM3E at 4.9 TB/s, up from 96 GB and 2.9 TB/s on Trainium2.[^S390] AWS says Trainium4 will offer twice the memory capacity and five times the memory bandwidth of Trainium3, against ten times the 4-bit compute.[^S390] Annapurna Labs is the first partner for NVIDIA's NVHBM and will support NVLink Fusion from Trainium4.[^S298] In December 2026 AWS also introduced Trainium3SR, which runs decode from large on-chip SRAM while Trainium3 handles prefill. AWS claims up to 2,200 output tokens per second on its trillion-parameter Ergo model, up to five times Trainium3 alone.[^S390]

Microsoft's Maia 200, announced in January 2026, uses 216 GB of HBM3E at 7 TB/s with 272 MB of on-chip SRAM. Maeil Business Newspaper reported SK hynix as sole HBM supplier, and Microsoft has not confirmed it.[^S391]

Meta's MTIA roadmap raises HBM from 216 GB on MTIA 300 to 288 GB on MTIA 400 and 450 and 384–512 GB on MTIA 500, all by 2027. The engineering vice-president in charge told CNBC that Meta was "absolutely worried about HBM supply" but had secured enough for its planned deployments.[^S392]

OpenAI's Jalapeño, developed with Broadcom, carries 216 GB of HBM4 at up to 15.4 TB/s in a 700 W part and scales to 128 chips per rack.[^S393] It has the highest ratio of bandwidth to capacity in the table (derived), which fits its stated use for inference. No HBM supplier has been named.

ASIC customers as a group now matter to memory allocation. TrendForce estimated in January that ASIC-based systems would reach 27.8% of AI server shipments in 2026, and several cloud providers are evaluating lower HBM capacities for their next in-house chips.[^S391][^S382] Meta and Microsoft also deploy AMD Helios racks, so their HBM demand reaches suppliers through more than one contract.[^S386]

## Huawei And The China Constraint

Huawei is the largest accelerator customer that cannot buy leading HBM. U.S. rules have barred exports of HBM to China since December 2024, and Huawei responded in 2025 with two in-house designs.[^S287] HiBL 1.0 is a low-cost memory for the Ascend 950PR prefill chip. HiZQ 2.0 is a faster stack for the 950DT decode and training chip, specified at 144 GB and 4 TB/s and due in the fourth quarter of 2026.[^S287]

Two gaps limit how much weight these parts can bear. The first shipping 950PR card, the Atlas 350, carries 112 GB against the 128 GB on the roadmap.[^S287] Huawei also declines to say who makes the memory. CXMT has supplied HBM3 samples to Huawei and HBM3E samples to several Chinese designers, with reported yields of 20–30%, and Tom's Hardware is skeptical that any Chinese fab will deliver HBM in volume before 2028.[^S287] Domestic HBM therefore looks likely to cap Ascend output through 2027.

## Custom HBM And Logic-Die-As-A-Service

Custom HBM moved from concept to signed programs during 2026. Micron's October 2025 report described HBM4E with customer-specific logic-die options, and Samsung's February 2026 report pointed to custom samples in 2027.[^S002][^S038] By December, Micron had NVHBM under development with NVIDIA and a first custom HBM5 program with an unnamed large customer.[^S271] SK hynix said it will develop custom HBM with key customers alongside its standard 8-high and 12-high HBM4E.[^S282]

The model lets customers change the memory subsystem without owning a DRAM fab. A GPU or ASIC designer may want its own controller, RAS telemetry, power states, repair policy, or floorplan hooks, while the DRAM vendor keeps core dies common. Micron expects these programs to carry higher margins and to require close work between engineering teams over several years.[^S271]

It also moves bargaining power, and the direction depends on who writes the specification. A base die designed by the memory vendor for one customer raises switching costs in the vendor's favor. A base die designed by NVIDIA and built by three vendors does the opposite. The second model is the one with a named product and a named first partner.[^S298] The [custom HBM and base-die file](06-hbm4e-custom-hbm-base-die.md) covers the engineering.

## Customer Demand Matrix

| Customer / platform | Current HBM role | Roadmap pressure | Supplier implication |
|---|---|---|---|
| NVIDIA Rubin / Rubin Ultra | Largest HBM4 buyer; $390B of supply commitments, mainly memory[^S394] | Stack height and generation for 2027 undecided[^S382] | Qualification is broad; allocation and price decide share[^S023][^S295] |
| AMD MI455X / MI500 | 432 GB per GPU, 31 TB per rack[^S385] | Fourth-quarter ramp; shared memory cost with customers[^S386] | Samsung primary; second route to HBM4 volume[^S387] |
| Google TPU 7 / 8 | HBM3E at scale in pods of up to 9,600 chips[^S388] | More capacity on inference parts[^S389] | Sustains HBM3E at Samsung and SK hynix[^S295] |
| AWS, Microsoft, Meta, OpenAI | 144–288 GB per chip, moving to HBM4[^S390][^S391][^S392][^S393] | Own silicon by 2027; SRAM decode at AWS[^S390] | Sticky programs, but designers are testing lower capacities[^S382] |
| Huawei | In-house HBM at 112–144 GB[^S287] | Domestic yield and supplier disclosure[^S287] | Closed to Korean and U.S. suppliers |

## Workload Implications

Training and inference stress HBM differently. Training large models needs bandwidth for activations, gradients, optimizer state, and collective communication. Inference stresses KV cache, batch size, context length, MoE routing, and time-to-token. The MI325X study's saturation finding shows that even 2 TB of aggregate HBM3E in one server becomes the limit under load.[^S094]

Inference itself is splitting. Prefill is compute-bound and tolerates cheaper memory; decode is bound by memory bandwidth. Vendors are answering in three ways. NVIDIA pairs Rubin with Groq LPUs that hold data in SRAM and has dropped the GDDR7-based Rubin CPX from its roadmap.[^S384] AWS pairs Trainium3 with an SRAM decode chip.[^S390] OpenAI argued at Hot Chips that phase mix is too variable to fix in hardware and built one balanced HBM4 part.[^S393] If the split designs win, HBM keeps the prefill, long-context, and training work, and loses part of the premium for the fastest token streams.

HBM demand also interacts with the tiers below it. Rubin systems combine HBM4 with SOCAMM2 modules and PCIe Gen6 SSDs.[^S059] HBM holds the hottest working set, while host memory, SSDs, and networked storage stage larger context, datasets, and checkpoints. See [HBF vs HBM vs CXL](../04-hbf-emerging-tech/03-hbf-vs-hbm-vs-cxl.md) for the technology comparison and [AI datacenter demand](../10-macro-drivers/01-ai-datacenter-demand.md) for the macro view.

## Model Memory Economics

The customer reason to pay for HBM is utilization. An accelerator is expensive, power-hungry, and deployed inside a rack whose networking, cooling, and real-estate costs are also high. If bandwidth stalls the compute units, or capacity forces smaller batches and shorter contexts, the customer loses value across the whole system.

Capacity per accelerator has become a selling point and a cost problem at the same time. The merchant race ran from 192 GB to 288 GB to 432 GB in about three years.[^S090][^S385] TrendForce now sees chip vendors weighing the opposite move, because limited supply and rising prices make lower-capacity configurations attractive.[^S382] An 8-high stack carries a 10–20% premium per Gb, since the base die is spread over less memory, but it costs less per stack and lets a fixed amount of DRAM equip more GPUs.[^S297]

Memory value also differs by model. Mixture-of-experts inference can be limited by routing imbalance and expert weights, long-context inference by KV-cache capacity, and training by interconnect plus bandwidth.

## Supplier Qualification Funnel

HBM customers run a qualification funnel. The first stage is technical sampling: the stack must meet capacity, speed, power, and signal requirements. The second is package integration with the interposer, substrate, cooling solution, and floorplan. The third is system validation, where memory errors, thermal throttling, repair, and telemetry must behave under long workloads. The fourth is supply validation: the customer must believe the supplier can ship enough qualified stacks on schedule.

Public claims of "passing certification" are therefore meaningful but incomplete. Passing HBM4 certification for Vera Rubin shows technical eligibility, while allocation depends on cost, yield, volume, stack height, and customer risk management.[^S023] Certification is also specific to stack height. Samsung and SK hynix completed NVIDIA's qualification for 12-high HBM4, and their 8-high versions need separate certification.[^S351] SK hynix described its first 8-high HBM4E output as production-grade units for qualification at multiple customers, so "mass production" in that announcement precedes platform approval.[^S282]

## Commercial Takeaways

HBM suppliers are selected by platform roadmaps, and those roadmaps became less stable in 2026. Rubin's bandwidth, Rubin Ultra's stack, and Vera's module capacity all changed because of memory supply. Forecasts built on a fixed gigabyte figure per GPU need a range.

Customer mix now drives supplier share and price. SK hynix's share fell to 44% in the third quarter of 2026 from 56% a year earlier while Samsung rose to 35% from 23%.[^S277] TrendForce's 2027 forecast has Samsung at 40%, SK hynix at 32%, and Micron at 23%.[^S295] The mechanism is exposure: more AMD, Google, and Rubin Ultra volume at higher prices for Samsung, and more NVIDIA volume at agreed prices for SK hynix.

The size of the market is still rising quickly. Micron expects the HBM market to triple in 2027 to nearly $200 billion.[^S271] TrendForce expected 2027 HBM bit shipments to grow 50–60%, which means that most of the value growth in Micron's figure would come from price and mix.[^S382] That makes the forecast sensitive to contract prices already fixed for 2027 and to renegotiation in 2028.

Customers with secured allocations keep an advantage in shipping AI capacity. The risk for memory suppliers is that commitments of this size sit with a small number of buyers, some of which depend on external financing. The [demand file](../10-macro-drivers/01-ai-datacenter-demand.md) covers that risk.

## Sources

[^S002]: Micron takes the HBM lead with fastest ever HBM4 memory with a 2.8TB/s bandwidth, TechRadar, published 2025-10-02, https://www.techradar.com/pro/micron-takes-the-hbm-lead-with-fastest-ever-hbm4-memory-with-a-2-8tb-s-bandwidth-putting-it-ahead-of-samsung-and-sk-hynix
[^S038]: Samsung says it took the leap with HBM4, TechRadar, published 2026-02-13, https://www.techradar.com/pro/samsung-says-it-took-the-leap-with-hbm4-as-it-starts-shipping-faster-ai-memory-built-on-advanced-process-nodes
[^S058]: NVIDIA Blackwell Platform Arrives to Power a New Era of Computing, NVIDIA Newsroom, published 2024-03-18, https://nvidianews.nvidia.com/news/nvidia-blackwell-platform-arrives-to-power-a-new-era-of-computing
[^S059]: Micron enters high-volume production of HBM4 for Nvidia Vera Rubin, Tom's Hardware, published 2026-03-16, https://www.tomshardware.com/pc-components/dram/micron-enters-high-volume-production-of-hbm4-for-nvidia-vera-rubin
[^S023]: SK hynix passes Samsung as South Korea's most valuable company, Tom's Hardware, published 2026-06-23, https://www.tomshardware.com/tech-industry/sk-hynix-passes-samsung-as-south-koreas-most-valuable-company-on-hbm-demand
[^S071]: The extraordinary rise of chipmaker Micron, The Times, published 2026-06-28, https://www.thetimes.com/business/technology/article/micron-semiconductor-ai-stock-volatile-7ftpl8v2j
[^S077]: Samsung and SK hynix warn AI-driven memory shortages could last until 2027 and beyond, Tom's Hardware, published 2026-04-30, https://www.tomshardware.com/tech-industry/artificial-intelligence/samsung-and-sk-hynix-warn-ai-driven-memory-shortages-could-last-until-2027-and-beyond-as-hbm-demand-explodes-customers-already-reserving-supply-years-ahead-while-the-wider-dram-market-begins-to-tighten
[^S089]: Nvidia reportedly cancels quad-die Rubin Ultra GPU in favor of dual-GPU design, Tom's Hardware, published 2026-06-30, exact day inferred from relative publication age, https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-reportedly-cancels-quad-die-rubin-ultra-gpu-in-favor-of-dual-gpu-design-report-claims-complex-design-purportedly-scrapped-over-manufacturing-execution-concerns
[^S090]: AMD Instinct overview, Wikipedia, Crawled 2026-01, no stable page publish date listed, https://en.wikipedia.org/wiki/AMD_Instinct
[^S091]: AMD touts Instinct MI430X, MI440X, MI455X and Helios rack-scale AI architecture, Tom's Hardware, published 2026-01, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/artificial-intelligence/amd-touts-instinct-mi430x-mi440x-and-mi455x-ai-accelerators-and-helios-rack-scale-ai-architecture-at-ces-full-mi400-series-family-fulfills-a-broad-range-of-infrastructure-and-customer-requirements
[^S094]: Architecture-Aware LLM Inference Optimization on AMD Instinct GPUs, arXiv, published 2026-02-27, https://arxiv.org/abs/2603.10031
[^S095]: Google deploys Axion CPUs and seventh-gen Ironwood TPU, Tom's Hardware, published 2025-11-06, https://www.tomshardware.com/tech-industry/artificial-intelligence/google-deploys-new-axion-cpus-and-seventh-gen-ironwood-tpu-training-and-inferencing-pods-beat-nvidia-gb300-and-shape-ai-hypercomputer-model
[^S096]: Google's Ironwood TPU supercomputer has 1.77PB combined memory, TechRadar, published 2025-09-04, https://www.techradar.com/pro/googles-most-powerful-supercomputer-ever-has-a-combined-memory-of-1-77pb-apparently-a-new-world-record-for-shared-memory-multi-CPU-setups
[^S097]: Google's Training Supercomputers from TPU v2 to Ironwood, arXiv, published 2026-06-14, https://arxiv.org/abs/2606.15870
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S273]: SK hynix draft registration statement (Form DRS/A), U.S. SEC, submitted 2026-06-11, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526266801/filename1.htm
[^S277]: Gap between SK, Samsung in HBM market share narrows to single digits (Counterpoint data), The Korea Times, published 2026-12-13, https://www.koreatimes.co.kr/business/tech-science/20261213/gap-between-sk-samsung-in-hbm-market-share-narrows-to-single-digits
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S295]: Samsung Poised to Reclaim HBM Revenue Leadership in 2027, TrendForce, published 2026-12-24, https://www.trendforce.com/presscenter/news/20261224-13372.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S382]: DRAM Supply to Remain Tight in 2027, Prompting NVIDIA to Lower HBM Configurations for Rubin Ultra, TrendForce, published 2026-08-04, https://www.trendforce.com/presscenter/news/20260804-13166.html
[^S351]: NVIDIA's Memory Shake-Up: Rubin Ultra Rethinks 12-Hi HBM4E for 8-Hi HBM4, Rubin GPU Bandwidth Cut 13%, TrendForce News, published 2026-10-27, https://www.trendforce.com/news/2026/10/27/news-nvidias-memory-shake-up-rubin-ultra-rethinks-12-hi-hbm4e-for-8-hi-hbm4-rubin-gpu-bandwidth-cut-13/
[^S384]: Nvidia updates data center roadmap with Rosa CPU and stacked Feynman GPUs, Tom's Hardware, published 2026-03-17, https://www.tomshardware.com/pc-components/gpus/nvidia-updates-data-center-roadmap-with-rosa-cpu-and-stacked-feynman-gpus-optical-nvlink-groq-lpus-with-nvfp4-and-nvlink-also-on-deck
[^S385]: AMD Instinct MI400 Series GPUs product page, AMD, no publish date listed, accessed 2026-12-29, https://www.amd.com/en/products/accelerators/instinct/mi400.html
[^S386]: AMD Q3 2026 Earnings Call transcript, AMD Investor Relations, published 2026-11-03, https://d1io3yog0oux5.cloudfront.net/_59a10fed42570ba5df5cfc8496b53b1d/amd/db/841/9247/webcast_transcript/AMD_Q3_2026_Earnings_Call.pdf
[^S387]: Samsung and AMD Expand Strategic Collaboration on Next-Generation AI Memory Solutions, Samsung Global Newsroom, published 2026-03-18, https://news.samsung.com/global/samsung-and-amd-expand-strategic-collaboration-on-next-generation-ai-memory-solutions
[^S388]: TPU 8t and TPU 8i technical deep dive, Google Cloud, published 2026-04-22, https://cloud.google.com/blog/products/compute/tpu-8t-and-tpu-8i-technical-deep-dive
[^S389]: Google Marks First 4-TPU Year with 8tx and 8i Max, as 8i Max Doubles HBM Bandwidth to Tackle Memory Wall, TrendForce, published 2026-11-10, https://www.trendforce.com/news/2026/11/10/news-google-marks-first-ever-4-tpu-year-with-8tx-and-8i-max-as-8i-max-doubles-hbm-bandwidth-to-tackle-memory-wall/
[^S390]: AWS Trainium product page, Amazon Web Services, no publish date listed, accessed 2026-12-29, https://aws.amazon.com/ai/machine-learning/trainium/
[^S391]: Microsoft Unveils Maia 200 AI Chip on TSMC 3nm; SK hynix Reportedly Sole HBM3E Supplier, TrendForce, published 2026-01-27, https://www.trendforce.com/news/2026/01/27/news-microsoft-unveils-maia-200-ai-chip-on-tsmc-3nm-sk-hynix-reportedly-sole-hbm3e-supplier/
[^S392]: Meta's In-House AI Chip Push: Four New Accelerators Gear Up Amid Memory Crunch by 2027, TrendForce, published 2026-03-12, https://www.trendforce.com/news/2026/03/12/news-metas-in-house-ai-chip-push-four-new-accelerators-gear-up-amid-memory-crunch-by-2027/
[^S393]: Hot Chips 2026: OpenAI's Jalapeño AI ASIC unpacked, Tom's Hardware, published 2026-08-27, https://www.tomshardware.com/tech-industry/artificial-intelligence/hot-chips-2026-openais-jalapeno-ai-asic-unpacked-accelerator-developed-using-ai-achieves-efficiency-and-throughput-gains-against-power-hungry-blackwell
[^S394]: CFO Commentary on Third Quarter Fiscal 2027 Results, NVIDIA via 6ix, published 2026-11-17, https://6ix.com/news/nvidia-third-quarter-2027-cfo-commentary
