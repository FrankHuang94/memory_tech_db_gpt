# HBM 封装工艺流程

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../08-manufacturing-process/03-hbm-packaging-process-flow.md)

## 核心要点

- 微凸块堆叠又延续了一代。SK 海力士于 2026 年 12 月 27 日开始量产 8 层堆叠、32GB 的 HBM4E，采用先进批量回流模制底部填充（Advanced MR-MUF）、1c DRAM 裸片和 12 nm 基底裸片。[^S282]公司在 Hot Chips 上排除了在 HBM4E 采用混合键合的可能，最早也要等到 HBM5。[^S336]
- 需求转向层数较少的堆叠。SK 海力士称，客户现在希望要更多数量、更少层数的 HBM 堆叠；在键合良率相同时，8 层堆叠浪费的良品裸片更少。[^S282]下文的计算说明了原因。
- 堆叠高度受旁边逻辑晶圆的厚度限制。高度上限在 HBM4 从 720 µm 提高到 775 µm，目前正在讨论 20 层堆叠的上限，报道的数值从 825–900 µm 到 900–1,000 µm 不等。[^S336][^S576]上限只要提高，微凸块技术就能沿用更久。
- 基底裸片已成为逻辑产品：三星 HBM4 采用 4 nm 工艺，SK 海力士 HBM4E 采用 12 nm，美光 HBM4E 采用代工厂逻辑工艺。[^S271][^S282][^S573]英伟达（NVIDIA）的 NVHBM 则把内存控制器移入这颗裸片。[^S298]
- 良率提升快于预期。媒体报道称，三星 HBM4 良率 8 月接近 80%，高于 2 月的不足 60%，SK 海力士也处于同一区间。[^S567]两家公司都没有公布良率定义或数值。
- 封装选择不再限于采用硅中介层的 CoWoS。JEDEC 于 7 月发布面向有机基板的 SPHBM4；英特尔称，已在 EMIB-T 上验证三家存储厂商的 HBM。[^S283][^S598]

到了 HBM 封装这一步，先进 DRAM 不再只是晶圆产品，而成为整个平台所依赖的部件。DRAM 裸片要经过制造、测试、减薄，用硅通孔（TSV）垂直连接，以微米级对准精度堆叠，键合到基底裸片，再做塑封，以整个堆叠为单位测试，贴装到 GPU 或 ASIC 旁边，解决散热，并在客户工作负载下完成认证。HBM4 采用 2,048 位接口，每个堆叠带宽超过 2 TB/s，使每一项要求都更高。[^S048][^S572]

```mermaid
flowchart TB
    FE["DRAM 晶圆制造<br/>TSV 在晶圆厂内形成"] --> Probe["晶圆测试/已知良品裸片筛选"]
    Probe --> Bump["正面微凸块成形"]
    Bump --> Thin["载片临时键合、晶圆减薄<br/>TSV 露铜、背面焊盘"]
    Thin --> Dice["切割"]
    Dice --> Stack["在基底裸片晶圆上堆叠<br/>TC-NCF 或批量回流"]
    BaseW["基底裸片晶圆<br/>逻辑工艺，已测试"] --> Stack
    Stack --> Fill["间隙填充与晶圆级模塑"]
    Fill --> KGSD["已知良品堆叠裸片测试"]
    KGSD --> Interposer["贴装到中介层、硅桥或有机基板"]
    Interposer --> Package["封装测试、老化测试、系统认证"]
```

相关内容见以下各章：架构见 [HBM 基础](../03-hbm-deep-dive/01-hbm-fundamentals.md)；HBM1 至 HBM5 规格见 [HBM 代际](../03-hbm-deep-dive/02-hbm-generations.md)；CoWoS、EMIB 与基板瓶颈见[基板、中介层与封测代工](../07-semicap-ecosystem/02-substrate-interposer-osat.md)；已知良品裸片与封装测试见[测试设备](../07-semicap-ecosystem/03-testing-equipment.md)；混合键合路线图见[混合键合与先进封装](../09-research-frontier/02-hybrid-bonding-advanced-packaging.md)。

## 封装经济性

HBM 封装的成本不是线性增长的。常规 DRAM 裸片通过产品测试即可销售。HBM 裸片则要通过晶圆测试，经受减薄和背面加工，在堆叠中对准，完成多个界面的键合，满足热和机械约束，并通过堆叠级和封装级测试。一颗不良裸片、一条薄弱的 TSV 链路或一处底部填充空洞，都可能毁掉原本很有价值的堆叠。因此，HBM 供应不仅受投片量限制，还受已知良品裸片（KGD）、堆叠组装、测试和客户认证的限制。[^S059][^S211][^S212]

```mermaid
flowchart LR
    Die["单颗裸片良率"] --> StackYield["堆叠良率"]
    TSV["TSV 良率"] --> StackYield
    Bond["键合界面良率"] --> StackYield
    Fill["底部填充/应力良率"] --> StackYield
    StackYield --> PackageYield["中介层与基板封装良率"]
    PackageYield --> Revenue["通过客户认证的 HBM 收入"]
```

### 良率计算

一个简单模型就能说明堆叠高度如何推高成本。假设每一层的综合良率相同，其中包含裸片隐性缺陷、减薄、键合和间隙填充，且任何一层失效都会使整个堆叠报废。堆叠良率就等于单层良率的层数次方。下表是示例计算，不是厂商数据。

| 单层综合良率 | 8 层 | 12 层 | 16 层 | 20 层 |
|---|---|---|---|---|
| 99.5% | 96.1% | 94.2% | 92.3% | 90.5% |
| 99.0% | 92.3% | 88.6% | 85.1% | 81.8% |
| 98.0% | 85.1% | 78.5% | 72.4% | 66.8% |
| 97.0% | 78.4% | 69.4% | 61.4% | 54.4% |

由此可得三点。第一，12 层堆叠良率为 80%，意味着单层良率约为 98.2%。同样的工艺做 8 层约为 86%，做 16 层约为 74%，做 20 层约为 69%。第二，单层良率为 98% 时，用三个 8 层 32GB 堆叠组成 96GB，约消耗 28 颗良品裸片；用两个 12 层 48GB 堆叠组成同样的 96GB，约消耗 31 颗。8 层方案的 DRAM 裸片用量约少 8%，并提供三个堆叠的带宽，而不是两个，代价是多用一颗基底裸片和更多中介层面积。第三，SK 海力士提出的混合键合采用条件是良率达到 90–98%；如果指的是堆叠成品，这一要求相当高：20 层堆叠要达到 90% 良率，单层良率约需 99.5%。[^S578]

在堆叠之前，HBM 每个位元消耗的晶圆就已经更多。美光预计，相对标准 DRAM 的晶圆消耗比将从 HBM3E 的约 3:1，升至 HBM4E 的接近 4:1 和 HBM5 的 5:1 以上。[^S271]

## 晶圆测试与已知良品裸片

HBM 流程在晶圆离开前道制造之前就已开始。晶圆测试按阵列功能、速度、漏电、修复图、功耗、TSV 相关结构和能否进入堆叠来筛选 DRAM 裸片。由于裸片即将嵌入多裸片堆叠，测试程序必须比通用 DRAM 更严格。一颗作为低档独立 DRAM 器件可以接受的裸片，如果会危及堆叠的带宽、功耗、散热或数据保持裕量，就可能不适合用于高端 HBM 堆叠。

```mermaid
flowchart TB
    W["完工 DRAM 晶圆"] --> Param["参数测试<br/>漏电、修复、速度、电流"]
    Param --> TSVMon["TSV/微凸块监控结构"]
    TSVMon --> Thermal["功耗与热筛选"]
    Thermal --> Map["裸片图与堆叠分档"]
    Map --> KGD["已知良品裸片候选"]
    Map --> Downgrade["降档或报废"]
```

测试分布在流程的多个环节，每一道测试都是为了保护下一步增加的价值。

| 测试环节 | 筛选内容 | 在此失效时损失的价值 |
|---|---|---|
| 核心裸片晶圆测试 | 阵列功能、数据保持、修复、TSV 监控、速度 | 一颗 DRAM 裸片 |
| 基底裸片晶圆测试 | 逻辑、物理层（PHY）、内建自测试 | 一颗逻辑裸片 |
| 键合后检测 | 空洞、桥连、对准偏差 | 未完成的堆叠 |
| 已知良品堆叠裸片（KGSD）测试 | 带宽、功耗、TSV 修复、高温数据保持 | 整个堆叠 |
| 封装测试 | 中介层布线、堆叠与逻辑裸片之间的链路 | 数个堆叠外加加速器裸片 |
| 系统认证 | 持续热负荷与工作负载表现 | 加速器模组与上市进度 |

SK 海力士把晶圆级的堆叠测试视为防止不良堆叠占用中介层面积的关键一步。[^S572]从三星的论文可以看出测试内容在哪些方面增加：其 HBM4 设计带有完全可编程的内建自测试，ISSCC 2027 发表的 HBM4E 又加入 I/O 眼图监测和电压骤降检测，用于晶圆上的信号与电源完整性测试。[^S561][^S563]经济上的目标是同时减少两类误判：把不良裸片判为合格，会让其进入昂贵的堆叠；把良品判为不合格，会丢弃稀缺的 HBM 可用硅片。因此，爱德万测试和泰瑞达的相关业务除成品测试外，还包括晶圆探针测试、高速存储器测试和老化测试。[^S211][^S212]

HBM 还要求数据可追溯。堆叠一旦失效，必须能够追溯到裸片位置、晶圆批次、TSV 模块、键合事件、模塑材料批次、中介层批次和测试条件。做不到这一点，良率学习就会变慢，客户也会失去信心。

## TSV 成形与背面加工

TSV 是贯穿 DRAM 裸片的垂直电气通路。[^S049]在 HBM 中，TSV 通常在晶圆厂内制作，工序位于晶体管之后、大部分金属层之前，减薄后再从背面露出。SK 海力士列出其 HBM4 有超过 20,000 个 TSV 和 16,148 个基底微凸块。[^S572]

```mermaid
flowchart TB
    Via["TSV 刻蚀/通孔成形"] --> Liner["介质衬层与阻挡层"]
    Liner --> Fill["铜或其他导电填充"]
    Fill --> Anneal["应力释放/退火"]
    Anneal --> CMP["CMP 与正面平坦化"]
    CMP --> Carrier["临时键合到载片"]
    Carrier --> Thin["背面研磨/减薄"]
    Thin --> Reveal["TSV 露铜与背面介质"]
    Reveal --> RDL["背面重布线/焊盘成形"]
```

TSV 加工会带来机械和电气两方面的失效模式。铜和硅的热膨胀率不同，因此每个通孔都会产生局部应力，引起器件参数漂移，并需要设置禁布区。减薄使晶圆脆弱且容易翘曲：SK 海力士把 16 层 HBM4 的核心裸片减薄到 50 µm 以下。[^S336]应用材料 2026 年 6 月推出一款沉积系统，在 TSV 周围沉积应力平衡薄膜，使这类薄裸片保持平整。[^S589]2025 年一篇设计论文发现，TSV 的位置还会影响热传导路径和版图规划。[^S052]

这一模块把前道与封装设备连在一起，包括刻蚀、沉积、镀铜、化学机械抛光（CMP）、临时键合与解键合、清洗、检测和载片搬运，供应商有应用材料、泛林集团、东京电子、KLA 和 Entegris 等。[^S199][^S201][^S202][^S203][^S216]

## 堆叠与键合方法

HBM 主要涉及三种接合方法。

| 方法 | 工作方式 | 优点 | 局限 | 2026 年底的地位 |
|---|---|---|---|---|
| 热压非导电膜（TC-NCF） | 在裸片上贴合非导电膜，逐颗加热加压键合 | 对薄裸片翘曲较不敏感 | 逐颗键合，生产效率较低；热阻较高 | 三星的量产路线；媒体报道把其 HBM4 良率提升归因于工艺改进。[^S567][^S572] |
| MR-MUF | 先摆放裸片，一次批量回流完成接合，再用液态模塑料填充间隙 | 生产效率高，热阻低 | 对裸片翘曲敏感；窄间隙难以填充 | SK 海力士直到 HBM4E 都采用的路线。[^S282][^S336][^S572] |
| 铜混合键合 | 氧化物表面在室温下键合，铜焊盘在 200 °C 以上退火时接合 | 没有凸块间隙，节距低于 18 µm，热阻更低 | 颗粒与平整度控制、产出速度，且要重复 16–20 层 | 处于样品与认证阶段，尚未用于量产 HBM。[^S336][^S572] |

表中 TC-NCF 与 MR-MUF 两行依据 SK 海力士在 Hot Chips 上的幻灯片，反映的是一家厂商对竞争工艺的看法。[^S572][^S965]该公司至少从 2024 年起就主张，与在各层之间铺设薄膜相比，MR-MUF 效率更高、散热更好；其 Advanced 版本又加入翘曲控制，弥补了原工艺的弱点。[^S963]在翘曲问题上，三星的看法一致，预计裸片越薄，薄膜的作用越明显；但在散热问题上，三星并不认同：它称通过减薄薄膜（12 层 HBM3E 的裸片间隙为 7 µm），并在需要散热的位置布置较大的凸块，散热性能得到改善。[^S964]ServeTheHome 报道这场演讲时，文字把两种工艺的优劣写反了，但同一页面刊出的幻灯片与本表一致。[^S572]

```mermaid
flowchart LR
    subgraph NOW["2026 年底量产"]
        A["TC-NCF<br/>三星"]
        B["Advanced MR-MUF<br/>SK 海力士"]
    end
    subgraph NEXT["过渡技术"]
        C["无助焊剂热压键合<br/>焊盘低于 20 µm"]
        D["用于更大裸片的宽幅键合机"]
    end
    subgraph LATER["HBM5 与定制堆叠"]
        E["铜混合键合<br/>裸片对晶圆"]
        F["晶圆对晶圆堆叠<br/>vHBM、zHBM"]
    end
    A --> C
    B --> C
    C --> E
    D --> E
    E --> F
```

无助焊剂热压键合是从微凸块到混合键合的过渡技术，它消除了狭窄间隙中难以清洗的助焊剂残留。Besi 称，其 TC Next 设备面向 10–20 µm 的键合焊盘节距，而市场标准为 20 多微米，目前已有七家客户。一家领先的存储厂商在第三季度同时订购了 TC Next 和混合键合机，用于两条不同的产品路线图。[^S575]SK 海力士目前采用 MR-MUF，凸块节距为 30 µm。[^S336]据报道，韩美半导体受益于一款宽幅热压键合机，该设备面向更大的 HBM 裸片，也就是在增加堆叠层数之外的另一条路线。[^S576]

### 混合键合何时导入

导入时间已经推迟两次，先从 HBM4 推到 HBM4E，对 SK 海力士来说现在又推到 HBM5。原因都很实际。775 µm 的高度上限，使 16 层堆叠不必取消凸块。客户并没有要求更高的堆叠，一位业内高管告诉 ZDNet Korea，关于 16 层的讨论仍然有限。[^S576]存储器严重短缺也使业界偏向成熟工艺，Besi 管理层 10 月就提到这一点。[^S575]

技术上的理由依然成立。SK 海力士的数据显示，在 20 层堆叠中，混合键合可使核心裸片比 MR-MUF 最多加厚 24%，热阻比 TC-NCF 低约 35%，比 MR-MUF 低约 25%。[^S572]这两个比较容易混淆。该公司图表上 8 层标注 19%、12 层标注 25%，正好等于混合键合相对 TC-NCF 的数值（0.89 对 1.10，1.18 对 1.58），因此 20 层的 35% 也是相对 TC-NCF 而言。[^S572]Tom's Hardware 报道时把它写成了与 MR-MUF 的比较。[^S336]图中 16 层和 20 层的数值为预测。SK 海力士已验证 12 层混合键合堆叠，并订购了首套面向量产的设备，即由应用材料和 Besi 提供、价值约 200 亿韩元的系统。[^S577]三星宣称，与热压键合相比，热阻可降低 20% 以上。[^S335]业界目前预期，最早在 16 层 HBM4E 或 20 层 HBM5 导入；Counterpoint 预计全面采用在 2029–2030 年前后。[^S336][^S578]

中国走的是另一条路线。华为将在 ISSCC 2027 上发表一款 64 通道定制 HBM，采用五层晶圆对晶圆混合键合，并在堆叠上集成内存控制器。[^S561]会议议程没有写明 DRAM 供应商。据报道，长鑫存储（CXMT）HBM3E 样品的良率只有 20–30%。[^S287]

## 堆叠高度、间隙填充与散热路径

HBM 堆叠与加速器共用一块冷板，因此不能高于逻辑裸片；逻辑裸片保持整片晶圆厚度时约为 775 µm。[^S336]每增加一层，都要靠更薄的裸片和更窄的间隙来腾出空间。SK 海力士的 HBM4 从 12 层增加到 16 层时，把裸片间隙减半；公司称，间隙填充以及 50 µm 以下裸片的翘曲控制是主要制造难题。[^S336]8 月时，16 层 48GB 的 HBM4 处于客户认证阶段，12 层产品则已量产。[^S336]

高度上限也限定了裸片厚度。媒体报道称 16 层产品的核心裸片约为 50 µm，但 16 片这样的裸片叠起来就有 800 µm，还没有计入基底裸片和间隙。[^S336]在 775 µm 的上限内，平均每片不能超过 48 µm。SK 海力士的幻灯片显示，从 720 µm 的 12 层堆叠到 775 µm 的 16 层堆叠，裸片厚度变为 0.9 倍，间隙减半。[^S572]假设基底裸片为 60 µm，由这些比例可推算出每片裸片约 39 µm、间隙约 6 µm。这是本数据库的推算，该公司没有公布这两个数字。

```mermaid
flowchart LR
    Stack["键合后的 HBM 堆叠"] --> Flow["底部填充/模制底部填充流动"]
    Flow --> Cure["固化与应力松弛"]
    Cure --> Void["空洞与分层检测"]
    Void --> Thermal["热界面路径设计"]
    Thermal --> Reliability["温度循环/湿度/老化测试"]
```

SK 海力士在 VLSI 和 IEDM 2026 发表的 HBM4 封装论文称，12 层堆叠没有空洞，可靠性测试后微凸块完好。论文也揭示了一项新风险：封装采用热膨胀率更高的先进基板时，逻辑裸片低 k 介质层承受的应力升至硅中介层方案的 2.5 倍。[^S442][^S562]随着封装从硅转向有机基板或硅桥基板，HBM 必须与封装一起重新做可靠性认证。

热量来自 DRAM 阵列、TSV 和 I/O、基底裸片以及相邻的加速器。温度最高的位置，是基底裸片上的裸片间互连接口区。SK 海力士的 iHBM 在该处放置冷却元件，三星的 Heat Path Block（导热路径块）则通过独立的柱体把热量导出；两者都面向 HBM5 设计，预计 2028 年以后才会量产。[^S061][^S062][^S336]SK 海力士表示，这种设计无法加到规格已定的代际上，因为必须与客户的处理器协同设计。[^S336]散热数据见[功耗与散热挑战](../09-research-frontier/03-power-thermal-challenges.md)。

材料供应商也处在这条良率链中。液化空气集团（Air Liquide）2026 年在韩国的投资，用于为 SK 海力士在清州新建的封装测试厂供应气体；即使 DRAM 晶圆充足，模塑料、薄膜或气体短缺也可能拖延 HBM 出货。[^S216][^S222]

## 基底裸片、中介层与封装整合

基底裸片把堆叠的 DRAM 转换为对外的 HBM 接口，并管理信号、供电、测试、修复，有时还承载客户专用逻辑。各厂商的工艺选择不同。

| 厂商 | HBM4 基底裸片 | HBM4E 基底裸片 | 方向 |
|---|---|---|---|
| 三星 | 自家代工厂的 4 nm 逻辑工艺。[^S573] | 4 nm；ISSCC 2027 将发表 4 nm 定制 HBM PHY。[^S561][^S062] | HBM5 采用 2 nm；基底裸片上集成内存控制器、SRAM 修复和处理单元。[^S062][^S573] |
| SK 海力士 | 代工厂逻辑工艺。[^S572] | 12 nm，因量产稳定性已获验证而选用。[^S282] | 与重点客户合作定制 HBM。[^S282] |
| 美光 | 自有 CMOS 工艺。[^S059] | 代工厂先进逻辑工艺。[^S271] | 与英伟达合作 NVHBM，并与一家未具名客户开展首个定制 HBM5 项目。[^S271] |

英伟达 2026 年 8 月公布的 NVHBM，把自家内存控制器放进 HBM 基底裸片，并通过 NVLink Fusion 提供给合作伙伴。英伟达宣称，与标准 HBM4E 相比，带宽最多提高 30%，HBM 功耗降低 15%，加速器面积最多可释放 25%。这些数据尚无第三方验证。[^S298]对封装而言，定制基底裸片意味着同一款 DRAM 堆叠设计要配合多种逻辑裸片分别认证，测试程序和库存品种都会成倍增加。

```mermaid
flowchart TB
    HBM["通过认证的 HBM 堆叠"] --> Route{"封装路线"}
    Logic["GPU/ASIC/TPU 逻辑裸片"] --> Route
    Route --> COW["CoWoS<br/>硅中介层或硅桥中介层"]
    Route --> EMIB["EMIB-T<br/>基板内嵌带 TSV 的硅桥"]
    Route --> ORG["SPHBM4<br/>有机基板、串行化 I/O"]
    COW --> Lid["散热盖/冷板界面"]
    EMIB --> Lid
    ORG --> Lid
    Lid --> System["板级与系统认证"]
```

中介层或硅桥是逻辑与内存之间的封装级互连。CoWoS 仍是高端 AI 处理器的参考方案；台积电称，晶圆级封装还能扩展到 14 倍光罩面积，面板级封装则作为补充。[^S050][^S057]2026 年下半年，两种替代方案取得实质进展：

- **EMIB-T。** 2026 年 5 月有报道称，SK 海力士正在测试英特尔的硅桥封装，此后验证范围进一步扩大。[^S054]12 月，英特尔称已在约 9 倍光罩面积的封装上完成对三大存储厂商 HBM 的验证，点名微软为客户，并表示已开始初期生产。[^S598]
- **SPHBM4。** JEDEC 的 JESD330-4 沿用 HBM4 的 DRAM 裸片，但更换基底裸片，以 4:1 串行化承载 512 个数据信号，使堆叠可以安装在有机基板上，并支持更长的通道。[^S283]

## 检测、失效分析与认证

HBM 的检测与测试分布在整个流程中。晶圆测试筛选裸片；TSV 监控发现垂直方向的缺陷；键合后检测查找微凸块开路、桥连、空洞和对准误差；堆叠测试验证带宽、功耗、修复和热表现；封装测试验证中介层与基板的组装；系统认证则在加速器平台内验证 HBM 堆叠。如今在许多流程中，HBM 先于封装的其他部分组装。与过去最后才贴装内存相比，HBM 堆叠要经历更多工艺步骤，承受更大应力。[^S572]

缺陷是三维分布的，往往隐藏在裸片、模塑料或基板下面。2026 年一项关于 CoWoS X 射线检测的研究，把检测本身当作一个独立的设计问题。[^S206]应用材料 2026 年 6 月推出用于先进封装的电子束量测和缺陷复查设备，并指出凸块级缺陷已小于光学分辨率，一处缺陷就可能使整个 HBM 堆叠报废。[^S589]

```mermaid
flowchart TB
    Early["早期发现缺陷<br/>晶圆测试或 TSV 监控"] --> Cheap["相对损失小<br/>单颗裸片或晶圆位置"]
    Mid["中段发现缺陷<br/>堆叠后测试"] --> Costly["损失堆叠价值<br/>多颗 DRAM 裸片与组装时间"]
    Late["后期发现缺陷<br/>贴装到中介层/封装之后"] --> Severe["损失逻辑/封装产能<br/>影响客户进度"]
    Cheap --> Lesson["良率学习数据库"]
    Costly --> Lesson
    Severe --> Lesson
```

缺陷发现得太晚，几乎没有补救余地。贴装到中介层之后，只有在少数情况下才能返修不良堆叠，而且成本和进度代价都很大。堆叠失效的根源可能是 DRAM 缺陷、TSV 衬层开裂、减薄损伤、凸块桥连、底部填充空洞、基底裸片 PHY 问题或热界面，因此失效分析要结合切片、X 射线、声学显微镜、热成像和裸片图关联分析。

HBM 关系到产品能否按期上市，所以客户认证很严格。加速器项目针对特定的电路板、散热方案、固件和工作负载范围，对堆叠与封装的组合做认证。[^S058][^S059]供应商可以宣布量产，但真正有意义的出货，是通过指定平台认证的出货。SK 海力士 12 月发布 HBM4E 时的措辞明确说明了这一点：初期量产提供的是用于认证的量产级产品。[^S282]

新产线无法立即达到成熟良率，需要针对不同堆叠高度制定配方，确定键合压力与温度窗口、固化曲线、检测阈值，并准备客户专用的测试载具。SK 海力士清州 P&T7 封装厂的洁净室目标是 2027 年底完工，印第安纳厂则为 2028 年下半年。美光预计新加坡的 HBM 封装从 2027 年初开始产出。[^S065][^S272][^S273]

## KPI 观察清单

- **堆叠组合：** 客户订单中 8 层、12 层和 16 层 HBM4E 的比例，以及尚未公开的 Rubin Ultra 最终内存配置。
- **高度标准：** HBM5 正式公布的厚度上限。若为 900 µm 或以上，混合键合将再次推迟。
- **键合：** 首个采用混合键合 HBM 的具名产品，以及设备订单是否从认证用途转向产能建设。
- **良率：** 由堆叠良率推算的单层良率、堆叠测试淘汰率和底部填充空洞率。对单一媒体数据应保持谨慎。
- **基底裸片：** 4 nm 与 12 nm 基底裸片在相同引脚速率下的表现，以及定制版本所需的代工产能。
- **封装路线：** CoWoS 配额分配、EMIB-T 在微软等客户的用量，以及首款 SPHBM4 产品。
- **出口政策：** 《出口管制现代化法案》（Export Controls Modernization Act）已于 12 月在国会通过，但尚未确认成为法律，涵盖对华出口的热压键合机、混合键合机以及 TSV 刻蚀和沉积设备。[^S289]

即使拥有最好的 DRAM 裸片，供应商若不能跟上客户的上市节奏，完成堆叠、散热、测试和封装，仍会丢失份额。

## 来源

[^S048]: High Bandwidth Memory overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/High_Bandwidth_Memory
[^S049]: Through-silicon via overview, Wikipedia, crawled 2025-05, no stable page publish date listed, https://en.wikipedia.org/wiki/Through-silicon_via
[^S050]: 2.5D integrated circuit overview, Wikipedia, crawled 2026-03, no stable page publish date listed, https://en.wikipedia.org/wiki/2.5D_integrated_circuit
[^S052]: Through Silicon Via Aware Design Planning for Thermally Efficient 3-D Integrated Circuits, arXiv, published 2025-07-19, https://arxiv.org/abs/2508.13160
[^S054]: Intel, SK hynix shares surge following reports of chip packaging partnership, Tom's Hardware, published 2026-05-11, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-shares-surge-to-all-time-high-on-reports-of-intel-emib-partnership
[^S057]: TSMC says panel packaging won't replace CoWoS anytime soon for the largest future AI processors, Tom's Hardware, published 2026-06-16, https://www.tomshardware.com/tech-industry/semiconductors/tsmc-says-panel-packaging-wont-replace-cowos-anytime-soon-for-the-largest-future-ai-processors-wafer-level-tech-can-scale-to-58-massive-dies-in-one-package
[^S058]: NVIDIA Blackwell Platform Arrives to Power a New Era of Computing, NVIDIA Newsroom, published 2024-03-18, https://nvidianews.nvidia.com/news/nvidia-blackwell-platform-arrives-to-power-a-new-era-of-computing
[^S059]: Micron enters high-volume production of HBM4 for Nvidia Vera Rubin, Tom's Hardware, published 2026-03-16, https://www.tomshardware.com/pc-components/dram/micron-enters-high-volume-production-of-hbm4-for-nvidia-vera-rubin
[^S061]: SK hynix unveils iHBM thermal architecture for future HBM5 accelerators, Tom's Hardware, published 2026-05-26, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-unveils-ihbm-thermal-architecture-that-cools-ai-memory-at-the-source-integrated-cooling-elements-inside-hbm-interface-cut-thermal-resistance-by-30-percent-target-next-gen-hbm5-accelerators-and-dense-ai-data-centers
[^S062]: Samsung shows first HBM5 mockup with Heat Path Block cooling, Tom's Hardware, published 2026-06-03, https://www.tomshardware.com/tech-industry/semiconductors/samsung-shows-first-hbm5-mockup-at-computex-with-heat-path-block-cooling
[^S065]: SK hynix announces nearly $13 billion AI packaging facility, PC Gamer, published 2026-01-13, https://www.pcgamer.com/hardware/memory/in-a-bid-to-meet-the-memory-supply-crisis-head-on-sk-hynix-announces-it-will-invest-nearly-usd13-billion-into-fresh-ai-packaging-facility/
[^S199]: Product Library, Applied Materials, accessed 2026-07-06, no stable page publish date listed, https://www.appliedmaterials.com/us/en/product-library.html
[^S201]: Products, Lam Research, accessed 2026-07-06, no stable page publish date listed, https://www.lamresearch.com/products/
[^S202]: Products and Services, Tokyo Electron, accessed 2026-07-06, no stable page publish date listed, https://www.tel.com/product/
[^S203]: Products, KLA, accessed 2026-07-06, no stable page publish date listed, https://www.kla.com/products
[^S206]: Design Guidelines for In-line X-ray Inspection in Advanced Packaging Technology: A CoWoS Case Study, arXiv, published 2026-06-24, https://arxiv.org/abs/2606.26430
[^S211]: Chip Testing Stock Sees More Red, Yet Wall Street Has High Profit Hopes, Investor's Business Daily, published 2026-06-09, https://www.investors.com/research/chip-robotics-company-semiconductor-memory-testing-ter/
[^S212]: Teradyne's stock soars after this absolute blowout forecast that was fueled by AI, MarketWatch, published 2026-02-03, https://www.marketwatch.com/story/teradynes-stock-soars-after-this-absolute-blowout-forecast-that-was-fueled-by-ai-2dfc3d8a
[^S216]: Product Catalog, Entegris, accessed 2026-07-06, no stable page publish date listed, https://www.entegris.com/en/home/products.html
[^S222]: Air Liquide Invests $233 Million in South Korea to Back SK Hynix's AI Chips Production, Wall Street Journal, published 2026-06, exact day not captured in accessed search result, https://www.wsj.com/tech/air-liquide-invests-233-million-in-south-korea-to-back-sk-hynixs-ai-chips-production-92fde1f1
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S272]: Micron Technology Form 10-Q for the quarter ended December 3, 2026, U.S. SEC, dated 2026-12-17, https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000044/mu-20261203.htm
[^S273]: SK hynix draft registration statement (Form DRS/A), U.S. SEC, submitted 2026-06-11, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526266801/filename1.htm
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S283]: New JEDEC SPHBM4 Standard Enables HBM4-Class Bandwidth on Organic Substrates, JEDEC via Business Wire/Yahoo Finance, published 2026-07-13, https://finance.yahoo.com/technology/ai/articles/jedec-sphbm4-standard-enables-hbm4-150000348.html
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S289]: The Export Controls Modernization Act Passes Congress, Baker McKenzie, published 2026-12-24, https://sanctionsnews.bakermckenzie.com/the-export-controls-modernization-act-passes-congress-tighter-ai-chip-controls-chip-security-requirements-and-more/
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S442]: 2026 IEDM Technical Program (version 3, abstracts for the 12-16 December 2026 conference), IEEE IEDM, published 2026-11, exact day not listed, https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf
[^S561]: ISSCC 2027 Advance Program, IEEE Solid-State Circuits Society, published 2026-12-21, https://submissions.mirasmart.com/ISSCC2027/PDF/ISSCC2027AdvanceProgram.pdf
[^S562]: 2026 IEEE/JSAP Symposium on VLSI Technology and Circuits Technical Program, VLSI Symposium, published 2026-05, exact day not listed, https://archive.vlsisymposium.org/26web/wp-content/uploads/2026/05/VLSI26_Program_Finalv2.pdf
[^S563]: ISSCC 2026 Advance Program, IEEE Solid-State Circuits Society, published 2026-02-12, https://submissions.mirasmart.com/ISSCC2026/PDF/ISSCC2026AdvanceProgram.pdf
[^S567]: Samsung's HBM4 Yield Reportedly Hits 80% as HBM Race Heats Up, TrendForce News, published 2026-08-10, https://www.trendforce.com/news/2026/08/10/news-samsungs-hbm4-yield-reportedly-hits-80-as-race-to-supply-vera-rubin-heats-up-sk-hynix-labor-talks-add-a-twist/
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
[^S572]: SK hynix HBM Packaging at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/sk-hynix-hbm-packaging-at-hot-chips-2026/
[^S573]: Samsung Evolving HBM Base Die at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/samsung-evolving-hbm-base-die-at-hot-chips-2026/
[^S575]: BE Semiconductor Industries Q3 2026 Earnings Call Transcript, StockAnalysis, published 2026-10-22, https://stockanalysis.com/quote/ams/BESI/transcripts/655426-q3-2026/
[^S576]: Samsung, SK hynix Reportedly Reconsider Hybrid Bonding Timeline; 16-High HBM4E May Be Earliest Adoption, TrendForce News, published 2026-07-07, https://www.trendforce.com/news/2026/07/07/news-samsung-sk-hynix-reportedly-reconsider-hybrid-bonding-timeline-16-high-hbm4e-may-be-earliest-adoption/
[^S577]: SK hynix Reportedly Completes 12-High Hybrid Bonding HBM Validation, Raises Yields for Mass Production, TrendForce News, published 2026-04-29, https://www.trendforce.com/news/2026/04/29/news-sk-hynix-reportedly-completes-12-high-hybrid-bonding-hbm-validation-works-to-raise-yields-for-mass-production/
[^S578]: SK hynix holds firm on 90% yield threshold for hybrid bonding despite HBM stacking race, The Herald Business, published 2026-09-20, https://biz.heraldcorp.com/article/10878775
[^S589]: Applied Materials Introduces New Systems to Accelerate DRAM and Advanced Packaging for AI Chips, Applied Materials via Yahoo Finance, published 2026-06-25, https://finance.yahoo.com/technology/ai/articles/applied-materials-introduces-systems-accelerate-130000832.html
[^S335]: The current state of Hybrid Bonding in 2026, Tom's Hardware, published 2026-09-02, https://www.tomshardware.com/tech-industry/semiconductors/hybrid-bonding-roadmap-examined
[^S598]: Intel VP Lee Seok-hee says HBM validation completed with all three memory makers, challenges TSMC, MoneyToday, published 2026-12-04, https://www.mt.co.kr/en/tech/2026/12/04/2026120413044230357
[^S963]: SK hynix Begins Volume Production of the World's First 12-Layer HBM3E, SK hynix Newsroom, published 2024-09-26, https://news.skhynix.com/en/sk-hynix-begins-volume-production-of-the-world-first-12-layer-hbm3e/
[^S964]: Samsung Develops Industry-First 36GB HBM3E 12H DRAM, Samsung Newsroom, published 2024-02-27, https://news.samsung.com/global/samsung-develops-industry-first-36gb-hbm3e-12h-dram
[^S965]: SK Hynix Unpacks Advanced Packaging Technologies, Including Intel EMIB, For Its Next-Gen HBM Memory, Wccftech, published 2026-08-23, https://wccftech.com/sk-hynix-advanced-packaging-technologies-intel-emib-next-gen-hbm-memory/
