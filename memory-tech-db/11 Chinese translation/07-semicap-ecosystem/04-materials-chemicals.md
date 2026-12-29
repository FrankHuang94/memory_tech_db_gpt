# 材料与化学品：光刻胶、抛光液、气体、前驱体、清洗液与封装材料

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../07-semicap-ecosystem/04-materials-chemicals.md)

## 核心要点

- 氦气问题已受控，但尚未解决。三星和 SK 海力士 4 月签订了更多美国长期供应协议；林德则表示，卡塔尔产量可恢复到约 75%，但仍缺少外运路线和容器。[^S673][^S674]
- 对存储器而言，钨的风险更紧迫。据报道，两家合计约占全球六氟化钨（WF6）供应四分之一的日本供应商将从 7 月起退出，韩国厂商则把 2026 年价格上调 70–90%。[^S676]
- 中国暂停执行对美镓、锗、锑出口禁令，期限只到 2027 年 1 月 27 日，出口仍需许可证。[^S677]
- 光刻胶供应商掌握定价权。据中国媒体报道，JSR、东京应化（TOK）和信越化学自 10 月 1 日起执行新价格，基础价格上调 15%，高端 ArF 合约上调 16–22%。[^S678]
- 300 mm 晶圆价格开始回升。信越化学 10 月起对现有合约以外的供货涨价，2027 年合约涨幅的讨论范围从 15% 到 40% 以上。[^S681][^S680]
- 低热膨胀玻璃布和味之素积层膜（ABF）目前制约着 AI 封装的产出。日东纺表示，即使到 2029 年 3 月结束的财年把低热膨胀玻璃布（T-glass）产能提高到三倍，仍然不够。[^S546]

一座晶圆厂即使备齐了光刻机、刻蚀机、沉积设备、检测设备和封装产能，仍可能因缺少超高纯气体、光刻胶、抛光液、前驱体、清洗液、过滤产品、底部填充料或基板材料而停产。2026 年有三方面的变化：海湾地区冲突扰乱了氦气和石化原料供应；中国的管制使钨和小金属重新定价；AI 封装消耗玻璃布和树脂膜的速度，超过了供应商增设产线的速度。[^S673][^S676][^S546]

```mermaid
flowchart TB
    Gulf["海湾冲突<br/>氦气、CO2 与溶剂原料"] --> Gas["大宗气体与特种气体"]
    China["中国出口管制<br/>钨、镓、锗、稀土"] --> Metals["六氟化钨、靶材、光学件、磁体"]
    AI["AI 封装增长"] --> PackMat["T-glass、ABF、底部填充料、导热材料"]
    Gas --> Fab["存储晶圆厂"]
    Metals --> Fab
    Resist["光刻胶、显影液、掩模材料"] --> Fab
    CMP["CMP、清洗液、前驱体"] --> Fab
    Wafers["300 mm 抛光片与外延片"] --> Fab
    PackMat --> Pack["HBM 堆叠与加速器封装"]
    Fab --> Pack
    Pack --> Ship["通过认证的 HBM 与 AI 模组"]
```

## 材料版图与 2026 年状态

| 材料类别 | 代表供应商 | 与存储器的关系 | 2026 年 12 月状态 |
|---|---|---|---|
| 光刻胶与显影液 | JSR、东京应化、信越化学、富士胶片、杜邦/Qnity | DRAM 与基底裸片的极紫外（EUV）、深紫外（DUV）图形化 | 交期拉长，价格上涨 |
| 化学机械抛光（CMP）用抛光液、抛光垫，以及清洗液 | 英特格（Entegris）、富士胶片、杜邦/Qnity | 接触孔、NAND 堆叠、键合表面 | 销量强劲，新获存储客户认证 |
| 金属前驱体 | 六氟化钨与钼供应商、Entegris、默克、液化空气集团（Air Liquide） | 字线、接触孔、高介电材料、阻挡层 | 六氟化钨紧张；钼开始用于 NAND |
| 大宗气体与特种气体 | 林德、空气产品公司（Air Products）、液化空气集团、大阳日酸 | 刻蚀、沉积、EUV 冷却、晶圆背面冷却 | 氦气改道运输，成本上升 |
| 硅晶圆 | 信越化学、胜高（SUMCO）、环球晶圆 | 每一片 DRAM 和 NAND 投片 | 300 mm 供应偏紧，正在重新定价 |
| 封装材料 | 纳美仕（Namics）、力森诺科（Resonac）、汉高、味之素、日东纺 | 底部填充料、薄膜、ABF、玻璃布 | T-glass 与 ABF 短缺 |

## 海湾供应中断之后的氦气

氦气用于冷却晶圆、光刻机和工艺腔体，在许多芯片工序中没有有效替代品。[^S223]2026 年伊朗袭击拉斯拉凡（Ras Laffan）工业区之前，卡塔尔供应全球约三分之一的氦气。[^S673]据 4 月报道，约 200 个专用容器滞留在霍尔木兹海峡附近，而晶圆厂的氦气储存量只够约六周使用。[^S223]

韩国避免了最坏的情况。截至 4 月 8 日，林德和空气产品公司已与三星、SK 海力士就美国来源的氦气签订更多长期协议，韩国总统府称国内约有四个月的供应量。更依赖卡塔尔的液化空气集团和岩谷产业（Iwatani）受到的冲击更大。[^S673]在本章查阅的资料中，没有发现因氦气导致存储器减产的记录。

供应中断仍未结束。林德在 10 月的电话会上表示，各地区氦气价格均有上涨，其亚太地区的涨价约有一半来自氦气，合同中也已加入改道运输成本的回收条款。林德预计卡塔尔产量将恢复到此前的约 75%，但瓶颈在运输：经陆路运往远处港口会长时间占用容器，而现有容器太少，无法支撑这种绕行。[^S674]林德还预计市场最终会再次供过于求，因此不宜用当前价格外推未来。[^S674]中国从 7 月 10 日起增设临时性氦气出口限制。中国产量只占全球供应的约 1.6%，因此这一措施主要是为了保障本国晶圆厂。[^S675]

相关原料随后也受到影响。韩国用于精细 DRAM 结构超临界清洗的高纯 CO2，据报道 6 月库存已不足一个月用量，原因是炼油和石化装置开工率下降。据估计，三星每月用量为 1,800–2,000 吨，SK 海力士为 600–700 吨。当时生产未受影响。[^S683]

## 钨、钼与 NAND 字线

六氟化钨用于沉积接触孔和字线中的钨薄膜。3D NAND 的需求最大，因为每一层都需要反复沉积。[^S676]中国对钨的管制推高了原料成本，而钨粉占六氟化钨生产成本的 60–70%。2026 年 4 月，中国六氟化钨平均出口价格达到每公斤 149.79 美元，比 3 月上涨 204%。[^S676]

随后，中国以外的供应收缩。全球产量约 8,000–9,000 吨，其中关东电化和中央硝子约占 2,000–2,200 吨，据报道两家公司将从 2026 年 7 月起停产。据报道，SK Specialty 和 Foosung 正把 2026 年价格上调 70–90%。替代来源是中国厂商，其产能约 4,500 吨，接近全球一半，这会加深对掌握钨矿供应的中国的依赖。[^S676]

钼可以部分对冲这一风险，而且本来就在导入。由于钨的电阻随线宽缩小而上升，SK 海力士正在其 375 层 NAND 中用钼取代字线中的部分钨。[^S580]这一转换降低了电阻，也减少了每个位元的六氟化钨用量，但需要新的固态或氯化物前驱体、输送硬件和刻蚀化学品。因此，认证工作会转移到前驱体供应商，钨也不会很快退出。

## 镓、锗与稀土

中国生产全球约 99% 的原生镓。中国商务部 2026 年 11 月 24 日表示，针对美国的镓、锗、锑和超硬材料出口禁令将继续暂停至 2027 年 1 月 27 日，即延长两个月。对美国军事用户的禁令从未暂停，所有出口也仍需许可证。[^S677]最初的禁令始于 2024 年 12 月。[^S266]

硅基 DRAM 和 NAND 很少直接使用镓或锗，因此首要风险在射频、光学、功率器件和设备部件。稀土对设备的影响更大。中美贸易休战已延长至 2027 年 7 月 10 日，但路透社报道称，如果美国的芯片设备法案成为法律，中国政府正考虑扩大稀土限制，范围包括含有中国稀土的外国芯片设备。[^S698]该法案已在国会通过，截至 12 月 28 日尚未确认成为法律。[^S290]

## 光刻胶与 EUV 材料

光刻胶直接关系到光刻机的产出效率、图形倒塌、随机缺陷和线边缘粗糙度。日本公司占全球市场约 80%，几乎垄断高端 EUV 光刻胶。[^S220]这种集中度如今正反映到价格上。《科创板日报》报道，JSR、东京应化和信越化学自 2026 年 10 月 1 日起实行新的全球定价；业内人士称，JSR 的交期最长已达四个月，2027 年还可能继续延长。[^S678]中国晶圆厂受影响最大：KrF 光刻胶的国产化率约为 3%，ArF 不足 1%。[^S678]业内人士称，由于采用多重图形化，中国晶圆厂在 14 nm 及以下制程的光刻胶用量是海外同行的数倍；长鑫存储（CXMT）不使用 EUV 生产 DRAM，也面临同样的问题。[^S678]

金属氧化物光刻胶（MOR）是 DRAM 光刻胶的前沿方向。JSR 为供应三星和 SK 海力士而建的韩国 MOR 工厂，目前预计 2027 年初全面投产，晚于 5 月报道的 2026 年量产时间。[^S678][^S220]泛林集团与之竞争的干式光刻胶采用气相沉积，已随低数值孔径 EUV 在 HBM 量产中放量。[^S521]imec 在 2 月展示，在曝光后烘烤中提高氧气浓度，可使 MOR 的感光速度提高 15–20%。[^S221]由于 ASML 直到 2028 年都无法满足光刻机需求，感光更快的光刻胶相当于增加了光刻机产能。[^S574]

所有权也可能发生变化。三井化学 11 月确认正在研究多种方案，其中包括从日本投资公司（Japan Investment Corp.）手中收购 JSR，《日经》估计交易价值超过 1.3 万亿日元。目前尚未宣布任何决定。[^S679]JSR 另计划在台湾建设光刻胶工厂，最早 2028 年投产。[^S220]

```mermaid
flowchart LR
    EUV["EUV 光刻机，短缺持续至 2028 年"] --> CAR["化学放大光刻胶"]
    EUV --> MOR["金属氧化物光刻胶<br/>JSR 韩国工厂 2027 年初"]
    EUV --> Dry["干式光刻胶<br/>泛林 Aether，已用于 HBM 生产"]
    CAR --> Dose["曝光剂量、缺陷、线粗糙度"]
    MOR --> Dose
    Dry --> Dose
    Dose --> DRAM["1c、1d DRAM 与 HBM 裸片的良率和产出"]
```

## CMP、清洗与工艺材料

在上市公司中，Entegris 最能代表这一领域，因为它销售 CMP 后和刻蚀后清洗液、原子层沉积（ALD）与化学气相沉积（CVD）前驱体、抛光液、特种气体、过滤产品、流体输送产品和晶圆载具。[^S216]公司 2026 年第三季度销售额为 10.057 亿美元，创下纪录，增长 25%，第一季度为 8.119 亿美元。[^S682][^S217]与晶圆产量相关的收入增长 20%，是公司预计的 2026 年投片量增速（约 8%）的两倍以上，直接证明了单片晶圆的材料价值量在上升。[^S682]公司在领先存储厂商赢得多个 CMP 基准工艺（POR）席位，第四季度销售额指引为 10.25 亿至 10.55 亿美元。[^S682]

随着键合应用扩大，CMP 更加重要。DRAM 接触孔、NAND 堆叠和晶圆键合都依赖平整度、碟形凹陷控制、缺陷去除和 CMP 后清洗。表面颗粒、铜碟形凹陷、介质侵蚀和晶圆弯曲，都会变成键合缺陷或潜在失效。因此，抛光液、抛光垫、清洗和过滤要作为一套工艺共同调校。[^S218]

材料公司也躲不开存储周期：投片量下降，耗材需求就会下降。能起到缓冲作用的是单片晶圆价值量和认证带来的客户黏性，因此靠近台积电、三星和 SK 海力士，与名义产能同样有价值。[^S219][^S220]

## 硅晶圆

在大宗投入品中，硅晶圆是最后一个复苏的。信越化学表示，9 月当季 300 mm 晶圆市场实现中个位数百分比增长，同比增长略高于 10%。公司从 10 月起，对超出现有承诺的供货以及没有长期协议的客户涨价，客户也开始提前商谈下一期合同。[^S681]2027 年上半年的新增产能仅限于现有厂区的小规模扩建。[^S681]

《工商时报》报道，2027 年新合约中，外延片价格可能上涨 15–25%，抛光片可能上涨 40% 以上，而存储器用得最多的正是抛光片。[^S680]胜高总裁表示，5–10% 的涨幅远不足以覆盖新建工厂的成本，并排除了近期新建工厂扩产的可能。[^S680]HBM 进一步加重负担：美光的 HBM 与标准 DRAM 晶圆消耗比，将从 HBM3E 的约 3:1 升至 HBM4E 的约 4:1。[^S271]SK 海力士的营业利润率达到 80%，存储厂商承受得起晶圆涨价；[^S269]真正的风险在于 2028 年能否买到足够的晶圆。

## 大宗气体工厂、纯度与水

气体供应商的工作包括现场制气、纯化、钢瓶物流、安全和分析检测。液化空气集团 2026 年 6 月同意在韩国投资近 2 亿欧元，为 SK 海力士清州封装测试厂供气，其中制氮装置将于 2027 年底投产，工业气体由此与 HBM 后道产能直接挂钩。[^S222]

通常，首要约束是纯度，其次才是产量。万亿分之一级的污染、金属离子、颗粒或水分都可能改变良率，因此供应商出售的是一整套方案，包括化学品、纯化器、过滤器、阀门、容器和现场支持。[^S216]超纯水、排气和尾气处理同样决定着新建厂区的进度。在气体、化学品、水和废弃物处理系统通过认证之前，设备订单不会带来产出。

## 封装材料：T-glass、ABF 与 HBM 塑封料

**玻璃布。** T-glass 是低膨胀纤维布，用于保持大尺寸基板平整，日东纺是主要供应商。公司已承诺在日本和台湾投入 800 亿日元用于半导体材料，目标是到 2029 年 3 月把产能提高到 2026 年 3 月的三倍。其总裁表示，这次扩产仍然不够。[^S546]《日经》报道，英伟达（NVIDIA）、微软、Google 和亚马逊已预订其全年大部分高端玻璃布。[^S546]日东纺已完成计划中的涨价，截至 8 月没有安排进一步涨价。[^S546]

**ABF 膜。** 据报道，味之素占积层膜市场的 95% 或更多。按揖斐电（Ibiden）的路线图，基板尺寸将从 2026 年的约 90 × 90 mm 增至 2028 年的 110 × 110 mm，层数也会增加，因此膜的需求增速快于封装数量。[^S684]欣兴电子董事长预计，2027 年关键材料缺口为 20%，并点名低热膨胀玻璃布、覆铜板和 ABF。[^S539]对基板的影响见[基板、中介层与封测代工](02-substrate-interposer-osat.md)。

**HBM 塑封料。** 目前有两种材料体系相互竞争。SK 海力士的先进批量回流模制底部填充（Advanced MR-MUF）一次回流所有凸块，再用液态模塑料填充间隙，12 月量产的 HBM4E 产品即采用这一工艺。[^S282]三星采用热压非导电膜（TC-NCF）。[^S347]SK 海力士在 Hot Chips 上表示，主要制造难题是在 16 层堆叠中填充宽度减半的间隙，同时控制厚度不足 50 µm 的裸片翘曲；裸片越薄，氧化物占比越高，而氧化物导热性差。[^S336]因此，塑封料的黏度、填料粒径和导热率都是影响良率的变量。HBM4E 转向 8 层堆叠，降低了间隙填充难度，但每个位元消耗的塑封料、基底裸片和键合步骤更多。

**EMIB-T 也使用非导电膜。** 硅桥下方的薄膜在键合时可能裹入气泡，这是基板良率偏低的两个原因之一。[^S542]HBM 积累的材料技术正在进入基板领域。

## 键合机供应商

热压键合机和混合键合机供应商（韩美半导体、ASMPT、韩华 Semitech、SEMES 和 Besi）见[基板、中介层与封测代工](02-substrate-interposer-osat.md)。从材料角度看，混合键合会取消 HBM 堆叠中的凸块、底部填充料和薄膜，代之以 CMP 抛光液、等离子体活化、清洗液和介质薄膜。混合键合每推迟一次，塑封料和薄膜的市场就得以延续；每向前推进一步，支出就向前道材料转移。

## 供应链与地缘政治

材料供应在地域上高度集中，且各类投入品的集中地不同：光刻胶、玻璃布、积层膜和晶圆集中在日本；氦气集中在美国和卡塔尔；钨、镓和稀土集中在中国；工业气体和纯化系统集中在欧洲和美国。2026 年的冲击依次波及各个地区，而 HBM 产量大多来自韩国，韩国正处在所有这些供应链的下游。

认证是第二道壁垒。客户无法随意更换抛光液、光刻胶、气体或底部填充料。新材料必须通过设备兼容性、缺陷率、电性、可靠性、储存、安全和环保等多道关口。这保护了现有供应商，也意味着供应一旦突然中断，无法迅速修复。2026 年，存储厂商的应对方式与设备采购相同：签更长的合同，引入第二供应商，接受更高的价格。

## KPI 观察清单

- 2027 年 1 月 27 日：中国对镓、锗、锑禁令的暂停期届满，以及中国是否用稀土措施回应美国设备法案。
- 氦气容器的供应情况和霍尔木兹海峡的通行状况。
- 六氟化钨合约价、韩国晶圆厂使用中国供应的比例，以及三星、SK 海力士和铠侠导入钼的速度。
- 2027 年硅晶圆合约价，以及胜高或信越化学是否宣布新建工厂。
- JSR 韩国 MOR 工厂的爬坡进度及 JSR 的所有权变化。
- Entegris 与晶圆产量相关的收入增速和投片量增速的对比，可用来衡量单片晶圆价值量。
- T-glass 与 ABF 的配额分配，以及两者的第二供应商。
- HBM4E 12 层和 HBM5 的塑封料与薄膜选择。

工艺窗口收窄，材料强度就会上升，而 DRAM、NAND、HBM 和封装的微缩正在同时收窄窗口。2026 年，供应商的定价权既来自产品性能，也来自供应稀缺；随着新产能投产，氦气、钨和玻璃布的稀缺溢价预计会消退。

## 相关章节

阅读本章时可结合以下章节：设备背景见[晶圆厂设备供应商](01-wafer-fab-equipment-vendors.md)；基板与键合机见[基板、中介层与封测代工](02-substrate-interposer-osat.md)；工艺模块见 [DRAM 工艺流程](../08-manufacturing-process/01-dram-process-flow.md)和 [3D NAND 工艺流程](../08-manufacturing-process/02-3d-nand-process-flow.md)；底部填充料和导热材料见 [HBM 封装工艺流程](../08-manufacturing-process/03-hbm-packaging-process-flow.md)；贸易管制见[地缘政治与出口管制](../10-macro-drivers/03-geopolitics-export-controls.md)。

## 来源

[^S216]: Product Catalog, Entegris, accessed 2026-07-06, no stable page publish date listed, https://www.entegris.com/en/home/products.html
[^S217]: Chip Gear Firm Entegris Tops Targets On AI-Fueled Demand, Investor's Business Daily, published 2026-04-30, https://www.investors.com/news/technology/entegris-stock-entg-q1-2026-earnings/
[^S218]: Entegris Stock Rises After Chip-Gear Maker's Q4 Beat, Guidance, Investor's Business Daily, published 2026-02-10, https://www.investors.com/news/technology/entegris-stock-entg-q4-2025-earnings/
[^S219]: These overlooked stocks are a backdoor way to play the AI chip boom, MarketWatch, published 2026-01-31, https://www.marketwatch.com/story/these-overlooked-stocks-are-a-backdoor-way-to-play-the-ai-chip-boom-7157eab9
[^S220]: JSR to build first Taiwan photoresist plant to co-develop advanced resists with TSMC, Tom's Hardware, published 2026-05-05, https://www.tomshardware.com/tech-industry/jsr-to-build-first-taiwan-photoresist-plant-to-co-develop-advanced-resists-with-tsmc
[^S221]: Imec's new post-exposure bake method speeds up EUV chipmaking tools, Tom's Hardware, published 2026-02-27, https://www.tomshardware.com/tech-industry/semiconductors/imecs-new-post-exposure-bake-method-speeds-up-euv-chipmaking-tools-boosting-production-for-the-most-advanced-chips-20-percent-gain-in-photoresist-improvement-from-increased-oxygen-concentration
[^S222]: Air Liquide Invests $233 Million in South Korea to Back SK Hynix's AI Chips Production, Wall Street Journal, published 2026-06, exact day not captured in accessed search result, https://www.wsj.com/tech/air-liquide-invests-233-million-in-south-korea-to-back-sk-hynixs-ai-chips-production-92fde1f1
[^S223]: Air Liquide opens Taiwan factory as helium shortage tightens around chip makers, Tom's Hardware, published 2026-04, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/semiconductors/air-liquide-opens-taiwan-factory-as-helium-shortage-tightens-around-chip-makers
[^S266]: China bans exports to US of gallium, germanium, antimony in response to chip sanctions, Associated Press, published 2024-12-03, https://apnews.com/article/6b4216551e200fb719caa6a6cc67e2a4
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S290]: Trump says he won't sign chip export control bill but will let it become law, ABC News, published 2026-12-28, https://abcnews.com/Politics/trump-sign-chip-export-control-bill-become-law/story?id=139199507
[^S347]: SK hynix Hits HBM4E Mass Production Milestone, Betting on 8-High over 12-High as NVIDIA Demand Reportedly Shifts, TrendForce News, published 2026-12-28, https://www.trendforce.com/news/2026/12/28/news-sk-hynix-hits-hbm4e-mass-production-milestone-betting-on-8-high-over-12-high-as-nvidia-demand-reportedly-shifts/
[^S521]: Q1 FY2027 Lam Research Earnings Call Transcript, LSEG via Lam Research Investor Relations, published 2026-10-21, https://filecache.investorroom.com/mr5ir_lamresearch2/1525/LRCX-USQ_Transcript_2026-10-21.pdf
[^S539]: Unimicron Warns of IC Substrate Crunch: Up to 30-Month Equipment Lead Times, 20% Material Gap in 2027, TrendForce News, published 2026-10-20, https://www.trendforce.com/news/2026/10/20/news-unimicron-warns-of-ic-substrate-crunch-up-to-30-month-equipment-lead-times-20-material-gap-in-2027/
[^S542]: Google Reportedly Sticks With Intel EMIB-T Despite 35% Substrate Yields as HumuFish Schedule Tightens, TrendForce News, published 2026-10-22, https://www.trendforce.com/news/2026/10/22/breaking-google-reportedly-sticks-with-intel-emib-t-despite-35-substrate-yields-as-humufish-schedule-tightens/
[^S546]: Nittobo Raises FY2027 Net Profit Forecast by JPY 3B; No Further T-Glass Price Hikes Planned, TrendForce News, published 2026-08-06, https://www.trendforce.com/news/2026/08/06/news-nittobo-raises-fy2027-net-profit-forecast-by-jpy-3b-no-further-t-glass-price-hikes-planned/
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
[^S574]: ASML Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-14, https://www.fool.com/earnings/call-transcripts/2026/10/14/asml-asml-q3-2026-earnings-call-transcript/
[^S580]: SK hynix to Mass Produce 375-Layer NAND by Year-End, Introduce Molybdenum, The Elec, published 2026-06-11, https://www.thelec.net/news/articleView.html?idxno=11210
[^S673]: Samsung, SK hynix Secure Long-Term U.S. Helium Supply Deals, The Elec, published 2026-04-08, https://www.thelec.net/news/articleView.html?idxno=6422
[^S674]: Linde Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-29, https://www.fool.com/earnings/call-transcripts/2026/10/29/linde-lin-q3-2026-earnings-call-transcript/
[^S675]: China Curbs Helium Exports Amid Global Supply Risks; Critical for EUV and Advanced Chipmaking, TrendForce News, published 2026-07-13, https://www.trendforce.com/news/2026/07/13/news-china-curbs-helium-exports-amid-global-supply-risks-critical-for-euv-and-advanced-chipmaking/
[^S676]: Key Semiconductor Gas WF6 Prices Reportedly Surge Over 200% as Supply Tightens Ahead of Japan Output Cuts, TrendForce News, published 2026-06-12, https://www.trendforce.com/news/2026/06/12/news-key-semiconductor-gas-wf%E2%82%86-prices-reportedly-surge-over-200-in-china-as-supply-tightens-ahead-of-japan-output-cuts/
[^S677]: China Extends Gallium, Germanium, Antimony Export Ban Pause to January 27; Licenses Still Required, Tech Times, published 2026-11-25, https://www.techtimes.com/articles/331482/20261125/china-extends-gallium-germanium-antimony-export-ban-pause-january-27-licenses-still-required.htm
[^S678]: Photoresist Squeeze Threatens China's Advanced-Node Push as JSR Lead Times Reportedly Hit 4 Months, TrendForce News, published 2026-12-01, https://www.trendforce.com/news/2026/12/01/breaking-photoresist-supply-squeeze-threatens-chinas-advanced-node-push-as-jsr-lead-times-reportedly-hit-4-months/
[^S679]: Mitsui Chemicals Eyes Record $8.2B JSR Acquisition to Expand EUV Materials Business, TrendForce News, published 2026-11-05, https://www.trendforce.com/news/2026/11/05/news-mitsui-chemicals-eyes-record-8-2b-jsr-acquisition-to-expand-euv-materials-business/
[^S680]: 12-inch Wafer Price Hikes Loom for 2027 as AI Demand Tightens Supply, with LTAs Reportedly Up 15-40%+, TrendForce News, published 2026-09-25, https://www.trendforce.com/news/2026/09/25/news-12-inch-wafer-price-hikes-loom-for-2027-as-ai-demand-tightens-supply-with-ltas-reportedly-up-15-40/
[^S681]: Summary of Telephone Conference on Financial Results for the First Half Ended September 30, 2026, Shin-Etsu Chemical, published 2026-10-27, https://www.shinetsu.co.jp/wp-content/uploads/2026/08/20261027_summary_E.pdf
[^S682]: Entegris Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-29, https://www.fool.com/earnings/call-transcripts/2026/10/29/entegris-entg-q3-2026-earnings-call-transcript/
[^S683]: Korea's High-Purity CO2 Inventory Reportedly Falls Below One Month; Samsung, SK hynix Under Pressure, TrendForce News, published 2026-06-29, https://www.trendforce.com/news/2026/06/29/news-koreas-high-purity-co%e2%82%82-inventory-reportedly-falls-below-one-month-samsung-sk-hynix-under-pressure/
[^S684]: The state of ABF substrates in data center silicon in 2026, Tom's Hardware, published 2026-09-10, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-abf-substrates-in-data-center-silicon-in-2026-solving-the-supply-crunch-and-material-wall-beneath-every-ai-accelerator
[^S698]: U.S., China Extend Trade Truce to July 2027, but Chip Export Bill Could Reignite Trade Tensions, TrendForce News, published 2026-12-24, https://www.trendforce.com/news/2026/12/24/news-u-s-china-extend-trade-truce-to-july-2027-but-chip-export-bill-could-reignite-trade-tensions/
