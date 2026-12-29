# Memory And Interconnect Standards Tracker

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

This file records which specifications are published, which are previews, and which are vendor generations with no standard behind them. Roadmap articles often blur the three. A published JEDEC document sets a floor that several suppliers can build to; a preview can still change; a vendor generation such as HBM4E is whatever the supplier and its customer agree.

## Key Takeaways

- JEDEC published SPHBM4 as JESD330-4 on 13 July 2026. It reuses HBM4 DRAM dies, replaces the base die, and cuts data signals from 2,048 to 512 through 4:1 serialization so that the stack can sit on an organic substrate.[^S283]
- DDR6 is a preview, not a standard. JEDEC's November 2026 outline starts RDIMMs at 12.8 GT/s, widens the bus from 64 to 96 DQ, supports dies up to 128Gb and shortens the module to 74 mm. JEDEC gave no publication date.[^S605]
- UCIe 4.0, released 12 November 2026, adds UCIe.mem, an on-package link between a compute die and a memory logic die. It gives chip designers an open route to moving the memory controller off the compute die, the same idea NVIDIA is pursuing with NVHBM.[^S607][^S298]
- High Bandwidth Flash has a public specification: the first version was released through the Open Compute Project on 4 August 2026, with capacity up to 512GB, three bandwidth grades from about 0.4 to 3.0 TB/s, and UCIe as the processor interface.[^S284]
- HBM4E is in mass production at SK hynix, but it remains a supplier generation. No JEDEC HBM4E publication was found in JEDEC's 2026 press-release list, so HBM4E figures in this database are attributed to the vendors.[^S282][^S611]

## How To Read The Status Column

| Status | Meaning | How to use the numbers |
|---|---|---|
| Published | Standards body has released a final document | Treat as a baseline that suppliers may exceed |
| Preview | Standards body has described direction before approval | Treat as targets that can change |
| Vendor generation | Named and sold by suppliers with no matching standard | Attribute each figure to the supplier |
| Consortium specification | Open specification from an industry group | Check membership and versioning before assuming interoperability |

```mermaid
timeline
    title Memory and interconnect specifications, 2024 to 2026
    2024 : GDDR7 (JESD239)
    2025 : HBM4 (JESD270-4) in April : PCIe 7.0 in June : LPDDR6 (JESD209-6) in July : UCIe 3.0 in August : CXL 4.0 in November
    2026 H1 : UFS 5.0 in February : DDR5 MRDIMM data buffer and LPDDR6 data-center preview in April : SOCAMM2 (JESD328)
    2026 H2 : SPHBM4 (JESD330-4) in July : First HBF specification and NVMe 2.4 in August : UCIe 4.0 and DDR6 preview in November
```

## DRAM Standards

| Standard | Document | Status at end-2026 | Headline parameters | Why it matters |
|---|---|---|---|---|
| HBM4 | JESD270-4 | Published April 2025 | Up to 8 Gb/s over a 2,048-bit interface, up to 2 TB/s per stack, 32 channels with two pseudo-channels each[^S340] | Baseline that 2026 products exceed; SK hynix, Samsung and Micron all ship faster than 8 Gb/s |
| HBM4E | None found | Vendor generation | SK hynix states more than 16 Gb/s per pin; Micron up to 16 Gb/s[^S282][^S271] | Specifications are negotiated with accelerator customers |
| SPHBM4 | JESD330-4 | Published July 2026 | 512 data signals, 4:1 serialization, organic substrate, same DRAM dies as HBM4[^S283] | Reduces dependence on silicon interposers and allows longer channels |
| LPDDR6 | JESD209-6 | Published July 2025 | Two sub-channels per die with 12 data lines each; 32B and 64B access[^S601] | Replaces LPDDR5X in phones first, then in servers |
| LPDDR6 for data centers | Extension to JESD209-6 | Preview, April 2026 | Narrower x6 sub-channel mode, flexible metadata, densities to 512GB, SOCAMM2 form factor planned[^S603] | Brings LPDDR6 into AI server main memory |
| SOCAMM2 | JESD328 | Published 2026 | Compression-attached module for LPDDR5/5X, intended for data-center and AI-server main memory[^S321] | Makes low-power DRAM replaceable and multi-sourced |
| DDR5 MRDIMM Gen2 | JESD82-552 buffer published; module standard in progress | Partly published | Raw cards target 12,800 MT/s; Gen3 in development[^S604] | Extends DDR5 bandwidth until DDR6 arrives |
| DDR6 | None yet | Preview, November 2026 | 12.8 GT/s start, 14.4 GT/s roadmap, 96 DQ, dies to 128Gb, 74 mm module[^S605] | Next server and client main memory; timing not announced |
| GDDR7 | JESD239 | Published | Synchronous graphics RAM specification for GDDR7[^S627] | Used where cost and board integration matter more than package-level bandwidth |

Two points follow from the table. First, the HBM baseline has been overtaken by its own products: the published HBM4 rate is half of what suppliers quote for HBM4E.[^S340][^S282] Procurement teams should therefore specify vendor data, not the JEDEC number, and should expect less interchangeability between suppliers than the shared name implies. Second, the low-power and server roadmaps are converging. SOCAMM2, the LPDDR6 data-center extension and MRDIMM Gen2 all compete for the same sockets beside AI CPUs. The product comparison is in [LPDDR, GDDR, DDR and module families](../05-other-emerging-memory/05-lpddr-gddr-ddr-module-families.md).

## Flash And Storage Standards

| Standard | Body | Status at end-2026 | Headline parameters | Why it matters |
|---|---|---|---|---|
| HBF first specification | OCP, led by Sandisk and SK hynix | Released 4 August 2026 | Up to 512GB, 8-high and 16-high NAND stacks, about 0.4 to 3.0 TB/s in three grades, UCIe interface[^S284] | Creates a tier between HBM and SSDs; no confirmed sample shipments by late December |
| UFS 5.0 | JEDEC JESD220H, with UFSHCI 5.0 as JESD223G | Published February 2026 | Sequential transfers up to 10.8 GB/s, compatible with UFS 4.x hardware[^S602] | Sets the ceiling for phone and vehicle storage from 2027 |
| NVMe 2.4 | NVM Express | Released 4 August 2026 | Base, command-set, transport and management updates[^S610] | Governs how SSDs expose features used for key-value cache and placement |

HBF details are in [HBF standardization](../04-hbf-emerging-tech/02-hbf-standardization.md); the storage tier is covered in [AI storage and key-value cache](../04-hbf-emerging-tech/04-ai-storage-kv-cache-essd.md).

## Interconnect And Chiplet Standards

| Standard | Body | Status at end-2026 | Headline parameters | Why it matters |
|---|---|---|---|---|
| CXL 4.0 | CXL Consortium | Released November 2025 | PCIe 7.0 physical layer, 128 GT/s, bundled ports, native x2 width, up to four retimers[^S608] | Extends memory pooling across racks on paper; products follow later |
| PCIe 7.0 | PCI-SIG | Released June 2025 | 128 GT/s raw, up to 512 GB/s bidirectional at x16[^S609] | Physical layer for CXL 4.0 and future SSDs |
| UCIe 3.0 | UCIe Consortium | Released 5 August 2025 | 64 GT/s and added manageability[^S612] | Current reference for most announced chiplet IP |
| UCIe 4.0 | UCIe Consortium | Released 12 November 2026 | UCIe.mem with up to 93.75% data efficiency and about 2.5 TB/s per mm of die edge, by the consortium's figures[^S607][^S612] | Standard link to a memory logic die that can front HBM or LPDDR |
| UALink 2.0 | UALink Consortium | Released 2026 | Follows UALink 200G 1.0; adds in-network compute, chiplet and manageability specifications[^S613] | Open scale-up fabric that competes with NVLink |

UCIe.mem and NVHBM address the same constraint from different directions. NVIDIA defines NVHBM itself, expects memory makers to build to it, and offers it to partners through NVLink Fusion.[^S298] UCIe.mem leaves the memory logic die open to any vendor. If the open version is adopted, value in the base die moves toward foundries and IP suppliers; if NVHBM prevails, NVIDIA gains influence over part of the memory maker's product. See [HBM4E, custom HBM and the base die](../03-hbm-deep-dive/06-hbm4e-custom-hbm-base-die.md).

## Open Items For 2027

| Item | Current position | What would change it |
|---|---|---|
| HBM5 | Suppliers describe products and nodes; no JEDEC document located | JEDEC publication, stack-height limit, channel width |
| DDR6 | Preview with no date[^S605] | Final JESD number and first server platform announcement |
| MRDIMM Gen2 | Module standard described as nearing completion in April 2026[^S604] | Publication and platform support |
| LPDDR6 SOCAMM2 | Planned as part of the April 2026 preview[^S603] | Separate JESD number and supplier samples |
| HBF revision | First specification public; consortium includes Google and Tenstorrent[^S284] | Sample silicon, a host with a UCIe HBF port |

## Sources

[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S283]: New JEDEC SPHBM4 Standard Enables HBM4-Class Bandwidth on Organic Substrates, JEDEC via Business Wire/Yahoo Finance, published 2026-07-13, https://finance.yahoo.com/technology/ai/articles/jedec-sphbm4-standard-enables-hbm4-150000348.html
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S340]: JEDEC and Industry Leaders Collaborate to Release JESD270-4 HBM4 Standard, JEDEC, published 2025-04-16, https://www.jedec.org/news/pressreleases/jedec%C2%AE-and-industry-leaders-collaborate-release-jesd270-4-hbm4-standard-advancing
[^S601]: JEDEC Releases New LPDDR6 Standard to Enhance Mobile and AI Memory Performance, JEDEC via EEJournal, published 2025-07-10, https://www.eejournal.com/industry_news/jedec-releases-new-lpddr6-standard-to-enhance-mobile-and-ai-memory-performance
[^S602]: Updated JEDEC Universal Flash Storage (UFS) and Memory Interface Standards, StorageNewsletter, published 2026-03-30, https://www.storagenewsletter.com/2026/03/30/updated-jedec-universal-flash-storage-ufs-and-memory-interface-standards/
[^S603]: JEDEC Previews LPDDR6 Memory With SOCAMM2 Modules and 512 GB Capacities, Wccftech, published 2026-04-23, https://wccftech.com/jedec-lpddr6-memory-socamm2-modules-512-gb-capacities/
[^S604]: JEDEC Advances DDR5 MRDIMM Ecosystem with New Memory Interface Logic and Expanded MRDIMM Roadmap, StorageNewsletter, published 2026-07-01, https://www.storagenewsletter.com/2026/07/01/jedec-advances-ddr5-mrdimm-ecosystem-with-new-memory-interface-logic-and-expanded-mrdimm-roadmap
[^S605]: JEDEC Previews Next-Generation DDR6 DRAM, JEDEC via Design & Reuse, published 2026-11-18, https://www.design-reuse.com/news/202531462-jedec-previews-next-generation-ddr6-dram-higher-performance-greater-capacity-improved-power-efficiency-and-data-center-class-reliability/
[^S321]: JESD328: LPDDR5/5X Small Outline Compression Attached Memory Module (SOCAMM2) Common Standard, JEDEC, accessed 2026-12-29, no publish date shown on page, https://www.jedec.org/standards-documents/docs/jesd328
[^S607]: UCIe 4.0 intros means to boost chiplet memory bandwidth and power efficiency, SDxCentral, published 2026-12-01, https://www.sdxcentral.com/news/ucie-40-intros-means-to-boost-chiplet-memory-bandwidth-and-power-efficiency/
[^S608]: CXL 4.0 doubles bandwidth and stretches memory pooling to multi-rack setups, Blocks & Files, published 2025-11-24, https://www.blocksandfiles.com/ai-ml/2025/11/24/cxl-40-doubles-bandwidth-and-stretches-memory-pooling-to-multi-rack-setups/1709444
[^S609]: PCIe 7.0 spec finalized with up to 512GB/s speeds, Tom's Hardware, published 2025-06-12, https://www.tomshardware.com/tech-industry/pcie-7-0-spec-finalized-with-up-to-512gb-s-speeds-pci-sig-targets-1tb-s-for-8-0-as-exploration-phase-begins
[^S610]: NVM Express specifications page (NVMe 2.4, released 2026-08-04), NVM Express, accessed 2026-12-29, https://nvmexpress.org/specifications/
[^S611]: JEDEC news and press releases list, JEDEC, accessed 2026-12-29, https://www.jedec.org/news/pressreleases
[^S612]: UCIe Consortium press releases, UCIe Consortium, accessed 2026-12-29, https://www.uciexpress.org/press-releases
[^S613]: UALink Consortium press room, UALink Consortium, accessed 2026-12-29, https://ualinkconsortium.org/news/
[^S627]: JESD239: Graphics Double Data Rate 7 SGRAM Standard (GDDR7), JEDEC document page, accessed 2026-12-29, no publish date shown on page, https://www.jedec.org/standards-documents/docs/jesd239d
