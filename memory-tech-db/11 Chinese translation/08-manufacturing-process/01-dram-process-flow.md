# DRAM 工艺流程

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../08-manufacturing-process/01-dram-process-flow.md)

## 核心要点

- 截至 2026 年底，量产 DRAM 仍采用平面 6F² 单元，但各厂商的光刻策略不同。SK 海力士称其 1c 节点有五层或更多层使用极紫外光刻（EUV）。[^S570]美光直到 1γ 才导入 EUV，该节点目前贡献其三分之二以上的 DRAM 位元；美光计划在 2027 年下半年的 1δ 节点增加 EUV 用量。[^S271][^S587]
- 下一项结构性变化，是把存储单元和外围电路做在不同的晶圆上。The Elec 报道，三星的 D0A 设计把 D1b 单元晶圆与 D1d 外围晶圆键合，目标是 2027 年下半年转入量产线，面向 HBM5。[^S565]美光则把晶圆键合安排在 1δ 之后的 1ε 节点。[^S299]
- 三星、SK 海力士和长鑫存储（CXMT）的垂直晶体管 DRAM 已做出 16Gb 和 32Gb 测试芯片。[^S561][^S563][^S568]截至资料截止日，没有厂商确认量产；美光则表示不会开发 4F² 单元。[^S299]
- 外围电路如今本身就是决定性能的模块。高介电金属栅（HKMG）晶体管已成标配，厂商和设备供应商正在为 DRAM 准备源漏外延、替换栅和 FinFET。[^S442][^S586][^S589]
- HBM 在同一批晶圆中的占比不断上升：TrendForce 估计，HBM 占 DRAM 晶圆投入的比例 2026 年约为 23%，2027 年约为 30%；美光预计晶圆消耗比将从 HBM3E 的约 3:1 升至 HBM5 的 5:1 以上。[^S297][^S271]
- SEMI 预计 2026 年 DRAM 设备支出为 461 亿美元，增长 65%，2027 年再增长 43.2%。[^S280]设备支出比通过认证的产出早几个季度，因此不应视为 2026 年的供应量。

DRAM 制造是一个前道工艺整合问题，核心是一个微小的模拟存储器件，即一个晶体管加一个电容（1T1C）的单元。电路图很简单，晶圆厂流程却不简单。一颗量产 DRAM 裸片要完成密集字线和位线的图形化，制作漏电控制严格的访问晶体管，在极小面积内形成大电容的存储节点，把阵列接到灵敏放大器，并在足以容纳外围电路的整颗裸片上重复这些结构。存储的电荷会泄漏，因此每一行都必须刷新。[^S233][^S234]DRAM 的经济性取决于晶圆厂围绕这一单元执行光刻、高深宽比刻蚀、共形沉积、化学机械抛光（CMP）、清洗、检测、参数测试和修复的水平。

```mermaid
flowchart TB
    W0["300 mm 正片晶圆<br/>来料清洗、氧化准备"] --> ISO["隔离与有源区<br/>倾斜有源岛、STI、阱"]
    ISO --> WL["埋入式字线<br/>沟槽、薄栅氧、金属填充、回刻、盖层"]
    WL --> PERI["外围晶体管<br/>高介电金属栅、结"]
    PERI --> BL["位线模块<br/>位线接触、位线、低 k 侧墙"]
    BL --> SNC["存储节点接触<br/>从着陆垫连到访问晶体管"]
    SNC --> CAP["电容模块<br/>模层、高深宽比刻蚀、电极、高 k ALD"]
    CAP --> BEOL["后道金属与钝化<br/>HBM 裸片另加 TSV"]
    BEOL --> Sort["晶圆测试<br/>参数测试、冗余、修复图"]
    Sort --> BackEnd["组装、封装、老化测试<br/>分流为 DDR、LPDDR 或 HBM 裸片"]
```

理解厂商公告，需要先弄清这一顺序。在主流 6F² 流程中，字线最先埋入硅中，位线做在字线之上，电容再做在位线之上。形成电容时外围晶体管已经就位，必须承受存储阵列的退火：imec 给出的条件是 550–600 °C、持续数小时。[^S586]这一热约束是厂商希望把外围电路移到单独晶圆的主要原因之一。

DRAM 单元的器件级定义见[内存与存储基础](../01-overview/01-memory-storage-fundamentals.md)，设备供应商分布见[晶圆厂设备供应商](../07-semicap-ecosystem/01-wafer-fab-equipment-vendors.md)，1c 之后的路线图见 [DRAM 微缩：4F²、晶圆键合与 3D DRAM](../09-research-frontier/04-dram-scaling-4f2-3d-dram.md)。本章讲述晶圆厂内的工序：一片晶圆要经过哪些步骤，才能成为 DDR5 裸片、LPDDR 裸片，或可进入 HBM 堆叠的已知良品候选裸片。

## 流程经济性

即使工艺技术先进，DRAM 仍受通用产品的单位位元成本约束。逻辑 SoC 只要售价支撑得起，就可以把裸片面积用于缓存和加速器。而在通用 DRAM 中，每增加一个工艺步骤、一张掩模、一种缺陷模式或一分良率损失，都要靠出货位元收回成本，因此电容微缩、阵列效率、冗余和测试时间与节点名称同样重要。1a、1b、1c 等标签是厂商在“10 nm 级”内划分的节点系列，并非栅长的测量值。[^S041]

标签相近的节点，做法也不一样。下表把厂商自己的说法与行业媒体的报道分开列出。

| 厂商 | 2026 年底量产的最先进节点 | EUV 使用情况 | 下一步 |
|---|---|---|---|
| SK 海力士 | 1c：用于 DDR5、LPDDR6 以及 HBM4E 中的 32Gb 核心裸片。[^S034][^S282] | 公司称 1c 有五层或更多层使用 EUV。[^S570] | 4F² 垂直栅，据报道用于 10b 节点；16Gb 晶圆键合测试芯片将在 ISSCC 2027 发表。[^S561][^S566] |
| 三星 | 1c：用于 HBM4，搭配 4 nm 基底裸片。[^S573] | 已使用 EUV，未披露 1c 的层数。计划在 2028 年前把高数值孔径 EUV 用于 DRAM 量产。[^S588] | LPDDR 用 D1d，HBM5 用晶圆键合的 D0A，两者均以 2027 年下半年转入量产线为目标；4F² 的 D0AV 目标为 2028 年（据报道）。[^S565] |
| 美光 | 1γ：占 DRAM 位元的三分之二以上。[^S271] | 首个采用 EUV 的节点。2025 年有媒体报道称 1γ DDR5 样品中有一层 EUV。[^S570][^S587] | 1δ 于 2027 年下半年爬坡，密度提升 25% 左右；1ε 采用晶圆键合。[^S299] |
| 长鑫存储 | G5，2026 年 9 月宣布量产。[^S568] | 无；无法获得 EUV 设备。[^S287] | 4F² 服务器 DDR5 RDIMM，目标 2026 年底，尚未确认出货。[^S568] |

较老的节点仍有价值。美光 2026 年开始在马纳萨斯生产 1α，服务需要长生命周期供货的客户；其后与苹果达成的协议，涵盖 2028 年起在当地以 1α 生产的 LPDDR5X。[^S035][^S271]因此，“DRAM 工艺流程”是一组经过认证的路线，它们的光刻方案、设计规则、产品和封装去向各不相同。

厂商先围绕漏电、电容、数据保持和访问时间锁定整合配方，再转移到大批量产线。完工裸片分为几类：常规 DDR/LPDDR 产品、已知良品裸片（KGD）要求更严的 HBM 可用裸片、工程样品，以及报废品。同样一片投片晶圆，因分档结果不同，收入可能相差很大。

## 投片与隔离

流程从正片硅晶圆开始，先做来料检验和清洗，再做阱与隔离的准备。早期缺陷代价很高，因为它们会一直带到流程末端。首轮清洗中的颗粒、埋藏的晶体缺陷或污染，后来可能表现为漏电拖尾或数据保持能力偏弱的单元。DRAM 阵列让数量极大、名义上完全相同的单元处于同一环境，因此化学品、气体和 CMP 耗材的纯度会直接反映在良率上。[^S216][^S222][^S223]

隔离决定有源器件能在哪里形成。浅沟槽隔离（STI）、阱注入、阈值调节注入和退火，在制作存储电容之前就确定了晶体管的基本格局。结漏电、栅致漏极泄漏（GIDL）或字线耦合过大，会压缩数据保持裕量；串联电阻过大，会拖慢访问时间；工艺波动过大，会加宽刷新和纠错码（ECC）必须覆盖的分布。这些器件参数直接影响阵列时序和产品分档。

```mermaid
flowchart LR
    A["来料晶圆"] --> B["预清洗<br/>去除有机物、金属、颗粒"]
    B --> C["隔离光刻<br/>定义有源区"]
    C --> D["STI 刻蚀与填充<br/>隔开相邻单元"]
    D --> E["阱与沟道注入<br/>设定漏电与阈值电压"]
    E --> F["激活退火<br/>修复注入损伤、激活掺杂"]
    F --> G["栅前清洗<br/>准备晶体管界面"]
```

## 字线与访问晶体管

访问晶体管和字线把处理好的硅片变成可寻址的阵列。字线激活后，存储电容与位线共享电荷，由灵敏放大器判定单元状态。读取会扰动存储的电荷，因此感测之后要把整行数据写回；器件漏电、电容、灵敏放大器失调和刷新时序都与工艺流程密不可分。[^S233][^S234]

目前的 6F² DRAM 采用埋入式栅极。晶圆厂先刻蚀一条横穿有源岛的沟槽，在槽壁上生长或沉积薄栅氧，再用金属填满沟槽，把金属回刻到硅表面以下，最后覆上介质盖层。沟道绕过沟槽底部，在很小的占地内得到较长的沟道长度。三星在 VLSI 2026 上发表了 11 nm 级（1c）单元晶体管论文，介绍了这种埋入式沟道阵列晶体管：栅氧厚度低于 45 Å，栅极结合两种功函数以抑制漏电。论文还指出，该节点的单元电容已大幅下降，并给出了在 12 层堆叠 HBM 上于 120 °C 测得的刷新性能。[^S562]

```mermaid
flowchart TB
    Trench["字线沟槽刻蚀<br/>横穿有源岛与 STI"] --> GateOx["栅氧<br/>槽壁上薄而均匀"]
    GateOx --> Fill["栅极金属填充<br/>现用 TiN/W，评估 Mo"]
    Fill --> Recess["金属回刻与第二功函数层<br/>降低栅致漏极泄漏"]
    Recess --> CapN["介质盖层与平坦化"]
    CapN --> SD["源漏与接触开口"]
    SD --> WLCheck["电性监控<br/>阈值电压、漏电、线电阻"]
```

字线金属正成为微缩的瓶颈：沟槽变窄后电阻迅速上升，而阻挡层又占去本可用于导电的空间。NAND 已有部分字线改用钼，DRAM 还处于更早的阶段。泛林集团 2025 年 5 月表示，其钼沉积设备已用于 3D NAND 量产，在 DRAM 上仍处于研发阶段。[^S579]The Elec 报道，三星原计划在首款垂直沟道 DRAM 中用钼取代氮化钛，后来仍把字线材料列为待评估项目，因为钼有腐蚀性，其固态前驱体还要求改动供气方式和工艺控制。[^S566]在面向 3D DRAM 的氧化物半导体晶体管接触研究中，还出现了钌。[^S442]

光刻策略直接影响成本和良率。ASML 预计 2026 年其存储器客户的系统销售额增长约 75%，并将其归因于产能扩张和先进 DRAM 节点采用 EUV。[^S574]SK 海力士 2026 年的 EUV 订单，公开说明的用途是截至 2027 年 12 月的 HBM 与先进 DRAM 产能。[^S196][^S197]没有厂商在 DRAM 的每一层都使用 EUV。各家根据掩模数量、套刻、随机缺陷风险、生产周期和设备可得性，搭配浸没式深紫外光刻（DUV）多重图形化与 EUV。美光直到 1β 都采用 DUV 多重图形化。[^S299]美光称，1γ 结合了 EUV 与新一代高介电金属栅 CMOS，每片晶圆的位元产出比 1β 多 30% 以上，功耗降低 20% 以上。[^S587]

处于临界状态的栅极叠层可能通过早期参数测试，却在老化测试后出现数据保持异常值。因此，晶圆厂团队会把晶体管参数分布用于晶圆测试阶段的冗余和修复决策。

## 位线与存储节点接触

位线在字线之后、电容之前形成。它是连接灵敏放大器的平衡模拟节点，其寄生电容会直接削弱读取单元时可用的信号。因此，这道工艺既要做出低电阻的走线，又要用低 k 或气隙侧墙把位线与旁边的存储节点接触隔开。随后，存储节点接触和着陆垫把访问晶体管连到将在上方制作的电容。这些步骤若出现套刻误差，会造成接触与位线短路，或使接触电阻偏高、拖慢单元。

```mermaid
flowchart LR
    Cell["访问晶体管阵列"] --> Contact["位线接触<br/>控制套刻与电阻"]
    Contact --> Bitline["位线与低 k 侧墙<br/>低电阻、低电容"]
    Bitline --> SNC["存储节点接触与着陆垫"]
    SNC --> CapN["位线上方的电容阵列"]
    Bitline --> SA["灵敏放大器<br/>小信号判定与写回"]
    SA --> Decode["行列译码<br/>选择存储库与子阵列"]
    Decode --> IO["I/O、冗余、ECC 支持"]
```

## 存储电容模块

电容是 DRAM 最具代表性的工艺模块。单元面积缩小后，电容仍须保存足够电荷，使灵敏放大器能把存储信号与噪声、漏电和耦合区分开。业界因此从平面电容转向高耸的堆叠式结构，原子层沉积（ALD）共形高 k 薄膜和高深宽比刻蚀也成为流程的核心。[^S233][^S235][^S236]各厂商的配方属于专有技术，但基本逻辑不变：在牺牲模层中刻蚀密集的深孔阵列，在孔内沉积底电极，去除模层并由支撑层防止电极倾倒，在表面覆盖高 k 介质，最后制作公共极板。在最先进节点，电极正转向高深宽比的实心柱，[^S586]因为空心圆筒的内外两侧已没有足够空间容纳薄膜。

```mermaid
flowchart TB
    HM["模层与硬掩模叠层<br/>定义电容阵列节距"] --> Litho["电容光刻<br/>阵列图形，对准着陆垫"]
    Litho --> HAR["高深宽比刻蚀<br/>打开存储节点孔"]
    HAR --> Btm["底电极沉积<br/>共形 TiN 或柱状填充"]
    Btm --> Release["去除模层，保留支撑层<br/>防止柱体弯曲"]
    Release --> HK["高 k 介质 ALD<br/>保证电容并控制漏电"]
    HK --> Top["顶电极/极板沉积"]
    Top --> CapTest["在线监控<br/>电容、漏电、短路"]
```

电容也解释了业界路线图为何分化。美光技术负责人 Scott DeBoer 认为，DRAM 密度由电容节距决定，在同样的电容下面缩小晶体管占地意义不大。[^S299]三星、SK 海力士和长鑫存储不同意这一看法，正在开发 4F² 单元。

与该模块关系最密切的供应商包括：泛林集团（刻蚀、沉积、清洗）、应用材料（ALD、化学气相沉积（CVD）、CMP、离子注入、量测）、东京电子（沉积、刻蚀、清洗、涂胶显影）、KLA（检测与量测），以及 Entegris 等材料供应商。[^S199][^S201][^S202][^S203][^S216]

电容模块的几种失效模式，经济影响与晶体管缺陷不同。底电极开路会使单元报废。介质针孔可能形成只在偏压和温度条件下才显现的漏电。相邻电容桥连会在阵列局部造成相互关联的失效。刻蚀后清洗不够彻底，残留物会引起漏电拖尾。CMP 出现问题会留下高度差，后续损害接触或金属整合。DRAM 阵列有大量冗余，孤立缺陷可以修复，整体分布偏移却无法修复。因此，在线量测和电性监控与最终测试同样重要。

## 外围晶体管与 HKMG 转换

外围电路包括行译码器、灵敏放大器、控制逻辑、电源管理和 I/O。imec 把这些器件分为三类：普通逻辑器件、要求严格匹配的模拟灵敏放大器，以及需要厚栅氧来承受约 3 V 电压的行译码器。厂商希望用同一个低成本平台满足三类需求。[^S586]

2018 年以前，这些晶体管大多在 SiO₂ 或 SiON 上使用多晶硅栅。imec 称，如今几乎所有带 DRAM 的设备都含有平面高介电金属栅外围晶体管。[^S586]推动这一变化的是接口提速和电压下降：美光把 1γ 的部分提升归功于新一代 HKMG，其路线图还要经过三代 HKMG，之后才转向 3D CMOS。[^S299][^S587]SK 海力士在 IEDM 2026 全体会议日的特邀报告中提出了同样的观点：AI 存储器的竞争力越来越取决于外围晶体管，业界需要专为存储器设计的 HKMG、替换金属栅和 FinFET 工艺。[^S442]应用材料 2026 年 6 月推出面向 DRAM 晶圆厂的外延系统，用于生长掺杂的硅锗和硅磷源漏区，这一步骤过去主要用于先进逻辑制程。[^S589]

障碍在于热。为逻辑优化的栅极叠层或结，会在电容和阵列的长时间退火中退化，DRAM 厂商因此只能接受比代工厂产品更慢的外围器件。HBM 基底裸片改用逻辑工艺，绕开了这个问题；把同样的思路用到 DRAM 裸片上，就引出了晶圆键合。

## 后道互连、钝化与晶圆测试

后道互连层负责局部和全局信号布线、供电、焊盘连接和裸片保护。DRAM 的金属层以阵列规整和低成本为目标，层数远少于先进逻辑。接触电阻、通孔开路、金属短路、电迁移、钝化应力和水汽侵入，仍是良率和可靠性风险。若 CMP 控制不好，电容模块造成的表面起伏会传递到金属图形化。HBM 核心裸片还要增加硅通孔（TSV）和供电结构，裸片面积随之变大。

晶圆厂的工艺产出，要经过晶圆测试才成为可销售的库存。测试程序检查连通性、漏电、刷新表现、速度分档、可修复性、电流消耗和接口功能。冗余行列可以屏蔽许多局部缺陷；只要备用资源足够，修复熔丝或非易失性修复数据就能把有缺陷的原始阵列变成可销售的裸片。一片晶圆可能同时产出可用于 HBM 的高端裸片、标准 DDR/LPDDR 裸片、降档品和失效裸片。平均售价取决于这种分布，而不只取决于裸片总数。

```mermaid
flowchart TB
    Metal["局部/全局金属"] --> Pass["钝化与焊盘开口"]
    Pass --> Probe["晶圆探针测试<br/>直流、交流、保持、修复分析"]
    Probe --> Repair["冗余分配<br/>行列修复、熔丝图"]
    Repair --> Bin["产品分档<br/>速度、功耗、温度、去向"]
    Bin --> DDR["DDR/LPDDR 封装流程"]
    Bin --> HBM["HBM KGD 候选<br/>移交先进封装"]
    Bin --> Scrap["失效/工程分析"]
```

用于 HBM 的裸片要求更严，因为一颗不良裸片就可能毁掉整个堆叠。已知良品裸片的管控从晶圆测试开始，并反馈给晶圆厂：参数筛选更严，修复图用得更充分，晶圆测试、堆叠测试与客户认证之间的关联分析也更紧密。[^S211][^S212]TrendForce 援引 ETNews 报道，三星 1c DRAM 良率在 2026 年初突破 80%，推动其 HBM4 良率从 2 月的不足 60% 升至 8 月的约 80%。[^S567]这些是媒体数据，厂商并未公布良率的定义。

刷新和扰动特性对工艺很敏感。美光 DDR5 数据手册要求，85 °C 以下每 32 ms 刷新全部行一次，85 °C 至 95 °C 每 16 ms 刷新一次，因此单元漏电越大或封装越热，带宽和功耗的代价就越高。[^S596]微缩还会带来新的扰动模式。2025 年一篇论文测量了三大厂商 DDR4 和 HBM2 芯片中沿列方向的读取扰动，发现节点越小，这种效应越严重。[^S237]佐治亚理工学院在 IEDM 2026 发表论文，对未来 3D DRAM 的行锤击（RowHammer）和列扰动建模，预测阈值分别约为 57,000 次和 120,000 次激活，两者都落在常规 64 ms 刷新窗口之内。[^S442]这些结果并不预示产品会失效，但使扰动测试成为工艺认证的一部分。

## 从 1c 到晶圆键合 DRAM

现有流程之后，已能看到三项变化，它们不必同时到来。第一项是保留现有 6F² 单元并引入晶圆键合；第二项是采用垂直访问晶体管的 4F² 单元；第三项是在裸片内部堆叠多层单元。

```mermaid
flowchart LR
    A["单晶圆 6F²<br/>1c、1γ、1δ、D1d"] --> B["键合 6F²<br/>三星 D0A、美光 1ε"]
    A --> C["键合 4F² 垂直晶体管<br/>三星 VCT、SK 海力士 VG、<br/>长鑫存储 VSG"]
    B --> D["3D DRAM<br/>水平单元堆叠，外围在第二片晶圆"]
    C --> D
```

| 路线 | 新增工艺模块 | 减轻压力的模块 | 公开证据 |
|---|---|---|---|
| 键合 6F² | 阵列晶圆与 CMOS 晶圆、晶圆对晶圆键合、减薄、晶圆间通孔 | 外围不再经历电容退火；单元晶圆的阵列效率更高 | 据报道三星 D0A 用于 HBM5，2027 年下半年转入量产线；美光 1ε 开发中。[^S565][^S569] |
| 键合 4F² | 以上全部，再加垂直柱状沟道、埋入式位线、位线屏蔽、背栅 | 同等密度下，横向微缩压力减轻 | 三星 16Gb 发表于 ISSCC 2026；SK 海力士 16Gb 与长鑫存储 32Gb 将发表于 ISSCC 2027。[^S561][^S563][^S568] |
| 堆叠式 3D DRAM | 多层外延、横向凹陷刻蚀、全环绕栅单元、水平电容、阶梯焊垫 | 层数增加后，光刻节距可以放宽 | 三星在 VLSI 与 IEDM 2026 展示 16 层器件。[^S442][^S562] |

各家的键合方法不同。三星和长鑫存储用铜混合键合连接晶圆，SK 海力士的 ISSCC 2027 芯片则采用熔融键合加深硅通孔。[^S561][^S563]三星 2026 年的论文把单元放在外围电路上方，SK 海力士则把外围电路放在单元上方。[^S561][^S563]Tom's Hardware 报道，三星称在相同设计规则下，键合可使每片晶圆的裸片数增加 20% 以上。[^S568]代价是多用一片晶圆，多一道缺陷难以修复的键合步骤，并且要在变形的晶圆之间保持对准。SK 海力士没有自己的 300 mm 逻辑产线来生产这类外围晶圆，4 月有报道称，公司正在权衡自行投资还是外包。[^S566]

## 爬坡、良率学习与产能转换

爬坡是一个循环过程。在线检测发现系统性缺陷，电性测试给出漏电、电容、时序和修复的分布，失效分析定位到具体模块，工艺和设计团队再调整配方、版图规则和冗余。当新节点、新产品接口、新厂房和新封装路线同时变动时，这一循环最慢。

```mermaid
flowchart LR
    Inline["在线缺陷检测与量测"] --> SortData["晶圆测试分布"]
    SortData --> FA["失效分析<br/>物理与电性定位"]
    FA --> ModuleTune["模块调优<br/>光刻、刻蚀、沉积、CMP、清洗"]
    ModuleTune --> Qual["认证批次<br/>可靠性、老化、客户测试"]
    Qual --> Release["放行大规模量产/分档"]
    Release --> Inline
```

正因为有这个循环，解读产能公告需要谨慎。SK 海力士的大额 EUV 订单确实预示先进 DRAM 和 HBM 产能扩张，但光刻机还要完成安装、认证，并与其余设备匹配。[^S197]SEMI 2026 年 12 月的预测显示，2026 年 DRAM 设备支出为 461 亿美元，增长 65%，2028 年将升至 788 亿美元。[^S280][^S281]美光在截至 2026 年 12 月 3 日的季度内，把首批设备搬入爱达荷晶圆厂，预计 2027 年年中产出首批晶圆，再过几个季度才有可观产量。[^S271]ASML 新的套刻量测设备于 2026 年第三季度出货，规格对应 1d DRAM 节点，可见设备部署比量产提前多少。[^S574]

任何 DRAM 晶圆厂项目都有四个不同的日期：厂房或洁净室完工、设备搬入、工艺认证、产出通过客户认证。一个节点可以已经“量产”，高端档位却仍然紧缺；而以 HBM 为主的 1c 或 1γ 路线，每片晶圆产出的位元更少，因为 HBM 裸片更大，还带有 TSV。

## KPI 观察清单

- **光刻：** 1c、1γ 和 1δ 的 EUV 层数；高数值孔径 EUV 何时导入 DRAM，三星计划在 2028 年前实现。[^S588]
- **电容：** 模块良率、高 k 前驱体供应、ALD 生产效率、漏电分布和刻蚀后缺陷率。
- **外围：** HKMG 代际、源漏外延的采用情况，以及是否有厂商宣布建设专用外围晶圆产线。
- **键合：** D0A 能否在 2027 年下半年转入量产线；长鑫存储的 4F² RDIMM 能否接受独立测试。[^S565][^S568]
- **良率分布：** 晶圆测试修复率，以及 HBM 可用、标准、降档和失效裸片的比例。可作为独立内存销售的裸片，仍可能通不过 HBM 筛选。
- **产品组合：** 新增产能是面向 DDR、LPDDR，还是专供 HBM。笼统的“DRAM 产能”说法，掩盖了真正能解决客户瓶颈的是哪条路线。

## 来源

[^S034]: SK hynix introduces LPDDR6, Tom's Hardware, published 2026-03-28, https://www.tomshardware.com/pc-components/dram/sk-hynix-introduces-turbocharged-lpddr6-33-percent-faster-and-20-percent-more-power-efficient-than-lpddr5x-16gb-chips-deliver-10-7-gbps-uses-10nm-node
[^S035]: Micron's Virginia fab begins producing America's most advanced DRAM memory, Tom's Hardware, published 2026-06-07, https://www.tomshardware.com/tech-industry/micron-begins-producing-americas-most-advanced-dram-at-its-virginia-fab
[^S041]: 10 nm process overview, Wikipedia, crawled 2026-02, no stable page publish date listed, https://en.wikipedia.org/wiki/10_nm_process
[^S196]: EUV lithography systems, ASML, accessed 2026-07-06, no stable page publish date listed, https://www.asml.com/en/products/euv-lithography-systems
[^S197]: SK hynix places record $8 billion order for ASML EUV lithography machines, Tom's Hardware, published 2026-03-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-places-record-8-billion-order-for-asml-euv-lithography-machines
[^S199]: Product Library, Applied Materials, accessed 2026-07-06, no stable page publish date listed, https://www.appliedmaterials.com/us/en/product-library.html
[^S201]: Products, Lam Research, accessed 2026-07-06, no stable page publish date listed, https://www.lamresearch.com/products/
[^S202]: Products and Services, Tokyo Electron, accessed 2026-07-06, no stable page publish date listed, https://www.tel.com/product/
[^S203]: Products, KLA, accessed 2026-07-06, no stable page publish date listed, https://www.kla.com/products
[^S211]: Chip Testing Stock Sees More Red, Yet Wall Street Has High Profit Hopes, Investor's Business Daily, published 2026-06-09, https://www.investors.com/research/chip-robotics-company-semiconductor-memory-testing-ter/
[^S212]: Teradyne's stock soars after this absolute blowout forecast that was fueled by AI, MarketWatch, published 2026-02-03, https://www.marketwatch.com/story/teradynes-stock-soars-after-this-absolute-blowout-forecast-that-was-fueled-by-ai-2dfc3d8a
[^S216]: Product Catalog, Entegris, accessed 2026-07-06, no stable page publish date listed, https://www.entegris.com/en/home/products.html
[^S222]: Air Liquide Invests $233 Million in South Korea to Back SK Hynix's AI Chips Production, Wall Street Journal, published 2026-06, exact day not captured in accessed search result, https://www.wsj.com/tech/air-liquide-invests-233-million-in-south-korea-to-back-sk-hynixs-ai-chips-production-92fde1f1
[^S223]: Air Liquide opens Taiwan factory as helium shortage tightens around chip makers, Tom's Hardware, published 2026-04, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/semiconductors/air-liquide-opens-taiwan-factory-as-helium-shortage-tightens-around-chip-makers
[^S233]: Dynamic random-access memory overview, Wikipedia, crawled 2026-06, no stable page publish date listed, https://en.wikipedia.org/wiki/Dynamic_random-access_memory
[^S234]: Memory refresh overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/Memory_refresh
[^S235]: Atomic layer deposition overview, Wikipedia, crawled 2026-04, no stable page publish date listed, https://en.wikipedia.org/wiki/Atomic_layer_deposition
[^S236]: Deep reactive-ion etching overview, Wikipedia, crawled 2025-10, no stable page publish date listed, https://en.wikipedia.org/wiki/Deep_reactive-ion_etching
[^S237]: ColumnDisturb: Understanding Column-based Read Disturbance in Real DRAM Chips and Implications for Future Systems, arXiv, published 2025-10-16, https://arxiv.org/abs/2510.14750
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S280]: SEMI Forecasts 35.1% Growth in Global Chip Equipment Market This Year, DRAM Tools Up 65%, The Elec, published 2026-12-16, https://www.thelec.net/news/articleView.html?idxno=16486
[^S281]: SEMI raises semiconductor equipment forecast to $279bn, IN Electronics & Design, published 2026-12-10, https://www.inelectronics.co.uk/semi-raises-semiconductor-equipment-forecast-to-279bn/
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S299]: Micron's Technology Webinar Routes DRAM Scaling to 3D, Futurum Group, published 2026-10-26, https://futurumgroup.com/insights/micron-accelerates-3d-dram-from-a-fifth-consecutive-node-of-process-leadership/
[^S442]: 2026 IEDM Technical Program (version 3, abstracts for the 12-16 December 2026 conference), IEEE IEDM, published 2026-11, exact day not listed, https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf
[^S561]: ISSCC 2027 Advance Program, IEEE Solid-State Circuits Society, published 2026-12-21, https://submissions.mirasmart.com/ISSCC2027/PDF/ISSCC2027AdvanceProgram.pdf
[^S562]: 2026 IEEE/JSAP Symposium on VLSI Technology and Circuits Technical Program, VLSI Symposium, published 2026-05, exact day not listed, https://archive.vlsisymposium.org/26web/wp-content/uploads/2026/05/VLSI26_Program_Finalv2.pdf
[^S563]: ISSCC 2026 Advance Program, IEEE Solid-State Circuits Society, published 2026-02-12, https://submissions.mirasmart.com/ISSCC2026/PDF/ISSCC2026AdvanceProgram.pdf
[^S565]: Samsung Electronics Finalizes Three-Track Development Strategy for Next-Generation DRAM, The Elec, published 2026-11-17, https://www.thelec.net/news/articleView.html?idxno=15696
[^S566]: Samsung Reportedly Produces Sub-10nm 10a DRAM Working Die Using 4F Square, VCT, Targets 2028 Production, TrendForce News, published 2026-04-24, https://www.trendforce.com/news/2026/04/24/news-samsung-reportedly-produces-sub-10nm-10a-dram-working-die-using-4f-square-and-vct-targets-2028-production/
[^S567]: Samsung's HBM4 Yield Reportedly Hits 80% as HBM Race Heats Up, TrendForce News, published 2026-08-10, https://www.trendforce.com/news/2026/08/10/news-samsungs-hbm4-yield-reportedly-hits-80-as-race-to-supply-vera-rubin-heats-up-sk-hynix-labor-talks-add-a-twist/
[^S568]: CXMT president says company's first 4F² DRAM will be a server DDR5 RDIMM due by year-end, Tom's Hardware, published 2026-10-13, https://www.tomshardware.com/pc-components/dram/cxmt-president-says-companys-first-4f2-dram-will-be-a-server-ddr5-rdimm-due-by-year-end-vertical-transistors-cut-each-memory-cells-footprint-by-a-third-on-paper-but-no-speeds-or-capacities-yet
[^S569]: Micron plans to use wafer bonding and High-NA EUV for next-gen DRAM, Tom's Hardware, published 2026-10-26, https://www.tomshardware.com/pc-components/dram/micron-plans-to-use-wafer-bonding-and-high-na-euv-for-next-gen-dram-company-also-developing-vertical-high-bandwidth-memory-and-vertical-edge-inference-memory-integrated-directly-on-top-of-processors
[^S570]: SK hynix 1c DRAM EUV layer count, with SK hynix correction of 14 August (in Chinese), TechNews, published 2025-08-12, https://technews.tw/2025/08/12/euv-sk-hynix-1c-dram/
[^S573]: Samsung Evolving HBM Base Die at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/samsung-evolving-hbm-base-die-at-hot-chips-2026/
[^S574]: ASML Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-14, https://www.fool.com/earnings/call-transcripts/2026/10/14/asml-asml-q3-2026-earnings-call-transcript/
[^S579]: Lam Research announces ALTUS Halo molybdenum ALD tool (in Japanese), TECH+ (Mynavi), published 2025-05-15, https://news.mynavi.jp/techplus/article/20250515-3320303/
[^S586]: A technology platform for thermally stable DRAM peripheral transistors, imec, accessed 2026-12-29, no stable page publish date listed, https://www.imec-int.com/en/articles/technology-platform-thermally-stable-dram-peripheral-transistors
[^S587]: 1γ (1-gamma) DDR5 DRAM Technology Brief, Micron Technology (hosted by WPG Americas), published 2025-02, exact day not listed, https://wpgacorp.com/wp-content/uploads/2025/04/1-gamma-technology-brief-1.pdf
[^S588]: Samsung Electronics and ASML Expand Strategic Collaboration for Next-Generation Semiconductor Manufacturing, Samsung Global Newsroom, published 2026-09-08, https://news.samsung.com/global/samsung-electronics-and-asml-expand-strategic-collaboration-for-next-generation-semiconductor-manufacturing
[^S589]: Applied Materials Introduces New Systems to Accelerate DRAM and Advanced Packaging for AI Chips, Applied Materials via Yahoo Finance, published 2026-06-25, https://finance.yahoo.com/technology/ai/articles/applied-materials-introduces-systems-accelerate-130000832.html
[^S596]: 16Gb DDR5 SDRAM Die Revision D data sheet addendum, Micron Technology (hosted by DigiKey), accessed 2026-12-29, no stable page publish date listed, https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7969/16gb-ddr5-sdram-dierevd.pdf
