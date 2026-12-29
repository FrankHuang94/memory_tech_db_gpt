# DRAM 演进：从 SDRAM 到 DDR5、LPDDR、HBM 与节点命名

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../02-history/01-dram-evolution.md)

## 核心要点

- 三十年来，DRAM 带宽的提升来自接口，而一个晶体管加一个电容的单元始终未变。DDR 数据速率从 2000 年的 200 MT/s 提高到 DDR5 上限的 9.2 GT/s；HBM4 凭借 2,048 位总线，每个堆叠达到 2 TB/s。[^S027][^S316][^S002]
- 标准发布比放量早数年。DDR5 于 2020 年 7 月发布；到 2026 年底，DDR6 仍只有 JEDEC 预览。[^S016][^S316]
- 2026 年底的领先节点是三星和 SK 海力士的 1c，以及美光的 1γ。1γ 已占美光 DRAM 位元的三分之二以上，1δ 定于 2027 年下半年推出。[^S153][^S282][^S271]
- HBM4 在 2026 年实现量产。SK 海力士于 2026 年 12 月 27 日开始量产 8 层堆叠、32GB 的 HBM4E。以往堆叠层数不断增加，8 层产品则反其道而行。[^S282]
- 6F² 之后走向何方，行业已出现分歧。三星、SK 海力士和长鑫存储（CXMT）在开发 4F² 垂直晶体管，美光则计划在 1ε 节点采用晶圆键合，之后转向 3D DRAM。[^S331][^S337]
- 中国厂商已进入前沿产品的历史。到 2026 年 9 月，长鑫存储的 LPDDR6 已随一款小米手机出货，而三星计划在 2027 年底推出移动版 LPDDR6。[^S326]

DRAM 的演进主要依靠接口标准的更迭，其底层则是难度不断上升的电容、晶体管和阵列微缩。存储单元仍是一个访问晶体管加一个电容，读取具有破坏性，由灵敏放大器恢复数据。从 SDRAM 到 DDR5，厂商提高外部带宽的手段包括：提高时钟传输效率、加宽内部并行度、降低 I/O 电压、增加存储库（bank）和子通道数量，以及改善模组信号完整性。移动 DRAM 分化出 LPDDR，图形 DRAM 分化出 GDDR，AI 加速器则使堆叠式 DRAM 发展为 HBM。[^S016][^S027][^S030][^S034]

```mermaid
timeline
    title DRAM 接口演进
    1992 年 : 三星推出商用 SDRAM
    1998 年 : 首批商用 DDR SDRAM 与 GDDR SGRAM
    2000 年 : JEDEC 完成 DDR 规范
    2003 年 : DDR2 标准发布
    2007 年 : DDR3 进入市场
    2012 年 : DDR4 标准发布
    2013 年 : HBM 完成标准化，首颗 HBM 芯片制成
    2014 年 : DDR4 进入服务器与 PC
    2015 年 : 首款采用 HBM 的 GPU 出货
    2019 年 : LPDDR5 标准发布
    2020 年 : DDR5 标准发布，首款 DDR5 DRAM 推出
    2024 年 : GDDR7 标准发布
    2025 年 : HBM4 与 LPDDR6 标准发布
    2026 年 : HBM4 放量，首款 LPDDR6 手机，DDR6 预览，首批 HBM4E 量产
```

## SDRAM 与 DDR 之前的基线

同步 DRAM（SDRAM）使内存传输与系统时钟对齐，不再依赖异步控制时序。这一转变使 DRAM 对芯片组和内存控制器更可预测，也为 DDR 在不提高基础时钟的情况下将传输次数翻倍奠定了平台。三星的企业历史记载，公司于 1992 年推出商用 SDRAM，1998 年推出 DDR SDRAM 和 GDDR SGRAM，因此 1990 年代是异步通用 DRAM 向由时钟和接口定义的产品系列过渡的十年。[^S037]

其基本的经济含义是，DRAM 厂商不能再只比拼每位元裸片成本，还必须提供 CPU、芯片组、主板、模组、验证和操作系统生态都能采用的接口。优秀的接口如果缺乏广泛的控制器支持，只能是小众产品；拥有多家供应商和已验证平台的 JEDEC 接口，才能成为大批量市场。

当 CPU 时钟频率和图形负载超过单倍数据速率的传输能力时，SDRAM 的局限便显现出来。解决办法是在同一存储单元上采用更好的外部传输方案。DDR 在时钟的上升沿和下降沿都传输数据，在给定时钟频率下使有效数据速率翻倍。尽管电气特性、封装、功耗和命令协议后来差异巨大，这一核心抽象仍把 DDR、DDR2、DDR3、DDR4、DDR5 以及各类 LPDDR 和 GDDR 联系在一起。[^S027]

## DDR1 至 DDR3：以接口规范提升带宽

DDR SDRAM 于 1998 年商用，JEDEC 于 2000 年 6 月完成 DDR 规范，编号 JESD79。[^S027]DDR 的主要贡献是双沿信号传输和标准化的模组生态。第一代 DDR 把行业从 PC133 SDRAM 带到 DDR-200、DDR-266、DDR-333 和 DDR-400 等模组，在沿用传统 DIMM 加芯片组导入路径的同时提高了峰值带宽。[^S027]

DDR2 由 JEDEC 于 2003 年 9 月首次发布，预取架构改为 4n，标称电压从 DDR 的约 2.5/2.6 V 降至 1.8 V；公开汇总表中的标准数据速率从 DDR2-400 到 DDR2-1066。[^S028]代价是延迟。传输速率提高，绝对访问延迟却没有随之下降，因此在实际负载中，早期 DDR2 与成熟的 DDR 相比可能并不突出。这一规律在后续各代反复出现：标称带宽先提高，系统能否真正受益，则取决于控制器调度、模组设计和应用行为。

DDR3 于 2007 年进入市场，标称电压再次降低，通常为 1.5 V，后来又有 1.35 V 的低电压版本，主流传输速率也超过 DDR2。[^S029]DDR3 时期恰逢内存控制器集成到 CPU 中，DRAM 时序控制的所在位置随之改变。内存控制器与处理器的耦合更加紧密，平台认证也更加重要。DIMM 不再只是通用模组，而成为服务器、工作站、笔记本和消费级 PC 路线图中经过验证的组成部分。

因此，2000 年代的 DDR 路线从三方面改变了 DRAM 竞争。第一，接口速度成为独立于制程缩小的产品周期手段。第二，随着笔记本、服务器以及后来的移动设备成为核心需求来源，每传输一位的能耗更加重要。第三，标准时点具有了战略意义。较早拿出可用芯片的厂商可以影响客户认证，但如果出货过于领先平台的成熟程度，库存就会积压在市场尚无法消化的产品上。

标准滞后是 DRAM 普及过程中反复出现的特征。供应商展示更快的器件时，CPU 内存控制器、BIOS 固件、服务器平台、模组厂和 OEM 认证计划可能尚未就绪。反过来，一旦平台支持到位，DRAM 供应滞后又会拖累系统出货。因此，DRAM 的历史有两个时钟：一个是存储厂商内部的器件开发时钟，另一个是贯穿 CPU、芯片组、模组和 OEM 系统的平台导入时钟。投资分析需要同时关注两者。

## DDR4：存储库并行、更低电压与服务器密度

JEDEC 于 2012 年 9 月宣布发布 DDR4 标准，DDR4 从 2014 年起进入广泛市场应用。[^S029][^S030]DDR4 把标称电压降至 1.2 V；DDR4 参考页面汇总的 JEDEC 公开速率等级从 DDR4-1600 扩展到 DDR4-3200。[^S030]这一代提高了带宽和能效，但最具投资意义的是服务器密度。DDR4 问世时，云基础设施、虚拟化、数据分析和内存数据库正使主存容量成为数据中心的采购决策。

```mermaid
flowchart LR
    DDR["DDR<br/>双沿传输"] --> DDR2["DDR2<br/>4n 预取，更低电压"]
    DDR2 --> DDR3["DDR3<br/>更低电压，更高速率"]
    DDR3 --> DDR4["DDR4<br/>服务器密度，1.2 V 级"]
    DDR4 --> DDR5["DDR5<br/>子通道、PMIC、更高容量"]
```

DDR4 的成熟期也暴露了旧制式产品的长尾问题。汽车、工业、国防和医疗客户使用的平台认证周期很长，不可能因为新一代 DRAM 问世就立即转向 DDR5。到 2026 年，由于领先供应商已把产能转向 DDR5、LPDDR5X/LPDDR6 和 HBM，较老的 DRAM 类型出现紧缺。Tom's Hardware 于 2026 年 6 月报道，美光已在弗吉尼亚州马纳萨斯晶圆厂开始生产 1α DRAM，为汽车、国防、工业和医疗客户增加兼容 DDR4 的产出；同一报道称，汽车 DRAM 价格预计 2026 年上涨 70–100%，到 2028 年供应可能严重萎缩。[^S035]

紧缺使留在这一市场的供应商获利丰厚。凭借成熟产品，南亚科技 2026 年第三季度收入环比增长 59.9%，达 41.8 亿美元；由于最大的几家厂商持续减产，到 2026 年底消费类 DRAM 已高度依赖台系供应商。[^S274][^S310]马纳萨斯晶圆厂此后又承担了第二项任务：根据 2026 年 12 月与苹果签订的协议，该厂将从 2028 年起在同一 1α 节点上生产 LPDDR5X。[^S271]

## DDR5：子通道、PMIC、容量与信号完整性

JEDEC 于 2020 年 7 月 14 日发布 DDR5 标准，初始速率等级从 4.0 GT/s 起。此后上限不断提高，JEDEC 目前给出的数值为 9.2 GT/s，即每个 64 位模组 73.6 GB/s。[^S016][^S316]DDR5 把标称电压降至 1.1 V，通过电源管理芯片（PMIC）把更多电源管理功能移到模组上，把 DIMM 分为两个独立的 32 位子通道，并使模组的实际容量目标高于 DDR4。[^S016]

SK 海力士曾在 2018 年和 2019 年宣布 DDR5 开发进展，并于 2020 年 10 月 6 日推出首款量产 DDR5 DRAM 芯片。[^S016]标准发布远早于平台大规模放量。早期 DDR5 模组价格高、供货有限、平台不成熟，并没有很快成为 PC 和服务器的默认内存。它必须等待 CPU 内存控制器支持、主板布线、BIOS 成熟、模组供应和成本交叉点。

2024–2026 年，DDR5 与 HBM 和高速 LPDDR 争用晶圆，因此即使 DRAM 位元总产能在增长，AI 需求仍使 DDR5 市场趋紧。仅 2026 年第一季度，常规 DRAM 合约价就上涨 93–98%。[^S021][^S312]2026 年底的服务器平台标志着该标准进入成熟期：AMD 的 EPYC 9006 以 8,000 MT/s 运行普通 RDIMM，以 12,800 MT/s 运行多路复用的 MRDIMM，后者正是 DDR6 计划的起步速率。[^S319][^S316]

DDR5 还改变了模组周边的价值分配。模组上的 PMIC、串行存在检测（SPD）扩展、时钟器件、寄存时钟驱动器，以及更高的信号完整性要求，使模组生态远比单看 DRAM 裸片参数所显示的复杂。[^S016]因此，服务器内存换代消耗的不只是晶圆，还包括验证插座、PCB 设计、电源管理器件和测试时间。

## LPDDR：移动低功耗技术进入数据中心

LPDDR 起初是 DRAM 的移动分支，针对低电压、电源状态、封装集成和电池续航进行优化。随着时间推移，移动 DRAM 与服务器 DRAM 的界限逐渐模糊。每瓦带宽在智能手机之外同样有价值，LPDDR 封装因此进入笔记本、AI PC、边缘设备和高度集成的计算模块。

LPDDR5 于 2019 年完成标准化，LPDDR5X 于 2021 年扩展了这一系列；公开的 LPDDR 参考资料记载，三星于 2021 年 11 月发布 16Gb、14 nm 的 LPDDR5X，速率为 8,533 MT/s。[^S039]LPDDR6 随后成为 2025–2026 年的转折点。JEDEC 于 2025 年 7 月发布 JESD209-6，每颗裸片有两个各含 12 条数据线的子通道，数据速率为 10,667 至 14,400 MT/s。[^S317][^S001]SK 海力士于 2026 年 3 月发布首款 LPDDR6，采用 1c 工艺，速率超过 10.7 Gbps，比 LPDDR5X 快 33%，能效高 20%。[^S034]长鑫存储的产品于 2026 年 9 月随小米 18 Fold 上市，早于三星的移动版产品。[^S326]

LPDDR 如今也是服务器内存。英伟达（NVIDIA）的 Vera CPU 采用可拆卸 SOCAMM2 模组上的 LPDDR5X，SK 海力士自 2026 年 4 月起量产该模组；TrendForce 预计，2028 年至 2030 年间，AI 服务器将超过智能手机，成为最大的 LPDRAM 市场。[^S322][^S324]三星预计，由于高价延缓了 LPDDR6 在手机中的采用，服务器模组将从 2027 年起引领 LPDDR6 的过渡。[^S326][模组系列章节](../05-other-emerging-memory/05-lpddr-gddr-ddr-module-families.md)详细介绍了这些产品。

## GDDR 与图形内存分支

图形 DDR 面向需要高带宽、但不愿承担 HBM 成本和封装复杂度的 GPU。三星于 1998 年推出商用 GDDR SGRAM，GDDR6 于 2018 年量产；GDDR6 的公开概要记载，三星于 2018 年 1 月以 10 nm 级工艺生产 16Gb 芯片，单引脚速率最高 18 Gbit/s。[^S037][^S040]GDDR6 和 GDDR6X 后来用于显卡和部分加速器，这些产品使用板级带宽已经足够，不值得采用先进封装。JEDEC 于 2024 年 3 月发布 GDDR7，改用三电平 PAM3 信号，每颗器件带宽最高 192 GB/s。[^S327]到 2026 年底，供应商正在逐步停产 GDDR6，而 GDDR7 的产出因争夺先进产能仍然受限。[^S310]

GDDR 说明，只要某类工作负载付得起价钱，行业就会为其开发专用接口。DDR 优化的是标准化的插槽式容量，LPDDR 优化的是功耗和集成度，GDDR 优化的是板级图形带宽，HBM 则在最高端加速器中优化封装带宽和能效。它们都是 DRAM，但彼此之间无法完全替代。

## HBM：封装再次决定产品形态

HBM 使 DRAM 的演进走向三维。它不只是提高 DIMM 速度或降低电压，而是把多颗 DRAM 裸片堆叠起来，用硅通孔（TSV）连接，并在先进封装中把堆叠放置在逻辑芯片旁边。JEDEC 于 2013 年 10 月采纳 HBM 标准，同年 SK 海力士制成首颗芯片；2015 年，AMD 的 Fiji GPU 将其带入市场。HBM2 于 2016 年推出，HBM3 于 2022 年 1 月推出，HBM4 标准于 2025 年 4 月发布，HBM2E 和 HBM3E 则是其间的提速版本。[^S048][^S037]

2025 年 9 月，SK 海力士宣布完成 HBM4 开发；公开报道提到其采用 2,048 位接口、10 GT/s 速率、12 层堆叠、1b nm 工艺和先进 MR-MUF 封装。[^S003]美光的 HBM4 于 2025 年送样，2026 年初开始量产，单引脚速率高于 11 Gbps，带宽超过 2.8 TB/s，采用 1β DRAM。2025 年的部分报道把它与 1γ 联系起来，但 1γ 要到 HBM4E 才会使用。[^S159][^S158][^S002][^S271]2026 年关于三星 HBM4 的报道称，该产品已量产出货，采用第六代 10 nm 级 DRAM 和 4 nm 逻辑基底裸片，速率为 11.7 Gbps，每个堆叠带宽最高 3.3 TB/s。[^S038]

2026 年以 HBM4E 收官。SK 海力士于 2026 年 12 月 27 日开始量产 8 层堆叠、32GB 版本，采用 32Gb 1c 裸片和 12nm 基底裸片，单引脚速率超过 16 Gbps；此前于 6 月对 12 层堆叠、48GB 版本送样。公司解释说，采用较少层数是因为客户更愿意使用数量更多、层数更少的堆叠。[^S282]美光正在对 HBM4E 送样，采用 1γ DRAM 和代工厂制造的逻辑基底裸片。[^S271]供应格局也趋于均衡：截至 2026 年第三季度的一年间，SK 海力士的 HBM 收入份额从 56% 降至 44%，三星则从 23% 升至 35%。[^S277]

HBM 把 DRAM 从通用模组产品变为与加速器共同封装的部件，拥有自己的利润率、认证路径和资本需求。其每位元消耗的晶圆面积也逐代增加：按美光估算，HBM3E 约为标准 DRAM 的三倍，到 HBM5 将超过五倍。[^S271]

```mermaid
flowchart TB
    DRAM["先进 DRAM 晶圆"] --> KGDie["已知良品裸片筛选"]
    KGDie --> TSV["带 TSV 的堆叠路径"]
    TSV --> Base["基底裸片/逻辑接口"]
    Base --> Assy["堆叠组装与散热材料"]
    Assy --> Qual["加速器平台认证"]
    Qual --> Revenue["高溢价 HBM 收入"]
```

## 各厂商的节点命名

DRAM 节点名称与代工逻辑节点名称并不等同。公开技术概要指出，“10 nm 级”DRAM 泛指 DRAM 的特征尺寸范围，并不直接对应代工节点；1x、1y 和 1z 通常指第一、第二和第三代 10 nm 级产品，其后有三星的 D1a/D1b 命名和美光的 1α/1β 命名。[^S041]因此，1b、1c 和 1γ 等标签不能在供应商之间直接比较，因为密度、EUV 使用、电容集成、良率和产品结构各不相同。

| 厂商 | 公开使用的命名顺序 | 2026 年底位置 | 已公布或报道的后续步骤 |
|---|---|---|---|
| 三星 | 1z、1a、1b、1c | HBM4 采用 1c DRAM 与 4nm 基底裸片[^S153][^S152] | 4F² 单元配合键合外围电路，预计不早于 2028 年[^S337] |
| SK 海力士 | 1a、1b、1c | HBM4 用 1b；HBM4E、LPDDR6 和 SOCAMM2 用 1c[^S003][^S282][^S034][^S322] | 垂直栅 4F²，随后为 3D DRAM[^S337][^S036] |
| 美光 | 1α、1β、1γ | 1γ 占位元三分之二以上；HBM4 用 1β；1α 重新用于长生命周期产品[^S271][^S158][^S035] | 2027 年下半年 1δ，1ε 采用晶圆键合，1ζ 之后为 3D DRAM[^S331] |
| 长鑫存储 | G4、G5（公司平台名称） | G5 有源区半间距 11.95nm，未使用 EUV[^S287] | 4F² DDR5 服务器模组目标为 2026 年底，发布情况未获确认[^S337] |

同一节点标签并不能界定产品。SK 海力士在六个月内先后发布了基于 1b 的 HBM4 和基于 1c 的 LPDDR6；美光以 1α 生产汽车和工业用 DDR4，同时以 1γ 生产最新产品。[^S003][^S034][^S035]一旦单元架构出现分化，节点命名的参考价值将进一步下降。三星已展示结合 4F² 单元与晶圆对晶圆键合的 16Gb 器件；美光经过 20 多年评估后则认为，密度由电容间距决定，4F² 只会增加制造复杂度和成本。[^S337][^S331]

## 到 2020 年代末的路线图

DDR6 是 DDR 的下一步。JEDEC 2026 年 11 月的预览给出 12.8 GT/s 起步速率、96 位数据总线、最高 128Gb 的裸片和 74mm 模组，但没有发布日期。[^S316]SK 海力士 2025 年的路线图把 DDR6 列在 2029–2030 年，MRDIMM Gen2 和 CXL 扩展器列在 2026 年至 2028 年，LPDDR6-PIM 列在 2028 年，3D DRAM 列在 2030 年前后；三星在 2026 年 12 月表示，预计到 2030 年转向 DDR6 和 LPDDR7。[^S036][^S326]MRDIMM Gen2 已按计划推出。同一路线图中 HBM 约每 1.5 至 2 年一代的节奏得以保持，甚至有所提前。[^S036][^S319][^S282]

路线图意味着三条过渡路径将同时推进。第一，通用服务器内存依次经历 DDR5 增强版、MRDIMM、CXL 扩展，最终走向 DDR6。第二，低功耗内存从 LPDDR5X 迁移到 LPDDR6，并可能出现存内计算（PIM）版本。第三，加速器内存沿 HBM4、HBM4E、HBM5 和定制基底裸片推进。这些路径共用 DRAM 工艺技术，商业约束却各不相同。

2030 年之前，这些路径不太可能合流。CXL 使 DDR 容量更易灵活组合，但不能取代 HBM 的带宽；LPDDR6 达不到 HBM 堆叠的带宽；DDR6 则必须等待 CPU 平台和新插槽。预测时应把它们视为争夺同一批晶圆的平行产品。[^S036]

供应建模需要回答的问题包括：哪些 CPU 平台支持 DDR6，哪些模组形态通过认证，为已装机平台保留多少 DDR5 产出，为 HBM 预留多少产能，以及 CXL 模组是否会吸收原本用于本地 DIMM 的 DRAM 位元。答案因超大规模云厂商、OEM 和加速器架构而异。

## 投资要点

DRAM 建模应把接口细分、节点迁移和封装用量放在一起考虑。DDR5 的收入来自服务器和客户端容量，LPDDR 来自每瓦带宽，GDDR 来自板级图形带宽，HBM 来自封装级加速器带宽。当供应商把资源转向新产品时，旧制式 DDR3 和 DDR4 的收入则来自长尾客户的认证需求。

从 1998 年到 2026 年，DDR 使数据传输翻倍，DDR2 和 DDR3 降低电压并提高传输速率，DDR4 扩大了服务器容量，DDR5 增加了子通道并改变了模组供电，LPDDR 从手机走向更广泛的 AI 相关用途，HBM 则使先进封装成为 DRAM 经济性的核心。[^S027][^S028][^S030][^S016][^S001][^S003]下一个转折点在单元。如果 4F² 或晶圆键合在 2027 年至 2029 年间实现量产，这将是 6F² 布局成为标准以来 DRAM 阵列的首次改变，设备需求也将转向键合和垂直晶体管工艺。[^S331][^S337]NAND 早在十年前就经历过这样的变革。DRAM 微缩受刷新、电容和高速接口制约；NAND 微缩则受垂直层集成、耐久性、控制器和块管理经济性制约。

## 来源

[^S001]: JEDEC publishes first LPDDR6 standard, Tom's Hardware, published 2025-07-10, https://www.tomshardware.com/pc-components/dram/jedec-publishes-first-lpddr6-standard-new-interface-promises-double-the-effective-bandwidth-of-current-gen
[^S002]: Micron takes the HBM lead with fastest ever HBM4 memory with a 2.8TB/s bandwidth, TechRadar, published 2025-10-02, https://www.techradar.com/pro/micron-takes-the-hbm-lead-with-fastest-ever-hbm4-memory-with-a-2-8tb-s-bandwidth-putting-it-ahead-of-samsung-and-sk-hynix
[^S003]: SK hynix completes development of next-gen HBM4, Tom's Hardware, published 2025-09-12, https://www.tomshardware.com/pc-components/dram/sk-hynix-completes-development-of-hbm4-2-048-bit-interface-and-10-gt-s-speeds-promised
[^S016]: DDR5 SDRAM overview, Wikipedia, crawled 2026-06, no stable page publish date listed, https://en.wikipedia.org/wiki/DDR5_SDRAM
[^S021]: RAM is ruining everything, The Verge, published 2025-12-09, https://www.theverge.com/report/839506/ram-shortage-price-increases-pc-gaming-smartphones
[^S027]: DDR SDRAM overview, Wikipedia, crawled 2026-06, no stable page publish date listed, https://en.wikipedia.org/wiki/DDR_SDRAM
[^S028]: DDR2 SDRAM overview, Wikipedia, crawled 2026-06, no stable page publish date listed, https://en.wikipedia.org/wiki/DDR2_SDRAM
[^S029]: DDR3 SDRAM overview, Wikipedia, crawled 2026-06, no stable page publish date listed, https://en.wikipedia.org/wiki/DDR3_SDRAM
[^S030]: DDR4 SDRAM overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/DDR4_SDRAM
[^S034]: SK hynix introduces LPDDR6, Tom's Hardware, published 2026-03-28, https://www.tomshardware.com/pc-components/dram/sk-hynix-introduces-turbocharged-lpddr6-33-percent-faster-and-20-percent-more-power-efficient-than-lpddr5x-16gb-chips-deliver-10-7-gbps-uses-10nm-node
[^S035]: Micron's Virginia fab begins producing America's most advanced DRAM memory, Tom's Hardware, published 2026-06-07, https://www.tomshardware.com/tech-industry/micron-begins-producing-americas-most-advanced-dram-at-its-virginia-fab
[^S036]: SK hynix reveals DRAM development roadmap through 2031, Tom's Hardware, published 2025-11-01, https://www.tomshardware.com/pc-components/dram/sk-hynix-reveals-dram-development-roadmap-through-2031-ddr6-gddr8-lpddr6-and-3d-dram-incoming
[^S037]: Samsung Electronics overview, Wikipedia, crawled 2026-06, no stable page publish date listed, https://en.wikipedia.org/wiki/Samsung_Electronics
[^S038]: Samsung says it took the leap with HBM4, TechRadar, published 2026-02-13, https://www.techradar.com/pro/samsung-says-it-took-the-leap-with-hbm4-as-it-starts-shipping-faster-ai-memory-built-on-advanced-process-nodes
[^S039]: LPDDR overview, Wikipedia, crawled 2026-01, no stable page publish date listed, https://en.wikipedia.org/wiki/LPDDR
[^S040]: GDDR6 SDRAM overview, Wikipedia, crawled 2026-02, no stable page publish date listed, https://en.wikipedia.org/wiki/GDDR6_SDRAM
[^S041]: 10 nm process overview, Wikipedia, crawled 2026-02, no stable page publish date listed, https://en.wikipedia.org/wiki/10_nm_process
[^S048]: High Bandwidth Memory overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/High_Bandwidth_Memory
[^S152]: Samsung Electronics begins mass production and shipment of HBM4, Samsung Newsroom Korea, published 2026-02-12, https://news.samsung.com/kr/%EC%82%BC%EC%84%B1%EC%A0%84%EC%9E%90-%EC%84%B8%EA%B3%84-%EC%B5%9C%EC%B4%88-%EC%97%85%EA%B3%84-%EC%B5%9C%EA%B3%A0-%EC%84%B1%EB%8A%A5%EC%9D%98-hbm4-%EC%96%91%EC%82%B0-%EC%B6%9C%ED%95%98
[^S153]: Samsung HBM4 product page, Samsung Semiconductor Global, Accessed 2026-07-06, no stable page publish date listed, https://semiconductor.samsung.com/dram/hbm/hbm4/
[^S158]: Micron Technology, Inc. Reports Record Results for the Third Quarter of Fiscal 2026, Micron Investor Relations, published 2026-06-24, https://investors.micron.com/news-releases/news-release-details/micron-technology-inc-reports-record-results-third-quarter
[^S159]: Micron in High-Volume Production of HBM4 Designed for NVIDIA Vera Rubin, PCIe Gen6 SSD and SOCAMM2, Micron Investor Relations, published 2026-03-16, https://investors.micron.com/news-releases/news-release-details/micron-high-volume-production-hbm4-designed-nvidia-vera-rubin
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S277]: Gap between SK, Samsung in HBM market share narrows to single digits (Counterpoint data), The Korea Times, published 2026-12-13, https://www.koreatimes.co.kr/business/tech-science/20261213/gap-between-sk-samsung-in-hbm-market-share-narrows-to-single-digits
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S310]: AI Server Demand Sustains Memory Contract Price Increases in 4Q26, While Consumer-Side Pressure Persists, TrendForce, published 2026-09-30, https://www.trendforce.com/presscenter/news/20260930-13258.html
[^S312]: Rapid Contract Price Surge Drives 1Q26 DRAM Industry Up 81% QoQ, TrendForce, published 2026-06-01, https://www.trendforce.com/presscenter/news/20260601-13070.html
[^S316]: JEDEC Previews Next-Generation DDR6 DRAM, JEDEC, published 2026-11-18, https://www.jedec.org/news/pressreleases/jedec%C2%AE-previews-next-generation-ddr6-dram-higher-performance-greater-capacity
[^S317]: JEDEC Releases New LPDDR6 Standard to Enhance Mobile and AI Memory Performance, JEDEC, published 2025-07-09, https://www.jedec.org/news/pressreleases/jedec%C2%AE-releases-new-lpddr6-standard-enhance-mobile-and-ai-memory-performance
[^S319]: Scaling Memory Bandwidth on AMD EPYC 9006 Server CPUs (white paper), AMD, dated 2026-11-09 (PDF creation date), https://www.amd.com/content/dam/amd/en/documents/epyc-technical-docs/white-papers/scaling-memory-bandwidth-on-amd-epyc-9006-server-cpus.pdf
[^S322]: SK hynix Begins Mass Production of 192GB SOCAMM2, SK hynix via PR Newswire APAC, published 2026-04-20, https://en.prnasia.com/releases/global/sk-hynix-begins-mass-production-of-192gb-socamm2-setting-a-new-standard-for-ai-server-memory-performance--529653.shtml
[^S324]: NVIDIA Cuts Vera CPU Memory Configuration, Highlighting Persistent LPDRAM Supply Constraints, TrendForce, published 2026-06-10, https://www.trendforce.com/presscenter/news/20260610-13090.html
[^S326]: Samsung Expects AI Servers to Lead LPDDR6 Adoption in 2027 as High Costs Slow Mobile Transition, TrendForce News, published 2026-12-17, https://www.trendforce.com/news/2026/12/17/news-samsung-expects-ai-servers-to-lead-lpddr6-adoption-in-2027-as-high-costs-slow-mobile-transition
[^S327]: JEDEC Publishes GDDR7 Graphics Memory Standard, JEDEC, published 2024-03-05, https://www.jedec.org/news/pressreleases/jedec-publishes-gddr7-graphics-memory-standard
[^S331]: Micron Reportedly Rules Out 4F² DRAM Scaling, Backs 6F² and 3D DRAM in Next-Gen Memory Roadmap, TrendForce News, published 2026-10-22, https://www.trendforce.com/news/2026/10/22/news-micron-reportedly-rules-out-4f%C2%B2-dram-scaling-backs-6f%C2%B2-and-3d-dram-in-next-gen-memory-roadmap/
[^S337]: CXMT Accelerates 4F² DRAM Push, Eyes Year-End Server DDR5 RDIMM Launch, TrendForce News, published 2026-10-12, https://www.trendforce.com/news/2026/10/12/news-cxmt-accelerates-4f%C2%B2-dram-push-eyes-year-end-server-ddr5-rdimm-launch/
