# HBM Generations: HBM1 Through HBM5

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- HBM4 is now the volume generation. SK hynix expected HBM4 to pass HBM3E in both bits and revenue during 4Q26, HBM4 was 60% of Samsung's HBM sales in 3Q26, and Micron expects the crossover early in 2027.[^S269][^S346][^S271]
- HBM4E keeps HBM4's 2,048-bit interface and raises speed and die density. Vendor parts run at 14–16 Gb/s per pin with 32 Gb dies, and SK hynix announced mass production of an 8-high 32 GB version on December 27, 2026.[^S344][^S282]
- Stack height has stopped rising monotonically. The first HBM4E product in production is 8-high, because customers short of supply prefer more cubes to taller ones.[^S282][^S345]
- SPHBM4 is a published standard, JESD330-4, dated July 13, 2026. It uses the same DRAM dies as HBM4 with 512 data signals at 4:1 serialization, so stacks can mount on organic substrates.[^S283]
- HBM5 has no published JEDEC standard as of late December 2026. Samsung's target is twice HBM4E performance; interface width, pin rate and final stack bandwidth are open.[^S359]

HBM generations differ in interface width, per-pin rate, channel count, stack height, base-die function, thermal design and customer qualification. JEDEC published the formal steps as JESD235 (HBM1, October 2013), JESD235A (HBM2, January 2016), JESD238 (HBM3, January 2022) and JESD270-4 (HBM4, April 2025).[^S048][^S343][^S341][^S340] HBM2E, HBM3E and HBM4E sit between those steps as commercial extensions that run above the published baseline. Vendor speeds and JEDEC baselines are therefore listed separately below.

```mermaid
timeline
    title HBM Generation Timeline
    2013 : JEDEC publishes HBM as JESD235
    2015 : AMD Fiji brings HBM into shipping GPUs
    2016 : JESD235A lifts HBM2 to 256 GB/s and 8 GB
    2018 : JESD235B lifts the ceiling to 307 GB/s and 24 GB
    2020 : HBM2E in mass production at 460 GB/s
    2022 : JESD238 HBM3 at 819 GB/s
    2024 : HBM3E volume ramps for AI accelerators
    2025 : JESD270-4 HBM4 with 2,048-bit interface
    2026 : HBM4 volume shipments : SPHBM4 published as JESD330-4 : HBM4E sampled then 8-high mass production
    2027 : HBM4E volume ramps guided by all three suppliers
    2028 : Earliest HBM5 mass production indicated by Samsung and SK hynix
```

## Cross-Generation Specification Table

Formal values come from JEDEC releases where one exists. Commercial values are vendor claims for shipping or sampled parts. The JEDEC documents remain the reference for design work.

| Generation | Standard and timing | Interface and channels | JEDEC baseline per pin | Commercial pin rate | Stack capacity | Stack bandwidth | Commercial meaning |
|---|---|---|---:|---:|---|---:|---|
| HBM1 | JESD235, October 2013; first shipping GPU use in AMD Fiji, 2015.[^S048] | 1,024-bit; 8 × 128-bit.[^S048] | 1.0 Gb/s.[^S048] | 1.0 Gb/s.[^S048] | Up to 4 GB.[^S048] | 128 GB/s.[^S048] | Proved TSV-stacked DRAM on an interposer; capacity too small for later AI use. |
| HBM2 | JESD235A, January 12, 2016.[^S343] | 1,024-bit; 8 channels; adds pseudo channels.[^S343] | 2.0 Gb/s, equivalent to 256 GB/s over 1,024 bits.[^S343] | 2.0–2.4 Gb/s.[^S048][^S343] | 1–8 GB, up to 8-high.[^S343] | 256 GB/s.[^S343] | Moved HBM into HPC GPUs. |
| HBM2 update | JESD235B, December 17, 2018.[^S342] | 1,024-bit; 8 channels.[^S342] | 2.4 Gb/s.[^S342] | See HBM2E. | 1–24 GB, up to 12-high.[^S342] | 307 GB/s.[^S342] | Added 12-high and 16 Gb layers to the standard. |
| HBM2E | Commercial extension, 2019–2020.[^S048] | 1,024-bit.[^S048] | None under this name. | Up to 3.6 Gb/s.[^S048] | Up to 24 GB.[^S048] | About 461 GB/s.[^S048] | Bridge for AI and HPC accelerators ahead of HBM3. |
| HBM3 | JESD238, January 27, 2022.[^S341] | 1,024-bit; 16 channels, 32 pseudo channels.[^S341] | 6.4 Gb/s.[^S341] | 6.4 Gb/s.[^S341] | 4–64 GB in the standard; first devices on 16 Gb layers.[^S341] | 819 GB/s.[^S341] | Memory tier of Hopper-era AI accelerators. |
| HBM3E | Commercial extension; volume from 2024.[^S048] | HBM3-class, 1,024-bit. | None under this name. | Up to 9.6 Gb/s (Samsung).[^S152] | 24 GB 8-high and 36 GB 12-high.[^S161] | >1.2 TB/s (Micron).[^S161] | The volume generation of 2024–2026; still in demand from Google TPU projects in 2027.[^S295] |
| HBM4 | JESD270-4, April 16, 2025; commercial shipments from February 2026.[^S340][^S152] | 2,048-bit; 32 channels, 64 pseudo channels.[^S340] | 8 Gb/s.[^S340] | Samsung 11.7 Gb/s, up to 13; Micron >11 Gb/s.[^S152][^S159] | 4- to 16-high, 24/32 Gb dies, up to 64 GB in the standard; 36 GB 12-high in volume.[^S340][^S159] | 2 TB/s JEDEC; >2.8 TB/s Micron; up to 3.3 TB/s Samsung.[^S340][^S159][^S152] | Doubles interface width and makes the base die a logic product. |
| HBM4E | Vendor extension; sampled May–December 2026; first mass production December 27, 2026.[^S344][^S282][^S271] | 2,048-bit, HBM4-class. | No separate standard published; official rate reported at around 12 GT/s.[^S359] | SK hynix >16; Samsung 14, scalable to 16; Micron up to 16 Gb/s.[^S282][^S344][^S271] | 32 Gb dies: 32 GB 8-high, 48 GB 12-high; Samsung plans 64 GB 16-high.[^S282][^S344] | Up to 3.6 TB/s Samsung; about 4.1 TB/s at 16 Gb/s (arithmetic).[^S344] | Standard and custom versions split; base-die choice becomes strategic. |
| SPHBM4 | JESD330-4, July 13, 2026.[^S283] | 512 data signals with 4:1 serialization.[^S283] | Same aggregate throughput as HBM4.[^S283] | No product announced in sources reviewed. | Same DRAM layers and capacity per stack as HBM4.[^S283] | HBM4-class.[^S283] | Organic-substrate branch with longer channels, which allows more stacks per package. |
| HBM5 | In development; no published standard.[^S359] | Undecided; 4,096-bit appears only in roadmaps and analyst inference.[^S359][^S062] | Not published. | Not published. | Not published. | Samsung targets 2× HBM4E performance.[^S359] | Thermal design and advanced-node base dies lead the discussion; mass production not expected before 2028.[^S062] |

The 2.4 Gb/s and 307 GB/s figures often attributed to the January 2016 HBM2 standard belong to the December 2018 revision; the 2016 document specified 256 GB/s and 8 GB.[^S343][^S342]

## HBM1: Proof Of The Package

HBM1 matters because it proved that TSV-stacked DRAM could be a commercial graphics memory, not just a conference demonstration. Public HBM histories say SK hynix manufactured the first HBM module based on TSV technology in 2013, JEDEC adopted HBM in October 2013, and AMD Fiji GPUs in 2015 were the first devices to use HBM in shipping products.[^S048] AMD's Fiji/Radeon R9 Fury X generation is therefore the right commercial starting point: it did not create today's AI HBM market, but it made the architecture visible to system designers, board makers, reviewers, and semiconductor investors.

The limitations were equally important. HBM1's public table values of 4 GB per stack and 128 GB/s per stack were impressive for the time but small against later accelerator needs.[^S048] Four HBM1 stacks could deliver bandwidth that looked extraordinary beside GDDR5, yet total capacity remained tight. That constraint shaped early positioning: HBM was attractive for bandwidth-constrained graphics workloads but did not immediately become the default for every high-end GPU because package cost, interposer complexity, and limited capacity narrowed the economic window.

HBM1 also established the recurring HBM pattern. A memory generation is not accepted solely because it is faster. It must be manufacturable as a stack, routable beside a logic die, testable at yield, coolable in the package, and deliverable in enough volume to support platform launches. That is why HBM's long-term importance was clearer in the architecture than in first-generation volumes. HBM1 showed the shape of the future: memory bandwidth would move inside the package.

## HBM2: From Novelty To HPC Memory Tier

HBM2 took the HBM concept into a broader high-performance memory tier. JEDEC published JESD235A on January 12, 2016 with up to 8 GB per device at 256 GB/s, and introduced a pseudo-channel architecture to lift effective bandwidth.[^S343] The value proposition improved on both axes that mattered: more bandwidth and more capacity. HBM2 still had to compete against cheaper and simpler GDDR implementations, but it became more plausible for HPC GPUs, professional accelerators, networking parts, and other high-bandwidth devices.

The generational shift was also a supply-chain signal. Moving from HBM1 to HBM2 required better TSV yield, better stack assembly, better interposer economics, and stronger customer commitment. Those improvements compound slowly. A conventional DRAM generation can benefit from massive commodity volume; HBM volume depends on a smaller number of complex platforms. That narrower customer base raises per-unit cost but also lets memory vendors work deeply with customers on package qualification and roadmap alignment.

HBM2's commercial lesson was that bandwidth alone is not enough. Capacity per stack determined whether accelerators could hold larger working sets, and package economics determined whether OEMs could justify the cost. This is the pattern repeated in every later generation. HBM is always a three-way negotiation among bandwidth, capacity, and integration cost.

## HBM2E: The Enhanced Bridge

HBM2E was the first "E" bridge between formal generations. JEDEC's December 2018 revision, JESD235B, raised the ceiling to 2.4 Gb/s, 307 GB/s and 24 GB with 12-high support.[^S342] Vendors then went past it: Samsung's Flashbolt and SK hynix's HBM2E disclosures in 2019 were in the 410–460 GB/s-per-stack class, with 3.6 Gb/s at the top end.[^S048]

The bridge character matters for investment analysis. The "E" generations let vendors monetize process, packaging, and binning improvements while customers wait for the next larger JEDEC step. For HBM2E, that meant more useful capacity without forcing customers immediately into an HBM3 platform. For accelerator designers, it reduced the risk of being trapped between generations: they could increase memory subsystem performance while still using a familiar controller and package design.

HBM2E also foreshadowed the AI era's procurement dynamics. If a customer can launch a product with an enhanced generation and then migrate to the next formal generation, the supply chain must carry overlapping parts, test flows, package designs, and qualification lots. That overlap becomes expensive when CoWoS-like capacity, TSV stacking, and high-speed test are constrained. It is one reason vendors and customers often sign multi-year roadmaps rather than buying HBM as a spot component.

## HBM3: Channelization And AI Server Pull

HBM3 was the first HBM generation to align with the modern AI accelerator inflection. JEDEC published JESD238 on January 27, 2022, doubling both the per-pin rate and the independent channel count of HBM2: 6.4 Gb/s, 16 channels with two pseudo channels each, and 819 GB/s per device.[^S341] It also added symbol-based on-die ECC and real-time error reporting, which mattered for the reliability demands of large AI clusters.[^S341] The channel change mattered because raw interface width is only useful if the memory system can exploit parallelism. More channels create more scheduling opportunities and help accelerators distribute traffic across independent resources.

HBM3's commercial relevance was amplified by NVIDIA Hopper-era systems. Public HBM summaries describe SK hynix starting mass production of HBM3 for NVIDIA H100, and NVIDIA H100 configurations using HBM3 with multi-terabyte-per-second aggregate memory bandwidth.[^S048] Whether a given accelerator activated five or six HBM sites, the system point was clear: HBM was no longer a niche graphics feature. It became the memory tier that allowed expensive tensor engines to maintain utilization.

HBM3 also exposed a harder software problem. FPGA and accelerator research around HBM frequently shows that reaching peak bandwidth requires careful channel-aware design. A 2022 arXiv paper on HBM-based FPGA sorting described use of 32 HBM channels and HBM-specific optimizations, while also noting that fully exploiting off-chip HBM bandwidth is non-trivial because algorithmic and on-chip-resource scaling can become limiting.[^S063] That observation generalizes to GPUs and AI ASICs. HBM provides the physical bandwidth; compilers, kernels, caches, DMA engines, and collective libraries decide how much becomes useful throughput.

## HBM3E: The AI Workhorse

HBM3E became the commercial workhorse of the generative-AI buildout because it added the two things hyperscale accelerators needed immediately: higher bandwidth per stack and higher capacity per package. Vendor disclosures began in 2023 and volume followed in 2024.[^S048] Micron's 24 GB 8-high and 36 GB 12-high parts exceed 1.2 TB/s per stack, and Samsung puts its maximum HBM3E pin speed at 9.6 Gb/s.[^S161][^S152] The industry moved from sub-terabyte HBM3 stacks to the 1.0–1.2 TB/s class.

The 24 GB, 36 GB, and 48 GB capacity discussion matters because AI demand is not only bandwidth-limited. Larger models, longer context windows, higher batch sizes, and inference key-value cache growth push capacity. An accelerator can have enough compute and enough instantaneous bandwidth yet still lose economic attractiveness if it cannot hold the model state, activations, optimizer state, or inference cache required by target workloads. HBM3E therefore improved platform economics even before HBM4 arrived. It has not disappeared with the HBM4 ramp: TrendForce expects Google's custom accelerators to keep Samsung's and SK hynix's HBM3E shipments growing in 2027.[^S295]

HBM3E also became the comparison base for HBM4 power-efficiency claims. Micron compared its 36 GB 12-high HBM4 with its own HBM3E and claimed 2.3 times the bandwidth and more than 20% better power efficiency.[^S159] Samsung claimed a 40% power-efficiency gain over HBM3E for its HBM4.[^S152] Those claims are vendor-specific, but they confirm HBM3E's role as the baseline that next-generation AI memory must beat.

## HBM4: Wider Interface, Logic Base Die, Higher Stakes

HBM4 changed both the electrical interface and the role of the base die. JESD270-4 doubles the interface to 2,048 bits and the channel count to 32, supports up to 8 Gb/s and 2 TB/s per stack, allows 4- to 16-high stacks of 24 Gb or 32 Gb dies up to 64 GB, and lets vendors choose among several VDDQ and VDDC levels.[^S340] The wider interface is the headline and also the root of several system problems: the accelerator must give more die edge, package routing and power delivery to each stack.

Vendor parts moved well beyond that baseline. SK hynix completed HBM4 development in September 2025 at 10 GT/s on 1b-nm DRAM with Advanced MR-MUF packaging.[^S003] Samsung began mass production and commercial shipment on February 12, 2026 at 11.7 Gb/s, with up to 13 Gb/s and 3.3 TB/s per stack claimed, using 1c DRAM and a 4nm logic base die.[^S152] Micron's volume part delivers more than 2.8 TB/s at more than 11 Gb/s on 1-beta DRAM.[^S159][^S158] Reports from October 2025 that tied Micron's HBM4 to 1-gamma DRAM are superseded by the company's own description; 1-gamma arrives with HBM4E.[^S158][^S271]

Platform requirements settled below those headline speeds. NVIDIA lowered the per-GPU HBM4 bandwidth of Vera Rubin from 22 TB/s to 19.2 TB/s, which works out to about 9.4 Gb/s per pin across eight 36 GB stacks.[^S351] The change makes it easier for parts from all three suppliers to qualify, and it is a reminder that a vendor's top speed bin and a customer's purchased specification are different numbers.

The market shifted during the second half of 2026. SK hynix began full-scale HBM4 shipments in the third quarter and expected HBM4 to exceed HBM3E in volume and revenue in the fourth.[^S269] Samsung's HBM4 sales more than tripled quarter on quarter in 3Q26.[^S346] A 16-high 48 GB version exists as Micron samples and as an SK hynix part in customer qualification, but mainstream volume is 12-high.[^S159][^S336]

## HBM4E: More Speed, Denser Dies, Shorter Stacks

HBM4E extends HBM4 without changing the 2,048-bit interface. The DRAM die moves from 24 Gb to 32 Gb, which raises capacity per layer by a third, and vendor pin rates rise to 14–16 Gb/s.[^S271][^S344][^S282] The three suppliers reached it on different schedules. Samsung sampled a 12-high 48 GB part in May 2026.[^S344] SK hynix sampled its 12-high version in June and started mass production of an 8-high 32 GB version in December, claiming more than 20% better power efficiency than HBM4.[^S282] Micron was sampling multiple customers by its December report.[^S271]

Two features separate HBM4E from earlier "E" generations. The first is the retreat in stack height. An 8-high HBM4E cube carries the same bandwidth as a 12-high one, uses a third fewer dies, and holds nearly as much as a 12-high HBM4 cube because each die is denser. TrendForce expects 8-high to be a priority option for many GPU and ASIC vendors in 2027.[^S351] The second is the split between standard and custom versions. NVIDIA's NVHBM, Samsung's reported customer-specific designs and Micron's custom programs all start at this generation.[^S298][^S365][^S271] The supply logic, base-die sourcing, pricing and the open question of Rubin Ultra's memory are covered in [06-hbm4e-custom-hbm-base-die.md](06-hbm4e-custom-hbm-base-die.md).

For generation analysis, the important point is that "HBM4E" no longer names one product. A buyer can choose 8-high or 12-high, a standard or customized base die, and a qualified speed anywhere from about 12 to 16 Gb/s. Comparisons need all three attributes.

## SPHBM4: The Organic-Substrate Branch

Standard Package HBM4 is now a published standard. JEDEC released JESD330-4 on July 13, 2026. It keeps HBM4's DRAM layers and capacity per stack, replaces the base die, and narrows the interface from 2,048 to 512 data signals with 4:1 serialization to reach the same aggregate throughput.[^S283] Fewer, faster signals allow the wider bump pitch that organic substrates need, and JEDEC highlights the longer supported channel, which can place more stacks around a processor and raise total capacity.[^S283]

SPHBM4 addresses a physical problem created by HBM's success. A 2,048-bit stack interface consumes die edge, interposer area and advanced-packaging slots. A design that can accept serialization overhead can trade some energy and latency for a cheaper substrate and more capacity. It still pays for TSV stacking and HBM-grade DRAM, so it does not relieve the DRAM wafer shortage, and it does not compete with GDDR on cost.

Publication removes the specification risk that existed when the effort was first reported in December 2025.[^S060] What remains is adoption: no shipping SPHBM4 product had been announced in the public sources reviewed as of late December 2026. The candidates are inference ASICs and networking devices that need HBM-class bandwidth but cannot secure or justify large silicon interposers.

## HBM5: Targets And Thermal Architecture Before Specification

HBM5 remains a development program. At a September 2026 industry event Samsung said its goal is to double HBM4E performance and improve performance per watt by 20%. Because doubling the pin rate again would be difficult, Tom's Hardware reads that as a hint of a wider interface, while stressing that a 4,096-bit bus is not even semi-officially confirmed.[^S359] A KAIST roadmap had earlier projected 4,096 bits, roughly 4 TB/s and about 100 W per stack.[^S062] Bandwidth projections depend on the starting point: doubling Samsung's own 3.6 TB/s HBM4E figure implies more than 7 TB/s per stack, while Tom's Hardware starts from a lower standard-rate base and arrives at about 4 TB/s.[^S344][^S359] Vendor HBM4E claims already approach the KAIST bandwidth figure, so that roadmap is useful mainly for its power warning.

The suppliers' disclosed work centers on heat, base dies and DRAM nodes:

- **Samsung** showed an HBM5 mockup at Computex 2026 with its Heat Path Block structure, already verified on HBM4E, and a 2nm base die from its own foundry.[^S062]
- **SK hynix** introduced iHBM in May 2026, with cooling elements around the die-to-die PHY and a claimed reduction in thermal resistance of more than 30%.[^S061] It said in August that iHBM cannot be retrofitted to generations already in design, and that hybrid bonding is not ready for HBM4E, which makes HBM5 the earliest candidate for both.[^S336]
- **Micron** is developing HBM5 on 1-delta DRAM and has signed a first custom HBM5 program with an unnamed large customer. It expects HBM5 to need more than five times the wafers of standard DRAM for the same bits, against about four times for HBM4E.[^S271]

Neither Samsung nor SK hynix expected HBM5 mass production before 2028.[^S062] Package height is part of the same decision. JEDEC raised the ceiling from 720 µm to 775 µm for HBM4, and a further increase to 825–900 µm is under discussion for 20-high stacks.[^S336] Until a standard is published, thermal architecture, base-die node, thickness and custom design wins are better indicators than any single bandwidth projection.

```mermaid
flowchart LR
    HBM3E["HBM3E<br/>1,024-bit, 1.2 TB/s class"] --> HBM4["HBM4, JESD270-4<br/>2,048-bit, 2.0 to 3.3 TB/s"]
    HBM4 --> SPHBM4["SPHBM4, JESD330-4<br/>512 signals, organic substrate"]
    HBM4 --> STD["Standard HBM4E<br/>32 Gb dies, 14 to 16 Gb/s"]
    HBM4 --> CUS["Custom HBM4E<br/>controller in base die, NVHBM"]
    STD --> HBM5["HBM5<br/>in development, no published standard"]
    CUS --> HBM5
    HBM5 --> V["Memory stacked on processor<br/>zHBM, vHBM concepts"]
```

## Reading The Generation Table Correctly

The most common mistake is to compare HBM generations as if they were only bandwidth numbers. That misses five commercial constraints. First, capacity per stack can dominate model fit and inference economics. HBM1's 128 GB/s per stack was important, but its 4 GB stack capacity limited use cases; HBM3E's rise mattered partly because 24 GB and 36 GB stacks improved model and batch flexibility.[^S048][^S161] The 2026 shift to 8-high shows the reverse case, in which customers give up capacity per stack to obtain more stacks.[^S345] Second, package integration can dominate time to volume. A JEDEC standard does not create interposer capacity, known-good-die test capacity, or high-yield stack assembly.

Third, power and thermals can erase theoretical bandwidth. HBM4 vendor claims show impressive per-stack bandwidth, but Samsung and SK hynix's 2026 HBM5 disclosures focus on heat extraction at the D2D PHY because high data movement concentrates heat near the memory-processor interface.[^S061][^S062] Fourth, software utilization matters. HBM channel count and bank structure require workload-aware scheduling; the HBM-based FPGA sorting paper is a useful reminder that algorithms must be designed to exploit channels rather than merely attached to a high-bandwidth part.[^S063]

Fifth, price per gigabit no longer falls with maturity in a shortage. TrendForce put HBM4 at $2.05/Gb in 2026 and $3.00–5.50/Gb in 2027, with HBM4E above $5/Gb.[^S297]

For buyers, the generation decision is therefore workload-specific. Training dense transformer models may prioritize aggregate bandwidth and capacity across many stacks. Inference may prioritize capacity, bandwidth per watt, and time-to-token under batch-size constraints. Networking ASICs may prioritize deterministic throughput and packet-buffer behavior. FPGA accelerators may prioritize channel partitioning and memory-access regularity. The same HBM generation can look attractive or uneconomic depending on whether the system can keep the interface busy.

## Commercial Cycle Implications

HBM generation transitions are especially important because they create temporary scarcity. A new generation usually requires new DRAM die, new stack height options, new base die, new PHY, new package qualification, new thermal data, and customer-specific validation. Even if the DRAM wafer process is mature, the packaging and test learning curve can constrain output. That is why HBM supply frequently tightens ahead of major accelerator launches and why memory vendors publicly emphasize readiness for named platforms.

The 2025–2026 HBM4 cycle followed this pattern. Micron framed volume production around NVIDIA Vera Rubin.[^S159] SK hynix completed development in September 2025, but its full-scale shipments came in 3Q26, roughly a year later.[^S003][^S269] The same interval should be applied to HBM4E: a mass-production announcement in December 2026 supports production-grade qualification units first, with volume tied to customer launches in 2027.[^S282][^S347]

Transitions also move share. SK hynix's HBM revenue share fell from 56% in 3Q25 to 44% in 3Q26 as HBM4 opened the door to Samsung, whose share rose from 23% to 35%.[^S277] Counterpoint attributes the change to market growth and the generation shift.[^S277] TrendForce expects Samsung to lead HBM revenue in 2027.[^S295] An incumbent's advantage in one generation is a weak guide to the next.

Generation labels tell the reader what is technically possible. [03-hbm-vendor-roadmaps.md](03-hbm-vendor-roadmaps.md) covers who can build it, where and when; [04-hbm-key-tech-patents-ip.md](04-hbm-key-tech-patents-ip.md) covers TSV, thermal and base-die intellectual property; [05-hbm-customer-ecosystem.md](05-hbm-customer-ecosystem.md) covers the accelerator platforms that absorb the supply; and [06-hbm4e-custom-hbm-base-die.md](06-hbm4e-custom-hbm-base-die.md) covers custom HBM and base-die control.

## Sources

[^S003]: SK hynix completes development of next-gen HBM4, Tom's Hardware, published 2025-09-12, https://www.tomshardware.com/pc-components/dram/sk-hynix-completes-development-of-hbm4-2-048-bit-interface-and-10-gt-s-speeds-promised
[^S048]: High Bandwidth Memory overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/High_Bandwidth_Memory
[^S060]: Industry preps new SPHBM4 memory spec with narrow interface, Tom's Hardware, published 2025-12-13, https://www.tomshardware.com/pc-components/dram/industry-preps-cheap-hbm4-memory-spec-with-narrow-interface-but-it-isnt-a-gddr-killer-jedecs-new-sphbm4-spec-weds-hbm4-performance-and-lower-costs-to-enable-higher-capacity
[^S061]: SK hynix unveils iHBM thermal architecture for future HBM5 accelerators, Tom's Hardware, published 2026-05-26, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-unveils-ihbm-thermal-architecture-that-cools-ai-memory-at-the-source-integrated-cooling-elements-inside-hbm-interface-cut-thermal-resistance-by-30-percent-target-next-gen-hbm5-accelerators-and-dense-ai-data-centers
[^S062]: Samsung shows first HBM5 mockup with Heat Path Block cooling, Tom's Hardware, published 2026-06-03, https://www.tomshardware.com/tech-industry/semiconductors/samsung-shows-first-hbm5-mockup-at-computex-with-heat-path-block-cooling
[^S063]: TopSort: A High-Performance Two-Phase Sorting Accelerator Optimized on HBM-based FPGAs, arXiv, published 2022-05-16, https://arxiv.org/abs/2205.07991
[^S152]: Samsung Electronics begins mass production and shipment of HBM4, Samsung Newsroom Korea, published 2026-02-12, https://news.samsung.com/kr/%EC%82%BC%EC%84%B1%EC%A0%84%EC%9E%90-%EC%84%B8%EA%B3%84-%EC%B5%9C%EC%B4%88-%EC%97%85%EA%B3%84-%EC%B5%9C%EA%B3%A0-%EC%84%B1%EB%8A%A5%EC%9D%98-hbm4-%EC%96%91%EC%82%B0-%EC%B6%9C%ED%95%98
[^S158]: Micron Technology, Inc. Reports Record Results for the Third Quarter of Fiscal 2026, Micron Investor Relations, published 2026-06-24, https://investors.micron.com/news-releases/news-release-details/micron-technology-inc-reports-record-results-third-quarter
[^S159]: Micron in High-Volume Production of HBM4 Designed for NVIDIA Vera Rubin, PCIe Gen6 SSD and SOCAMM2, Micron Investor Relations, published 2026-03-16, https://investors.micron.com/news-releases/news-release-details/micron-high-volume-production-hbm4-designed-nvidia-vera-rubin
[^S161]: HBM3E product page, Micron Technology, Accessed 2026-07-06, no stable page publish date listed, https://www.micron.com/products/memory/hbm/hbm3e
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S277]: Gap between SK, Samsung in HBM market share narrows to single digits (Counterpoint data), The Korea Times, published 2026-12-13, https://www.koreatimes.co.kr/business/tech-science/20261213/gap-between-sk-samsung-in-hbm-market-share-narrows-to-single-digits
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S283]: New JEDEC SPHBM4 Standard Enables HBM4-Class Bandwidth on Organic Substrates, JEDEC via Business Wire/Yahoo Finance, published 2026-07-13, https://finance.yahoo.com/technology/ai/articles/jedec-sphbm4-standard-enables-hbm4-150000348.html
[^S295]: Samsung Poised to Reclaim HBM Revenue Leadership in 2027, TrendForce, published 2026-12-24, https://www.trendforce.com/presscenter/news/20261224-13372.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S340]: JEDEC and Industry Leaders Collaborate to Release JESD270-4 HBM4 Standard, JEDEC, published 2025-04-16, https://www.jedec.org/news/pressreleases/jedec%C2%AE-and-industry-leaders-collaborate-release-jesd270-4-hbm4-standard-advancing
[^S341]: JEDEC Publishes HBM3 Update to High Bandwidth Memory (HBM) Standard, JEDEC, published 2022-01-27, https://www.jedec.org/news/pressreleases/jedec-publishes-hbm3-update-high-bandwidth-memory-hbm-standard
[^S342]: JEDEC Updates Groundbreaking High Bandwidth Memory (HBM) Standard (JESD235B), JEDEC, published 2018-12-17, https://www.jedec.org/news/pressreleases/jedec-updates-groundbreaking-high-bandwidth-memory-hbm-standard-0
[^S343]: JEDEC Updates Groundbreaking High Bandwidth Memory (HBM) Standard (JESD235A), JEDEC, published 2016-01-12, https://www.jedec.org/news/pressreleases/jedec-updates-groundbreaking-high-bandwidth-memory-hbm-standard
[^S344]: Samsung Electronics Begins Shipment of Industry-First HBM4E Samples, Samsung Global Newsroom, published 2026-05-29, https://news.samsung.com/global/samsung-electronics-begins-shipment-of-industry-first-hbm4e-samples
[^S345]: SK hynix Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-28, https://www.fool.com/earnings/call-transcripts/2026/10/28/sk-hynix-skhy-q3-2026-earnings-call-transcript/
[^S346]: Samsung Electronics Q3 2026 Earnings Call Transcript, ROIC AI, published 2026-10-29, https://www.roic.ai/quote/KRX-005930/transcripts/2026-year/3-quarter
[^S347]: SK hynix Hits HBM4E Mass Production Milestone, Betting on 8-High over 12-High as NVIDIA Demand Reportedly Shifts, TrendForce News, published 2026-12-28, https://www.trendforce.com/news/2026/12/28/news-sk-hynix-hits-hbm4e-mass-production-milestone-betting-on-8-high-over-12-high-as-nvidia-demand-reportedly-shifts/
[^S351]: NVIDIA's Memory Shake-Up: Rubin Ultra Rethinks 12-Hi HBM4E for 8-Hi HBM4, Rubin GPU Bandwidth Cut 13%, TrendForce News, published 2026-10-27, https://www.trendforce.com/news/2026/10/27/news-nvidias-memory-shake-up-rubin-ultra-rethinks-12-hi-hbm4e-for-8-hi-hbm4-rubin-gpu-bandwidth-cut-13/
[^S359]: Samsung teases new HBM5 with twice the performance of HBM4E, Tom's Hardware, published 2026-09-02, https://www.tomshardware.com/pc-components/dram/samsung-teases-new-hbm5-with-twice-the-performance-of-hbm4e-ambitious-data-transfer-rates-could-hint-at-4-096-bit-interface
[^S365]: Samsung Grapples with HBM Base Die Crunch as Internal Demand Seen Doubling to 30K per Month in 2027, TrendForce News, published 2026-11-25, https://www.trendforce.com/news/2026/11/25/breaking-samsung-grapples-with-hbm-base-die-crunch-as-internal-wafer-demand-seen-doubling-to-30k-per-month-in-2027/
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
