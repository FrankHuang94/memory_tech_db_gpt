# HBM 代际：从 HBM1 到 HBM5

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../03-hbm-deep-dive/02-hbm-generations.md)

## 核心要点

- HBM4 已成为出货主力。SK 海力士预计，其 HBM4 的位元出货量和营收都将在 2026 年第四季度超过 HBM3E；2026 年第三季度，HBM4 占三星 HBM 销售额的 60%；美光预计 2027 年初实现交叉。[^S269][^S346][^S271]
- HBM4E 沿用 HBM4 的 2,048 位接口，提高速率和裸片密度。厂商产品单引脚速率为 14–16 Gb/s，采用 32 Gb 裸片；SK 海力士于 2026 年 12 月 27 日宣布量产 32 GB 的 8 层版本。[^S344][^S282]
- 堆叠高度不再逐代单向增加。首款投产的 HBM4E 是 8 层产品，因为供应不足的客户宁愿要更多堆叠，也不要更高的堆叠。[^S282][^S345]
- SPHBM4 已是正式标准，编号 JESD330-4，发布日期为 2026 年 7 月 13 日。它与 HBM4 使用相同的 DRAM 裸片，采用 512 个数据信号和 4:1 串行化，使堆叠可以安装在有机基板上。[^S283]
- 截至 2026 年 12 月下旬，JEDEC 尚未发布 HBM5 标准。三星的目标是性能达到 HBM4E 的两倍；接口位宽、引脚速率和最终的堆叠带宽都未确定。[^S359]

高带宽内存（HBM）各代的差异体现在接口位宽、单引脚速率、通道数、堆叠高度、基底裸片功能、散热设计和客户认证上。JEDEC 发布的正式标准依次是 JESD235（HBM1，2013 年 10 月）、JESD235A（HBM2，2016 年 1 月）、JESD238（HBM3，2022 年 1 月）和 JESD270-4（HBM4，2025 年 4 月）。[^S048][^S343][^S341][^S340]HBM2E、HBM3E 和 HBM4E 介于这些标准之间，是运行速率高于已发布基线的商业扩展版。因此，下文把厂商速率与 JEDEC 基线分开列示。

```mermaid
timeline
    title HBM 代际时间线
    2013 年 : JEDEC 以 JESD235 发布 HBM
    2015 年 : AMD Fiji 把 HBM 带入出货的 GPU
    2016 年 : JESD235A 把 HBM2 提升到 256 GB/s 和 8 GB
    2018 年 : JESD235B 把上限提高到 307 GB/s 和 24 GB
    2020 年 : HBM2E 量产，460 GB/s
    2022 年 : JESD238 发布 HBM3，819 GB/s
    2024 年 : HBM3E 面向 AI 加速器放量
    2025 年 : JESD270-4 发布 HBM4，2,048 位接口
    2026 年 : HBM4 批量出货 : SPHBM4 以 JESD330-4 发布 : HBM4E 先送样，随后 8 层产品量产
    2027 年 : 三家供应商均指引 HBM4E 放量
    2028 年 : 三星和 SK 海力士所示 HBM5 最早量产时间
```

## 历代规格对照表

有 JEDEC 发布稿的，正式数值以其为准。商业数值是厂商对出货或送样产品的说法。设计工作仍应以 JEDEC 文件为准。

| 代际 | 标准与时间 | 接口与通道 | JEDEC 单引脚基线 | 商业引脚速率 | 堆叠容量 | 堆叠带宽 | 商业意义 |
|---|---|---|---:|---:|---|---:|---|
| HBM1 | JESD235，2013 年 10 月；2015 年 AMD Fiji 首次用于出货的 GPU。[^S048] | 1,024 位；8 × 128 位。[^S048] | 1.0 Gb/s。[^S048] | 1.0 Gb/s。[^S048] | 最高 4 GB。[^S048] | 128 GB/s。[^S048] | 证明了中介层上的硅通孔（TSV）堆叠 DRAM 可行；容量太小，无法满足后来的 AI 用途。 |
| HBM2 | JESD235A，2016 年 1 月 12 日。[^S343] | 1,024 位；8 个通道；新增伪通道。[^S343] | 2.0 Gb/s，按 1,024 位折合 256 GB/s。[^S343] | 2.0–2.4 Gb/s。[^S048][^S343] | 1–8 GB，最高 8 层。[^S343] | 256 GB/s。[^S343] | 把 HBM 带入 HPC GPU。 |
| HBM2 更新版 | JESD235B，2018 年 12 月 17 日。[^S342] | 1,024 位；8 个通道。[^S342] | 2.4 Gb/s。[^S342] | 见 HBM2E。 | 1–24 GB，最高 12 层。[^S342] | 307 GB/s。[^S342] | 把 12 层堆叠和 16 Gb 层纳入标准。 |
| HBM2E | 商业扩展版，2019–2020 年。[^S048] | 1,024 位。[^S048] | 无此名称的基线。 | 最高 3.6 Gb/s。[^S048] | 最高 24 GB。[^S048] | 约 461 GB/s。[^S048] | HBM3 之前 AI 与 HPC 加速器的过渡产品。 |
| HBM3 | JESD238，2022 年 1 月 27 日。[^S341] | 1,024 位；16 个通道，32 个伪通道。[^S341] | 6.4 Gb/s。[^S341] | 6.4 Gb/s。[^S341] | 标准范围 4–64 GB；首批器件采用 16 Gb 层。[^S341] | 819 GB/s。[^S341] | Hopper 时代 AI 加速器的内存层级。 |
| HBM3E | 商业扩展版；2024 年起放量。[^S048] | HBM3 级别，1,024 位。 | 无此名称的基线。 | 最高 9.6 Gb/s（三星）。[^S152] | 24 GB 8 层和 36 GB 12 层。[^S161] | >1.2 TB/s（美光）。[^S161] | 2024–2026 年的出货主力；2027 年 Google TPU 项目仍有需求。[^S295] |
| HBM4 | JESD270-4，2025 年 4 月 16 日；2026 年 2 月起商业出货。[^S340][^S152] | 2,048 位；32 个通道，64 个伪通道。[^S340] | 8 Gb/s。[^S340] | 三星 11.7 Gb/s，最高 13；美光 >11 Gb/s。[^S152][^S159] | 标准支持 4 至 16 层、24/32 Gb 裸片，最高 64 GB；批量产品为 36 GB 12 层。[^S340][^S159] | JEDEC 2 TB/s；美光 >2.8 TB/s；三星最高 3.3 TB/s。[^S340][^S159][^S152] | 接口位宽翻倍，基底裸片成为逻辑产品。 |
| HBM4E | 厂商扩展版；2026 年 5–12 月送样；2026 年 12 月 27 日首次宣布量产。[^S344][^S282][^S271] | 2,048 位，HBM4 级别。 | 未发布独立标准；据报道官方速率约为 12 GT/s。[^S359] | SK 海力士 >16；三星 14，可扩展至 16；美光最高 16 Gb/s。[^S282][^S344][^S271] | 32 Gb 裸片：32 GB 8 层、48 GB 12 层；三星规划 64 GB 16 层。[^S282][^S344] | 三星最高 3.6 TB/s；按 16 Gb/s 计算约 4.1 TB/s。[^S344] | 标准版与定制版分化；基底裸片的选择具有战略意义。 |
| SPHBM4 | JESD330-4，2026 年 7 月 13 日。[^S283] | 512 个数据信号，4:1 串行化。[^S283] | 总吞吐量与 HBM4 相同。[^S283] | 所查资料中未见产品公布。 | DRAM 层与每堆叠容量均与 HBM4 相同。[^S283] | HBM4 级别。[^S283] | 有机基板分支，通道更长，每个封装可容纳更多堆叠。 |
| HBM5 | 开发中；尚无已发布标准。[^S359] | 未定；4,096 位仅见于路线图和分析师推断。[^S359][^S062] | 未公布。 | 未公布。 | 未公布。 | 三星目标为 HBM4E 性能的 2 倍。[^S359] | 讨论焦点是散热设计和先进节点基底裸片；预计 2028 年前不会量产。[^S062] |

常被归到 2016 年 1 月 HBM2 标准名下的 2.4 Gb/s 和 307 GB/s，实际属于 2018 年 12 月的修订版；2016 年的文件规定的是 256 GB/s 和 8 GB。[^S343][^S342]

## HBM1：验证封装概念

HBM1 的意义在于证明了 TSV 堆叠 DRAM 可以成为商用图形内存，而不只是会议上的演示。公开的 HBM 历史资料称，SK 海力士于 2013 年制造出首个基于 TSV 技术的 HBM 模组，JEDEC 于 2013 年 10 月采纳 HBM，2015 年的 AMD Fiji GPU 是首批采用 HBM 的出货器件。[^S048]因此，AMD 的 Fiji/Radeon R9 Fury X 一代是合适的商业起点：它没有创造今天的 AI HBM 市场，但让系统设计者、板卡厂商、评测者和半导体投资者看到了这一架构。

局限同样重要。公开表格中，HBM1 每个堆叠 4 GB、128 GB/s，在当时令人印象深刻，但与后来加速器的需求相比很小。[^S048]四个 HBM1 堆叠的带宽远远超过 GDDR5，总容量却仍然紧张。这一约束决定了早期定位：HBM 对带宽受限的图形负载有吸引力，但由于封装成本、中介层复杂度和容量有限压缩了经济空间，它没有立即成为所有高端 GPU 的默认选择。

HBM1 还确立了此后反复出现的规律。一代内存不会仅仅因为更快就被接受。它必须能以堆叠形式制造，能在逻辑裸片旁边布线，能在保证良率的前提下测试，能在封装内散热，并能以足够数量交付以支持平台发布。因此，HBM 的长期重要性更多体现在架构上，而不是第一代的出货量上。HBM1 展示了未来的方向：内存带宽将进入封装内部。

## HBM2：从新奇技术到 HPC 内存层级

HBM2 把 HBM 概念推广为更广泛的高性能内存层级。JEDEC 于 2016 年 1 月 12 日发布 JESD235A，单器件最高 8 GB、256 GB/s，并引入伪通道架构以提高有效带宽。[^S343]两个关键维度都有改善：带宽更高，容量更大。HBM2 仍要与更便宜、更简单的 GDDR 方案竞争，但对 HPC GPU、专业加速器、网络芯片和其他高带宽器件来说，它已经更具可行性。

这次换代也是供应链信号。从 HBM1 过渡到 HBM2，需要更高的 TSV 良率、更好的堆叠组装、更合理的中介层经济性，以及更坚定的客户承诺。这些改进的累积很慢。常规 DRAM 换代可以依托庞大的通用产品出货量，HBM 出货量则依赖数量较少的复杂平台。客户群较窄推高了单位成本，但也让存储厂商能在封装认证和路线图协同上与客户深入合作。

HBM2 的商业经验是，只有带宽还不够。单堆叠容量决定加速器能否容纳更大的工作集，封装经济性决定 OEM 能否承受成本。此后每一代都重复这一模式：HBM 始终要在带宽、容量和集成成本三者之间权衡。

## HBM2E：增强型过渡产品

HBM2E 是正式代际之间第一个带“E”的过渡产品。JEDEC 2018 年 12 月的修订版 JESD235B，把上限提高到 2.4 Gb/s、307 GB/s 和 24 GB，并支持 12 层堆叠。[^S342]随后厂商超越了这一标准：三星的 Flashbolt 和 SK 海力士 2019 年披露的 HBM2E，每个堆叠带宽在 410–460 GB/s 级别，单引脚速率最高 3.6 Gb/s。[^S048]

这种过渡性质对投资分析很重要。带“E”的代际，让厂商在客户等待下一次较大的 JEDEC 升级期间，把工艺、封装和分档方面的改进转化为收入。就 HBM2E 而言，这意味着更多可用容量，而客户不必立即转向 HBM3 平台。对加速器设计者来说，它降低了被夹在两代之间的风险：可以提升内存子系统性能，同时继续使用熟悉的控制器和封装设计。

HBM2E 也预示了 AI 时代的采购格局。如果客户可以先用增强版推出产品，再迁移到下一个正式代际，供应链就必须同时承担重叠的器件、测试流程、封装设计和认证批次。当类似 CoWoS 的产能、TSV 堆叠和高速测试受限时，这种重叠的成本很高。厂商与客户往往签订多年路线图，而不把 HBM 当作现货器件采购，这是原因之一。

## HBM3：通道化与 AI 服务器需求拉动

HBM3 是第一代与现代 AI 加速器拐点重合的 HBM。JEDEC 于 2022 年 1 月 27 日发布 JESD238，单引脚速率和独立通道数都比 HBM2 翻倍：6.4 Gb/s，16 个通道且每通道含两个伪通道，单器件 819 GB/s。[^S341]它还新增基于符号的片上纠错码（ECC）和实时错误报告，这对大型 AI 集群的可靠性要求很重要。[^S341]通道变化之所以重要，是因为只有内存系统能够利用并行性，原始位宽才有用。通道越多，调度机会越多，加速器也越容易把流量分散到相互独立的资源上。

英伟达（NVIDIA）Hopper 时代的系统放大了 HBM3 的商业意义。公开的 HBM 综述资料称，SK 海力士为 NVIDIA H100 开始量产 HBM3，采用 HBM3 的 H100 配置总内存带宽达到每秒数 TB。[^S048]无论某款加速器启用五个还是六个 HBM 位置，系统层面的结论都很清楚：HBM 不再是小众的图形功能，它已成为使昂贵的张量引擎保持利用率的内存层级。

HBM3 也暴露出更难的软件问题。围绕 HBM 的 FPGA 和加速器研究经常表明，要达到峰值带宽，必须针对通道精心设计。2022 年一篇关于基于 HBM 的 FPGA 排序的 arXiv 论文，介绍了如何使用 32 个 HBM 通道和针对 HBM 的优化，同时指出充分利用片外 HBM 带宽并不容易，因为算法和片上资源的扩展可能成为限制因素。[^S063]这一观察同样适用于 GPU 和 AI ASIC。HBM 提供物理带宽，而有多少能转化为有效吞吐量，取决于编译器、计算核函数、缓存、DMA 引擎和集合通信库。

## HBM3E：AI 主力产品

HBM3E 成为生成式 AI 建设的主力产品，因为它提供了超大规模加速器当时最急需的两样东西：更高的单堆叠带宽和更大的单封装容量。厂商从 2023 年开始披露产品，2024 年放量。[^S048]美光的 24 GB 8 层和 36 GB 12 层产品，每个堆叠带宽超过 1.2 TB/s；三星给出的 HBM3E 最高引脚速率为 9.6 Gb/s。[^S161][^S152]行业由此从不足 1 TB/s 的 HBM3 堆叠进入 1.0–1.2 TB/s 级别。

24 GB、36 GB 和 48 GB 的容量之所以受到关注，是因为 AI 需求并非只受带宽限制。更大的模型、更长的上下文窗口、更大的批次，以及推理键值缓存的增长，都在推高容量需求。即使加速器有足够的算力和瞬时带宽，如果装不下目标负载所需的模型状态、激活值、优化器状态或推理缓存，经济吸引力仍会下降。因此，早在 HBM4 到来之前，HBM3E 就已改善了平台经济性。HBM4 放量后它也没有消失：TrendForce 预计，2027 年 Google 的定制加速器将使三星和 SK 海力士的 HBM3E 出货继续增长。[^S295]

HBM3E 还成为 HBM4 能效宣传的比较基准。美光把 36 GB 12 层 HBM4 与自家 HBM3E 对比，宣称带宽为其 2.3 倍，能效提高 20% 以上。[^S159]三星宣称其 HBM4 能效比 HBM3E 提高 40%。[^S152]这些说法只适用于各自厂商，但也印证了 HBM3E 的角色：下一代 AI 内存必须超越的基线。

## HBM4：更宽的接口、逻辑基底裸片与更高的风险收益

HBM4 同时改变了电气接口和基底裸片的角色。JESD270-4 把接口翻倍至 2,048 位，通道数翻倍至 32 个，支持最高 8 Gb/s 和每个堆叠 2 TB/s，允许用 24 Gb 或 32 Gb 裸片堆叠 4 至 16 层，最高 64 GB，并允许厂商选择多档 VDDQ 和 VDDC 电压。[^S340]更宽的接口是最大亮点，也是若干系统问题的根源：加速器必须为每个堆叠提供更多裸片边缘、封装布线和供电资源。

厂商产品远远超过这一基线。SK 海力士于 2025 年 9 月完成 HBM4 开发，速率为 10 GT/s，采用 1b nm DRAM 和 Advanced MR-MUF（批量回流模制底部填充）封装。[^S003]三星于 2026 年 2 月 12 日开始量产并商业出货，速率为 11.7 Gb/s，宣称最高可达 13 Gb/s 和每个堆叠 3.3 TB/s，采用 1c DRAM 和 4nm 逻辑基底裸片。[^S152]美光的批量产品采用 1β DRAM，速率超过 11 Gb/s，带宽超过 2.8 TB/s。[^S159][^S158]2025 年 10 月曾有报道把美光 HBM4 与 1γ DRAM 联系起来，但该公司自己的说明已推翻这一说法；1γ 要到 HBM4E 才采用。[^S158][^S271]

平台要求最终低于这些标称速率。英伟达把 Vera Rubin 的单 GPU HBM4 带宽从 22 TB/s 下调到 19.2 TB/s，按八个 36 GB 堆叠计算，单引脚约为 9.4 Gb/s。[^S351]这一调整使三家供应商的产品都更容易通过认证，也提醒我们，厂商的最高速率档位与客户采购的规格是两个不同的数字。

市场在 2026 年下半年发生转变。SK 海力士从第三季度开始全面出货 HBM4，并预计第四季度 HBM4 的出货量和营收都将超过 HBM3E。[^S269]2026 年第三季度，三星的 HBM4 销售额环比增至三倍以上。[^S346]48 GB 的 16 层版本已经存在，美光处于送样阶段，SK 海力士处于客户认证阶段，但主流批量产品仍是 12 层。[^S159][^S336]

## HBM4E：更高速率、更高密度裸片与更矮的堆叠

HBM4E 扩展了 HBM4，但不改变 2,048 位接口。DRAM 裸片从 24 Gb 提高到 32 Gb，每层容量增加三分之一；厂商的引脚速率提高到 14–16 Gb/s。[^S271][^S344][^S282]三家供应商的进度不同。三星于 2026 年 5 月对 48 GB 的 12 层产品送样。[^S344]SK 海力士于 6 月对 12 层版本送样，12 月开始量产 32 GB 的 8 层版本，宣称能效比 HBM4 提高 20% 以上。[^S282]美光在 12 月发布财报时已向多家客户送样。[^S271]

HBM4E 有两点不同于此前带“E”的代际。第一是堆叠高度回落。8 层 HBM4E 堆叠的带宽与 12 层相同，裸片用量少三分之一；由于每颗裸片密度更高，容量接近 12 层 HBM4。TrendForce 预计，2027 年 8 层产品将成为许多 GPU 和 ASIC 厂商的优先选项。[^S351]第二是标准版与定制版分化。英伟达的 NVHBM、据报道由三星开发的客户专属设计，以及美光的定制项目，都从这一代开始。[^S298][^S365][^S271]供应逻辑、基底裸片采购、定价，以及 Rubin Ultra 内存配置这一悬而未决的问题，见 [HBM4E、定制 HBM 与基底裸片](06-hbm4e-custom-hbm-base-die.md)。

就代际分析而言，关键在于“HBM4E”不再对应单一产品。买家可以选择 8 层或 12 层、标准或定制基底裸片，以及约 12 至 16 Gb/s 之间的任一认证速率。比较时必须同时说明这三项属性。

## SPHBM4：有机基板分支

标准封装 HBM4（SPHBM4）现已成为正式标准。JEDEC 于 2026 年 7 月 13 日发布 JESD330-4。它保留 HBM4 的 DRAM 层和每堆叠容量，更换基底裸片，把接口从 2,048 个数据信号缩减到 512 个，并通过 4:1 串行化达到相同的总吞吐量。[^S283]信号更少、速率更高，就可以采用有机基板所需的较宽凸块间距；JEDEC 还强调支持更长的通道，因此处理器周围可以放置更多堆叠，从而提高总容量。[^S283]

SPHBM4 解决的是 HBM 普及后带来的物理问题。2,048 位的堆叠接口会占用裸片边缘、中介层面积和先进封装产能。如果设计能接受串行化开销，就可以付出一定的能耗和延迟代价，换取更便宜的基板和更大的容量。它仍要承担 TSV 堆叠和 HBM 级 DRAM 的成本，因此既不能缓解 DRAM 晶圆短缺，也无法在成本上与 GDDR 竞争。

标准发布消除了 2025 年 12 月首次报道这项工作时存在的规格风险。[^S060]剩下的问题是采用情况：截至 2026 年 12 月下旬，所查公开资料中尚无已出货的 SPHBM4 产品。可能的用户是需要 HBM 级带宽、但拿不到大尺寸硅中介层或认为其成本不合理的推理 ASIC 和网络器件。

## HBM5：规格之前，先有目标与散热架构

HBM5 仍是开发项目。三星在 2026 年 9 月的一场行业活动上表示，目标是把 HBM4E 的性能提高一倍，并把每瓦性能提高 20%。由于再次把引脚速率翻倍会很困难，Tom's Hardware 将其解读为接口可能加宽，同时强调 4,096 位总线连半官方的确认都没有。[^S359]KAIST 的路线图此前预测 4,096 位、约 4 TB/s 和每个堆叠约 100 W。[^S062]带宽预测取决于起点：以三星自家 3.6 TB/s 的 HBM4E 数据翻倍，每个堆叠将超过 7 TB/s；Tom's Hardware 则从较低的标准速率出发，得出约 4 TB/s。[^S344][^S359]厂商宣称的 HBM4E 带宽已经接近 KAIST 的数字，所以该路线图的主要价值在于对功耗的警示。

供应商已披露的工作集中在散热、基底裸片和 DRAM 节点上：

- **三星**在 Computex 2026 上展示了 HBM5 模型，采用已在 HBM4E 上验证的 Heat Path Block 结构，以及自家代工厂制造的 2nm 基底裸片。[^S062]
- **SK 海力士**于 2026 年 5 月推出 iHBM，在裸片间 PHY 周围布置冷却元件，宣称热阻降低 30% 以上。[^S061]该公司 8 月表示，iHBM 无法加装到已进入设计阶段的代际，混合键合也赶不上 HBM4E，因此两项技术最早都要到 HBM5 才可能采用。[^S336]
- **美光**正在用 1δ DRAM 开发 HBM5，并已与一家未具名的大客户签下首个定制 HBM5 项目。该公司预计，同样位元数下，HBM5 所需晶圆超过标准 DRAM 的 5 倍，HBM4E 约为 4 倍。[^S271]

三星和 SK 海力士都预计 HBM5 不会在 2028 年前量产。[^S062]封装高度也是这项决策的一部分。JEDEC 已为 HBM4 把上限从 720 µm 提高到 775 µm，目前正在讨论为 20 层堆叠进一步提高到 825–900 µm。[^S336]在标准发布之前，散热架构、基底裸片节点、厚度和定制设计订单，都比任何单一带宽预测更有参考价值。

```mermaid
flowchart LR
    HBM3E["HBM3E<br/>1,024 位，1.2 TB/s 级"] --> HBM4["HBM4，JESD270-4<br/>2,048 位，2.0 至 3.3 TB/s"]
    HBM4 --> SPHBM4["SPHBM4，JESD330-4<br/>512 个信号，有机基板"]
    HBM4 --> STD["标准 HBM4E<br/>32 Gb 裸片，14 至 16 Gb/s"]
    HBM4 --> CUS["定制 HBM4E<br/>控制器在基底裸片内，NVHBM"]
    STD --> HBM5["HBM5<br/>开发中，尚无已发布标准"]
    CUS --> HBM5
    HBM5 --> V["内存堆叠在处理器上<br/>zHBM、vHBM 概念"]
```

## 如何正确解读代际对照表

最常见的错误，是把各代 HBM 仅仅当作带宽数字来比较。这会漏掉五个商业约束。第一，单堆叠容量可能主导模型能否装下以及推理经济性。HBM1 每个堆叠 128 GB/s 的带宽很重要，但 4 GB 的堆叠容量限制了用途；HBM3E 的兴起，部分原因在于 24 GB 和 36 GB 堆叠提高了模型和批次的灵活性。[^S048][^S161]2026 年转向 8 层则是相反的例子：客户放弃部分单堆叠容量，换取更多堆叠。[^S345]第二，封装集成可能决定量产时间。JEDEC 标准不会自动带来中介层产能、已知良品裸片测试产能或高良率的堆叠组装。

第三，功耗和散热可能抵消理论带宽。HBM4 厂商宣称的单堆叠带宽令人印象深刻，但三星和 SK 海力士 2026 年披露 HBM5 时，重点放在裸片间（D2D）PHY 的散热上，因为大量数据移动会使热量集中在内存与处理器的接口附近。[^S061][^S062]第四，软件利用率很重要。HBM 的通道数和存储库结构要求针对负载调度；前述基于 HBM 的 FPGA 排序论文提醒我们，算法必须为利用通道而设计，仅仅接上高带宽器件是不够的。[^S063]

第五，在短缺时期，每 Gb 价格不再随产品成熟而下降。TrendForce 给出的 HBM4 价格为 2026 年 2.05 美元/Gb、2027 年 3.00–5.50 美元/Gb，HBM4E 则高于 5 美元/Gb。[^S297]

因此，买家选择哪一代取决于具体负载。训练稠密 Transformer 模型，可能优先考虑多个堆叠的总带宽和总容量。推理在批次大小受限时，可能优先考虑容量、每瓦带宽和词元生成时间。网络 ASIC 可能优先考虑确定性吞吐量和数据包缓冲行为。FPGA 加速器可能优先考虑通道划分和内存访问的规则性。同一代 HBM 是有吸引力还是不经济，取决于系统能否让接口保持忙碌。

## 对商业周期的影响

HBM 换代尤其重要，因为它会造成暂时性短缺。新一代产品通常需要新的 DRAM 裸片、新的堆叠高度选项、新的基底裸片、新的 PHY、新的封装认证、新的热数据和针对客户的验证。即使 DRAM 晶圆工艺已经成熟，封装和测试的学习曲线仍会限制产出。这就是 HBM 供应经常在重要加速器发布前趋紧、存储厂商也总是公开强调已为指名平台做好准备的原因。

2025–2026 年的 HBM4 周期符合这一规律。美光围绕英伟达 Vera Rubin 宣传其量产。[^S159]SK 海力士于 2025 年 9 月完成开发，全面出货则在 2026 年第三季度，相隔约一年。[^S003][^S269]对 HBM4E 也应考虑同样的时间差：2026 年 12 月宣布量产，首先支持的是量产级认证样品，批量出货要看客户 2027 年的产品发布。[^S282][^S347]

换代也会改变份额。HBM4 为三星打开了机会，SK 海力士的 HBM 营收份额从 2025 年第三季度的 56% 降至 2026 年第三季度的 44%，三星则从 23% 升至 35%。[^S277]Counterpoint 把这一变化归因于市场增长和代际转换。[^S277]TrendForce 预计三星将在 2027 年取得 HBM 营收第一。[^S295]领先厂商在某一代的优势，对预测下一代帮助不大。

代际名称告诉读者技术上能做到什么。[HBM 厂商路线图](03-hbm-vendor-roadmaps.md)说明谁能制造、在哪里、何时制造；[HBM 关键技术、专利与 IP](04-hbm-key-tech-patents-ip.md)介绍 TSV、散热和基底裸片的知识产权；[HBM 客户生态](05-hbm-customer-ecosystem.md)介绍消化这些供应的加速器平台；[HBM4E、定制 HBM 与基底裸片](06-hbm4e-custom-hbm-base-die.md)介绍定制 HBM 和基底裸片控制权。

## 来源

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
