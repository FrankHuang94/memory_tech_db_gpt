# HBM 关键技术专利与知识产权

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../03-hbm-deep-dive/04-hbm-key-tech-patents-ip.md)

## 核心要点

- Netlist 在 2026 年为堆叠内存专利定出了价格。三星于 8 月 5 日和解，签订五年期交叉许可，Netlist 最多可获 8.98 亿美元；美光于 10 月 6 日和解，五年共支付 6 亿美元。[^S370][^S371]SK 海力士已于 2021 年 4 月支付 4,000 万美元取得许可，在本章查阅的资料中未见续约公告。[^S381]
- 尚未了结的进口禁令风险由 SK 海力士承担。美国国际贸易委员会（ITC）根据 MonolithIC 3D 的申诉，于 2026 年 3 月立案调查，案号 337-TA-1492，公告将高带宽内存（HBM）DRAM 芯片列为被控产品。[^S373]SK 海力士告知投资者，无法预测结果。[^S273]
- 在专利局胜诉并不能免去许可成本。2026 年 11 月 13 日，联邦巡回上诉法院维持三项 Netlist 专利无效的决定，而美光此前被判赔 4.45 亿美元正是基于这三项专利；此时距美光同意付款已过五周。[^S372]
- 混合键合已经产生许可成本。SK 海力士（2020 年）和美光（2022 年）均已取得现归 Adeia 所有的专利组合的许可；AMD 于 2026 年 3 月取得许可以终止诉讼；据《日经》报道，三星和 SK 海力士都与长江存储（YMTC）就 Xtacking 专利达成交叉许可。[^S375][^S376][^S374][^S332]
- 几项常被称作“HBM 基底裸片”专利的文件，实际覆盖范围更窄。三星的 US12236997B2 和 US12535960B2 要求保护的是 DRAM 阵列内的行锤击（row hammer）计数，HBM 只是其中一个实施例。[^S079][^S080]
- 基底裸片的控制权正向客户转移。英伟达（NVIDIA）的 NVHBM 把英伟达设计的内存控制器放入 HBM 基底裸片，使有价值的接口 IP 从存储厂商转到加速器公司。[^S298]

HBM 专利不适合用“谁的专利最多”来简单排名。商业地位取决于若干专利集群：硅通孔（TSV）堆叠架构、基底裸片与控制逻辑、测试与修复、刷新与通道调度、热机械封装、底部填充与模塑流动、混合键合，以及客户专用基底裸片。一款 HBM 产品可能同时涉及 DRAM 单元与工艺 IP、TSV 集成、封装组装、逻辑电路、物理层（PHY）训练、可靠性固件和系统级内存控制专利。因此，HBM 的知识产权结构更接近先进封装加内存子系统，而非单颗 DRAM 器件。

专利记录也滞后于产品。2025 至 2026 年披露的 HBM4 和 HBM4E 采用 2,048 位接口、定制基底裸片、更高的堆叠和新的散热结构，但许多相关专利族早在数年前就以“semiconductor memory device”或“stacked memory device”之类的通用名称提交。[^S002][^S003][^S038][^S059]本章先按技术控制点梳理专利族，再跟踪谁向谁付费。

```mermaid
flowchart TB
    DRAM["DRAM 核心裸片<br/>单元、修复、刷新、行锤击逻辑"] --> TSV["TSV / 垂直互连<br/>通孔结构、禁布区、冗余"]
    TSV --> Stack["堆叠组装<br/>微凸块、底部填充、模塑、翘曲"]
    Stack --> Base["基底裸片<br/>PHY、命令/地址、RAS<br/>测试、电源、控制器"]
    Base --> Package["2.5D 封装<br/>中介层、硅桥、基板布线"]
    Package --> System["加速器平台<br/>内存控制器、固件、负载调度"]
    Thermal["散热 IP<br/>导热路径、冷却元件<br/>D2D PHY 发热"] --> Stack
    Thermal --> Base
    Test["已知良品裸片与堆叠测试"] --> DRAM
    Test --> Base
    Netlist["Netlist 许可<br/>三星与美光，2026 年"] -.-> Stack
    M3D["MonolithIC 3D<br/>ITC 337-TA-1492 诉 SK 海力士"] -.-> TSV
    Bond["Adeia 与长江存储<br/>混合键合专利"] -.-> Stack
    NVHBM["英伟达 NVHBM<br/>客户自有控制器"] -.-> Base
```

## 专利检索范围

下文所列专利是有代表性的公开记录，不构成自由实施（FTO）分析。检索工具为 Google Patents，关键词包括 HBM、堆叠内存、TSV、基底裸片以及各厂商作为专利权人的名称。本版逐一重读了摘要，凡以往仅凭标题理解而写错的描述，均已更正。权利要求可能被缩小、宣告无效、授予许可或通过设计规避，因此公开文本并不证明其具有阻断效力。到期日为 Google 的估算值，Google 自己也注明这只是假设。

术语是第二个陷阱。SK 海力士在产品报道中使用 Advanced MR-MUF（批量回流模制底部填充），三星使用低电压 TSV 和 Heat Path Block（导热块），美光强调基底裸片和客户专用逻辑定制。[^S003][^S038][^S059][^S062]专利文件可能完全不用这些名称。同一个问题，封装专利可能用树脂、模塑、裸片堆叠、导热孔或重布线层等说法来描述。因此，本章先按问题领域归类 IP，再列举具体专利。

专利组合的数量能说明规模，但参考价值有限。SK 海力士披露，截至 2026 年 3 月 31 日，其单体口径持有韩国专利 4,823 项、海外专利 16,680 项，并告知潜在美国投资者，公司业务并不显著依赖其中任何一项。[^S273]

## 核心 IP 控制点

第一个控制点是垂直堆叠。HBM 依赖多颗 DRAM 裸片、TSV、微凸块或键合界面，以及基底裸片。[^S048][^S049]这一层的专利之所以重要，是因为堆叠良率、信号完整性、热流、裸片减薄和机械应力决定了厂商能否规模出货 12 层和 16 层堆叠产品。

第二个控制点是基底裸片。HBM4 提升了这一层的战略地位：堆叠接口翻倍至 2,048 位，厂商也越来越多地谈到逻辑与基底裸片定制。[^S048][^S002][^S059]基底裸片可以容纳 PHY 电路、测试接口、修复与重映射逻辑、电源管理、命令/地址分配、可靠性、可用性与可维护性（RAS）功能，以及客户专用逻辑。自 2026 年 8 月起，它还可以容纳客户自己的内存控制器：英伟达称，NVHBM 把控制器从加速器裸片移入 HBM 基底裸片，并将由多家存储厂商按同一规格供货。[^S298]

第三个控制点是刷新、调度和通道利用率。只有当主机和堆叠能充分利用通道、存储库（bank）和刷新窗口时，HBM 带宽才有价值。SK 海力士的 US9620194B1 全称为“Stacked memory device having serial to parallel address conversion, refresh control unit, and pipe control unit”，描述的基底裸片会存储弱单元地址，以串行方式发送给各核心裸片，并用它们替代正常刷新地址。[^S081]该专利优先权日在 2015 年，公开日在 2017 年，正处于 HBM2 开发阶段。SK 海力士的 US11894096B2（“Memory systems for high speed scheduling”）先把选中的整行锁存到 I/O 缓冲器，再从中按列读出；HBM 是其中一个封装实施例。[^S086]

第四个控制点是热机械封装。2026 年有关 HBM5 路线图的报道集中在导热路径上：SK 海力士的 iHBM 宣称在裸片间（D2D）PHY 附近加入冷却元件，可使热阻降低 30% 以上；三星的 HBM5 模型则采用 Heat Path Block 散热，并规划使用自家 2nm 基底裸片。[^S061][^S062]这一领域的专利策略，重点已从连接堆叠裸片转向在不牺牲良率的前提下导出高功率堆叠的热量。

## 各层权利要求的主题

在 DRAM 核心层，专利往往看似普通，因为内容不外乎刷新、修复、模式寄存器、行锤击缓解、存储库组织或命令时序。它们与 HBM 的关联来自密度和并行度：堆叠中裸片更多、温度梯度更大、通道更多，单个封装的价值也高得多。三星的行锤击专利和 SK 海力士的弱单元刷新专利属于这一层。[^S079][^S080][^S081]

在 TSV 与互连层，权利要求涉及垂直导电结构、绝缘、应力控制、冗余和对准。其价值体现在实际良率上，因为一个失效的 TSV 就可能毁掉整个堆叠，而且堆叠越高损失越大。这一层还吸引了非实施主体。MonolithIC 3D 的 ITC 申诉就用同一个专利组合同时指向 3D NAND 和 HBM 两条产品线。[^S373]

在基底裸片层，进入 HBM4 和 HBM4E 后，权利要求的战略意义上升，因为基底裸片把标准 HBM 变成了平台专用内存。三星的 US11049584B2 是这组专利中最清楚的例子：其缓冲裸片接收低速外部测试信号，在内部生成频率为其三倍以上的测试信号，因此可用较便宜的晶圆级测试机对堆叠 HBM 裸片做全速测试。[^S085]SK 海力士优先权日在 2024 年的申请 US20260068757A1 是另一例。其基底芯片带有切片控制电路，可协调处于不同刷新模式的各堆叠切片的刷新。[^S082]

在封装层，专利看起来可能像材料或机械发明。模制底部填充、翘曲控制、裸片间距、导热孔和基板贴装，往往决定了一个堆叠是停留在实验室，还是成为通过认证的加速器内存。SK 海力士的 Advanced MR-MUF 通过回流键合多颗芯片，再以模制底部填充加以保护，与散热和堆叠高度控制密切相关。[^S003]2026 年 12 月 27 日进入量产的 8 层堆叠 HBM4E，SK 海力士仍采用这一工艺。[^S282]其价值很大一部分在于工艺窗口：升温曲线、树脂化学成分、空洞控制、裸片压力和检测阈值。

在系统层，权利要求超出了单个堆叠的范围。美光的 CN121195305A 描述了以串联或并联方式连接到处理器的多个 HBM 堆叠，并用辅助通信电路延长堆叠之间的链路。[^S087]Blackwell 级机架说明了这为何重要：消耗 HBM 的平台拥有大量 GPU、机架级冷却和极大的内存容量。[^S058]

## HBM4、HBM4E 与 HBM5 如何改变 IP 筹码

HBM4 提高了 IP 的筹码价值，因为更宽的接口带来更多布线、PHY、测试和电源管理问题。[^S048][^S002]涉及基底裸片测试访问或供电的专利族，即使在 HBM4 放量之前就已提交，也可能因此升值。

HBM4E 使格局的标准化程度下降。美光把定制 HBM 描述为在先进逻辑基底裸片上结合美光专有 IP 与客户专有 IP，并称这类项目需要数年的联合开发。[^S271]美光正与英伟达合作开发 NVHBM，作为其首个定制 HBM4E 产品；2026 年 12 月，美光又宣布了首个定制 HBM5 项目，客户为一家未具名的大客户。[^S271]第二供应商即便符合 JEDEC 公开规格，要匹配定制行为仍可能需要数月的工程工作。

NVHBM 让存储厂商的处境更复杂。如果控制器模块归英伟达所有，并通过 NVLink Fusion 提供给其他芯片设计公司，供应商就成了为客户自有接口代工的合格制造商。英伟达宣称，NVHBM 的带宽比 HBM4E 最多高 30%，HBM 功耗低 15%，并可释放最多 25% 的加速器裸片面积；这些均为厂商数据，未经第三方验证。[^S298]存储厂商仍保有 DRAM、TSV、堆叠和测试 IP，但会让出一部分原本期待由 HBM4E 带来的基底裸片差异化。产品细节见[定制 HBM 与基底裸片](06-hbm4e-custom-hbm-base-die.md)。

另一条标准路线方向相反。JEDEC 于 2026 年 7 月 13 日发布 SPHBM4，编号 JESD330-4。它沿用 HBM4 的 DRAM 裸片，配以新的基底裸片，以 4:1 串行化承载 512 个数据信号，使堆叠可以安装在有机基板上。[^S283]这开辟了新的基底裸片与 SerDes（串行器/解串器）专利领域，也削弱了硅中介层 IP 的控制力。

HBM5 使价值向散热架构转移。SK 海力士的 iHBM 和三星的 Heat Path Block 披露内容，都指向靠近 D2D PHY 和基底裸片的散热结构。[^S061][^S062]因此，检索 HBM5 专利时，除“存储器”外，还应加入散热、封装、冷却、中介层和基底裸片等关键词。

专利年限同样需要留意。美光有一个优先权日在 2008 年的堆叠内存专利族，与任何置于逻辑裸片之上的堆叠 DRAM 都相关，但 Google 估计所列专利将于 2028 年 7 月到期，早于 HBM5 放量。[^S083]尽职调查应逐项追踪权利要求范围、延续申请、司法辖区和到期日，而不是清点公开文本数量。

## 已核实专利记录表

| 记录 | 专利权人与日期 | 摘要实际覆盖的内容 | 与 HBM 的关系 |
|---|---|---|---|
| US12236997B2[^S079] | 三星；优先权日 2022-07-25，2025-02-25 授权；估计 2043 年到期 | 用于行锤击的逐行访问计数器，在预充电时更新 | HBM 是实施例之一，堆叠中每颗裸片重复该电路 |
| US12535960B2[^S080] | 三星；优先权日 2022-06-22，2026-01-27 授权；估计 2043 年到期 | 上电时为行锤击计数器写入随机初始值，并执行锤击刷新 | 同上；属 DRAM 核心 IP，摘要中未见基底裸片权利要求 |
| US11049584B2[^S085] | 三星；优先权日 2019-01-15，2021-06-29 授权；估计 2039 年到期 | 缓冲裸片电路，为堆叠裸片倍增测试信号频率 | 直接相关：堆叠测试成本与已知良品堆叠筛选 |
| US9620194B1[^S081] | SK 海力士；优先权日 2015-11-23，2017-04-11 授权；估计 2036 年到期 | 基底裸片以串行方式向核心裸片发送弱单元地址，做定向刷新 | 直接相关：整个堆叠的刷新与良率管理 |
| US11894096B2[^S086] | SK 海力士；优先权日 2020-06-15，2024-02-06 授权；估计 2041 年到期 | 控制器与内存之间按“行到 I/O 缓冲器”方式调度读取 | 间接相关：通用 DRAM 调度，HBM 封装为一个实施例 |
| US20260068757A1[^S082] | SK 海力士；优先权日 2024-09-02，2026-03-05 公开；审查中 | 由基底芯片的切片控制电路管理各堆叠切片的刷新 | 直接相关：属基底裸片控制，并非堆叠结构专利 |
| US8793460B2[^S083] | 美光；优先权日 2008-07-21，2014-07-29 授权；估计 2028 年到期 | 逻辑裸片为每颗堆叠 DRAM 裸片校正读取时序 | 直接相关，但临近到期 |
| US11755515B2[^S084] | 美光；优先权日 2017-12-11，2023-09-12 授权；估计 2038 年到期 | 在主机协议（如 HBM）与另一种内存之间转换的装置 | 间接相关：让非 HBM 器件服务于 HBM 主机接口 |
| CN121195305A[^S087] | 美光；优先权日 2023-05-02，2025-12-23 公开 | 多个 HBM 堆叠以串联或并联方式连接处理器 | 直接相关：无需增加裸片边缘长度即可为每颗加速器配置更多堆叠 |

## 三星：基底裸片、内存系统与散热集成

三星的 HBM 知识产权地位建立在垂直整合之上。它可以围绕 DRAM 器件、基底裸片逻辑、代工工艺、封装结构、导热路径和完整内存系统提交专利。其 HBM4 把第六代 10nm 级 DRAM 与 4nm 逻辑基底裸片结合；有关 HBM5 模型的报道称，HBM5 将采用自家 2nm 基底裸片。[^S038][^S062]代工业务的业绩已经体现出这一效应：三星把 2026 年第三季度代工业务改善的一部分归因于 HBM 基底裸片销售。[^S270]

本组中三星近期的两项专利属于 DRAM 核心层。US12236997B2 和 US12535960B2 都在存储阵列内保存逐行激活计数，并触发锤击刷新；前者管理计数写回的时机，后者把起始值随机化。[^S079][^S080]它们对 HBM 的价值在于高密度下的可靠性，因为堆叠中每颗裸片都重复这一电路。不应把它们当作三星在基底裸片上领先的证据。

US11049584B2 才是更有说服力的基底裸片实例。[^S085]在缓冲裸片中倍增测试频率具有商业意义：即使 DRAM 单元本身良好，如果测试可见性、修复能力和接口行为不佳，堆叠仍可能不合格；而且高频测试设备价格昂贵。

三星的散热路线图又增加了一层。2026 年 6 月有关模型的报道称，Heat Path Block 已在 HBM4E 样品上得到验证，HBM5 预计不会早于 2028 年量产。[^S062]如果这类结构成为高功率堆叠的标准配置，导热柱、热通道和基底裸片热耦合方面的专利，价值可能不亚于经典的 TSV 专利。

三星也曾提前付费换取使用权。据媒体报道，三星在转向采用晶圆键合的 V10 NAND 之前，于 2025 年 2 月取得长江存储键合专利的许可；它与 Netlist 和解时，HBM 份额正在回升。[^S287][^S370]

## SK 海力士：堆叠执行力、调度与模塑封装诀窍

SK 海力士的执行力放大了其专利地位，不过领先幅度正在收窄。2026 年第三季度其 HBM 收入份额为 44%，一年前为 56%；TrendForce 预计三星将在 2027 年反超。[^S277][^S295]2026 年上半年的报道曾把其份额列为 57% 至 61%。[^S023][^S067]经过实际验证的量产，仍能积累有关良率、散热和失效模式的隐性知识，这是规模更大但未经验证的专利组合所缺乏的。

本章选取的 SK 海力士专利集中在刷新与时序。US9620194B1 由基底裸片分发弱单元地址，US20260068757A1 协调各切片的刷新模式，US11894096B2 优化行缓冲读取。[^S081][^S082][^S086]前两项有共同主题：随着堆叠增高，同一堆叠内各裸片的老化和发热程度不同，基底裸片必须按切片管理刷新。

专利记录之外与 IP 相关的一层是 Advanced MR-MUF。有关 SK 海力士 HBM4 的报道描述了这样的流程：把内存芯片放置在基础衬底上，经一次回流完成键合，再用模制底部填充加以保护。[^S003]保护手段很可能由专利、工艺配方、设备参数和材料供应商协议共同构成。

三家厂商中，SK 海力士面临的美国未决诉讼风险最大。MonolithIC 3D 于 2026 年 2 月 17 日向 ITC 提出申诉，请求颁布有限排除令和停止令。ITC 于 3 月 30 日刊登的公告把被控产品界定为 3D NAND 存储芯片和 HBM DRAM 芯片。[^S373]SK 海力士在美国提交的注册声明草案称，对方主张的七项专利涉及其 DRAM 和 NAND 产品，结果无法预测。[^S273]立案并不等于认定侵权，而且针对最大 HBM 供应商的排除令，会遇到有力的公共利益抗辩。

## 美光：堆叠内存、细粒度架构与定制基底裸片的选择空间

美光的 HBM 知识产权与其 HBM4 和 HBM4E 的推进密切相关。2026 年 3 月，美光为英伟达 Vera Rubin 量产 36 GB 12 层堆叠 HBM4，采用自家 CMOS 基底裸片。[^S002][^S059]HBM4E 改变了这一安排：美光称其采用先进代工逻辑基底裸片、1γ DRAM 和 32Gb 裸片，速率最高 16 Gbps。[^S271]把基底裸片交给代工厂，使美光能用上更好的逻辑工艺，但也让一部分价值链和部分工艺 IP 落到公司之外。

US8793460B2 的优先权日为 2008 年 7 月 21 日，描述了为每颗堆叠 DRAM 裸片调整选通时序的逻辑裸片。[^S083]它说明堆叠内存的构想比 AI 带动的 HBM 热潮早了十多年，而其剩余保护期已不长。US11755515B2 的范围比标题所示更窄。它覆盖的是一种转换装置，使采用某种内存协议的主机（以 HBM 为示例）能够使用采用另一种协议的内存。[^S084]这可能与 SPHBM4 类接口，或与在 HBM 主机上连接其他内存有关。

CN121195305A 是本章所列美光专利中最具前瞻性的一项。[^S087]以菊花链方式串接多个堆叠，可以缓解封装边缘长度的限制。美光在 2026 年 12 月称，2028 年规划中的加速器配置，每颗加速器将使用更多 HBM4E 堆叠位。[^S271]

三家之中，美光的诉讼最多。Netlist 相关案件已经了结，但长江存储仍在美国加利福尼亚州和得克萨斯州、中国、英国及德国对其提起诉讼，涉及 3D NAND，部分案件还涉及 DDR5 和 LPDRAM。[^S272]2026 年 10 月 6 日，慕尼黑一家法院认定美光部分 3D NAND 产品侵犯长江存储的两项实用新型。美光提交 10-Q 报告时，该禁令尚未生效，因为上诉法院要求长江存储先提供担保。[^S272]已披露的诉由均未提及 HBM。

## 2021 至 2026 年许可与诉讼记录

| 日期 | 当事方 | 结果或状态 | 与 HBM 的关系 |
|---|---|---|---|
| 2021-04 | Netlist 与 SK 海力士 | 支付 4,000 万美元，专利交叉许可，并签订内存供应协议[^S381] | 早前纠纷涉及 RDIMM 和 LRDIMM；目前状态未披露 |
| 2026-03-09 | Adeia 与 AMD | 多年期许可，终结得克萨斯州两宗诉讼（涉及 10 项专利）以及针对 3D V-Cache 的 ITC 申请；未公布付款条款[^S374] | 专利组合涵盖混合键合与封装；说明专利权人不仅会起诉晶圆厂，也会起诉芯片设计公司 |
| 2026-03-26 | MonolithIC 3D 诉 SK 海力士与铠侠 | ITC 立案，案号 337-TA-1492；未决[^S373][^S273] | HBM DRAM 芯片被列为被控产品 |
| 2026-08-05 | Netlist 与三星 | 五年期交叉许可、产品供应、技术合作，并购买 1,000 万股 Netlist 股票；协议期内最高 8.98 亿美元[^S370][^S371] | 三星获得 Netlist 服务器 DIMM 与 HBM 专利的使用权 |
| 2026-10-06 | Netlist 与美光 | 6 亿美元，自 2026 年第四季度至 2031 年第三季度每季支付 3,000 万美元；五年期许可；全部案件终结[^S371] | 了结了一周前提交的 HBM 专利 ITC 申诉，该申诉还列有博通、Google 和英伟达 |
| 2026-10-06 | 长江存储诉美光，慕尼黑 | 认定侵犯两项实用新型；在提供担保前禁令不生效[^S272] | 目前仅涉及 NAND |
| 2026-11-03 | 韩美半导体与 Hanwha Semitech | 双方同意就互诉的热压键合机专利案进行调解；开庭延期[^S378] | 热压键合机用于堆叠 HBM 裸片；任何一方受到禁令都会影响设备选择 |
| 2026-11-13 | Netlist 与美光，联邦巡回上诉法院 | 维持 '417、'215 和 '912 专利无效，4.45 亿美元判决即以这三项专利为依据[^S372] | 美光此前已签约；其他潜在被许可方在这三项专利上获得更多谈判筹码 |
| 2026-11-25（报道日期） | 长江存储与三星、SK 海力士 | 《日经》报道，交叉许可涵盖 Xtacking 的部分内容[^S332] | 目前用于 NAND 晶圆键合；与未来采用键合工艺的 HBM 相关 |

从规律看，把客户列为被告的许可方更占上风。Netlist 在 2026 年 6 月针对三星的行动以 US 12,646,537（“Memory Package Having Stacked Array Dies and Reduced Driver Load”）为核心，9 月针对美光的申诉则把博通、Google 和英伟达一并列入。[^S370][^S371]加速器公司没有理由冒着进口禁令的风险为存储厂商的专利立场辩护，而利润率创下纪录的存储厂商完全有理由付费。从规模看，美光每季度 3,000 万美元的费用，不到其截至 2026 年 12 月 3 日的季度收入 636 亿美元的 0.1%（推算值）。[^S371][^S271]因此，对这些厂商而言，专利成本主要是信息披露和时间安排问题，对盈利影响很小。

## 混合键合与下一层 IP

已量产的 HBM 仍依赖 TSV、微凸块，以及模塑或薄膜底部填充。当凸块间距、堆叠高度、导热路径或每位元能耗要求更紧密的连接时，混合键合才会登场。各厂商预计何时采用，见 [HBM 各代产品](02-hbm-generations.md)。2026 年底需求转向 8 层堆叠，降低了短期内的紧迫性，因为层数减少，放宽了促使业界采用无凸块键合的高度限制。[^S282]

专利所有权集中在 HBM 厂商之外。TrendForce 转引的统计显示，2017 年至 2024 年 1 月，长江存储公开了 119 项混合键合专利；截至 2023 年，三星为 83 项，SK 海力士为 11 项。[^S332]Adeia 的前身是 Xperi 的知识产权许可部门，对外许可另一个大型专利组合。[^S376]SK 海力士 2020 年的协议包括 DBI Ultra 裸片对晶圆键合的技术转移，技术所有方称其可用于 8、12 和 16 层堆叠。[^S375]美光于 2022 年取得同一系列混合键合 IP 的使用权。[^S376]

《日经》对长江存储许可的解释是，400 层以上的晶圆键合 NAND 很难绕开长江存储的权利要求。[^S332]如果厂商直接键合裸片或晶圆，HBM 也可能遇到同样的问题。这还带来政治风险：长江存储被列入美国实体清单，韩国 HBM 向长江存储支付专利费会引起关注。[^S287]报道未给出财务条款。

工艺不同，专利风险也不同。微凸块加底部填充的堆叠，由凸块几何形状、树脂流动、回流和翘曲方面的权利要求保护。混合键合则增加了表面处理、铜焊盘冶金、介质界面、活化、对准和退火方面的权利要求。它还使工艺更趋保密，因为清洗、粗糙度或对准的微小变化就能决定良率。最强的护城河可能在于集成诀窍，而这在公开文献中只能看到一部分。

## 许可、交叉许可与商业秘密

三家存储厂商都拥有庞大的 DRAM 专利组合和长期的交叉许可历史，在供应短缺期间也有强烈动机避免相互起诉。上文所列 2026 年的诉讼与申诉，均由专利许可公司、设备厂商或一家中国 NAND 竞争对手提起，没有一宗发生在三星、SK 海力士与美光之间。

商业秘密与公开专利同样重要。MR-MUF 配方、TSV 填充条件、晶圆减薄参数、微凸块冶金、堆叠测试算法、老化筛选和良率学习数据，都很难从专利摘要中推断出来。[^S003]韩国法院如今把此类泄密视为重罪，但与 HBM 直接相关的案例比新闻标题所暗示的要少：

- 2026 年 10 月 22 日，首尔高等法院把一名三星前员工的刑期从七年减至五年，其罪名是向长鑫存储（CXMT）泄露并使用 18nm DRAM 技术。法院指出，他负责设备投资，并未参与芯片开发。涉案工艺方案由另一名工程师于 2016 年手抄在 12 页纸上。[^S380]
- 2026 年 8 月，同一法院维持对一名 SK 海力士前员工 18 个月监禁的判决。此人在向华为关联公司求职期间带走图像传感器资料。至于与 HBM 有关的混合键合文件，一审法院判其无罪，理由是其中的技术不符合政府对先进技术的定义。[^S379]

第二起案件对尽职调查有参考意义。如果官方技术清单滞后于产业，厂商视为关键的键合诀窍可能得不到法定保护。

标准也影响专利的可执行性。JEDEC 接口会带来标准必要专利方面的考量；在双方和解之前，三星曾指控 Netlist 未按合理条款许可与 JEDEC 相关的专利。[^S370]定制的 HBM4E 基底裸片可能完全不在标准互操作性范围内，IP 问题因此转入双边实施合同。

## 观察要点

第一项是 337-TA-1492 案的 ITC 日程，以及 SK 海力士是否会按 2026 年更高的价格水平与 Netlist 签订新许可。[^S373][^S371]此类案件通常以和解告终。如果在 HBM 供应实行配额分配期间，初步裁定认定侵权，对英伟达和 Google 的影响将不亚于对 SK 海力士的影响。

第二项是 NVHBM 与定制 HBM5 之下基底裸片 IP 的归属。应向供应商提出的问题包括：控制器归谁所有，谁可以把 PHY 用于其他客户，第二供应商能否制造相同的基底裸片。[^S298][^S271]

第三项是散热 IP。在 HBM5 到来之前，导热柱、嵌入式冷却元件和 D2D PHY 散热方面的专利申请应会增加。[^S061][^S062]

第四项是混合键合专利费。SK 海力士和美光的协议分别签于 2020 年和 2022 年，条款保密，因此续约时间不明。[^S375][^S376]Adeia 于 2025 年 11 月起诉 AMD，四个月后和解，说明产品一旦出货，它会迅速行动。[^S374]

第五项是设备。韩美半导体与 Hanwha Semitech 之间的调解，通常在申请后三个月内完成；若调解失败，双方可回到法院。[^S378]

HBM 知识产权是分层的。堆叠内存的基础专利正在老化，当前申请集中于基底裸片中的刷新与测试电路，争夺焦点则转向键合技术和客户自有的控制器。实力最强的供应商会同时保护所有这些层面：有的靠专利，有的靠商业秘密，有的靠竞争对手无法迅速复制的认证数据。

## 来源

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
