# HBF Standardization: OCP, Sandisk, SK hynix, BiCS, And The Path To AI Inference Hardware

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

## Key Takeaways

- The standard exists. The OCP HBF Architecture Specification v0.7 was released on 3–4 August 2026, about six months after the workstream began, with Sandisk and SK hynix as primary contributors and Google and Tenstorrent as consortium members.[^S400][^S401]
- It is a pre-1.0 document. It fixes the UCIe host link, three speed grades and access rules, but leaves NAND sense time, program time and ECC to the vendor. A revision with added functions is due in January 2027.[^S406][^S405]
- Silicon trails the paper. Sandisk's first HBF memory die taped out in the quarter ended 2 October 2026, and product samples are due in calendar 2027. The 2025 plan was samples in the second half of 2026 and the first inference hardware in early 2027.[^S402][^S099]
- OCP was chosen over JEDEC for speed, according to SK hynix. About 25 further companies, Meta among them, are giving input.[^S405]
- The largest gap is on the buyer side. NVIDIA, AMD, Broadcom and Intel had not expressed interest at release, and SK hynix reports resistance to changing GPUs.[^S410][^S405]
- Samsung is building its own variant, zNAND-O, for on-device AI in 2028, so the market may end up with more than one flash-stack interface profile.[^S408]

High Bandwidth Flash standardization turns a fast-NAND concept into something accelerator vendors, hyperscalers and memory suppliers can design against. Until August 2026 the question was whether a common specification would appear at all. That question is closed. The open questions now are whether the document is complete enough to build interoperable parts, whether a second supplier follows Sandisk into silicon, and whether a major accelerator reserves space for it. The technology itself is introduced in [01-hbf-overview.md](01-hbf-overview.md).

```mermaid
timeline
    title HBF standardization and silicon timeline
    2025-07 : Sandisk forms technical advisory board with David Patterson and Raja Koduri
    2025-08 : Sandisk and SK hynix sign MoU to standardize HBF : Samples targeted for 2H 2026
    2026-02 : OCP workstream and consortium launched
    2026-08 : OCP v0.7 specification released : Google and Tenstorrent named as members : Sandisk discloses first tape-out
    2026-10 : Sandisk confirms fabrication under way and CY2027 samples
    2027-01 : Follow-up specification planned
    2027 : Sandisk product samples targeted
    2028 : Volume production per broker notes : Samsung zNAND-O targeted
    2030 : Demand pick-up as framed by the sponsors
```

## What Has To Be Standardized

HBF cannot copy NVMe or HBM. NVMe assumes a drive with queues, namespaces and a translation layer. HBM assumes DRAM with nanosecond access and a memory controller inside the accelerator. HBF needs a device model that exposes high read bandwidth without pretending that NAND has DRAM latency. Five layers matter.

**Physical and electrical interface.** v0.7 answers this with UCIe, the open chiplet interconnect. Each stack has up to 16 independent channels, and each channel is a 64-lane UCIe module. Running the lanes at 8, 16 or 32 GT/s gives 48, 96 or 192 GB/s of usable bandwidth per channel, which produces the three grades of roughly 0.4, 1.5 and 3.0 TB/s per stack.[^S406] The upper two grades match 16 channels; by arithmetic, the 0.4 TB/s entry grade corresponds to eight.

**Logical access model.** v0.7 answers this too. HBF is a non-coherent memory device addressed with the AXI protocol, not a block drive. Reads can be as small as 64 bytes. Writes must be 4 KiB, sequential within a NAND block, and are acknowledged only after programming. There is no flash translation layer.[^S406]

**Reliability and serviceability.** The specification includes reliability and packaging guidance for the die stack.[^S400] It places ECC, bad-block handling and command scheduling in the base die and exposes average wear to the host.[^S407]

**Software contract.** A software guide for read and write operations is part of the release.[^S400] That covers how to use the device. It does not give operating systems and inference frameworks a common way to decide what belongs there.

**Management and compliance.** The workstream's scope covers telemetry, firmware interfaces, and interoperability and compliance test methods.[^S401] The companies' summary of v0.7 does not list these among its contents.[^S400] They decide whether a cloud operator can run HBF as a fleet.

### Three Grades, One Name

The grades differ enough to be separate products. A Grade 1 stack at about 0.4 TB/s delivers roughly the bandwidth of fourteen PCIe 6.0 drives at 28 GB/s each.[^S416] A Grade 3 stack at 3.0 TB/s exceeds a standard 2 TB/s HBM4 stack.[^S410] Tom's Hardware read the width of the range as a sign of a multi-generation roadmap.[^S410] Buyers should therefore ask which grade a supplier will sample first. Sandisk has not said publicly which grade its first die targets.

## Sandisk And SK hynix: From MoU To Published Specification

The path began in August 2025, when Sandisk and SK hynix signed a memorandum of understanding. HBF was described then as NAND in HBM-like packages with 8x to 16x the capacity of HBM at comparable cost. Sandisk's prototype used BiCS NAND and CBA wafer bonding and won a "Most Innovative Technology" award at FMS 2025.[^S099]

In February 2026 the two companies launched the consortium and placed the work under the Open Compute Project. At that point no formal release date was given and demand was expected to pick up around 2030.[^S098]

The August 2026 release delivered the first specification six months later. SK hynix said it covers up to 512GB in 8-high and 16-high stacks, three bandwidth grades, connection and electrical characteristics, reliability and packaging guidelines, and software input/output guidelines.[^S284] Sandisk said the two companies published early to position HBF as the de facto standard in AI storage.[^S400]

The supplier pairing makes sense. Sandisk brings NAND, controllers and the CBA bonding process it shares with Kioxia. SK hynix brings TSV stacking, advanced packaging and the closest customer relationships in HBM. SK hynix also has reason to be cautious, because HBF is a potential substitute for some HBM capacity, and the company's HBM business is far larger. Its public framing is that HBF complements HBM in a tiered portfolio.[^S284]

## Technical Advisory Board

Sandisk's Technical Advisory Board gave the effort architectural credibility before any specification existed. July 2025 reporting said David Patterson would lead it and Raja Koduri would bring GPU experience.[^S102] A separate report cited a concept with up to 4TB of memory on an AI card, using NAND dies connected through TSVs to a logic die.[^S103] A card with eight 512GB stacks would reach that figure, so the published specification is consistent with the early pitch. The claim is still a concept, not a product.

## BiCS9, CBA, And NAND Technology Context

HBF depends on NAND process and bonding technology. CMOS directly Bonded to Array (CBA) builds the logic wafer and the memory-cell wafer separately and then joins them. Sandisk's Investor Day described a "two-dimensional scaling strategy" on this base: its BiCS9 QLC product pairs a proven BiCS8 array with a CMOS wafer from BiCS10.[^S427] The same modularity is what a specialized HBF die needs, since its value lies in peripheral circuits that can sense many arrays in parallel.

The node behind the first HBF die has not been disclosed in the sources used here. In 2025 Sandisk did not confirm whether the prototype used the same generation it had developed with Kioxia.[^S099] BiCS9 samples from July 2025 paired a 112-layer structure with CBA and a 4.8 Gb/s interface, which shows the direction of the platform but not the HBF recipe.[^S005]

Manufacturing overlaps with HBM only in part. TSV formation, thinning, stacking and base-die logic carry over. The memory die itself does not: its TSVs must cross hundreds of NAND film layers instead of a thin DRAM die. Stack yield will be a central cost variable, and no supplier has quantified it in the sources used here.

## Open Compute Project Role

OCP is the governing venue, and that choice shapes the standard in three ways.

First, speed. SK hynix's Lee Seung-pil said OCP was preferred over JEDEC because it can move faster.[^S405] HBM generations go through JEDEC, where all the major DRAM makers take part. The HBF specification was written by two suppliers, with two user companies helping to validate it.

Second, openness. The document is available to the whole industry, so a company can design a base die or an accelerator interface without joining the consortium.[^S284]

Third, scope. The workstream coordinates with OCP's storage, composable memory, open chiplet and AI system projects.[^S401] Vendor NAND processes, die designs, pricing and roadmaps are out of scope.[^S401] That leaves the performance of a compliant part to the supplier.

The trade-off is weight. A JEDEC standard signals that competing memory makers will build to it. An OCP specification with two supplier authors does not yet signal that. Samsung, Kioxia and Micron are absent from the published member list.[^S400]

## Standards Checklist

| Standard layer | Status at v0.7 | What remains open |
|---|---|---|
| Stack and capacity | Settled: 8-high and 16-high, up to 512GB.[^S284] | Which capacity and height samples first |
| Host interface | Settled: AXI over UCIe, up to 16 channels, three grades.[^S406] | Interoperability tests between different PHY and base-die vendors |
| Access semantics | Settled: non-coherent, linear channel space, 4 KiB sequential writes.[^S406] | How frameworks and operating systems expose it |
| Media timing | Not specified: sense, program and erase times are left to the vendor.[^S406] | A way to compare parts beyond peak bandwidth |
| Reliability | Partly settled: packaging and reliability guidance; ECC in the base die.[^S400][^S407] | Retention at accelerator temperatures; failure and spare-channel policy |
| Management telemetry | In the workstream scope.[^S401] | Mandatory health counters, firmware update, predictive failure data |
| Security | Not described in the public summaries used here | Encryption, secure erase, attestation, tenant isolation |
| Benchmarks and compliance | Test methods are in scope.[^S401] | A shared workload suite with background writes and thermal limits |

The media-timing gap is the most consequential. A December 2026 simulator reproduced the specification's peak bandwidth to within 0.32%, then showed that performance collapses under modest writes, with p99 read latency rising 15-fold when writes were 0.3% of traffic.[^S406] Two parts can carry the same grade and behave very differently in service.

## Stakeholder Map

**NAND suppliers.** Sandisk is furthest ahead in disclosed silicon. SK hynix co-leads the specification. Samsung's zNAND-O uses TSVs and UCIe as HBF does, but Samsung says it is meant to hold large models beside an NPU in on-device applications, in 4- and 8-layer versions targeted for 2028.[^S408] Kioxia's European SSD chief said in March 2026 that HBF was under investigation, that up to 32 dies could be stacked, that NVIDIA was leading interconnect discussions with suppliers, and that cost was a concern.[^S409] Because Kioxia and Sandisk share fabs and silicon, Kioxia could follow quickly if it chose to.

**Accelerator vendors.** This is the decisive group and the least visible. At release, AMD, Broadcom, Intel, NVIDIA, Marvell, Micron and Qualcomm had not expressed interest in the consortium.[^S410] Google matters because it designs its own accelerators and helped validate the specification. Tenstorrent gives the group a merchant chip designer.[^S400]

**Hyperscalers.** They own the workloads and suffer the cost of moving data. They also have alternatives. NVIDIA's CMX flash tier and Meta's CXL memory reuse can both be deployed without a new package.[^S413][^S412]

**Software and IP vendors.** UCIe controllers, base-die logic and runtime libraries are a merchant opportunity that does not require a NAND fab. SK hynix calls the controller and software ecosystem the most important part of the work.[^S405]

```mermaid
flowchart TB
    OCP["OCP HBF workstream"] --> Spec["Specification v0.7<br/>follow-up due January 2027"]
    SNDK["Sandisk<br/>first die taped out"] --> OCP
    HYNIX["SK hynix<br/>co-author, HBM packaging"] --> OCP
    GOOG["Google, Tenstorrent<br/>members, validation"] --> OCP
    INPUT["About 25 companies including Meta<br/>input only"] -.-> OCP
    Spec --> PKG["Package-local HBF<br/>needs accelerator redesign"]
    Spec --> LINK["Link-attached HBF<br/>separate high-speed connection"]
    Spec --> CARD["Accelerator card<br/>HBF with an NPU"]
    SEC["Samsung zNAND-O<br/>on-device, 2028 target"] -. "similar TSV + UCIe approach" .-> PKG
    KIOXIA["Kioxia<br/>under investigation"] -.-> PKG
```

## Integration Profiles

The specification describes a stack, not a complete system, so more than one physical arrangement can use it.

The **package-local profile** puts HBF on the interposer beside the processor. It delivers the full bandwidth of the grade. It also requires the chip vendor to add UCIe ports, reserve package area and manage heat from flash. Customers are reluctant to change the GPU for this.[^S405]

The **link-attached profile** connects HBF over a separate high-speed network. SK hynix is studying it because it keeps existing system designs.[^S405] It gives up some locality and must prove it beats PCIe drives and pod-level flash by enough to justify a new part.

The **card profile** pairs HBF with an accelerator on an add-in card, also under study.[^S405] It suits smaller systems. SK hynix's December target of a workstation with two HBF stacks, 640GB and 3.2 TB/s compares with 128GB and 273 GB/s for NVIDIA's DGX Spark.[^S405]

The earlier Kioxia prototype, a 5TB PCIe 6.0 module at 64 GB/s, belongs to a different family.[^S047] It shows demand for fast flash modules, but it does not use the OCP interface and should not be counted as an HBF implementation.

The profiles have different business models. Package-local HBF would be sold like HBM, through multi-year co-design and qualification. Cards and link-attached modules would be sold like accelerators or drives, and could reach customers sooner.

## Sample And Production Timeline

| Milestone | 2025 plan | Status at 28 December 2026 |
|---|---|---|
| Standard | Joint definition by Sandisk and SK hynix.[^S099] | v0.7 released August 2026; follow-up due January 2027.[^S401][^S405] |
| First memory samples | 2H 2026.[^S099] | Die taped out and in fabrication; product samples in CY2027.[^S402] |
| First inference hardware | Early 2027.[^S099] | No system announced in the sources used here |
| Mass production | Not stated | 2028 per Mizuho and Goldman Sachs notes; not confirmed by Sandisk.[^S403] |
| Volume demand | Around 2030.[^S098] | No change; excluded from Sandisk's FY2028–FY2030 model.[^S402] |

The tape-out timing needs care. Sandisk's statement on 29 October 2026 was that the tape-out happened in its fiscal first quarter, which ran from early July to 2 October, and that fabrication was under way.[^S402] The tape-out had already been disclosed at the 13 August Investor Day.[^S403] October was the month of the statement, not of the tape-out. Sandisk also said a wafer takes about 120 days to produce, which is why first silicon and characterization run into 2027.[^S402]

"Samples" also needs care. The August 2025 plan promised samples of HBF memory. The October 2026 wording is "samples of our first HBF-based products".[^S402] A customer that receives samples in 2027 still has to characterize them, change a package or board, qualify the part and write software. Four gates remain: working silicon at a stated grade, a stable specification with compliance tests, a named design-in, and production with telemetry and a second source. Broker expectations of 2028 production are plausible only for customers that start design work before samples arrive.

SK hynix has not published an HBF date. In August it dated its 375-layer enterprise SSDs for early 2027 and gave no equivalent for HBF.[^S284]

## Standardization Risks

**Overpromising HBM equivalence.** The top grade beats standard HBM4 on bandwidth, which invites the wrong comparison. Latency differs by roughly two orders of magnitude, and writes are slow.[^S407] "HBM complement" is the accurate label.

**Two authors, one tape-out.** A specification with a single silicon source is a product with good documentation. Second-source confidence depends on SK hynix parts or on a third NAND maker adopting the interface.

**Interface divergence.** Samsung's zNAND-O shares TSVs and UCIe but targets a different use, and Kioxia is undecided.[^S408][^S409] If each settles on its own command set, base-die and software reuse suffers.

**The wrong first workload.** An independent study concluded that HBF used as a drop-in replacement for SSDs in a KV-cache pool raises latency by 2–5.5x and shortens flash life.[^S407] If early customers test HBF that way, the standard could be judged on its weakest case.

**Competing tiers mature first.** NVIDIA's partners were due to offer CMX-class storage from the second half of 2026, and PCIe 6.0 SSDs are already in mass production.[^S414][^S416] Each makes the incremental value of HBF harder to prove.

**The NAND cycle.** TrendForce expects NAND contract prices to fall from 1Q27.[^S419] Lower prices make HBF cheaper to build but also make plain SSD capacity cheaper, and they reduce the cash suppliers can spend on new formats.

## Implications For The Memory Stack

If HBF succeeds, high-end inference systems gain a tier inside the package that is about ten times larger than HBM. The likely split would put weights and experts in HBF, active state in HBM, evicted context in a pod-level flash pool and everything else on SSDs and hard drives. NAND suppliers would then sell some of their output as a co-designed memory component instead of a drive.

If HBF stalls, the demand does not vanish. It moves to high-IOPS SSDs, context-memory storage, CXL expansion and larger HBM stacks. NAND suppliers still gain volume, but the value goes to drives and controllers, and packaging vendors gain less. This is why the investment case for AI storage should not rest on HBF. The nearer-term tier is covered in [04-ai-storage-kv-cache-essd.md](04-ai-storage-kv-cache-essd.md).

For semicap, a package-local HBF ramp would add TSV, thinning, bonding and test demand on NAND wafers, which today need few of those steps. A drive-only outcome would leave NAND spending concentrated in layer scaling and wafer bonding.

## Watch Items

- **January 2027 specification.** Look for a version number of 1.0, published media-timing classes, compliance tests and new members.
- **Sandisk samples.** Look for the grade, stack height, NAND generation and measured power. Silence through mid-2027 would point to a 2028 sample date.
- **A second supplier.** SK hynix tape-out, or Kioxia or Samsung adopting the OCP interface.
- **An accelerator commitment.** Google is the most plausible first name because it is already in the consortium. An NVIDIA statement in either direction would reset expectations.
- **Independent measurement.** Sustained bandwidth and p99 latency with a write load, at package temperature.
- **Guidance.** Sandisk adding HBF to its long-term model would be the clearest commercial signal, since management has said it will give more detail as adoption and manufacturing readiness become defined.[^S402]

The decisive event is still a named inference system with HBF on board and a published workload result. As of late December 2026 the industry has the document and is waiting for the part.

## Sources

[^S005]: Kioxia and SanDisk start shipping BiCS9 3D NAND samples, Tom's Hardware, published 2025-07-27, https://www.tomshardware.com/pc-components/storage/kioxia-and-sandisk-start-shipping-bics9-3d-nand-samples-hybrid-design-combining-112-layer-bics5-with-modern-cba-and-ddr6-0-interface-for-higher-performance-and-cost-efficiency
[^S047]: Kioxia's new 5TB, 64 GB/s flash module puts NAND toward the memory bus for AI GPUs, Tom's Hardware, published 2025-08-23, https://www.tomshardware.com/pc-components/gpus/kioxias-new-5tb-64-gb-s-flash-module-puts-nand-toward-the-memory-bus-for-ai-gpus-hbf-prototype-adopts-familiar-ssd-form-factor
[^S098]: SK hynix and SanDisk announce High Bandwidth Flash standard for inference AI servers, Tom's Hardware, published 2026-02, exact day not captured in accessed search result, https://www.tomshardware.com/pc-components/ssds/sk-hynix-and-sandisk-announce-new-high-bandwidth-flash-speedy-hbf-standard-is-targeted-at-inference-ai-servers
[^S099]: SanDisk and SK hynix to standardize High Bandwidth Flash memory, Tom's Hardware, published 2025-08-07, https://www.tomshardware.com/tech-industry/sandisk-and-sk-hynix-join-forces-to-standardize-high-bandwidth-flash-memory-a-nand-based-alternative-to-hbm-for-ai-gpus-move-could-enable-8-16x-higher-capacity-compared-to-dram
[^S102]: SanDisk adds David Patterson and Raja Koduri to HBF Technical Advisory Board, TechRadar, published 2025-07, exact day not captured in accessed search result, https://www.techradar.com/pro/sandisk-high-bandwidth-flash-gets-serious-as-david-patterson-and-raja-koduri-join-technical-advisory-board
[^S103]: Ex-Intel and AMD chief architect Raja Koduri joins SanDisk to standardize HBF, Tom's Hardware, published 2025-07-25, https://www.tomshardware.com/tech-industry/artificial-intelligence/ex-intel-and-amd-chief-architect-raja-koduri-joins-sandisk-to-standardize-potentially-massive-4tb-of-vram-on-ai-cards
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
[^S400]: Sandisk and SK hynix Advance Global Standardization of High Bandwidth Flash with Release of First OCP Technical Specification, Sandisk, published 2026-08-03, https://www.sandisk.com/company/newsroom/press-releases/2026/2026-08-03-Sandisk-and-sk-hynix-advance-global-standardization-of-hbf
[^S401]: High Bandwidth Flash workstream page, Open Compute Project, published 2026-08-31, https://www.opencompute.org/projects/semi-private-workstreams/high-bandwidth-flash/
[^S402]: SanDisk (SNDK) Q1 2027 Earnings Call Transcript, The Motley Fool, published 2026-10-30, https://www.fool.com/earnings/call-transcripts/2026/10/30/sandisk-sndk-q1-2027-earnings-call-transcript/
[^S403]: Sandisk Reportedly Tapes Out First HBF Product, Targets 2027 Samples and 2028 Production, TrendForce News, published 2026-08-14, https://www.trendforce.com/news/2026/08/14/news-sandisk-reportedly-tapes-out-first-hbf-product-targets-2027-samples-and-2028-production/
[^S405]: SK hynix to publish new HBF specification in January and expand cooperation with Google (in Korean), iNews24, published 2026-12-02, https://www.inews24.com/view/2033187
[^S406]: A Discrete-Event Simulation Framework for High-Bandwidth Flash, arXiv, published 2026-12-03, https://arxiv.org/abs/2612.04793
[^S407]: HBF Sucks? A Full-Stack Characterization of High-Bandwidth Flash for KV-Centric LLM Serving, arXiv, published 2026-08-12 (v5 2026-12-06), https://arxiv.org/abs/2608.11668
[^S408]: Samsung Debuts New 3D HBM, Flash Memory Technologies, Mark LaPedus, published 2026-08-04, https://marklapedus.substack.com/p/samsung-debuts-new-3d-hbm-flash-memory
[^S409]: Kioxia eyes GPU memory stack with high-bandwidth flash push, Blocks & Files, published 2026-03-20, https://www.blocksandfiles.com/flash/2026/03/20/kioxia-eyes-gpu-memory-stack-with-high-bandwidth-flash-push/5210520
[^S410]: New HBF spec outlines tech that can give GPUs terabytes of extra memory, Tom's Hardware, published 2026-08-04, https://www.tomshardware.com/pc-components/ssds/sandisk-and-sk-hynix-unveil-hbf-spec-up-to-16-hi-nand-stacks-3-tb-s-bandwidth-ucie
[^S412]: The CXL state of play in 2026, Tom's Hardware, published 2026-12-15, https://www.tomshardware.com/pc-components/dram/the-cxl-state-of-play-in-2026-ddr4-returns-to-servers-no-certified-switches-yet-and-memory-pooling-limited-to-one-confirmed-deployment
[^S413]: Introducing NVIDIA BlueField-4-Powered CMX Context Memory Storage Platform for the Next Frontier of AI, NVIDIA Technical Blog, published 2026-03-16, https://developer.nvidia.com/blog/introducing-nvidia-bluefield-4-powered-inference-context-memory-storage-platform-for-the-next-frontier-of-ai/
[^S414]: NVIDIA Launches BlueField-4 STX Storage Architecture With Broad Industry Adoption, NVIDIA Newsroom, published 2026-03-16, https://nvidianews.nvidia.com/news/nvidia-launches-bluefield-4-stx-storage-architecture-with-broad-industry-adoption
[^S416]: Enterprise SSD roadmaps examined: 245TB drives shipping now, 512TB dated for 2027, and the race to 100 million IOPS rests on PCIe 7.0, Tom's Hardware, published 2026-12-04, https://www.tomshardware.com/pc-components/ssds/enterprise-ssd-roadmaps-examined-245tb-drives-shipping-now-512tb-dated-for-2027-and-the-race-to-100-million-iops-rests-on-pcie-7-0
[^S419]: NAND Flash Prices Set to Decline in 2027 as Chinese CSP Order Cuts Outweigh North American Demand Growth, TrendForce, published 2026-11-19, https://www.trendforce.com/presscenter/news/20261119-13314.html
[^S427]: Sandisk Details Growth Strategy and Long-Term Financial Model at 2026 Investor Day, Sandisk, published 2026-08-13, https://www.sandisk.com/company/newsroom/press-releases/2026/2026-08-13-sandisk-investor-day-2026
