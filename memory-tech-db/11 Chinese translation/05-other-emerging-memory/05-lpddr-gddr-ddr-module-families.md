# LPDDR、GDDR 与 DDR 模组系列

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../05-other-emerging-memory/05-lpddr-gddr-ddr-module-families.md)

## 核心要点

- 低功耗 DRAM（LPDDR）已成为服务器内存。英伟达（NVIDIA）的 Vera CPU 通过可拆卸的 SOCAMM2 模组支持最高 1.5TB LPDDR5X；SK 海力士自 2026 年 4 月起量产 192GB 模组；JEDEC 已将该模组标准发布为 JESD328。[^S322][^S323][^S321]
- 供应已经制约这一市场。TrendForce 于 2026 年 6 月报道，2027 年初的配额仅能满足英伟达估计 LPDRAM 需求的约 60%，英伟达因此把 Vera Rubin 超级芯片的内存减半。[^S324]
- DDR6 仍只是预览。JEDEC 于 2026 年 11 月 18 日公布的纲要显示，带寄存器的内存条（RDIMM）起步速率为 12.8 GT/s，采用 96 位总线，未给出发布日期；SK 海力士与三星的路线图指向 2029–2030 年前后。[^S316][^S036][^S326]
- 多路复用双列内存条（MRDIMM）Gen2 填补了空档。AMD 的 EPYC 9006 支持 12,800 MT/s 模组，每个 16 通道插槽带宽最高 1.6 TB/s，而 DDR5-8000 RDIMM 约为 1.0 TB/s。[^S319]
- GDDR7 已公布的最大 AI 设计被搁置。英伟达 2026 年 3 月表示，已撤下 Rubin CPX，集中资源做 LPU 产品，并会考虑在后续世代采用这一构想。[^S329][^S339]
- 这些系列争用同样的先进 DRAM 晶圆，配额因而跟着利润走：截至 2026 年第四季度，供应商一直优先保障服务器 DRAM，即使终端需求走弱，移动、PC 和图形 DRAM 仍然短缺。[^S310]

## 产品系列为何重要

高带宽内存（HBM）最受关注，但按 TrendForce 对 2027 年的估计，它只占 DRAM 位元的约 13%。[^S297]其余部分以多种形态交到客户手中：DDR 模组用于服务器和 PC，LPDDR 用于手机，并越来越多地用于 AI 主机，图形 DRAM（GDDR）则装在图形处理器旁边。它们都使用相同的单晶体管单电容单元，在先进产品上还共用相同的 1b/1c/1γ 工艺产能。差别在于接口宽度、信号方式、电压、封装和认证路径，正是这些差别决定了哪类客户愿意为同一片晶圆出价最高。

这些系列如今相互重叠。LPDDR 在 CPU 内存上与 RDIMM 竞争，在推理加速器上与 HBM 竞争；GDDR7 争夺的也是这些加速器；多路复用 DIMM 则提供了过去认为只有 DDR6 才能实现的带宽。因此，买家在设计阶段可以在不同系列之间替换，平台一旦确定就不行了：SOCAMM2 插槽与 RDIMM 主板不兼容，GDDR7 则是焊接的。[^S319]

```mermaid
flowchart TB
    W["先进 DRAM 晶圆<br/>1b、1c、1γ"] --> HBM["HBM 堆叠<br/>每位元晶圆面积为 3 倍或以上"]
    W --> DDR["DDR5 裸片"]
    W --> LP["LPDDR5X 与 LPDDR6 裸片"]
    W --> GD["GDDR7 裸片"]
    DDR --> RD["RDIMM 与 3DS RDIMM<br/>侧重每插槽容量"]
    DDR --> MR["MRDIMM Gen1 与 Gen2<br/>侧重每通道带宽"]
    LP --> SO["SOCAMM2 模组<br/>AI 主机 CPU"]
    LP --> SD["焊接式 LPDDR<br/>手机、PC、推理卡"]
    GD --> GPU["图形与工作站 GPU"]
    HBM --> ACC["AI 加速器"]
    SO --> ACC
    RD --> SRV["通用与智能体 AI 服务器"]
    MR --> SRV
```

## 对比表

下表的峰值带宽等于位宽乘以数据速率。系统实际吞吐量更低，取决于通道数、插满程度和控制器。

| 系列 | 接口宽度 | 2026 年底数据速率 | 单件峰值带宽 | 单件容量 | 功耗定位 | 主要用途 | 量产供应商 |
|---|---|---|---|---|---|---|---|
| DDR5 RDIMM | 64 位数据（两个 32 位子通道）另加 ECC[^S016] | 主流 6,400；新平台 8,000；9,200 送样中[^S319][^S330] | 51 / 64 / 74 GB/s | 采用 32Gb 裸片最高 256GB；512GB 送样中[^S320][^S330] | 基准 | 服务器 | 三星、SK 海力士、美光；长鑫存储（CXMT）起步 |
| MRDIMM Gen1 | 连接器相同，两个 rank 多路复用 | 8,800[^S319] | 70 GB/s | 视平台而定 | 高于 RDIMM[^S319] | 部分 Xeon 6 系统 | 英特尔的内存合作伙伴[^S319] |
| MRDIMM Gen2 | 连接器相同，两个 rank 多路复用 | 12,800[^S319] | 102 GB/s | 三星展示最高 128GB[^S320] | 高于 RDIMM[^S319] | EPYC 9006、2027 年 Xeon | 美光、三星、SK 海力士 |
| SOCAMM2（LPDDR5X） | 128 位（由 Vera 通道数推算） | 7,500–9,600[^S323] | 120–154 GB/s | 192GB 已量产；256GB 已送样[^S322][^S311] | 约为 RDIMM 功耗的三分之一（美光宣称）[^S311] | AI 主机 CPU | SK 海力士、三星、美光 |
| LPDDR6 | 每颗裸片两个 12 位子通道[^S317] | 产品为 10,667–12,800；标准上限 14,400[^S001][^S326] | 每个 24 位裸片接口原始带宽 32–43 GB/s | 16GB 手机封装[^S326] | 优于 LPDDR5X 20–21%（SK 海力士、三星宣称）[^S147][^S326] | 先手机，后服务器 | 长鑫存储、SK 海力士、三星；美光送样中 |
| GDDR7 | 32 位器件，四个通道[^S327] | 量产 28–32；供应商产品最高 42.5 Gb/s[^S328] | 112–128 GB/s；标准最高 192 GB/s[^S327] | 16Gb 与 24Gb 裸片；标准允许 32Gb[^S327][^S328] | 无同口径数据 | 图形、工作站、部分推理 | 三星、SK 海力士、美光 |
| DDR6（预览） | 96 位[^S316] | 起步 12,800；后续 14,400 及以上[^S316] | 原始带宽约 154 GB/s | 裸片最高 128Gb[^S316] | 优于 DDR5（目标）[^S316] | 先服务器，后客户端 | 无 |
| HBM4（参考） | 2,048 位[^S002] | 标准 8 Gb/s；出货产品 >11 Gb/s[^S002][^S159] | 2.0–2.8+ TB/s[^S002][^S159] | 36GB 已量产；48GB 已送样[^S159] | 同等带宽下每位能耗最低 | AI 加速器 | SK 海力士、三星、美光 |

## DDR5：RDIMM 与多路复用 DIMM

### RDIMM 的速率与密度

DDR5 标准发布已六年，仍没有商用后继产品，供应商正在同时提高其速率和密度。2026 年，随着 AMD 推出 EPYC 9006，服务器领先速率等级从 6,400 MT/s 提高到 8,000 MT/s；其 16 通道平台使用普通 RDIMM，每插槽带宽即可达到约 1.0 TB/s。[^S319]JEDEC 现在将 DDR5 的上限描述为 9.2 GT/s。[^S316]

容量提升得更快。美光在 2026 年年中展示了 3D 堆叠的 256GB RDIMM，采用 32Gb 裸片，速率 8,000 MT/s。[^S320]SK 海力士于 2025 年 12 月在英特尔 Xeon 6 平台上验证了基于 32Gb 裸片的 256GB RDIMM。[^S337]美光 2026 年 9 月宣布已开始送样 512GB 模组，速率最高 9,200 MT/s，并计划推出 1TB 版本。[^S330][^S331]这些产品具有商业意义，因为高密度模组消耗容量最大的裸片，并享有堆叠封装溢价；不过 TrendForce 观察到，供应商在 2026 年第四季度把产品组合转向较低容量的 RDIMM，以满足运行智能体负载的通用服务器。[^S310]

### MRDIMM

MRDIMM 同时读取两个 rank，通过数据缓冲器合并，主机看到的速率因此是 DRAM 原生速率的两倍。速率为 12,800 MT/s 时，DRAM 本身约以 6,400 MT/s 运行，器件时序仍在成熟速度等级可达到的范围内。[^S319]

两代产品地位不同。按 AMD 的说法，面向部分 Xeon 6 处理器销售的 8,800 MT/s 模组是标准化之前的第一代产品，由英特尔和少数内存合作伙伴提供。Gen2 则是 JEDEC 模组类别，缓冲器和时钟驱动逻辑已标准化，有三家存储供应商。[^S319]JEDEC 于 2026 年 4 月发布了 Gen2 数据缓冲器标准 JESD82-552，称模组标准接近完成，并已启动 Gen3 工作。[^S318]

代价在于成本、功耗和容量。MRDIMM 元件更多，功耗略高于同类 RDIMM，最大容量也更低；三星主推的 Gen2 模组最高 128GB，只有最大堆叠 RDIMM 的一半。[^S319][^S320]AMD 把 RDIMM 定位为默认选择，MRDIMM 用于受带宽限制的高性能计算（HPC）、数据分析和 AI 主机节点。英特尔的同类 16 通道平台 Diamond Rapids 预计 2027 年推出。[^S319][^S320]因此，MRDIMM 的普及应跟随高核心数插槽，而不是整个服务器市场。

## DDR6：已知信息

JEDEC 2026 年 11 月的预览是对 DDR6 的首次官方说明，JEDEC 同时声明，内容反映的是仍可能变化的开发计划。[^S316]对供应商和平台厂商而言，要点如下：

- **带宽。** RDIMM 从 12.8 GT/s 起步，路线图达到 14.4 GT/s 及以上，数据总线从 64 个 DQ 加宽到 96 个。JEDEC 的目标是推出时带宽提高 50% 以上。[^S316]
- **密度。** 支持最高 128Gb 的裸片，并针对封装内堆叠做了优化。[^S316]
- **形态。** 模组长度从 133mm 缩短到 74mm，因此 DDR6 需要新的插槽和主板。可做成 RDIMM、UDIMM 和 CAMM 版本。[^S316]
- **可靠性与功耗。** 规划包括可选的系统 ECC 方案、数量翻倍的存储库、VSS 端接 I/O 以及数据中心低功耗模式。[^S316]

预览没有给出发布日期。[^S316]SK 海力士 2025 年的路线图把 DDR6 放在 2029–2030 年；三星 2026 年 12 月表示，预计通用 DRAM 到 2030 年将转向 DDR6 和 LPDDR7。[^S036][^S326]美光已将 DDR6 产品与 1δ 节点挂钩，该节点将于 2027 年下半年放量。[^S331]凡是假设 2028 年之前就有 DDR6 收入的预测，背后都没有标准、平台或供应商承诺支撑。此外，DDR6 的起步速率与 MRDIMM Gen2 相同，首批 DDR6 系统必须靠总线宽度、密度和功耗来证明更换平台是值得的。

## LPDDR5X、SOCAMM2 与 AI 主机

### 从焊接到可更换

LPDDR 是主流系列中每位能耗最低的一种，因为它本为电池供电设备设计，走线短，电源状态管理激进。它在服务器中的弱点是必须焊接，容量固定，维修昂贵。SOCAMM2 用平放在处理器旁边的压接式模组解决了这个问题。JESD328 规定了面向数据中心和 AI 服务器的 LPDDR5 与 LPDDR5X 版本的电气和机械要求；JEDEC 的相应页面未标日期，显示该文件可供下载。[^S321]第一代 SOCAMM 是英伟达的自有设计，标准化之后，其他平台也可以采用这种模组。[^S311]

英伟达的 Vera 是用量最大的客户。其 2026 年 11 月更新的调优指南列出了受支持的配置，可以清楚看到速率与容量之间的取舍。[^S323]

| Vera 配置 | 模组速率 | 峰值带宽 | 容量 |
|---|---:|---:|---:|
| 独立 CPU，24Gb 裸片，双 rank | 9,600 MT/s | 1,229 GB/s | 384GB 或 768GB |
| 独立 CPU，16Gb 裸片，双 rank | 8,533 MT/s | 1,092 GB/s | 512GB |
| 独立 CPU，24Gb 裸片，四 rank | 7,500 MT/s | 960 GB/s | 1,536GB |
| Vera Rubin 超级芯片，24Gb 裸片，32 个通道中启用 30 个 | 7,500 MT/s | 900 GB/s | 原始 768GB，可用 720GB |

来源：英伟达 Vera 性能调优指南。[^S323]

超级芯片采用 768GB 配置，与 TrendForce 6 月的报道一致，即英伟达把每个 Vera Rubin 模组的 SOCAMM 容量减半。TrendForce 将此归因于供应，并称英伟达会用省下的内存出货更多 Vera CPU，包括独立 CPU 机架。[^S324]

### 供应商地位

SK 海力士于 2026 年 4 月开始量产基于 1c 工艺的 192GB SOCAMM2，宣称带宽为常规 RDIMM 的两倍以上，能效提高 75% 以上。[^S322]美光在 2026 年 3 月已大批量生产 192GB 模组，并送样基于单片 32Gb LPDDR5X 裸片的 256GB 版本，使八模组 CPU 的容量可达 2TB。[^S159][^S311]美光表示，2026 财年第四季度 SOCAMM 营收环比增长一倍以上。[^S330]三星为 Vera 供应 SOCAMM2，据报道有望获得英伟达最大份额的订单。[^S326][^S311]

英伟达以外的采用已经开始，但规模仍小。AMD 称，SOCAMM2 尚未在主流服务器中广泛使用，部分 EPYC 9006 LP 型号将于 2027 年支持 LPDDR5X。[^S319]TrendForce 预计，AI 服务器将在 2028 年至 2030 年间的某个时点超过智能手机，成为 LPDRAM 最大的市场。[^S324]

## LPDDR6：移动标准，服务器去向

JEDEC 于 2025 年 7 月发布 LPDDR6，编号 JESD209-6。每颗裸片有两个子通道，各 12 条数据线，裸片接口由 LPDDR5X 的 16 位变为 24 位，访问粒度 32 字节，数据速率定义为 10,667 至 14,400 MT/s。[^S317][^S001]早期媒体所说的“四个 24 位子通道”与 JEDEC 文本不符。[^S317]标准包含逐行激活计数和片上 ECC，说明其用途不限于手机。[^S317]

在本次检索中，最早的商用设计来自中国。长鑫存储开始为小米 18 Fold 量产，该机于 2026 年 9 月上市。[^S287][^S326]SK 海力士 3 月发布 1c LPDDR6，按其自有数据，速度比 LPDDR5X 快 33%，能效高 20% 以上。[^S147]美光正向多个物理 AI 市场的客户送样 1γ LPDDR6。[^S330]

存储器价格高企，颠倒了通常的采用顺序。三星预计，多家 GPU 和 CPU 厂商将从 2027 年起采用 LPDDR6 SOCAMM 模组，速率 12.8 Gb/s，2028 年提高到 14.4 Gb/s；其移动产品则在 2027 年底推出，并在 2028 年底至 2029 年底之间放量。[^S326]JEDEC 正在制定服务器所需的部分：用更窄的 x6 子通道模式增加每通道裸片数，制定 LPDDR6 SOCAMM2 模组标准，并开发存内计算（PIM）版本。[^S325]这些日期都是计划；截至资料截止日，该模组标准尚未宣布发布。

## GDDR7：性能出色，供应受限，失去 AI 主力客户

GDDR7 于 2024 年 3 月完成标准化，编号 JESD239。它采用三电平 PAM3 信号，把每颗器件的独立通道数翻倍至四个，支持 16Gb 至 32Gb 密度，单颗器件带宽最高 192 GB/s。[^S327]三大供应商现在都销售 24Gb（3GB）产品。截至 2026 年 4 月，美光 28 Gb/s 产品已量产、32 Gb/s 正在送样，三星最高提供 42.5 Gb/s，SK 海力士提供 40 Gb/s，48 Gb/s 正在开发；而英伟达最快的消费级显卡，显存速率约为 30 Gb/s。[^S328]标准允许 32Gb 裸片，但本文查阅的供应商清单最高只到 24Gb。

2026 年，GDDR7 的 AI 用途有所削弱。英伟达于 2025 年 9 月发布 Rubin CPX，这是面向长上下文推理、基于 GDDR7 的处理器。它没有出现在 2026 年 3 月的 GTC 主题演讲中。负责英伟达超大规模业务的 Ian Buck 表示，公司已“撤下 CPX”，集中精力随 Vera Rubin 交付基于 LPU 的解码方案，同时称这对下一代产品是个好主意。[^S339][^S329]取而代之的 LPU 依靠片上 SRAM，几乎不需要外部内存。[^S339]此后未发现英伟达确认重启该产品，因此 2026–2027 年的 GDDR7 预测不应计入 CPX 用量。

尽管如此，GDDR7 仍然短缺。TrendForce 2026 年 9 月报道，需求主要来自 AI 芯片；由于先进产能流向服务器 DRAM，产量受限；供应商正逐步停产 GDDR6，尽管部分 PC 品牌为节省成本又重新考虑使用它。[^S310]

## 加速器中的 LPDDR

HBM 稀缺且昂贵，对于看重容量多过带宽的推理设备，LPDDR 成了可选方案。英特尔 D 系列 GPU（原代号 Crescent Island）于 2026 年 10 月送样，英特尔自有板卡配备 160GB LPDDR5X，合作伙伴设计最高 480GB，带宽 1.5 TB/s，功耗 350W。[^S338]其带宽约为一个 36GB HBM4 堆叠的一半，容量最高则为其 13 倍。[^S338][^S159]由于美国规则禁止向中国出口 HBM，中国的推理芯片也走上了同一条路线。[^S287]

限制来自物理层面。用 LPDDR5X 达到 1.5 TB/s，需要很宽的接口，还要在处理器周围布置许多封装，因此这种方案适合单卡推理和预填充，不适合训练。其供应又与手机和 Vera 来自同一来源，所以如果它在加速器上取得成功，结果会是 LPDDR 更紧张，而不是 HBM 得到缓解。

## 采用时间线

```mermaid
timeline
    title 主流 DRAM 系列里程碑
    2024 年 : GDDR7 标准发布
         : 第一代 8800 MT/s MRDIMM 用于 Xeon 6
    2025 年 : 7 月 LPDDR6 标准发布
    2026 年上半年 : 192GB SOCAMM2 开始量产
            : 英伟达搁置 Rubin CPX
            : JEDEC 发布 Gen2 MRDIMM 数据缓冲器标准
    2026 年下半年 : 长鑫存储 LPDDR6 用于小米手机并出货
            : EPYC 9006 带来 DDR5-8000 与 MRDIMM-12800
            : JEDEC 预览 DDR6
    2027 年 : 三星预计 LPDDR6 服务器模组面世
         : EPYC LP 型号与 Diamond Rapids 计划推出
    2028 至 2030 年 : LPDDR6 移动产品放量，首批 DDR6 平台预计面世
```

## 供应商现状

| 供应商 | DDR5 | LPDDR | GDDR7 | 地位 |
|---|---|---|---|---|
| 三星 | 展示最高 128GB 的 MRDIMM Gen2[^S320] | 供应 SOCAMM2；2027 年推出 12.8 Gb/s LPDDR6[^S326] | 24Gb，最高 42.5 Gb/s[^S328] | 2026 年第三季度最大 DRAM 供应商[^S274] |
| SK 海力士 | 256GB RDIMM 已在 Xeon 6 上验证[^S337] | 1c 工艺 192GB SOCAMM2 已量产；1c LPDDR6[^S322][^S147] | 24Gb，40 Gb/s；48 Gb/s 开发中[^S328] | 计划随 1c 放量扩大 DDR5 与 LPDDR5 SOCAMM 销售[^S269] |
| 美光 | 512GB RDIMM 送样中，9,200 MT/s[^S330] | 192GB 已量产，256GB 已送样；LPDDR6 送样中[^S159][^S311][^S330] | 24Gb，28 Gb/s 已量产[^S328] | 计划 2028 年起在马纳萨斯为苹果生产首批美国本土 LPDDR5X[^S271] |
| 长鑫存储 | 最高 8,000 MT/s，24Gb 裸片；4F² RDIMM 目标 2026 年底[^S287][^S337] | LPDDR5X 最高 10,667 MT/s；LPDDR6 已量产[^S287] | 未列出[^S287] | 占 2026 年第三季度 DRAM 营收 9.1%；以国内市场为主[^S275] |
| 南亚科技 | 以 DDR4 和 DDR3 为主[^S312] | 有限 | 无 | 受传统产品短缺推动，2026 年第三季度营收环比增长 59.9%，达 41.8 亿美元[^S274] |

长鑫存储总裁表示，其首款 4F² 产品是一款服务器 DDR5 RDIMM，将于 2026 年底前推出。截至资料截止日，未找到发布确认；TrendForce 提醒，推出产品并不等于具备量产条件。[^S337]

## 定价与配额压力

同样的晶圆可以做成上述任何一种产品，供应因此流向利润率最高的品类。2026 年第四季度，这一品类是服务器 DRAM。常规 DRAM 合约价预计当季上涨 10–15%；服务器产品供不应求，移动产品配额也偏紧，因为供应商正把产能转向 AI 相关产品。[^S310]各系列受到的影响不同：

- **RDIMM** 最先受益，日后风险也最大。北美云服务商推动了 2026 年第三季度的价格上涨，中国云服务商则已削减订单。[^S274][^S294]
- **LPDDR** 同时受到两股相反力量牵引：AI 服务器需求供不应求，而 IDC 预计手机出货量 2026 年下降 14.0%，2027 年下降 12.6%。[^S324][^S313]
- **GDDR** 买家议价能力很弱：GDDR7 产量有限，GDDR6 则在需求尚未消失时就已逐步停产。[^S310]
- **传统 DDR4 和 DDR3** 在大厂减产后，越来越依赖台湾供应商。[^S310]

12 月，现货走弱波及 DDR5，16Gb 芯片在约三周内下跌 16%。[^S292]模组厂和分销商首先感受到压力。已签约的服务器和 SOCAMM2 供货按设有价格上限和下限的协议定价，反应会更晚。[^S274]

## 关注事项

| 指标 | 意义 | 当前状态 |
|---|---|---|
| DDR6 正式发布 | 启动两到三年的平台开发周期 | 仅有预览[^S316] |
| LPDDR6 SOCAMM2 模组标准 | 决定服务器能否多供应商采用 | 制定中[^S325] |
| 2027–2028 年英伟达的 LPDRAM 配额 | 决定 Vera 能否恢复更大配置 | 2026 年 6 月约为需求的 60%[^S324] |
| MRDIMM Gen2 在 EPYC 9006 出货中的占比 | 显示买家是否愿意为带宽付费 | 尚无公开数据 |
| 第二个 LPDDR 主机平台 | 检验 SOCAMM2 在英伟达以外的接受度 | EPYC LP 计划 2027 年推出[^S319] |
| 长鑫存储服务器 RDIMM 认证 | 将在中国消费市场之外增加第四家供应商 | 已设目标，未获确认[^S337] |
| 规模化的 GDDR7 推理产品 | 可弥补失去的 CPX 需求 | 均未确认[^S329] |

实用的建模规则是按搭载对象预测。插槽、超级芯片、手机和板卡各有出货量预测和单机搭载量；由哪个系列供货、价格多少，则取决于供应商如今每季度都会重新审视的配额决策。

## 来源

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
