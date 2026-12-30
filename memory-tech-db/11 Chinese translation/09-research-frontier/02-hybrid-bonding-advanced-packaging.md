# 混合键合与先进封装

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../09-research-frontier/02-hybrid-bonding-advanced-packaging.md)

## 核心要点

- 混合键合在 NAND 和逻辑芯片中已经量产，在高带宽内存（HBM）中仍处于认证阶段。铠侠、闪迪和长江存储（YMTC）已出货键合 NAND，三星和 SK 海力士在 V10 一代转向这项技术，美光将在 2027 年下半年跟进。[^S271][^S584]AMD 和英特尔已出货采用混合键合的处理器。[^S335]
- HBM 采用混合键合的时间再度推迟。SK 海力士排除了在 HBM4E 上采用的可能，并要求良率达到 90–98% 才会导入，这意味着要等到 HBM5。[^S336][^S578]三星仍在开发 16 层 HBM4E，它可能成为首款采用混合键合的产品。[^S576][^S335]
- DRAM 本身带来的键合市场，可能比 HBM 堆叠更大。三星的 D0A、美光的 1ε，以及 SK 海力士和长鑫存储（CXMT）的垂直栅芯片，都把单元晶圆与外围电路晶圆键合在一起。[^S299][^S561][^S565]
- 设备需求已先于 HBM 放量而上升。2026 年前九个月，Besi 的混合键合订单超过 2025 年全年的两倍，客户达 23 家，累计需求超过 215 台。[^S575]
- 间距领先者是代工厂：台积电的 SoIC 目前为 6 µm，目标是 2029 年达到 4.5 µm；英特尔的出货产品为 9 µm，目标为 3 µm。[^S335]
- CoWoS 的替代封装方案正在推进，且不依赖混合键合。英特尔称 EMIB-T 已用三大存储厂商的 HBM 完成验证；台积电基于面板的 CoPoS 预计要到 2029–2030 年才会用于产品。[^S057][^S598]

混合键合让封装开始接近晶圆制造。其过程是：先制备极为平整的介质和铜表面，以精细间距对准，在室温下形成介质键合，再通过加热形成铜与铜的连接。AI 加速器、HBM、芯粒、3D NAND 和未来在逻辑芯片上堆叠内存的结构，都需要比焊料凸块更高的带宽、更低的单位位元能耗和更小的高度。[^S248][^S249]

```mermaid
flowchart TB
    Need["AI 封装与存储器微缩需求"] --> Pitch["更细的互连间距"]
    Need --> Energy["更低的单位位元能耗"]
    Need --> Height["更低的堆叠高度与热阻"]
    Pitch --> Hybrid["混合键合"]
    Energy --> Hybrid
    Height --> Hybrid
    Hybrid --> Vol["已量产<br/>键合 NAND、图像传感器、<br/>SoIC、Foveros Direct"]
    Hybrid --> Qual["认证中<br/>HBM5 级堆叠、<br/>外围电路键合 DRAM"]
    Hybrid --> Res["研究中<br/>3D DRAM、vHBM 与 zHBM、<br/>晶圆级互连网络"]
```

“混合键合”一词涵盖几种流程。裸片对晶圆键合把已知良品裸片（KGD）贴装到晶圆上。晶圆对晶圆键合把两片完整晶圆结合在一起，互连密度最高，但两片晶圆的尺寸、版图和良率都必须匹配。熔融键合只结合介质层，之后再制作通孔。本章讨论它对存储器和半导体设备的影响，包括工艺模块、良率关口、采用进度和间距路线图。

## 工艺流程

键合表面必须平整、洁净，并经过化学处理，否则界面会产生空洞。[^S249]铜等金属可以通过加热加压结合，但氧化、温度均匀性、热膨胀失配和表面处理都很关键。[^S250]混合键合必须同时满足这两方面的要求。抛光后介质表面的起伏只能在 0.2 nm 左右；铜焊盘必须比介质面低几纳米，以便在 200–300 °C 下膨胀并相互接触；一颗亚微米颗粒就可能造成波及许多焊盘的空洞。[^S335]

```mermaid
flowchart TB
    CMP["CMP<br/>表面平整度、碟形凹陷、侵蚀"] --> Clean["CMP 后与键合前清洗<br/>颗粒、有机物、氧化物"]
    Clean --> Activate["表面活化<br/>为介质键合做准备"]
    Activate --> Align["对准<br/>晶圆对晶圆或裸片对晶圆"]
    Align --> Prebond["室温预键合<br/>介质接触"]
    Prebond --> Anneal["退火 / 铜膨胀<br/>Cu-Cu 电气连接"]
    Anneal --> Inspect["空洞、套刻、电阻、可靠性检测"]
```

化学机械抛光（CMP）必须避免铜的碟形凹陷和介质侵蚀，清洗必须去除颗粒而不损伤表面，对准必须在晶圆弯曲和裸片变形的情况下仍保持精度，检测则必须在器件进入昂贵的堆叠之前发现空洞。

## 各产品的采用进度

| 产品 | 键合类型 | 2026 年底状态 | 下一个标志 |
|---|---|---|---|
| 3D NAND，阵列对 CMOS | 晶圆对晶圆 | 铠侠/闪迪和长江存储已量产；三星 V10 和 SK 海力士 375 层正在爬坡[^S583][^S584] | 美光 G11，2027 年下半年[^S271] |
| 逻辑对逻辑、缓存对逻辑 | 裸片对晶圆 | 已量产：AMD 采用 SoIC，英特尔 Clearwater Forest 采用 Foveros Direct[^S335] | 2029 年 SoIC 达到 4.5 µm[^S335] |
| DRAM，单元对外围电路 | 晶圆对晶圆 | 三星、SK 海力士（熔融键合）和长鑫存储已有测试芯片[^S561][^S563] | 据报道，三星 D0A 于 2027 年下半年转入产线[^S565] |
| HBM，裸片对裸片 | 裸片对晶圆 | SK 海力士已验证 12 层；三星已有样品[^S577] | 首款明确的产品：16 层 HBM4E 或 HBM5[^S578] |
| HBM，多晶圆堆叠 | 晶圆叠晶圆 | 华为五层定制 HBM 论文[^S561] | 披露良率和 DRAM 来源 |
| 处理器上堆叠内存 | 裸片对晶圆或晶圆叠晶圆 | 美光 vHBM 和三星 zHBM 在开发中[^S569][^S573] | Besi 预计 2020 年代末 DRAM 将直接键合到加速器上[^S575] |
| NAND，单元晶圆对单元晶圆 | 晶圆对晶圆 | 三星 900 层级研究[^S562] | 500 层以上节点的方案选择 |

## 存储器为何重视混合键合

存储器很适合采用混合键合，因为它的密度和带宽都取决于物理结构。铠侠分别制造存储单元晶圆和 CMOS 晶圆，再键合起来，以改善密度、性能和能效。[^S174][^S005]三星称，V10 的外围电路更快、更高效，同样得益于这种做法。[^S581]高带宽闪存（HBF）延续了这一技术脉络，首个规范包含 8 层和 16 层 NAND 堆叠以及 UCIe 接口。[^S099][^S284]

```mermaid
flowchart LR
    NAND["3D NAND<br/>阵列晶圆 + CMOS 晶圆"] --> HB["键合工艺基础"]
    DRAM["键合 DRAM<br/>单元晶圆 + 外围电路晶圆"] --> HB
    HBM["HBM 堆叠<br/>从微凸块到 18 µm 以下焊盘"] --> HB
    Chiplets["AI 芯粒 + 基底裸片"] --> HB
    HB --> Capex["CMP、清洗、键合机、量测、检测"]
```

### HBM：各厂商的立场

| 厂商 | 量产方法 | 对混合键合的立场 |
|---|---|---|
| SK 海力士 | 直至 HBM4E 均采用先进批量回流模制底部填充（Advanced MR-MUF）[^S282] | 对 HBM4E 尚不成熟；最早用于 HBM5，面向 20 层及以上堆叠。已验证 12 层样品。条件是良率达到 90–98%，且技术可沿用三至五年[^S336][^S577][^S578] |
| 三星 | 热压非导电膜（TC-NCF）[^S567] | 宣称热阻比热压键合低 20% 以上。[^S335]媒体报道认为，16 层 HBM4E 可能部分采用，HBM5 则会广泛采用[^S576][^S578] |
| 美光 | 尚未宣布在 HBM4 或 HBM4E 上采用混合键合 | 计划把混合键合用于置于处理器之上的 vHBM 和 vEIM[^S569] |

有三个因素推迟了切换时点。第一，HBM4 的高度上限从 720 µm 提高到 775 µm，据报道 JEDEC 正考虑为 20 层 HBM5 设定 900–1,000 µm 的上限。[^S576]第二，客户转而采用数量更多、层数更少的堆叠，SK 海力士因此以 8 层规格推出 HBM4E。[^S282]第三，存储器严重短缺，供应商更愿意沿用良率已知的工艺。[^S575]

堆叠高度并不是唯一的触发因素。Besi 管理层认为，混合键合能改善能耗、延迟、带宽和散热，因此未来两年会在多种堆叠高度上得到采用，并称三大存储厂商都在继续开发。[^S575]SK 海力士自己的数据支持散热方面的理由：在 20 层堆叠下，热阻比 TC-NCF 低约 35%，比 MR-MUF 低约 25%；键合间距小于 18 µm，而目前为 30 µm。[^S336][^S572]一方希望卖出更多键合机，另一方已有大量 MR-MUF 产能，对同样的事实自然各有侧重。

## 晶圆对晶圆与裸片对晶圆

如果两片晶圆相互匹配，晶圆对晶圆键合可以实现很高的密度和对准精度，但良率风险会成倍放大：任何一片晶圆上的缺陷都可能使键合区域报废。裸片对晶圆键合允许制造商只贴装已知良品裸片，便于管控良率，但需要高产能的拾取、贴装和键合设备，以及精确的裸片级对准。存储器的应用也沿这条界线分开。CMOS 键合阵列（CBA）NAND 可以采用晶圆对晶圆键合，因为阵列晶圆和 CMOS 晶圆可以按匹配的层来设计。HBM 或芯粒组装通常必须严格使用已知良品裸片，因为单颗裸片昂贵，而且堆叠良率呈非线性变化。

```mermaid
flowchart TB
    Choice["键合形式"] --> W2W["晶圆对晶圆<br/>密度最高、晶圆需匹配"]
    Choice --> D2W["裸片对晶圆<br/>可控制 KGD、贴装更复杂"]
    W2W --> Risk1["两片晶圆良率相乘的风险"]
    W2W --> Use1["CBA NAND、图像传感器、<br/>晶圆级研究"]
    D2W --> Risk2["产能与裸片对准风险"]
    D2W --> Use2["芯粒、逻辑/缓存堆叠、<br/>HBM 相关流程"]
```

键合 DRAM 使存储器向晶圆对晶圆一侧靠拢。同一产品的单元晶圆和外围电路晶圆裸片尺寸相同，因此主要的良率问题是：两片晶圆和键合步骤的损失相乘之后，是否会超过节省面积带来的收益。据报道，三星宣称键合可使每片晶圆的裸片数增加 20% 以上。[^S568]按算术推算，如果第二片晶圆和键合步骤合计使良率下降约 17%（1 除以 1.2），这部分收益就会被抵消，而这还没有计入第二片晶圆的成本。

裸片对晶圆的瓶颈是产能。应用材料和 Besi 称，其 Kinex 集成产线每小时约可贴装 1,600 次；Besi 自有键合机的额定产能接近每小时 2,000 颗裸片。[^S335]

近期研究正在把这种取舍量化。2026 年 3 月的一篇晶圆对晶圆键合论文把键合视为流体与结构的耦合问题，晶圆变形与滞留空气相互作用；研究发现，键合波前的行为对初始间隙、空气黏度和界面能呈非线性敏感。[^S251]因此，混合键合良率可能因静态对准规格无法体现的原因而失效。晶圆弯曲、滞留空气、表面能、颗粒和局部形貌都会影响空洞的形成。

## 间距路线图

| 平台 | 目前 | 官方公布或报道的目标 |
|---|---|---|
| 台积电 SoIC | 2023 年 9 µm，2025 年 6 µm[^S335] | 2029 年达到 4.5 µm，实现 A14 对 A14 堆叠[^S335] |
| 英特尔 Foveros Direct | Clearwater Forest 为 9 µm[^S335] | 第二代为 3 µm[^S335] |
| HBM 微凸块 | 采用 MR-MUF 时约 30 µm[^S336] | 采用无助焊剂热压键合，焊盘 10–20 µm[^S575] |
| HBM 混合键合 | 样品 | 18 µm 以下[^S336] |
| 仅含阵列的 HBM 概念（imec） | 测试样件小于 2 µm[^S442] | 研究 |
| 裸片对晶圆的最佳结果 | 1 µm，CEA-Leti，ECTC 2026[^S335] | 研究 |

从表中可以看出，存储器为何不是间距上的领先者。HBM 只需从 30 µm 适度缩小，难点在于把洁净的键合重复 16 至 20 次。键合 DRAM 和仅含阵列的 HBM 需要精细得多的间距，但只有一到两个键合界面。

## 对设计与 EDA 的影响

混合键合使封装接口成为有源晶圆或裸片之间的一层高密度电气连接。设计者必须处理焊盘阵列、禁布区、散热路径、供电、测试接入、修复和失效隔离。工具需要支持考虑封装影响的参数提取、跨裸片边界的设计规则检查与版图原理图一致性检查（DRC/LVS）、热电联合仿真，以及考虑良率的布局。[^S227][^S228][^S229]

晶圆级混合键合研究展示了设计空间能扩展到多大。2026 年 3 月一篇关于晶圆叠晶圆混合键合系统的论文认为，键合晶圆可在各光罩区之间提供超高带宽，并针对通信拓扑研究了光罩区的布置策略。论文称，与基准相比，吞吐量最高提升 250%，延迟最多降低 36%，每传输一字节的能耗最多降低 38%。[^S252]这项工作尚处研究阶段。

## CoWoS、CoPoS、EMIB-T 与 SoIC

先进封装已成为代工竞争的一部分，而其中大多数方案仍使用凸块。

- **CoWoS** 仍是大型 AI 处理器的主流参照方案。台积电称，晶圆级工艺可扩展到 14 倍光罩尺寸。[^S057]
- **CoPoS** 用 310 × 310 mm 面板取代圆形中介层晶圆。台积电首条试产线原定于 2026 年 6 月建成。台积电称，面板工艺远不如晶圆工艺成熟；Tom's Hardware 判断，首批产品更可能在 2029 年或 2030 年出现。[^S057]
- **EMIB-T** 在英特尔的嵌入式桥接中加入硅通孔（TSV），用于垂直供电。英特尔 12 月表示，三大供应商的 HBM 均已在约 9 倍光罩尺寸（约 120 × 120 mm）的封装上完成验证，并点名微软为客户，称已开始初步生产。[^S598]这一说法出自英特尔，目前尚未展示任何客户产品。英特尔早先的测试样件曾把 18A 芯粒与 12 个 HBM4 级堆叠组合，并描述过最多搭配 24 个 HBM5 堆叠的方案。[^S253][^S254]
- **SoIC 与 Foveros Direct** 是位于上述封装内部的混合键合层，因此一颗处理器可以在逻辑裸片之间采用混合键合，同时用微凸块连接 HBM。

存储厂商必须让每种 HBM 堆叠分别通过其中几条路线的认证。SK 海力士报告称，在先进基板上，逻辑裸片低介电常数（low-k）层承受的应力最高达到硅中介层方案的 2.5 倍。[^S562]

## 存储器的采用顺序

2026 年年中时，看起来较可能的顺序是 HBM 排在 NAND 之后、位居第二。目前的证据支持另一种顺序：先是 NAND，然后是 DRAM 的单元对外围电路键合以及逻辑芯片上的定制内存；而堆叠式 HBM 裸片要到高度、带宽或散热限制使其别无选择时才会采用。

```mermaid
flowchart TB
    NAND["键合 NAND<br/>已量产，2027 年各大厂商全部采用"] --> DRAM2["外围电路键合 DRAM<br/>2027 年下半年起转入产线"]
    Logic["SoIC 与 Foveros Direct<br/>逻辑堆叠已量产"] --> VMEM["处理器上堆叠内存<br/>vHBM、zHBM，2020 年代末"]
    DRAM2 --> VMEM
    DRAM2 --> HBM5["HBM5 与 20 层堆叠<br/>2029-2030 年前后"]
    TCB["无助焊剂热压键合<br/>10-20 µm 焊盘"] --> HBM5
    HBM5 --> VMEM
```

中国走的是自己的路线。长江存储的 Xtacking（晶栈）经验涵盖大批量晶圆键合，因此对国产 HBM 和 DRAM 有借鉴意义；该公司正在此基础上开发 4F² LPDDR5 产品。[^S255][^S287][^S288]长鑫存储在其 ISSCC 2027 的 DDR5 芯片中采用了铜混合键合。[^S561]对于没有 EUV 的公司，键合可以带来光刻无法实现的密度。

## 设备与材料

| 供应商 | 定位 | 最新证据 |
|---|---|---|
| Besi | 裸片对晶圆混合键合机的领先厂商；TC Next 用于无助焊剂热压键合 | 2026 年第三季度订单 3.426 亿欧元，同比增长 96%。一家领先的存储厂商同时订购了这两类设备。贴装精度约 50 nm 的机型已在出货，25 nm 机型在开发中[^S575] |
| 应用材料 | CMP、等离子体预处理，以及与 Besi 合作的 Kinex 集成产线 | 向 SK 海力士供应了首条以量产为目标的产线，金额约 200 亿韩元。[^S577]推出面向混合键合的新 CMP 平台[^S589] |
| ASMPT | 用于逻辑和 HBM 的热压键合机；与 EV Group 合作混合键合 | 获得 HBM 重复订单，但新设备的决策时间取决于 HBM4 的推出进度。正与一家主要存储厂商开展独家联合评估[^S335][^S599] |
| 韩华 Semitech | 混合键合机处于客户评估阶段 | 设备即将送至 SK 海力士进行质量测试[^S577] |
| SEMES | 三星关联公司 | 混合键合机正在三星测试，据称成熟度较低[^S577] |
| 韩美半导体 | 用于 HBM 的热压键合机 | 受益于混合键合延后；推出面向更大裸片的宽幅键合机[^S576] |

Besi 预计第四季度营收基本持平，波动在 5% 以内，原因是部分客户按 2027 年上半年的产能计划调整了交付时间。[^S575]因此，订单比近期营收更能反映趋势。政策是另一个变量：混合键合机属于《出口管制现代化法案》（Export Controls Modernization Act）覆盖的设备；该法案已于 12 月获国会通过，但截至 12 月 28 日尚未确认成为法律。[^S289][^S290]

除键合机外，混合键合的普及还会拉动 CMP、清洗、等离子体活化、晶圆搬运、X 射线与声学检测以及失效分析的需求。东京电子（TEL）、应用材料、泛林集团、科磊（KLA）和 Entegris 都有产品覆盖这些环节。[^S199][^S201][^S202][^S203][^S216]

## 失效模式与关注清单

主要失效模式包括空洞、颗粒、套刻误差、铜碟形凹陷、介质侵蚀、铜接触不完全、接触电阻过高、分层、晶圆弯曲、裸片偏移、滞留空气、热应力，以及循环后出现的潜在可靠性失效。这些缺陷难以处理，因为它们可能埋在界面内，光学手段看不到，而且发现得越晚代价越高。先进封装需要能看清复杂内部结构的无损检测。[^S206]

需要跟踪的信号：

- HBM5 正式公布的厚度上限，以及首批 HBM5 样品采用的键合方法。
- SK 海力士在首条产线通过认证后，是否会下达第二笔、规模更大的混合键合机订单。
- 三星 D0A 转入量产线的情况，以及所用的键合类型。
- 美光 G11 的良率，可借此推断其 1ε DRAM 键合的情况。
- Besi 混合键合订单中存储客户的占比，以及 ASMPT、韩华或 SEMES 是否拿到量产订单。
- 出货产品的实际间距。演示中的间距几乎不能说明良率。
- 专利风险：Adeia 已就混合键合起诉 AMD，三星则已取得长江存储的专利授权。[^S287][^S335]

混合键合是一套工艺生态，任何单一设备或供应商都无法独占其价值。价值分布在多类企业之间：有键合 NAND 经验的存储厂商，拥有 3D 堆叠产线的代工厂，表面处理和键合机供应商，化学品已通过认证的材料厂商，以及能为多裸片堆叠做签核的 EDA 厂商。2027 年，存储器面临的首要约束是多个键合界面逐层累积后的良率，其次是第二片晶圆的成本。

## 来源

[^S057]: TSMC says panel packaging won't replace CoWoS anytime soon for the largest future AI processors, Tom's Hardware, published 2026-06-16, https://www.tomshardware.com/tech-industry/semiconductors/tsmc-says-panel-packaging-wont-replace-cowos-anytime-soon-for-the-largest-future-ai-processors-wafer-level-tech-can-scale-to-58-massive-dies-in-one-package
[^S099]: SanDisk and SK hynix to standardize High Bandwidth Flash memory, Tom's Hardware, published 2025-08-07, https://www.tomshardware.com/tech-industry/sandisk-and-sk-hynix-join-forces-to-standardize-high-bandwidth-flash-memory-a-nand-based-alternative-to-hbm-for-ai-gpus-move-could-enable-8-16x-higher-capacity-compared-to-dram
[^S174]: 3D Flash Memory BiCS FLASH product page, Kioxia, accessed 2026-07-06, no stable page publish date listed, https://www.kioxia.com/en-jp/business/memory/bics.html
[^S005]: Kioxia and SanDisk start shipping BiCS9 3D NAND samples, Tom's Hardware, published 2025-07-27, https://www.tomshardware.com/pc-components/storage/kioxia-and-sandisk-start-shipping-bics9-3d-nand-samples-hybrid-design-combining-112-layer-bics5-with-modern-cba-and-ddr6-0-interface-for-higher-performance-and-cost-efficiency
[^S199]: Product Library, Applied Materials, accessed 2026-07-06, no stable page publish date listed, https://www.appliedmaterials.com/us/en/product-library.html
[^S201]: Products, Lam Research, accessed 2026-07-06, no stable page publish date listed, https://www.lamresearch.com/products/
[^S202]: Products and Services, Tokyo Electron, accessed 2026-07-06, no stable page publish date listed, https://www.tel.com/product/
[^S203]: Products, KLA, accessed 2026-07-06, no stable page publish date listed, https://www.kla.com/products
[^S206]: Design Guidelines for In-line X-ray Inspection in Advanced Packaging Technology: A CoWoS Case Study, arXiv, published 2026-06-24, https://arxiv.org/abs/2606.26430
[^S216]: Product Catalog, Entegris, accessed 2026-07-06, no stable page publish date listed, https://www.entegris.com/en/home/products.html
[^S227]: CLIPGen: A Chiplet Link IP Modeling and Generation Framework for 2.5D Architecture Exploration, arXiv, published 2026-05-26, https://arxiv.org/abs/2605.27757
[^S228]: 3D-ICE 4.0: Accurate and efficient thermal modeling for 2.5D/3D heterogeneous chiplet systems, arXiv, published 2025-12-05, https://arxiv.org/abs/2512.05823
[^S229]: Toward Mitigating Process-Induced Performance Degradation in 3.5D Heterogeneous Packages via Pre-Silicon Firmware Co-Optimization, arXiv, published 2026-06-24, https://arxiv.org/abs/2606.26176
[^S248]: Advanced packaging overview, Wikipedia, crawled 2026-03, no stable page publish date listed, https://en.wikipedia.org/wiki/Advanced_packaging_(semiconductors)
[^S249]: Direct bonding overview, Wikipedia, crawled 2026-04, no stable page publish date listed, https://en.wikipedia.org/wiki/Direct_bonding
[^S250]: Thermocompression bonding overview, Wikipedia, crawled 2026-03, no stable page publish date listed, https://en.wikipedia.org/wiki/Thermocompression_bonding
[^S251]: Wafer-to-Wafer Bonding: Part I - The Coupled Physics Problem and the 2D Finite Element Implementation, arXiv, published 2026-03-24, https://arxiv.org/abs/2603.22827
[^S252]: Network Design for Wafer-Scale Systems with Wafer-on-Wafer Hybrid Bonding, arXiv, published 2026-03-05, https://arxiv.org/abs/2603.05266
[^S253]: Intel shows off leading-edge tech with massive AI processor test vehicle, Tom's Hardware, published 2026-02, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/semiconductors/intel-shows-off-leading-edge-tech-with-massive-ai-processor-test-vehicle-huge-chip-features-four-logic-tiles-12-hbm4-stacks-and-8x-reticle-size
[^S254]: Intel displays tech to build extreme multi-chiplet packages 12 times the size of the largest AI processors, Tom's Hardware, published 2025-12, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/semiconductors/intel-displays-tech-to-build-extreme-multi-chiplet-packages-12-times-the-size-of-the-largest-ai-processors-beating-tsmcs-planned-biggest-floorplan-the-size-of-a-cellphone-armed-with-hbm5-14a-compute-tiles-and-18a-sram
[^S255]: YMTC and CXMT team up to accelerate Chinese domestic HBM production, Tom's Hardware, published 2025-09, exact day not captured in accessed search result, https://www.tomshardware.com/pc-components/ram/ymtc-partners-with-cxmt-for-hbm
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S288]: YMTC Files for Landmark IPO After Climbing to No. 3 in Global NAND Race, With DRAM Next, Counterpoint Research, published 2026-10-13, https://counterpointresearch.com/en/insights/ymtc-files-for-landmark-ipo-after-climbing-to-no-3-in-global-nand-race-with-dram-next
[^S289]: The Export Controls Modernization Act Passes Congress, Baker McKenzie, published 2026-12-24, https://sanctionsnews.bakermckenzie.com/the-export-controls-modernization-act-passes-congress-tighter-ai-chip-controls-chip-security-requirements-and-more/
[^S290]: Trump says he won't sign chip export control bill but will let it become law, ABC News, published 2026-12-28, https://abcnews.com/Politics/trump-sign-chip-export-control-bill-become-law/story?id=139199507
[^S299]: Micron's Technology Webinar Routes DRAM Scaling to 3D, Futurum Group, published 2026-10-26, https://futurumgroup.com/insights/micron-accelerates-3d-dram-from-a-fifth-consecutive-node-of-process-leadership/
[^S442]: 2026 IEDM Technical Program (version 3, abstracts for the 12-16 December 2026 conference), IEEE IEDM, published 2026-11, exact day not listed, https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf
[^S561]: ISSCC 2027 Advance Program, IEEE Solid-State Circuits Society, published 2026-12-21, https://submissions.mirasmart.com/ISSCC2027/PDF/ISSCC2027AdvanceProgram.pdf
[^S562]: 2026 IEEE/JSAP Symposium on VLSI Technology and Circuits Technical Program, VLSI Symposium, published 2026-05, exact day not listed, https://archive.vlsisymposium.org/26web/wp-content/uploads/2026/05/VLSI26_Program_Finalv2.pdf
[^S563]: ISSCC 2026 Advance Program, IEEE Solid-State Circuits Society, published 2026-02-12, https://submissions.mirasmart.com/ISSCC2026/PDF/ISSCC2026AdvanceProgram.pdf
[^S565]: Samsung Electronics Finalizes Three-Track Development Strategy for Next-Generation DRAM, The Elec, published 2026-11-17, https://www.thelec.net/news/articleView.html?idxno=15696
[^S567]: Samsung's HBM4 Yield Reportedly Hits 80% as HBM Race Heats Up, TrendForce News, published 2026-08-10, https://www.trendforce.com/news/2026/08/10/news-samsungs-hbm4-yield-reportedly-hits-80-as-race-to-supply-vera-rubin-heats-up-sk-hynix-labor-talks-add-a-twist/
[^S568]: CXMT president says company's first 4F² DRAM will be a server DDR5 RDIMM due by year-end, Tom's Hardware, published 2026-10-13, https://www.tomshardware.com/pc-components/dram/cxmt-president-says-companys-first-4f2-dram-will-be-a-server-ddr5-rdimm-due-by-year-end-vertical-transistors-cut-each-memory-cells-footprint-by-a-third-on-paper-but-no-speeds-or-capacities-yet
[^S569]: Micron plans to use wafer bonding and High-NA EUV for next-gen DRAM, Tom's Hardware, published 2026-10-26, https://www.tomshardware.com/pc-components/dram/micron-plans-to-use-wafer-bonding-and-high-na-euv-for-next-gen-dram-company-also-developing-vertical-high-bandwidth-memory-and-vertical-edge-inference-memory-integrated-directly-on-top-of-processors
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
[^S573]: Samsung Evolving HBM Base Die at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/samsung-evolving-hbm-base-die-at-hot-chips-2026/
[^S575]: BE Semiconductor Industries Q3 2026 Earnings Call Transcript, StockAnalysis, published 2026-10-22, https://stockanalysis.com/quote/ams/BESI/transcripts/655426-q3-2026/
[^S576]: Samsung, SK hynix Reportedly Reconsider Hybrid Bonding Timeline; 16-High HBM4E May Be Earliest Adoption, TrendForce News, published 2026-07-07, https://www.trendforce.com/news/2026/07/07/news-samsung-sk-hynix-reportedly-reconsider-hybrid-bonding-timeline-16-high-hbm4e-may-be-earliest-adoption/
[^S577]: SK hynix Reportedly Completes 12-High Hybrid Bonding HBM Validation, Raises Yields for Mass Production, TrendForce News, published 2026-04-29, https://www.trendforce.com/news/2026/04/29/news-sk-hynix-reportedly-completes-12-high-hybrid-bonding-hbm-validation-works-to-raise-yields-for-mass-production/
[^S578]: SK hynix holds firm on 90% yield threshold for hybrid bonding despite HBM stacking race, The Herald Business, published 2026-09-20, https://biz.heraldcorp.com/article/10878775
[^S581]: V10 BV-NAND: Pushing the Boundaries of AI Storage Beyond 400 Layers, Samsung Semiconductor Tech Blog, published 2026-08-31, https://semiconductor.samsung.com/news-events/tech-blog/fms-2026-3d-nand-innovation-award-v10-bv-nand-pushing-the-boundaries-of-ai-storage-beyond-400-layers/
[^S583]: Kioxia Steps Up AI NAND Competition With South Korean Rivals, Eyes PCIe 6.0 and UFS 5.0 Mass Production, TrendForce News, published 2026-08-04, https://www.trendforce.com/news/2026/08/04/news-kioxia-steps-up-ai-nand-competition-with-south-korean-rivals-eyes-pcie-6-0-and-ufs-5-0-mass-production/
[^S584]: China's draft export rule threatens Samsung and SK hynix's reported patent licensing deals with YMTC, Tom's Hardware, published 2026-12-07, https://www.tomshardware.com/tech-industry/semiconductors/chinas-draft-export-rule-threatens-samsung-and-sk-hynixs-reported-patent-licensing-deals-with-countrys-premier-flash-fab-exporting-3d-nand-wafer-bonding-tech-would-need-beijings-approval
[^S589]: Applied Materials Introduces New Systems to Accelerate DRAM and Advanced Packaging for AI Chips, Applied Materials via Yahoo Finance, published 2026-06-25, https://finance.yahoo.com/technology/ai/articles/applied-materials-introduces-systems-accelerate-130000832.html
[^S335]: The current state of Hybrid Bonding in 2026, Tom's Hardware, published 2026-09-02, https://www.tomshardware.com/tech-industry/semiconductors/hybrid-bonding-roadmap-examined
[^S598]: Intel VP Lee Seok-hee says HBM validation completed with all three memory makers, challenges TSMC, MoneyToday, published 2026-12-04, https://www.mt.co.kr/en/tech/2026/12/04/2026120413044230357
[^S599]: ASMPT Announces 2026 Interim Results, ASMPT, published 2026-07-29, https://www.asmpt.com/en/investor-relations/news-events/asmpt-announces-2026-interim-results/
[^S572]: SK hynix HBM Packaging at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/sk-hynix-hbm-packaging-at-hot-chips-2026/
