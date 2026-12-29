# 存储器与互连标准跟踪

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../11-reference/02-standards-tracker.md)

本章记录哪些规范已经发布，哪些仍是预览，哪些只是厂商自行命名、并无标准对应的产品代际。路线图类文章常把三者混为一谈。JEDEC 正式发布的文件是多家供应商都能遵循的底线；预览内容仍可能变化；而 HBM4E 这类厂商代际，规格取决于供应商与客户的约定。

## 核心要点

- JEDEC 于 2026 年 7 月 13 日发布 SPHBM4，编号 JESD330-4。它沿用 HBM4 的 DRAM 裸片，更换基底裸片，并通过 4:1 串行化把数据信号从 2,048 个减少到 512 个，使堆叠可以安装在有机基板上。[^S283]
- DDR6 目前只是预览，尚非标准。JEDEC 在 2026 年 11 月公布的规划中，RDIMM 起步速率为 12.8 GT/s，数据总线从 64 个 DQ 加宽到 96 个，支持最高 128Gb 的裸片，模组长度缩短至 74 mm。JEDEC 未给出发布日期。[^S605]
- UCIe 4.0 于 2026 年 11 月 12 日发布，新增 UCIe.mem，即计算裸片与内存逻辑裸片之间的封装内链路。它为芯片设计者提供了一条把内存控制器移出计算裸片的开放路线，与英伟达（NVIDIA）NVHBM 的思路相同。[^S607][^S298]
- 高带宽闪存（HBF）已有公开规范：首个版本于 2026 年 8 月 4 日通过开放计算项目（OCP）发布，容量最高 512GB，分三个带宽等级，约 0.4 至 3.0 TB/s，处理器接口采用 UCIe。[^S284]
- SK 海力士已量产 HBM4E，但它仍是厂商代际。在 JEDEC 2026 年的新闻稿列表中未发现 HBM4E 标准，因此本数据库中的 HBM4E 数据均注明出自厂商。[^S282][^S611]

## 如何理解“状态”一栏

| 状态 | 含义 | 如何使用数据 |
|---|---|---|
| 已发布 | 标准组织已发布最终文件 | 视为供应商可以超越的基线 |
| 预览 | 标准组织在批准前公布方向 | 视为可能变化的目标 |
| 厂商代际 | 由供应商命名并销售，无对应标准 | 每个数据都要注明供应商 |
| 联盟规范 | 行业联盟发布的开放规范 | 先确认成员与版本，再判断互操作性 |

```mermaid
timeline
    title 存储器与互连规范，2024 年至 2026 年
    2024 年 : GDDR7（JESD239）
    2025 年 : 4 月 HBM4（JESD270-4） : 6 月 PCIe 7.0 : 7 月 LPDDR6（JESD209-6） : 8 月 UCIe 3.0 : 11 月 CXL 4.0
    2026 年上半年 : 2 月 UFS 5.0 : 4 月 DDR5 MRDIMM 数据缓冲器与 LPDDR6 数据中心预览 : SOCAMM2（JESD328）
    2026 年下半年 : 7 月 SPHBM4（JESD330-4） : 8 月首个 HBF 规范与 NVMe 2.4 : 11 月 UCIe 4.0 与 DDR6 预览
```

## DRAM 标准

| 标准 | 文件 | 2026 年底状态 | 主要参数 | 意义 |
|---|---|---|---|---|
| HBM4 | JESD270-4 | 2025 年 4 月发布 | 2,048 位接口，最高 8 Gb/s，每个堆叠最高 2 TB/s，32 个通道，每通道含两个伪通道[^S340] | 2026 年产品均已超越这一基线；SK 海力士、三星和美光的出货产品都高于 8 Gb/s |
| HBM4E | 未发现 | 厂商代际 | SK 海力士称单引脚超过 16 Gb/s；美光称最高 16 Gb/s[^S282][^S271] | 规格由供应商与加速器客户商定 |
| SPHBM4 | JESD330-4 | 2026 年 7 月发布 | 512 个数据信号，4:1 串行化，有机基板，DRAM 裸片与 HBM4 相同[^S283] | 降低对硅中介层的依赖，并允许更长的通道 |
| LPDDR6 | JESD209-6 | 2025 年 7 月发布 | 每颗裸片两个子通道，各 12 条数据线；支持 32B 与 64B 访问[^S601] | 先在手机中取代 LPDDR5X，随后进入服务器 |
| 面向数据中心的 LPDDR6 | JESD209-6 的扩展 | 2026 年 4 月预览 | 更窄的 x6 子通道模式，灵活的元数据，容量可达 512GB，规划 SOCAMM2 形态[^S603] | 把 LPDDR6 引入 AI 服务器主存 |
| SOCAMM2 | JESD328 | 2026 年发布 | 面向 LPDDR5/5X 的压接式模组，用作数据中心和 AI 服务器主存[^S321] | 使低功耗 DRAM 可更换、可多家采购 |
| DDR5 MRDIMM Gen2 | JESD82-552 缓冲器已发布；模组标准制定中 | 部分发布 | 原始卡目标速率 12,800 MT/s；Gen3 开发中[^S604] | 在 DDR6 到来前延续 DDR5 带宽 |
| DDR6 | 尚无 | 2026 年 11 月预览 | 起步 12.8 GT/s，路线图 14.4 GT/s，96 个 DQ，裸片最高 128Gb，模组 74 mm[^S605] | 下一代服务器与客户端主存；时间未公布 |
| GDDR7 | JESD239 | 已发布 | GDDR7 同步图形 RAM 规范[^S627] | 用于成本和板级集成比封装级带宽更重要的场景 |

从表中可以看出两点。第一，HBM 标准已被自家产品超越：已发布的 HBM4 速率只有供应商 HBM4E 标称值的一半。[^S340][^S282]因此，采购团队应以厂商数据而非 JEDEC 数值作为规格依据，并且不要因为名称相同就高估不同供应商产品的可互换性。第二，低功耗与服务器两条路线正在靠拢。SOCAMM2、LPDDR6 数据中心扩展和 MRDIMM Gen2 都在争夺 AI CPU 旁边的同一批插槽。产品对比见 [LPDDR、GDDR、DDR 与模组系列](../05-other-emerging-memory/05-lpddr-gddr-ddr-module-families.md)。

## 闪存与存储标准

| 标准 | 组织 | 2026 年底状态 | 主要参数 | 意义 |
|---|---|---|---|---|
| HBF 首个规范 | OCP，由闪迪和 SK 海力士主导 | 2026 年 8 月 4 日发布 | 最高 512GB，8 层和 16 层 NAND 堆叠，约 0.4 至 3.0 TB/s 三个等级，UCIe 接口[^S284] | 在 HBM 与 SSD 之间建立新层级；截至 12 月下旬未确认有样品出货 |
| UFS 5.0 | JEDEC JESD220H，配套 UFSHCI 5.0 为 JESD223G | 2026 年 2 月发布 | 顺序传输最高 10.8 GB/s，兼容 UFS 4.x 硬件[^S602] | 决定 2027 年起手机与车载存储的性能上限 |
| NVMe 2.4 | NVM Express | 2026 年 8 月 4 日发布 | 更新基础规范、命令集、传输与管理规范[^S610] | 规定 SSD 如何开放键值缓存与数据放置所需的功能 |

HBF 的细节见 [HBF 标准化](../04-hbf-emerging-tech/02-hbf-standardization.md)；存储层见 [AI 存储与键值缓存](../04-hbf-emerging-tech/04-ai-storage-kv-cache-essd.md)。

## 互连与芯粒标准

| 标准 | 组织 | 2026 年底状态 | 主要参数 | 意义 |
|---|---|---|---|---|
| CXL 4.0 | CXL 联盟 | 2025 年 11 月发布 | PCIe 7.0 物理层，128 GT/s，端口捆绑，原生 x2 宽度，最多四个重定时器[^S608] | 在规范层面把内存池化扩展到跨机架；产品要更晚 |
| PCIe 7.0 | PCI-SIG | 2025 年 6 月发布 | 原始速率 128 GT/s，x16 双向最高 512 GB/s[^S609] | CXL 4.0 与未来 SSD 的物理层 |
| UCIe 3.0 | UCIe 联盟 | 2025 年 8 月 5 日发布 | 64 GT/s，并增强可管理性[^S612] | 目前多数已公布芯粒 IP 的参考版本 |
| UCIe 4.0 | UCIe 联盟 | 2026 年 11 月 12 日发布 | UCIe.mem；按联盟数据，数据效率最高 93.75%，裸片边缘带宽密度约 2.5 TB/s/mm[^S607][^S612] | 连接内存逻辑裸片的标准链路，后端可接 HBM 或 LPDDR |
| UALink 2.0 | UALink 联盟 | 2026 年发布 | 接续 UALink 200G 1.0；新增网内计算、芯粒和可管理性规范[^S613] | 与 NVLink 竞争的开放纵向扩展互连 |

UCIe.mem 与 NVHBM 从不同方向解决同一个约束。NVHBM 由英伟达自行定义，由存储厂商按其设计制造，并通过 NVLink Fusion 提供给合作伙伴。[^S298]UCIe.mem 则把内存逻辑裸片向所有厂商开放。如果开放方案被采用，基底裸片的价值将流向代工厂和 IP 供应商；如果 NVHBM 胜出，英伟达将对存储厂商的部分产品取得更大影响力。参见 [HBM4E、定制 HBM 与基底裸片](../03-hbm-deep-dive/06-hbm4e-custom-hbm-base-die.md)。

## 2027 年待定事项

| 事项 | 当前状态 | 什么会改变判断 |
|---|---|---|
| HBM5 | 供应商已介绍产品与节点；未找到 JEDEC 文件 | JEDEC 正式发布、堆叠高度上限、通道宽度 |
| DDR6 | 仅有预览，未给出日期[^S605] | 正式 JESD 编号与首个服务器平台公布 |
| MRDIMM Gen2 | 2026 年 4 月称模组标准接近完成[^S604] | 正式发布与平台支持 |
| LPDDR6 SOCAMM2 | 属于 2026 年 4 月预览的规划内容[^S603] | 独立 JESD 编号与供应商送样 |
| HBF 后续版本 | 首个规范已公开；联盟成员包括 Google 和 Tenstorrent[^S284] | 样品，以及带 UCIe HBF 端口的主机芯片 |

## 来源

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
