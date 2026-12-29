# HBM Key Technology Patents And IP

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- Netlist set a price for stacked-memory patents in 2026. Samsung settled on August 5 with a five-year cross-license worth up to $898 million to Netlist, and Micron settled on October 6 for $600 million over five years.[^S370][^S371] SK hynix paid $40 million for its license in April 2021, and no renewal had been announced in the sources reviewed.[^S381]
- SK hynix carries the open import risk. The U.S. International Trade Commission instituted investigation 337-TA-1492 in March 2026 on a MonolithIC 3D complaint, and the notice names high-bandwidth-memory DRAM chips as an accused product.[^S373] SK hynix told investors it cannot predict the outcome.[^S273]
- Winning at the patent office did not remove the licensing cost. The Federal Circuit upheld invalidation of three Netlist patents behind a $445 million Micron verdict on November 13, 2026, five weeks after Micron had agreed to pay.[^S372]
- Hybrid bonding already carries license costs. SK hynix (2020) and Micron (2022) hold licenses to the portfolio now owned by Adeia, AMD took one in March 2026 to end litigation, and Nikkei reports that Samsung and SK hynix both cross-licensed YMTC's Xtacking patents.[^S375][^S376][^S374][^S332]
- Several patents often quoted as "HBM base-die" patents cover something narrower. Samsung's US12236997B2 and US12535960B2 claim row-hammer counting inside the DRAM array, with HBM named only as one embodiment.[^S079][^S080]
- Control of the base die is moving toward customers. NVIDIA's NVHBM places an NVIDIA-designed memory controller in the HBM base die, which shifts valuable interface IP from the memory vendor to the accelerator company.[^S298]

HBM patent analysis is a poor fit for simple rankings of who owns the most patents. The commercial position sits in clusters: TSV stack architecture, base-die and control logic, test and repair, refresh and channel scheduling, thermal-mechanical packaging, underfill and mold flow, hybrid bonding, and customer-specific base dies. A single HBM product can implicate DRAM cell and process IP, TSV integration, package assembly, logic circuits, PHY training, reliability firmware, and system-level memory-control patents. HBM therefore behaves more like an advanced-packaging and memory-subsystem IP stack than a stand-alone DRAM part.

Patent records also lag products. HBM4 and HBM4E disclosures in 2025–2026 describe 2,048-bit interfaces, custom base dies, higher stacks, and new thermal structures, but many relevant families were filed years earlier under generic titles such as "semiconductor memory device" or "stacked memory device".[^S002][^S003][^S038][^S059] This file maps patent families by technical control point, then tracks who is paying whom.

```mermaid
flowchart TB
    DRAM["DRAM core dies<br/>cell, repair, refresh, row-hammer logic"] --> TSV["TSV / vertical interconnect<br/>via structures, keep-out, redundancy"]
    TSV --> Stack["Stack assembly<br/>microbumps, underfill, mold, warpage"]
    Stack --> Base["Base die<br/>PHY, command/address, RAS, test, power, controller"]
    Base --> Package["2.5D package<br/>interposer, bridge, substrate routing"]
    Package --> System["Accelerator platform<br/>memory controller, firmware, workload scheduling"]
    Thermal["Thermal IP<br/>heat paths, cooling elements, D2D PHY heat"] --> Stack
    Thermal --> Base
    Test["Known-good-die and stack test"] --> DRAM
    Test --> Base
    Netlist["Netlist licenses<br/>Samsung and Micron, 2026"] -.-> Stack
    M3D["MonolithIC 3D<br/>ITC 337-TA-1492 v. SK hynix"] -.-> TSV
    Bond["Adeia and YMTC<br/>hybrid-bonding patents"] -.-> Stack
    NVHBM["NVIDIA NVHBM<br/>customer-owned controller"] -.-> Base
```

## Patent Search Boundary

The patent examples below are representative public records, not a freedom-to-operate study. They were found through Google Patents queries for HBM, stacked memory, TSV, base die, and vendor assignees. Each was re-read at abstract level for this edition, and descriptions have been corrected where the title had been taken at face value. Claims can be narrowed, invalidated, licensed, or designed around, so a publication does not prove blocking power. Expiry dates are Google's estimates, which Google itself labels as assumptions.

Terminology is a second trap. SK hynix uses Advanced MR-MUF in product reporting, Samsung uses low-voltage TSV and Heat Path Block, and Micron emphasizes base dies and customer-specific logic customization.[^S003][^S038][^S059][^S062] Patent records may use none of those names. A packaging patent can cover the same problem with language about resin, molding, die stacks, thermal vias, or redistribution layers. This file therefore groups IP by problem area before naming patents.

Portfolio size gives scale but little signal. SK hynix reported 4,823 Korean and 16,680 overseas patents on a standalone basis at March 31, 2026, and told prospective U.S. investors that its business is not significantly dependent on any single one.[^S273]

## Core IP Control Points

The first control point is the vertical stack. HBM depends on multiple DRAM dies, TSVs, microbumps or bonding interfaces, and a base die.[^S048][^S049] Patents around this layer matter because stack yield, signal integrity, thermal flow, die thinning, and mechanical stress decide whether a vendor can ship 12-high and 16-high products at scale.

The second control point is the base die. HBM4 makes this layer more strategic because the stack interface doubles to 2,048 bits, while vendors increasingly describe logic and base-die customization.[^S048][^S002][^S059] The base die can host PHY circuits, test interfaces, repair and remap logic, power management, command/address distribution, RAS functions, and customer-specific logic. Since August 2026 it can also host the customer's own memory controller: NVIDIA says NVHBM moves the controller from the accelerator die into the HBM base die and will be supplied to one specification by several memory makers.[^S298]

The third control point is refresh, scheduling, and channel utilization. HBM bandwidth is only valuable if the host and stack can exploit channels, banks, and refresh windows. SK hynix's US9620194B1, whose full title is "Stacked memory device having serial to parallel address conversion, refresh control unit, and pipe control unit", describes a base die that stores weak-cell addresses, serializes them to the core dies, and substitutes them for normal refresh addresses.[^S081] It has a 2015 priority date and a 2017 publication date, which places it in the HBM2 development period. SK hynix's US11894096B2, "Memory systems for high speed scheduling", latches a whole selected row into an I/O buffer and then serves columns from it; HBM appears as one packaging embodiment.[^S086]

The fourth control point is thermal-mechanical packaging. HBM5 roadmap reporting in 2026 focused on thermal paths: SK hynix's iHBM claimed more than 30% lower thermal resistance by adding cooling elements near the die-to-die PHY, while Samsung's HBM5 mockup used Heat Path Block cooling and a 2nm in-house base-die roadmap.[^S061][^S062] Patent strategy here shifts from connecting stacked dies to removing heat from a high-power cube without destroying yield.

## Claim Themes By Layer

At the DRAM-core layer, patents often look ordinary because they cover refresh, repair, mode registers, row-hammer mitigation, bank organization, or command timing. Their HBM relevance comes from density and parallelism: the stack has more dies, more thermal gradient, more channels, and much higher value per package. The Samsung row-hammer patents and the SK hynix weak-cell refresh patent sit here.[^S079][^S080][^S081]

At the TSV and interconnect layer, claims cover vertical conductive structures, insulation, stress control, redundancy, and alignment. The value is practical yield, since a failed TSV can destroy a stack and the penalty rises with height. This layer also attracts non-practising owners. MonolithIC 3D's ITC complaint uses one portfolio against two product lines, 3D NAND and HBM.[^S373]

At the base-die layer, claims become more strategic in HBM4 and HBM4E because the base die turns standard HBM into platform-specific memory. Samsung's US11049584B2 is the clearest example in this set: its buffer die takes slow external test signals and generates internal test signals at more than three times the frequency, so that stacked HBM dies can be tested at speed with cheaper wafer-level testers.[^S085] SK hynix's 2024-priority application US20260068757A1 is another. Its base chip carries a slice control circuit that coordinates refresh across stacked slices running in different refresh modes.[^S082]

At the package layer, patents can look like materials or mechanical inventions. Molded underfill, warpage control, die spacing, thermal vias, and substrate attach can separate a laboratory stack from a qualified accelerator memory. SK hynix's Advanced MR-MUF bonds multiple chips through reflow and then protects them with molded underfill, tied to heat dissipation and stack-height control.[^S003] SK hynix is still using it for the 8-high HBM4E that entered mass production on December 27, 2026.[^S282] Much of the value is the process window: temperature ramps, resin chemistry, void control, die pressure, and inspection thresholds.

At the system layer, claims reach beyond the cube. Micron's CN121195305A describes HBM cubes connected to a processor in series or in parallel, with secondary communication circuitry that extends the link between cubes.[^S087] Blackwell-class racks show why this matters: HBM is consumed by platforms with many GPUs, rack-level cooling, and very large memory footprints.[^S058]

## How HBM4, HBM4E And HBM5 Change IP Leverage

HBM4 raises IP leverage because the wider interface creates more routing, PHY, test, and power-management problems.[^S048][^S002] A family around base-die test access or power delivery may become more valuable even if it was filed before HBM4 ramped.

HBM4E makes the landscape less standardized. Micron describes custom HBM as the combination of Micron-specific and customer-specific IP on an advanced logic base die, and says these programs require co-engineering over several years.[^S271] It is developing NVHBM with NVIDIA as its first custom HBM4E implementation, and in December 2026 it announced a first custom HBM5 program with an unnamed large customer.[^S271] A second-source supplier may match the JEDEC-visible specification and still need months of engineering to match custom behavior.

NVHBM complicates the picture for memory vendors. If the controller block belongs to NVIDIA and is offered to other chip designers through NVLink Fusion, suppliers become qualified manufacturers of a customer-owned interface. NVIDIA claims up to 30% more bandwidth than HBM4E, 15% lower HBM power, and up to 25% of accelerator die area freed; these are vendor figures without third-party verification.[^S298] The memory maker keeps DRAM, TSV, stacking, and test IP, but gives up part of the base-die differentiation that HBM4E was expected to bring. See the [custom HBM and base-die file](06-hbm4e-custom-hbm-base-die.md) for product detail.

A second standards path runs the other way. JEDEC published SPHBM4 as JESD330-4 on July 13, 2026. It reuses HBM4 DRAM dies with a new base die that carries 512 data signals at 4:1 serialization, so the stack can sit on an organic substrate.[^S283] That opens a new base-die and SerDes patent field and weakens the hold of silicon-interposer IP.

HBM5 shifts value toward thermal architecture. SK hynix's iHBM and Samsung's Heat Path Block disclosures point to heat structures close to the die-to-die PHY and base die.[^S061][^S062] HBM5 patent searches should therefore include thermal, package, cooling, interposer, and base-die terms as well as "memory".

Patent age also needs care. Micron's stacked-memory family with a 2008 priority date is relevant to any stacked DRAM on a logic die, but Google estimates that the listed member expires in July 2028, before HBM5 volume.[^S083] Diligence should trace claim scope, continuations, jurisdictions, and expiry dates instead of counting publications.

## Verified Patent Record Table

| Record | Assignee and dates | What the abstract actually covers | HBM relevance |
|---|---|---|---|
| US12236997B2[^S079] | Samsung; priority 2022-07-25, granted 2025-02-25; est. expiry 2043 | Per-row access counters for row hammer, updated on precharge | HBM is one embodiment, with the circuit repeated in each stacked die |
| US12535960B2[^S080] | Samsung; priority 2022-06-22, granted 2026-01-27; est. expiry 2043 | Random initial values for row-hammer counters at power-up, plus hammer refresh | Same; DRAM-core IP, no base-die claim visible in the abstract |
| US11049584B2[^S085] | Samsung; priority 2019-01-15, granted 2021-06-29; est. expiry 2039 | Buffer-die circuit that multiplies test-signal frequency for stacked dies | Direct: stack test cost and known-good-stack screening |
| US9620194B1[^S081] | SK hynix; priority 2015-11-23, granted 2017-04-11; est. expiry 2036 | Base die sends weak-cell addresses serially to core dies for targeted refresh | Direct: refresh and yield management across a stack |
| US11894096B2[^S086] | SK hynix; priority 2020-06-15, granted 2024-02-06; est. expiry 2041 | Row-to-I/O-buffer read scheduling between controller and memory | Indirect: general DRAM scheduling, HBM package shown as an embodiment |
| US20260068757A1[^S082] | SK hynix; priority 2024-09-02, published 2026-03-05; pending | Base-chip slice control of refresh across stacked slices | Direct: base-die control, not a structural stacking patent |
| US8793460B2[^S083] | Micron; priority 2008-07-21, granted 2014-07-29; est. expiry 2028 | Logic die that corrects read timing for each stacked DRAM die | Direct but near expiry |
| US11755515B2[^S084] | Micron; priority 2017-12-11, granted 2023-09-12; est. expiry 2038 | Translation device between a host's protocol, such as HBM, and a different memory | Indirect: lets a non-HBM device serve an HBM host interface |
| CN121195305A[^S087] | Micron; priority 2023-05-02, published 2025-12-23 | HBM cubes attached to a processor in series or parallel | Direct: more cubes per accelerator without more shoreline |

## Samsung: Base-Die, Memory-System, And Thermal Integration

Samsung's HBM IP position rests on vertical integration. It can file around DRAM devices, base-die logic, foundry process, package structures, thermal paths, and complete memory systems. Its HBM4 combines sixth-generation 10nm-class DRAM with a 4nm logic base die, and the HBM5 mockup report said HBM5 would use an in-house 2nm base die.[^S038][^S062] Foundry earnings already show the effect: Samsung attributed part of its third-quarter 2026 foundry improvement to HBM base-die sales.[^S270]

The two recent Samsung patents in this set belong at the DRAM-core layer. US12236997B2 and US12535960B2 both keep per-row activation counts in the memory array and trigger hammer refresh, the first by managing when counts are written back and the second by randomizing starting values.[^S079][^S080] Their value for HBM is reliability at high density, since each die in a stack repeats the circuit. They should not be cited as evidence of base-die leadership.

US11049584B2 is the stronger base-die example.[^S085] Buffer-die test multiplication matters commercially because a stack can contain good DRAM cells and still fail if test visibility, repair, and interface behavior are weak, and because high-frequency test equipment is expensive.

Samsung's thermal roadmap adds another layer. The June 2026 mockup report said Heat Path Block had been verified on HBM4E samples and that HBM5 mass production was not expected before 2028.[^S062] If such structures become standard in high-power stacks, patents on thermal pillars, heat conduits, and base-die thermal coupling could become as valuable as classic TSV patents.

Samsung has also paid for access early. It licensed YMTC's bonding patents in February 2025, according to press reports, before moving to wafer-bonded V10 NAND, and it settled with Netlist while its HBM share was recovering.[^S287][^S370]

## SK hynix: Stack Execution, Scheduling, And Molded Packaging Know-How

SK hynix's patent position is amplified by execution, although the lead is narrowing. Its HBM revenue share was 44% in the third quarter of 2026, against 56% a year earlier, and TrendForce expects Samsung to pass it in 2027.[^S277][^S295] Reports from the first half of 2026 had put its share at 57% to 61%.[^S023][^S067] Field-proven production still creates tacit know-how about yield, thermals, and failure modes that a larger unproven portfolio lacks.

The selected SK hynix records cluster around refresh and timing. US9620194B1 distributes weak-cell addresses from the base die, US20260068757A1 coordinates refresh modes across slices, and US11894096B2 optimizes row-buffer reads.[^S081][^S082][^S086] The first two share a theme: as stacks grow, dies inside one cube age and heat differently, so the base die has to manage refresh per slice.

The IP-relevant layer outside the patent record is Advanced MR-MUF. SK hynix's HBM4 reporting described memory chips placed on a base substrate, bonded in a single reflow step, and protected by molded underfill.[^S003] Protection probably sits in a mixture of patents, recipes, equipment settings, and materials-supplier agreements.

SK hynix is the most exposed of the three to open U.S. litigation. MonolithIC 3D filed at the ITC on February 17, 2026 and asked for a limited exclusion order and cease-and-desist orders. The Commission's notice, published on March 30, defines the accused products as 3D NAND memory chips and HBM DRAM chips.[^S373] SK hynix's draft U.S. registration statement says that seven asserted patents concern its DRAM and NAND products and that the outcome cannot be predicted.[^S273] Institution of a case is not a finding of infringement, and an exclusion order on the largest HBM supplier would meet strong public-interest arguments.

## Micron: Stacked Memory, Fine-Grain Architecture, And Custom Base-Die Optionality

Micron's HBM IP story is linked to its HBM4 and HBM4E push. It entered volume production of 36 GB 12-high HBM4 for NVIDIA Vera Rubin in March 2026 with an in-house CMOS base die.[^S002][^S059] HBM4E changes that arrangement: Micron says it uses an advanced foundry logic base die, 1-gamma DRAM, and 32Gb dies at up to 16 Gbps.[^S271] Moving the base die to a foundry gives Micron access to better logic but places part of the value chain, and some of the process IP, outside the company.

US8793460B2 carries a priority date of July 21, 2008 and describes a logic die that adjusts strobe timing for each stacked DRAM die.[^S083] It shows that stacked-memory concepts predate the AI-HBM boom by more than a decade, and its remaining term is short. US11755515B2 is narrower than its title suggests. It covers a translation device that lets a host speaking one memory protocol, with HBM as a worked example, use a memory that speaks another.[^S084] That could be relevant to SPHBM4-style interfaces or to attaching other memories to HBM hosts.

CN121195305A is the most forward-looking Micron record here.[^S087] Daisy-chaining cubes addresses package shoreline limits. Micron said in December 2026 that accelerator configurations planned for 2028 use more HBM4E placements per accelerator.[^S271]

Micron's litigation docket is the busiest among the three. The Netlist cases are closed, but YMTC has open suits in California, Texas, China, the United Kingdom, and Germany, covering 3D NAND and in some cases DDR5 and LPDRAM.[^S272] A Munich court found on October 6, 2026 that certain Micron 3D NAND products infringe two YMTC utility models. The injunction was not in effect when Micron filed its 10-Q, because the appeal court required YMTC to post security first.[^S272] None of the disclosed counts names HBM.

## Licensing And Litigation Ledger, 2021–2026

| Date | Parties | Outcome or status | Relevance to HBM |
|---|---|---|---|
| 2021-04 | Netlist and SK hynix | $40 million payment, patent cross-license, and a memory supply agreement[^S381] | Earlier dispute covered RDIMM and LRDIMM; current status not disclosed |
| 2026-03-09 | Adeia and AMD | Multi-year license ends two Texas suits over 10 patents and an ITC request aimed at 3D V-Cache; no payment terms announced[^S374] | Portfolio covers hybrid bonding and packaging; shows owners will sue chip designers as well as fabs |
| 2026-03-26 | MonolithIC 3D v. SK hynix and Kioxia | ITC instituted 337-TA-1492; pending[^S373][^S273] | HBM DRAM chips are named as accused products |
| 2026-08-05 | Netlist and Samsung | Five-year cross-license, product supply, technology cooperation, and purchase of 10 million Netlist shares; up to $898 million over the term[^S370][^S371] | Samsung gains access to Netlist's server-DIMM and HBM patents |
| 2026-10-06 | Netlist and Micron | $600 million, paid at $30 million per quarter from 4Q26 to 3Q31; five-year license; all cases ended[^S371] | Closed an ITC complaint on HBM patents filed the week before that also named Broadcom, Google, and NVIDIA |
| 2026-10-06 | YMTC v. Micron, Munich | Infringement of two utility models found; injunction not in effect pending security[^S272] | NAND only so far |
| 2026-11-03 | Hanmi Semiconductor and Hanwha Semitech | Agreed to mediate TC-bonder patent claims in both directions; court hearing postponed[^S378] | TC bonders stack HBM dies; an order against either would affect equipment choice |
| 2026-11-13 | Netlist and Micron, Federal Circuit | Upheld invalidation of the '417, '215, and '912 patents behind a $445 million verdict[^S372] | Micron had already signed; other potential licensees gain leverage on those three patents |
| 2026-11-25 (reported) | YMTC with Samsung and SK hynix | Nikkei reports cross-licenses covering parts of Xtacking[^S332] | Wafer bonding for NAND now; relevant to future bonded HBM |

The pattern favors licensors that name customers. Netlist's June 2026 campaign against Samsung centred on US 12,646,537, "Memory Package Having Stacked Array Dies and Reduced Driver Load", and its September complaint against Micron pulled in Broadcom, Google, and NVIDIA.[^S370][^S371] Accelerator companies have little reason to defend a memory vendor's patent position at the risk of an import ban, and memory vendors earning record margins have every reason to pay. For scale, Micron's $30 million quarterly fee is less than 0.1% of its $63.6 billion of revenue in the quarter ended December 3, 2026 (derived).[^S371][^S271] Patent cost is therefore a disclosure and timing issue for these vendors more than an earnings issue.

## Hybrid Bonding And The Next IP Layer

HBM in volume production still relies on TSVs, microbumps, and molded or film underfill. Hybrid bonding enters when bump pitch, stack height, thermal path, or energy per bit require tighter joins. The [HBM generations file](02-hbm-generations.md) covers when vendors expect to adopt it. The late-2026 shift of demand toward 8-high stacks reduces the near-term urgency, because fewer layers relax the height limit that motivates bumpless bonding.[^S282]

Ownership is concentrated outside the HBM vendors. Counts relayed by TrendForce show YMTC publishing 119 hybrid-bonding patents between 2017 and January 2024, against 83 for Samsung and 11 for SK hynix as of 2023.[^S332] Adeia, the former IP-licensing arm of Xperi, licenses another large portfolio.[^S376] SK hynix's 2020 agreement included a technology transfer of DBI Ultra die-to-wafer bonding, which its owner described as capable of 8-, 12-, and 16-high stacks.[^S375] Micron took access to the same family of hybrid-bonding IP in 2022.[^S376]

Nikkei's explanation for the YMTC licenses is that wafer-bonded NAND above 400 layers is hard to build without crossing YMTC's claims.[^S332] The same problem could reach HBM if vendors bond dies or wafers directly. It also creates a political exposure, since YMTC is on the U.S. Entity List and a royalty stream from Korean HBM to YMTC would attract attention.[^S287] The reports give no financial terms.

The patent risk profile changes with the process. Microbump and underfill stacks are protected by claims on bump geometry, resin flow, reflow, and warpage. Hybrid bonding adds claims on surface preparation, copper pad metallurgy, dielectric interfaces, activation, alignment, and anneal. It also increases process secrecy, because small changes in cleaning, roughness, or alignment decide yield. The strongest moat may sit in integration know-how that is only partly visible in publications.

## Licensing, Cross-Licensing, And Trade Secrets

The three memory vendors have large DRAM portfolios, long histories of cross-licensing, and strong incentives to avoid suing each other during a shortage. All of the 2026 actions listed above were brought by licensing companies, equipment makers, or a Chinese NAND competitor. None was a suit between Samsung, SK hynix, and Micron.

Trade secrets matter as much as published patents. MR-MUF recipes, TSV fill conditions, wafer-thinning parameters, microbump metallurgy, stack-test algorithms, burn-in screens, and yield-learning data are difficult to infer from a patent abstract.[^S003] Korean courts now treat such leaks as serious crimes, but the HBM record is thinner than headlines suggest:

- On October 22, 2026 the Seoul High Court cut the sentence of a former Samsung employee from seven years to five for leaking and using 18nm DRAM technology at CXMT. The court noted that he oversaw equipment investment and did not develop chips. The underlying process plan had been copied by hand onto 12 pages by another engineer in 2016.[^S380]
- In August 2026 the same court upheld an 18-month sentence for a former SK hynix employee who took image-sensor material while seeking a job at a Huawei affiliate. The trial court had acquitted him on the hybrid-bonding documents linked to HBM, because the technology in them did not meet the government's definition of an advanced technology.[^S379]

The second case is instructive for diligence. Bonding know-how that a vendor regards as critical may fall outside statutory protection if the official technology list lags the industry.

Standards also shape enforceability. JEDEC interfaces create standard-essential considerations, and Samsung had accused Netlist of failing to license JEDEC-relevant patents on reasonable terms before the two settled.[^S370] Customised HBM4E base dies may fall outside standard interoperability altogether, which moves IP into bilateral implementation contracts.

## Watch Items

The first watch item is the ITC calendar for 337-TA-1492 and whether SK hynix signs a new license with Netlist at the higher 2026 price level.[^S373][^S371] Settlement is the common outcome in such cases. An initial determination of violation during a period of allocated HBM supply would matter to NVIDIA and Google as much as to SK hynix.

The second is ownership of base-die IP under NVHBM and custom HBM5. The questions to ask suppliers are who owns the controller, who may reuse the PHY for other customers, and whether a second source can manufacture the same base die.[^S298][^S271]

The third is thermal IP. Filings around thermal pillars, embedded cooling elements, and die-to-die PHY heat extraction should rise ahead of HBM5.[^S061][^S062]

The fourth is hybrid-bonding royalties. The SK hynix and Micron agreements date from 2020 and 2022, and their terms are confidential, so renewal timing is unknown.[^S375][^S376] Adeia's suit against AMD, filed in November 2025 and settled four months later, shows how quickly it acts once a product ships.[^S374]

The fifth is equipment. Hanmi–Hanwha mediation is normally completed within three months of an application, and the parties can return to court if it fails.[^S378]

HBM IP is layered. Foundational stacked-memory patents are aging, refresh and test circuits in the base die are where current filings concentrate, and the contested ground is moving toward bonding and toward controllers owned by customers. The strongest suppliers protect all of those layers at once: some through patents, some through trade secrets, and some through qualification data that competitors cannot copy quickly.

## Sources

[^S002]: Micron takes the HBM lead with fastest ever HBM4 memory with a 2.8TB/s bandwidth, TechRadar, published 2025-10-02, https://www.techradar.com/pro/micron-takes-the-hbm-lead-with-fastest-ever-hbm4-memory-with-a-2-8tb-s-bandwidth-putting-it-ahead-of-samsung-and-sk-hynix
[^S003]: SK hynix completes development of next-gen HBM4, Tom's Hardware, published 2025-09-12, https://www.tomshardware.com/pc-components/dram/sk-hynix-completes-development-of-hbm4-2-048-bit-interface-and-10-gt-s-speeds-promised
[^S038]: Samsung says it took the leap with HBM4, TechRadar, published 2026-02-13, https://www.techradar.com/pro/samsung-says-it-took-the-leap-with-hbm4-as-it-starts-shipping-faster-ai-memory-built-on-advanced-process-nodes
[^S048]: High Bandwidth Memory overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/High_Bandwidth_Memory
[^S049]: Through-silicon via overview, Wikipedia, crawled 2025-05, no stable page publish date listed, https://en.wikipedia.org/wiki/Through-silicon_via
[^S058]: NVIDIA Blackwell Platform Arrives to Power a New Era of Computing, NVIDIA Newsroom, published 2024-03-18, https://nvidianews.nvidia.com/news/nvidia-blackwell-platform-arrives-to-power-a-new-era-of-computing
[^S059]: Micron enters high-volume production of HBM4 for Nvidia Vera Rubin, Tom's Hardware, published 2026-03-16, https://www.tomshardware.com/pc-components/dram/micron-enters-high-volume-production-of-hbm4-for-nvidia-vera-rubin
[^S061]: SK hynix unveils iHBM thermal architecture for future HBM5 accelerators, Tom's Hardware, published 2026-05-26, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-unveils-ihbm-thermal-architecture-that-cools-ai-memory-at-the-source-integrated-cooling-elements-inside-hbm-interface-cut-thermal-resistance-by-30-percent-target-next-gen-hbm5-accelerators-and-dense-ai-data-centers
[^S062]: Samsung shows first HBM5 mockup with Heat Path Block cooling, Tom's Hardware, published 2026-06-03, https://www.tomshardware.com/tech-industry/semiconductors/samsung-shows-first-hbm5-mockup-at-computex-with-heat-path-block-cooling
[^S023]: SK hynix passes Samsung as South Korea's most valuable company, Tom's Hardware, published 2026-06-23, https://www.tomshardware.com/tech-industry/sk-hynix-passes-samsung-as-south-koreas-most-valuable-company-on-hbm-demand
[^S067]: SK Group chairman says memory chip shortage will last until 2030, Tom's Hardware, published 2026-03-18, https://www.tomshardware.com/pc-components/dram/sk-group-chairman-says-memory-chip-shortage-will-last-until-2030
[^S079]: Samsung US12236997B2, Semiconductor memory device and memory system including the same, Google Patents, published 2025-02-25, https://patents.google.com/patent/US12236997B2/en
[^S080]: Samsung US12535960B2, Semiconductor memory devices and memory systems including the same, Google Patents, published 2026-01-27, https://patents.google.com/patent/US12535960B2/en
[^S081]: SK hynix US9620194B1, Stacked memory device having serial to parallel address conversion, Google Patents, published 2017-04-11, https://patents.google.com/patent/US9620194B1/en
[^S082]: SK hynix US20260068757A1, Stacked semiconductor devices, Google Patents, published 2026-03-05, https://patents.google.com/patent/US20260068757A1/en
[^S083]: Micron US8793460B2, Memory system and method using stacked memory device dice, Google Patents, published 2014-07-29, https://patents.google.com/patent/US8793460B2/en
[^S084]: Micron US11755515B2, Translation system for finer grain memory architectures, Google Patents, published 2023-09-12, https://patents.google.com/patent/US11755515B2/en
[^S085]: Samsung US11049584B2, Integrated circuit memory devices having buffer dies and test interface circuits therein, Google Patents, published 2021-06-29, https://patents.google.com/patent/US11049584B2/en
[^S086]: SK hynix US11894096B2, Memory systems for high speed scheduling, Google Patents, published 2024-02-06, https://patents.google.com/patent/US11894096B2/en
[^S087]: Micron CN121195305A, Device containing multiple high-bandwidth memory cubes, Google Patents, published 2025-12-23, https://patents.google.com/patent/CN121195305A/en
[^S270]: Samsung Electronics Announces Third Quarter 2026 Results, Samsung Global Newsroom, published 2026-10-29, https://news.samsung.com/global/samsung-electronics-announces-third-quarter-2026-results
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S272]: Micron Technology Form 10-Q for the quarter ended December 3, 2026, U.S. SEC, dated 2026-12-17, https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000044/mu-20261203.htm
[^S273]: SK hynix draft registration statement (Form DRS/A), U.S. SEC, submitted 2026-06-11, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526266801/filename1.htm
[^S277]: Gap between SK, Samsung in HBM market share narrows to single digits (Counterpoint data), The Korea Times, published 2026-12-13, https://www.koreatimes.co.kr/business/tech-science/20261213/gap-between-sk-samsung-in-hbm-market-share-narrows-to-single-digits
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S283]: New JEDEC SPHBM4 Standard Enables HBM4-Class Bandwidth on Organic Substrates, JEDEC via Business Wire/Yahoo Finance, published 2026-07-13, https://finance.yahoo.com/technology/ai/articles/jedec-sphbm4-standard-enables-hbm4-150000348.html
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S295]: Samsung Poised to Reclaim HBM Revenue Leadership in 2027, TrendForce, published 2026-12-24, https://www.trendforce.com/presscenter/news/20261224-13372.html
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S370]: Netlist, Samsung settle multi-venue patent dispute, sign five-year memory patent cross-licensing deal, ip fray, published 2026-08-05, https://ipfray.com/netlist-samsung-settle-multi-venue-patent-dispute-sign-five-year-memory-patent-cross-licensing-deal/
[^S371]: Micron and Netlist settle all patent litigation; Micron to pay $600M for 5-year license, ip fray, published 2026-10-06, https://ipfray.com/micron-and-netlist-settle-all-patent-litigation-micron-to-pay-600m-for-5-year-license/
[^S372]: Federal Circuit Voids Netlist Memory Patents Aimed at Micron, Bloomberg Law, published 2026-11-13, https://news.bloomberglaw.com/ip-law/federal-circuit-voids-netlist-memory-patents-aimed-at-micron
[^S373]: Certain NAND and DRAM Memory Chips; Institution of Investigation 337-TA-1492, U.S. International Trade Commission via Federal Register, published 2026-03-30, https://www.govinfo.gov/content/pkg/FR-2026-03-30/pdf/2026-06113.pdf
[^S374]: Adeia continues licensing streak: ends AMD dispute with semiconductor patent deal, ip fray, published 2026-03-09, https://ipfray.com/adeia-continues-licensing-streak-ends-amd-dispute-with-semiconductor-patent-deal/
[^S375]: Xperi Enters into New Patent and Technology License Agreement with SK hynix, Xperi via 3D InCites, published 2020-02-07, https://www.3dincites.com/2020/02/xperi-enters-into-new-patent-and-technology-license-agreement-with-sk-hynix/
[^S376]: Xperi and Micron Enter Into License Agreement for Hybrid Bonding, Xperi/Adeia, published 2022-02-23, https://s21.q4cdn.com/329092987/files/doc_news/2022/02/1/Xperi-and-Micron-Enter-Into-License-Agreement-for-Hybrid-Bonding-2022.pdf
[^S332]: SK hynix Reportedly Joins Samsung in Licensing YMTC's Xtacking Technology as NAND Race Heats Up, TrendForce News, published 2026-11-25, https://www.trendforce.com/news/2026/11/25/news-sk-hynix-reportedly-joins-samsung-in-licensing-ymtcs-xtacking-technology-as-nand-race-heats-up
[^S378]: Hanmi Semiconductor, Hanwha Semitech Agree to Mediate TC Bonder Patent Dispute, The Elec, published 2026-11-03, https://www.thelec.net/news/articleView.html?idxno=15242
[^S379]: Ex-SK hynix Worker Jailed for Leaking Trade Secrets to Move to China, Seoul Economic Daily, published 2026-08-10, https://en.sedaily.com/society/2026/08/10/ex-sk-hynix-worker-jailed-for-leaking-trade-secrets-to-move
[^S380]: Ex-Samsung employee's prison term cut to five years over DRAM leak to China's CXMT, Korea JoongAng Daily, published 2026-10-22, https://www.koreajoongangdaily.com/business/exsamsung-employees-chip-leak-sentence-cut-on-appeal/12934022
[^S381]: Netlist bags $40m from SK hynix in patent cross-licensing deal, Blocks and Files, published 2021-04-07, https://blocksandfiles.com/2021/04/07/netlist-sk-hynix-in-patent-cross-licensing-deal/
