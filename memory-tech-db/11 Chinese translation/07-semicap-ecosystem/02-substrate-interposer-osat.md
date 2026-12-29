# 基板、中介层与 OSAT：安靠、日月光、CoWoS、EMIB 与 AI 封装产能

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../07-semicap-ecosystem/02-substrate-interposer-osat.md)

## 核心要点

- 封装环节最紧的约束正从 CoWoS 产能转向基板。台积电 8 月表示，CoWoS 产能已接近满足需求。欣兴电子（Unimicron）预计 2027 年关键材料短缺 20%，揖斐电（Ibiden）预计基板短缺将持续到 2030 年前后。[^S533][^S539][^S536]
- 分析师估计，台积电 CoWoS 产能 2026 年超过 13 万片/月，2027 年为 20 万至 22.75 万片/月。台积电不公布晶圆数量。[^S532]
- 客户开始为尚未建成的产能付款。据报道，英伟达（NVIDIA）和特斯拉正在为三星电机的产线出资，安靠持有 12 家客户的预付款，部分倒装芯片球栅阵列（FC-BGA）设备交期长达 30 个月。[^S538][^S535]
- 英特尔的 EMIB 已有公开客户，但存在良率问题。微软是首家公布的 EMIB 客户；据报道，EMIB-T 基板良率在 2026 年第三季度接近 35%，年底目标为 50%。[^S541][^S542]
- JEDEC 的标准封装 HBM4（SPHBM4）标准使 HBM4 级别的内存可以安装在有机基板上。它缓解了中介层需求，却增加了基板需求，而基板的短缺更严重。[^S283]
- 混合键合在高带宽内存（HBM）上的应用进度落后于热压键合。三星从 2026 年底开始安装约 50 台键合机，但预计要到 2029 年至 2030 年才会大量使用，热压键合机的景气周期因此延长。[^S364][^S549]

先进内存受封装的制约不亚于受晶圆的制约。HBM 堆叠只有通过硅中介层、嵌入式桥接、重布线层、有机基板、底部填充、散热材料和测试，与 GPU、ASIC 或交换芯片集成到同一封装，才能发挥作用。封装决定了 HBM 堆叠数量、布线密度、供电、热梯度、翘曲和认证时间，因此代工厂的封装产线、封装测试代工厂（OSAT）和基板厂商如今都在与 AI 客户洽谈多年期承诺。[^S050][^S057][^S535]

```mermaid
flowchart TB
    Logic["GPU 或 ASIC 逻辑裸片"] --> Interposer["硅中介层或嵌入式桥接"]
    HBM["HBM4 与 HBM4E 堆叠"] --> Interposer
    SP["SPHBM4 堆叠"] --> Substrate
    Interposer --> Substrate["有机 FC-BGA 基板<br/>ABF 膜、T-glass 芯板"]
    Substrate --> Board["加速器板卡或模组"]
    Interposer --> OSAT["代工厂或 OSAT 封装"]
    OSAT --> Test["封装测试、X 射线、老化测试"]
    Test --> Rack["通过认证的 AI 服务器出货"]
    Glass["T-glass 玻璃布、ABF、覆铜板"] --> Substrate
    Tools["FC-BGA 设备<br/>交期最长 30 个月"] --> Substrate
```

## 封装堆叠结构

简化来看，结构自上而下依次是：逻辑裸片与 HBM 置于中介层上，中介层置于有机基板上，整个封装再安装到电路板上。硅中介层在加速器与 HBM 之间提供间距极细的布线。英特尔 EMIB 等嵌入式桥接则在有机基板内嵌入小块硅片，以取代完整的中介层。扇出型封装和晶圆级封装通过介质层和金属层重新分配信号。基板提供供电、信号引出、机械支撑以及与电路板的接口。[^S050][^S054][^S057]

增加 HBM 堆叠可以提高带宽和容量，但也会扩大封装面积，提高布线密度、供电要求和热负荷。更大的逻辑裸片和芯粒会在硅、有机基板、铜、底部填充和散热盖之间造成热膨胀失配。2025 年一篇关于 STAMP-2.5D 的论文称，与只优化温度的方法相比，一种兼顾结构与热的布局规划方法把应力降低 11%，线长缩短 11%，温升仅增加 0.5%。[^S056]

## 产能图谱

| 层级 | 主要供应商 | 2026 年底状态 | 与存储器的关系 |
|---|---|---|---|
| 代工厂先进封装 | 台积电 CoWoS 与 SoIC、英特尔 EMIB 与 Foveros、三星 I-Cube 与 Cube-E | CoWoS 接近满足需求；EMIB-T 计划 2027 年下半年爬坡 | 决定可以安装多少 HBM 堆叠 |
| OSAT | 日月光/矽品（SPIL）、安靠、长电科技（JCET） | 日月光接近满载；安靠 2.5D 项目启动 | 承接外溢订单、测试、地域多元化 |
| FC-BGA 基板 | 揖斐电、欣兴电子、新光电气、三星电机、南亚电路板、景硕科技、奥特斯（AT&S） | 短缺；日本和韩国的新增产能大多在 2028 年至 2030 年投产 | 引出布线、供电、封装尺寸 |
| 上游材料 | 味之素积层膜（ABF）、日东纺（Nittobo）低热膨胀玻璃布（T-glass）、覆铜板 | 预计 2027 年关键材料短缺约 20% | 基板产量的硬上限 |
| 中介层 | 台积电、联电，以及 2028 年上半年起的格芯（GlobalFoundries） | 正外包给成熟制程晶圆厂 | HBM 与逻辑之间的带宽通路 |
| 键合机 | 韩美半导体、ASMPT、韩华 Semitech、SEMES、Besi | 热压键合延续使用；混合键合处于试产 | HBM 堆叠组装 |

状态来源：下文各节引用的台积电、日月光、安靠、揖斐电和欣兴电子的表述；基板厂商名单来自 Tom's Hardware。[^S684][^S533][^S534][^S535][^S536][^S539][^S547][^S364]

## 作为参照瓶颈的 CoWoS

台积电 CoWoS 仍是高端 AI 处理器的参照架构。在 2026 年 8 月的开放计算项目（OCP）亚太峰会上，台积电先进封装副总经理表示，5.5 倍掩模版尺寸的 CoWoS 已经量产，良率稳定在 98% 以上；产能连续三年几乎每年翻倍，公司“非常接近”满足需求。[^S533]他指出，存储器和 ABF 基板将是 AI 的下一批瓶颈。[^S533]一款 14 倍掩模版尺寸的版本计划于 2028 年量产，可承载约 10 颗大型计算裸片和 20 个 HBM 堆叠。[^S533]

公开的产能数字都是估计值。《工商时报》引述的分析师预计，2026 年超过 13 万片/月，2027 年为 20 万片/月。高盛预测 2026 年全年 127.5 万片（平均约 10.6 万片/月），2027 年 273 万片，2028 年 348 万片。[^S532]据 10 月的报道，台积电和 OSAT 正考虑再涨价 10% 至 20%，封装设备交期也从 3 至 6 个月拉长到 6 至 8 个月。[^S532]这些估计取代了 2026 年初依据 Counterpoint 数据得出的看法，即当年行业先进封装产能将增长约 80%。[^S205]

中介层供应正与 CoWoS 组装分离。台积电与格芯签署了 20 亿美元的硅中介层协议，2028 年上半年开始放量；据报道，联电正把中介层产量翻倍至 6,000 片/月。[^S547]中介层采用成熟的 65 nm 级工艺，外包可以把台积电的厂房空间腾给逻辑和键合工序。

```mermaid
flowchart LR
    Demand["AI 加速器需求"] --> CoWoS["台积电 CoWoS（估计）<br/>2026 年超 13 万片/月<br/>2027 年约 20 万片/月"]
    Demand --> EMIB["英特尔 EMIB 与 EMIB-T<br/>新墨西哥州、槟城"]
    Demand --> OSAT["日月光、矽品、安靠<br/>全流程 2.5D"]
    Demand --> Panel["面板级：CoPoS、Cube-E、Rapidus"]
    CoWoS --> Sub["大尺寸 FC-BGA 基板"]
    EMIB --> Sub
    OSAT --> Sub
    Panel --> Sub
    Sub --> Gap["基板短缺持续到 2030 年前后<br/>（揖斐电的判断）"]
```

## 面板级封装与 CoPoS

台积电 2026 年 6 月表示，对最大尺寸的处理器，面板级封装短期内不会取代晶圆级 CoWoS，因为面板工艺在互连密度和设备成熟度上都还赶不上晶圆级。[^S057]这一判断至今成立，但时间表已更加明确。台积电正在为 CoPoS 选择设备，外界普遍预计 2028 年前后量产，设备支出可能在 2027 年明显增加。[^S543]

竞争对手可能更早推出产品。三星正考虑建设第二条面板产线，博通则在三星的面板平台上验证一款 100 × 100 mm、含 12 个 HBM 堆叠的封装。Rapidus 展示了 600 × 600 mm 的重布线层中介层面板，可切出 121 个封装，每个封装含两颗逻辑芯片和八个 HBM 堆叠。[^S543]对存储厂商而言，面板的意义在于能否在翘曲可接受的前提下增加每个封装的 HBM 堆叠数。这些项目都不会改变 2027 年的 HBM 需求。

## 日月光/矽品：OSAT 规模与 AI 外溢订单

日月光是规模最大的 OSAT，如今也受产能限制。2026 年第三季度收入为 2,442 亿元新台币，同比增长 45%，创历史新高；封装测试业务毛利率达到 30.6%。[^S534]管理层把 2026 年先进封装与测试（LEAP）业务的目标从 37 亿美元上调至 40 亿美元以上，并预计该收入在 2027 年翻倍。其中，全流程 CoWoS 在 2026 年约为 3 亿美元，2027 年目标为 10 亿美元以上。[^S534]

2026 年预算从 105 亿美元增至 115 亿美元，在台湾有 22 个建厂项目正在推进。[^S534]第三季度设备支出一半以上用于测试，管理层把晶圆测试（CP）置于成品测试之前。在 Counterpoint 按扩展口径统计的 2025 年代工市场中，日月光排名第二，仅次于台积电。[^S205]无法从台积电取得 CoWoS 产能的客户，现在有了第二条全流程路线。

## 安靠：在美国和韩国扩产

安靠 2026 年第三季度收入约为 20 亿美元，计算类销售额同比增长 37%。[^S535]网络和数据中心领域的两个 2.5D 项目于第四季度启动，管理层预计 2027 年计算类收入增长 30% 以上。[^S535]

亚利桑那园区的规模已经扩大。位于皮奥里亚的一期工程于 2025 年 10 月动工，当时的说法是先投入 20 亿美元，最终建成 70 亿美元的基地，2028 年初投产，并拟获得最高 4 亿美元的《芯片与科学法案》（CHIPS）资助。[^S053]2026 年 9 月，安靠宣布二期工程；两期合计估算投资现为 120 亿美元，洁净室超过 9 万平方米，二期将于 2027 年底动工。[^S535]该基地旨在支持台积电 CoWoS 和 InFO 流程，封装在凤凰城制造的晶圆，主要客户为苹果和英伟达。[^S053][^S209]再加上 2028 年上半年起供应的格芯中介层，这是首个有望把 CoWoS 类供应链完整落在美国境内的可信方案。[^S547]但它无法缓解 2026 年至 2027 年的 HBM 封装紧张。

较近期的增长来自韩国。安靠正在光州增建两栋厂房，用于高密度扇出型封装，包括英伟达的业务，并在松岛增建一栋测试厂房。系统级封装业务正迁往越南，以腾出韩国的洁净室。[^S535]

## 英特尔 EMIB 与 EMIB-T

EMIB 已从传闻变为公开宣布的业务。2026 年 5 月有报道称，SK 海力士正在研究用 EMIB 集成 HBM；4 月则有消息称，英特尔正与 Google 和亚马逊谈判。[^S054][^S210]到 12 月，微软成为首家公开的 EMIB 客户，英特尔也已完成 EMIB-T 的首个客户流片，计划 2027 年量产。EMIB-T 是在桥接中加入硅通孔（TSV）的版本。[^S541]英特尔将于 2027 年 1 月启用槟城的 PG18 封装厂，并计划 2027 年至 2028 年在当地投入约 27 亿美元用于厂房和自动化，与新墨西哥州基地并行推进。[^S541]

基板良率是关键制约。EMIB-T 的桥接必须在有机基板内部对准并键合，据报道 2026 年第三季度良率约为 35%。[^S542]据称，英特尔已委托东丽工程（Toray Engineering）为揖斐电、新光电气和欣兴电子定制键合设备，为 2027 年下半年爬坡做准备。[^S540]揖斐电称桥接下方的电气连接是最难的一步，但表示自身进度没有变化。[^S536]据报道，Google 由联发科设计的“HumuFish”TPU 只采用 EMIB-T，2028 年上半年量产；由博通设计的版本则继续采用 CoWoS-L。[^S542]英特尔目前已占全球基板需求的 20% 出头，并称可能需要这一份额的两倍。[^S540]因此，EMIB 分散了中介层风险，却集中了基板风险。

## 基板供应商与长周期合同

基板已成为 AI 封装中交期最长的环节。AI GPU 和 ASIC 基板的面积与层数逐代增加。按揖斐电的规划情景，以半加成法工艺负荷衡量，2026 年至 2030 年 AI GPU 与 ASIC 基板需求将增至 5.4 倍，总需求增至 3.5 倍，而该公司在日本的产能只翻一倍。[^S672]

| 供应商 | 投入 | 时间 |
|---|---|---|
| 揖斐电 | 河间（Gama）厂追加 1,500 亿日元，用于 EMIB 基板；大野（Ono）厂追加 1,715 亿日元，用于 GPU 基板 | 河间厂 2029 财年下半年；大野厂 2030 财年 |
| 欣兴电子 | 2027 年资本开支预算上调 50%，至 891 亿元新台币；另有 455 亿元新台币的长交期设备订单 | 2027 预算年度 |
| 三星电机 | 在世宗和越南共投入 6.78 万亿韩元；Rubin GPU 基板样品制作中 | Rubin 基板 2027 年下半年产出；世宗扩建 2028 年 9 月；越南 2030 年 6 月 |

来源：公司公告与媒体报道。[^S536][^S537][^S540][^S538][^S545]

合同条款也随短缺而改变。据报道，英伟达希望三年内获得相当于目前 2.5 倍的基板产能，正为此与三星电机、揖斐电和欣兴电子合作。据报道，特斯拉将为三星电机的世宗基地出资 1.1 万亿韩元，换取 2029 年至 2033 年的供应保证。[^S538]揖斐电预计短缺将持续到 2030 年前后，称从投资决策到新厂房产出需要四年，并认为由于先进基板没有替代品，需求最终只能受到抑制。[^S536]

揖斐电承认，一家韩国厂商加入后，高端 AI 基板领域的参与者增至三家。[^S536]三星电机于 12 月 18 日开始生产 Rubin GPU 基板样品，通过认证后将于 2027 年下半年量产。[^S545]

### T-glass、ABF 与设备

基板背后有三项上游限制。日东纺的 T-glass 玻璃布用于增强芯板刚性；公司计划到截至 2029 年 3 月的财年把产能增至三倍，并称即便如此仍不够用。[^S546]公司没有进一步涨价的计划。据报道，味之素供应 95% 或更多的 ABF 膜，基板每增加一层积层，ABF 用量就随之增加。[^S684]欣兴电子董事长预计 2027 年关键材料短缺 20%。[^S539]设备方面，部分 FC-BGA 设备的交期已从约 6 个月拉长到 30 个月，主要原因是日本产电机和控制器短缺。[^S538]材料细节见 [04-materials-chemicals.md](04-materials-chemicals.md)。

### 玻璃芯基板

玻璃芯基板通过了第一次真正的考验，但时间表推迟了一年。据报道，三星电机的玻璃基板 12 月通过了博通的初步封装级可靠性评估，封装由台积电完成。更早的一款样品 8 月在另一家客户处未能通过，量产目标也从 2027 年下半年推迟到 2028 年。[^S544]后续仍需进一步认证，目前也没有公布采用它的产品。对超大尺寸封装而言，玻璃芯是 2028 年或更晚才能采用的选项。

## SPHBM4：有机基板上的 HBM

JEDEC 于 2026 年 7 月 13 日发布 JESD330-4。SPHBM4 使用与 HBM4 相同的 DRAM 裸片，搭配新的基底裸片，通过 4:1 串行化把接口减少到 512 个数据信号，从而使凸块间距放宽到有机基板可以承受的程度，通道也可以更长。[^S283]每个堆叠的容量不变。

它对供应链的影响是双向的。对接受该方案的设计，SPHBM4 省去了硅中介层，使拿不到 CoWoS 配额的二线 ASIC 和网络芯片也能用上 HBM 级内存。更长的通道可能允许每个封装容纳更多堆叠，因此会增大有机基板的面积并增加层数。在中介层供应缓解、FC-BGA 基板短缺的情况下，2028 年之前的净收益有限。在所查阅的资料中，尚未发现已宣布量产的 SPHBM4 产品。

## 热压键合机与混合键合机

堆叠 HBM 时，每一层 DRAM 都要用键合机完成键合。热压（TC）键合仍是量产工艺，业界预期的向铜混合键合的切换则一再推迟。SK 海力士于 2026 年 4 月完成 12 层混合键合堆叠的验证，但 8 月表示该技术赶不上 HBM4E，这意味着最早也要到 HBM5 才会采用。[^S577][^S336]

| 供应商 | 定位 | 最新依据 |
|---|---|---|
| 韩美半导体 | 向美光和 SK 海力士供应热压键合机 | 2026 年第三季度收入 1,810 亿韩元，环比下降 27.9%，因部分交付推迟到第四季度；营业利润率 50.2% |
| ASMPT | 用于逻辑和 HBM 的热压键合机 | 2026 年上半年获得 HBM 重复订单，新设备的采购决定取决于 HBM4 进度；7 月获得 50 多台逻辑封装键合机的批量订单 |
| 韩华 Semitech | 热压键合机的挑战者，混合键合机处于评估阶段 | 第二代混合键合机于 2026 年 4 月交付 SK 海力士；与韩美半导体的专利纠纷正在调解 |
| SEMES | 三星体系内的设备供应商 | 据信其混合键合机已通过三星认证 |
| Besi | 据一家媒体估计，约占混合键合设备的 70% | 2026 年第三季度订单 3.426 亿欧元，增长 96.1%；混合键合系统累计需求超过 215 台；应用材料将把持股提高到约 20% |

来源：公司业绩与韩国媒体。[^S548][^S599][^S364][^S378][^S575][^S699]

由此可以得出三点。第一，里昂证券（CLSA）估计，韩美半导体第三季度业绩由美光带动，SK 海力士没有贡献；只要堆叠仍不超过 16 层，热压键合机的投资就会延续。[^S549]第二，供应紧缺正在压低堆叠层数。Besi 称，严重的内存短缺使较低堆叠高度的沿用时间超出预期；SK 海力士的 HBM4E 量产也是从 8 层版本开始。[^S575][^S282]层数较少时，每个堆叠的键合次数减少，但需要更多的堆叠、基底裸片和封装位置。第三，三星对混合键合投入最坚决，计划从 2026 年底起在平泽安装约 50 台裸片对晶圆键合机，2029 年至 2030 年前后大量使用。[^S364]

热压键合机和混合键合机都是美国国会 12 月通过的 MATCH 法案条款点名的对象，韩国或欧洲厂商向中国 HBM 产线的任何销售都会受到影响。三星和 SK 海力士现有中国晶圆厂受到的影响预计有限。[^S551]混合键合的技术与设备细节见 [09-research-frontier/02-hybrid-bonding-advanced-packaging.md](../09-research-frontier/02-hybrid-bonding-advanced-packaging.md)。

## 客户架构带来的压力

美光 HBM4 的单引脚速率高于 11 Gb/s，每个 12 层堆叠带宽为 2.8 TB/s。[^S059]SK 海力士的 HBM4E 超过 16 Gb/s。[^S282]中介层、基板、插座和认证载具都必须随堆叠同步升级。

Rubin Ultra 表明，封装风险可以改变产品架构。6 月有报道称，出于制造方面的顾虑，英伟达放弃了四裸片设计，改用双 GPU 版本。[^S089]其最终内存配置尚未披露。产能分配同样影响产品形态：5 月时的预期是，英伟达约占 2026 年 CoWoS 需求的 60%，博通和 AMD 合计另占 26%。[^S054]规模较小的加速器厂商只能在 OSAT 的 CoWoS、EMIB、SPHBM4 或减少 HBM 用量的设计之间选择。

## 检测、测试与可靠性

先进封装使检测成为良率关口。2026 年 6 月一篇关于 CoWoS 在线 X 射线检测的论文认为，2.5D 和 3D 结构难以做无损检测，并提出了有助于提高缺陷检出率的设计规则。[^S206]空洞、凸块缺陷、中介层裂纹、翘曲和底部填充问题，都可能使昂贵的加速器报废，或埋下使用中失效的隐患。成品测试时间也在延长：野村估计，Blackwell 的测试时间约为 Hopper 的四倍，Rubin 可能达到七倍。[^S532]测试产能见 [03-testing-equipment.md](03-testing-equipment.md)。

## 关键指标观察清单

- 基板交期、T-glass 与 ABF 的配额分配，以及欣兴电子或三星电机原定 2027 年至 2028 年投产的产能是否推迟。
- EMIB-T 基板良率与 2026 年底 50% 目标的差距，以及 2027 年下半年的爬坡情况。
- CoWoS 价格变化，以及台积电是否宣布供需平衡。
- 日月光 2027 年全流程 CoWoS 收入与 10 亿美元目标的对比。
- 安靠亚利桑那一期工程能否在 2027 年底接近完工，并于 2028 年初投产。
- 首个公开披露的 SPHBM4 设计中标。
- 与 HBM5 相关的混合键合机订单，以及韩美半导体的客户结构。

如果有存储晶圆而没有基板，HBM 收入就无法转化为 AI 系统出货。从现有证据看，2027 年最可能造成这种局面的就是有机基板。

## 数据库链接

阅读本文时可参考：HBM 封装架构见 [03-hbm-deep-dive/01-hbm-fundamentals.md](../03-hbm-deep-dive/01-hbm-fundamentals.md)；各厂商封装产能见 [03-hbm-deep-dive/03-hbm-vendor-roadmaps.md](../03-hbm-deep-dive/03-hbm-vendor-roadmaps.md)；前道设备见 [01-wafer-fab-equipment-vendors.md](01-wafer-fab-equipment-vendors.md)；堆叠流程见 [08-manufacturing-process/03-hbm-packaging-process-flow.md](../08-manufacturing-process/03-hbm-packaging-process-flow.md)；混合键合研究见 [09-research-frontier/02-hybrid-bonding-advanced-packaging.md](../09-research-frontier/02-hybrid-bonding-advanced-packaging.md)。

## 来源

[^S050]: 2.5D integrated circuit overview, Wikipedia, crawled 2026-03, no stable page publish date listed, https://en.wikipedia.org/wiki/2.5D_integrated_circuit
[^S053]: Amkor breaks ground on Arizona advanced packaging campus, Tom's Hardware, published 2025-10-07, https://www.tomshardware.com/tech-industry/semiconductors/amkor-breaks-ground-on-arizona-advanced-packaging-campus
[^S054]: Intel, SK hynix shares surge following reports of chip packaging partnership, Tom's Hardware, published 2026-05-11, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-shares-surge-to-all-time-high-on-reports-of-intel-emib-partnership
[^S057]: TSMC says panel packaging won't replace CoWoS anytime soon for the largest future AI processors, Tom's Hardware, published 2026-06-16, https://www.tomshardware.com/tech-industry/semiconductors/tsmc-says-panel-packaging-wont-replace-cowos-anytime-soon-for-the-largest-future-ai-processors-wafer-level-tech-can-scale-to-58-massive-dies-in-one-package
[^S059]: Micron enters high-volume production of HBM4 for Nvidia Vera Rubin, Tom's Hardware, published 2026-03-16, https://www.tomshardware.com/pc-components/dram/micron-enters-high-volume-production-of-hbm4-for-nvidia-vera-rubin
[^S089]: Nvidia reportedly cancels quad-die Rubin Ultra GPU in favor of dual-GPU design, Tom's Hardware, published 2026-06-30, exact day inferred from relative publication age, https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-reportedly-cancels-quad-die-rubin-ultra-gpu-in-favor-of-dual-gpu-design-report-claims-complex-design-purportedly-scrapped-over-manufacturing-execution-concerns
[^S205]: Global semiconductor foundry market hit a record $320 billion in 2025 as TSMC pulled further ahead, Tom's Hardware, published 2026-04-02, https://www.tomshardware.com/tech-industry/global-semiconductor-foundry-market-hit-a-record-320-billion-in-2025
[^S206]: Design Guidelines for In-line X-ray Inspection in Advanced Packaging Technology: A CoWoS Case Study, arXiv, published 2026-06-24, https://arxiv.org/abs/2606.26430
[^S056]: STAMP-2.5D: Structural and Thermal Aware Methodology for Placement in 2.5D Integration, arXiv, published 2025-04-29, https://arxiv.org/abs/2504.21140
[^S209]: Amkor's Arizona mega-plant could plug the holes in America's chip ambitions, Tom's Hardware, published 2025-09-02, https://www.tomshardware.com/tech-industry/semiconductors/amkor-arizona-plant-plans-approved
[^S210]: Intel reportedly in talks with Google and Amazon over advanced packaging, Tom's Hardware, published 2026-04-07, https://www.tomshardware.com/tech-industry/semiconductors/intel-reportedly-in-talks-with-google-and-amazon-over-advanced-packaging
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S283]: New JEDEC SPHBM4 Standard Enables HBM4-Class Bandwidth on Organic Substrates, JEDEC via Business Wire/Yahoo Finance, published 2026-07-13, https://finance.yahoo.com/technology/ai/articles/jedec-sphbm4-standard-enables-hbm4-150000348.html
[^S364]: Samsung Reportedly Builds Hybrid Bonding Mass Production Line; Full-Scale Deployment Seen in 2029–2030, TrendForce News, published 2026-07-22, https://www.trendforce.com/news/2026/07/22/news-samsung-reportedly-builds-hybrid-bonding-mass-production-line-full-scale-deployment-seen-in-2029-2030/
[^S378]: Hanmi Semiconductor, Hanwha Semitech Agree to Mediate TC Bonder Patent Dispute, The Elec, published 2026-11-03, https://www.thelec.net/news/articleView.html?idxno=15242
[^S532]: TSMC Reportedly Eyes 20% CoWoS Price Hike, Skips Equipment Price Renegotiations Amid AI Demand Surge, TrendForce News, published 2026-10-27, https://www.trendforce.com/news/2026/10/27/news-tsmc-reportedly-eyes-20-cowos-price-hike-skips-equipment-price-renegotiations-amid-ai-demand-surge/
[^S533]: TSMC's 5.5-Reticle CoWoS Reportedly Tops 99% Yield; Flags Memory, ABF as AI Bottlenecks, TrendForce News, published 2026-08-11, https://www.trendforce.com/news/2026/08/11/news-tsmcs-5-5-reticle-cowos-reportedly-tops-99-yield-flags-memory-abf-as-ai-bottlenecks/
[^S534]: ASE Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-29, https://www.fool.com/earnings/call-transcripts/2026/10/29/ase-asx-q3-2026-earnings-call-transcript/
[^S535]: Amkor Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-26, https://www.fool.com/earnings/call-transcripts/2026/10/26/amkor-amkr-q3-2026-earnings-call-transcript/
[^S536]: Key Q&A: Financial Presentation for the 2nd Quarter Year Ended March 31, 2027, Ibiden, published 2026-10-30, https://www.ibiden.com/ir/items/en_QA_FY2026Q2.pdf
[^S537]: Notice Regarding Capital Investment for High-Performance IC Package Substrates, Ibiden, published 2026-11-30, https://www.ibiden.com/ir/items/261130_koteshisan.pdf
[^S538]: FC-BGA Equipment Lead Times Reportedly Jump Fivefold to 30 Months amid Surging AI Substrate Demand, TrendForce News, published 2026-11-26, https://www.trendforce.com/news/2026/11/26/news-fc-bga-equipment-lead-times-reportedly-jump-fivefold-to-30-months-amid-surging-ai-substrate-demand/
[^S539]: Unimicron Warns of IC Substrate Crunch: Up to 30-Month Equipment Lead Times, 20% Material Gap in 2027, TrendForce News, published 2026-10-20, https://www.trendforce.com/news/2026/10/20/news-unimicron-warns-of-ic-substrate-crunch-up-to-30-month-equipment-lead-times-20-material-gap-in-2027/
[^S540]: Intel Reportedly Taps Japan's Toray for Custom Bonding Equipment to Scale EMIB Amid Substrate Bottlenecks, TrendForce News, published 2026-12-16, https://www.trendforce.com/news/2026/12/16/news-intel-reportedly-taps-japans-toray-for-custom-bonding-equipment-to-scale-emib-amid-substrate-bottlenecks/
[^S541]: Intel Sets January Opening for Penang Plant: Inside Its Global Advanced Packaging Push, TrendForce News, published 2026-12-11, https://www.trendforce.com/news/2026/12/11/news-intel-sets-january-opening-for-penang-plant-inside-its-global-advanced-packaging-push/
[^S542]: Google Reportedly Sticks With Intel EMIB-T Despite 35% Substrate Yields as HumuFish Schedule Tightens, TrendForce News, published 2026-10-22, https://www.trendforce.com/news/2026/10/22/breaking-google-reportedly-sticks-with-intel-emib-t-despite-35-substrate-yields-as-humufish-schedule-tightens/
[^S543]: Panel-Level Packaging May Accelerate in 2027 as TSMC Eyes CoPoS Tools; Samsung, Intel Advance Plans, TrendForce News, published 2026-12-28, https://www.trendforce.com/news/2026/12/28/news-panel-level-packaging-may-accelerate-in-2027-as-tsmc-eyes-copos-tools-samsung-intel-advance-plans/
[^S544]: Samsung Electro-Mechanics Glass Substrate Reportedly Passes Broadcom Initial Tests, Packaged by TSMC, TrendForce News, published 2026-12-24, https://www.trendforce.com/news/2026/12/24/news-samsung-electro-mechanics-glass-substrate-reportedly-passes-broadcoms-initial-tests-packaged-by-tsmc/
[^S545]: Samsung Electro-Mechanics Begins FC-BGA Sampling for Nvidia's Rubin GPU, The Elec, published 2026-12-21, https://www.thelec.net/news/articleView.html?idxno=16614
[^S546]: Nittobo Raises FY2027 Net Profit Forecast by JPY 3B; No Further T-Glass Price Hikes Planned, TrendForce News, published 2026-08-06, https://www.trendforce.com/news/2026/08/06/news-nittobo-raises-fy2027-net-profit-forecast-by-jpy-3b-no-further-t-glass-price-hikes-planned/
[^S547]: TSMC's $2B Silicon Interposer Deal with GF Could Fast-Track U.S. Packaging to 1H28, Free Up Fab Capacity, TrendForce News, published 2026-10-12, https://www.trendforce.com/news/2026/10/12/news-tsmcs-2b-silicon-interposer-deal-with-gf-could-fast-track-u-s-packaging-to-1h28-free-up-fab-capacity/
[^S548]: Hanmi Semiconductor Q3 Profit Rises Year on Year but Falls 30% Sequentially, The Elec, published 2026-10-30, https://www.thelec.net/news/articleView.html?idxno=15108
[^S549]: Hanmi Semiconductor: Fourth-Quarter Recovery and Customer Diversification Expected (CLSA report), The Asia Business Daily, published 2026-11-02, https://view.asiae.co.kr/en/article/2026110214484021685
[^S551]: US Targets HBM Bonding Equipment Exports to China, The Elec, published 2026-12-22, https://www.thelec.net/news/articleView.html?idxno=16635
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
[^S575]: BE Semiconductor Industries Q3 2026 Earnings Call Transcript, StockAnalysis, published 2026-10-22, https://stockanalysis.com/quote/ams/BESI/transcripts/655426-q3-2026/
[^S577]: SK hynix Reportedly Completes 12-High Hybrid Bonding HBM Validation, Raises Yields for Mass Production, TrendForce News, published 2026-04-29, https://www.trendforce.com/news/2026/04/29/news-sk-hynix-reportedly-completes-12-high-hybrid-bonding-hbm-validation-works-to-raise-yields-for-mass-production/
[^S599]: ASMPT Announces 2026 Interim Results, ASMPT, published 2026-07-29, https://www.asmpt.com/en/investor-relations/news-events/asmpt-announces-2026-interim-results/
[^S672]: Financial presentation for the 2nd quarter, year ended March 31, 2027, Ibiden, published 2026-10-30, https://www.ibiden.com/ir/items/en_kessannsetsumei2026Q2.pdf
[^S684]: The state of ABF substrates in data center silicon in 2026, Tom's Hardware, published 2026-09-10, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-abf-substrates-in-data-center-silicon-in-2026-solving-the-supply-crunch-and-material-wall-beneath-every-ai-accelerator
[^S699]: Applied Materials to Double BESI Stake to 20% on Hybrid Bonding Demand, Pending U.S. Antitrust Review, TrendForce News, published 2026-10-27, https://www.trendforce.com/news/2026/10/27/news-applied-materials-to-double-besi-stake-to-20-on-hybrid-bonding-demand-pending-u-s-antitrust-review/
