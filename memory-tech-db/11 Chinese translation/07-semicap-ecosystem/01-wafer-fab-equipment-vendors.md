# 晶圆厂设备厂商：ASML、应用材料、泛林集团、东京电子与 KLA

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../07-semicap-ecosystem/01-wafer-fab-equipment-vendors.md)

## 核心要点

- DRAM 是增长最快的设备细分市场。SEMI 12 月预测，DRAM 设备销售额 2026 年为 461 亿美元（+65%），2027 年再增长 43.2%，2028 年达到 788 亿美元；NAND 设备 2026 年为 166 亿美元（+56.3%），此后增速放缓。[^S280]
- 阿斯麦（ASML）的光刻机供不应求。公司预计 2026 年交付约 65 台低数值孔径极紫外光刻（low-NA EUV）系统，计划 2027 年把产能再提高 30%，并表示 2027 年和 2028 年的计划产量都无法完全满足客户需求。[^S574]
- 存储器目前占 ASML 系统净销售额的 46%、泛林集团系统收入的 46%、东京电子新设备销售额的 44%、应用材料半导体系统销售额的 42%。科磊（KLA）落后，仅为 28%，但公司指引 12 月季度将升至约 40%。[^S574][^S521][^S522][^S520][^S524]
- 9 月季度，中国仍占应用材料、泛林集团、KLA 和东京电子销售额的 25% 至 36%，而美国国会恰在此时通过了 MATCH 法案中针对盟国设备与维修服务的条款。截至 12 月 28 日，尚未确认该法案已成为法律。[^S520][^S521][^S524][^S522][^S290]
- 最紧的约束已转移到零部件。据报道，由于堀场制作所（HORIBA）的质量流量控制器短缺，2027 年 1 月起的设备交付可能受影响，三星和 SK 海力士正在直接采购这类部件。[^S529]
- 高数值孔径（High-NA）EUV 在存储领域有了明确时间表：三星计划最迟于 2028 年将其用于 DRAM 量产。[^S588]

晶圆厂设备是存储行业产能的领先指标。厂商可以宣布厂房主体或洁净室完工，但有效产出取决于光刻机、沉积腔体、刻蚀机、清洗机、工艺控制设备、备件、现场服务团队和熟练工艺工程师能否按期到位。高带宽内存（HBM）、先进 DRAM、高层数 NAND、晶圆键合和先进封装对各类设备的需求各不相同：ASML 掌握光刻瓶颈；应用材料覆盖沉积、刻蚀、化学机械抛光（CMP）和工艺整合；泛林集团在存储刻蚀与沉积环节的强度最高；东京电子覆盖涂胶显影、刻蚀、沉积、清洗、探针台和键合；KLA 则通过检测与量测帮助客户加快良率学习。[^S196][^S199][^S201][^S202][^S203]

```mermaid
flowchart TB
    Memory["AI 存储器资本开支<br/>DRAM、HBM、NAND"] --> Litho["光刻<br/>ASML EUV 与 DUV、东京电子涂胶显影"]
    Memory --> Films["沉积与材料<br/>应用材料、泛林、东京电子<br/>ASM 国际、国际电气"]
    Memory --> Etch["刻蚀、去胶、清洗<br/>泛林、东京电子、应用材料"]
    Memory --> Control["检测与量测<br/>KLA、ASML、应用材料"]
    Parts["零部件限制<br/>质量流量控制器、传感器、特种钢"] --> Litho
    Parts --> Films
    Parts --> Etch
    Litho --> DRAM["1c 与 1d DRAM、HBM 裸片"]
    Films --> NAND["3D NAND 堆叠、电容、互连"]
    Etch --> NAND
    Control --> Yield["良率爬坡、套刻、缺陷密度"]
    DRAM --> Yield
    NAND --> Yield
    Yield --> Output["可销售的存储位元<br/>与通过认证的 HBM 堆叠"]
```

## 市场规模与预测

SEMI 的年末预测把 2026 年设备总销售额上调至 1,820 亿美元（较 1,347 亿美元增长 35.1%），2027 年为 2,400 亿美元，2028 年为 2,790 亿美元。[^S280][^S281]7 月时，该协会的预测分别为 1,659 亿美元、2,012 亿美元和 2,295 亿美元。[^S281]作为对比，2026 年初流传的预测是 2026 年 1,450 亿美元、2027 年 1,560 亿美元。[^S215]每次上调都由 DRAM 和先进逻辑制程推动。

| SEMI，2026 年 12 月 | 2026 年 | 2027 年 | 2028 年 |
|---|---|---|---|
| 设备总额 | 1,820 亿美元（+35.1%） | 2,400 亿美元 | 2,790 亿美元 |
| 晶圆厂设备 | 1,567 亿美元（+34.1%） | 2,069 亿美元（+32%） | 2,396 亿美元（+15.8%） |
| DRAM 设备 | 461 亿美元（+65%） | 约 660 亿美元（+43.2%，推算） | 788 亿美元（+19.5%） |
| NAND 设备 | 166 亿美元（+56.3%） | 约 200 亿美元（+20.2%，推算） | 208 亿美元（+4.3%） |
| 代工与逻辑 | 804 亿美元（+22.6%） | +29% | 1,234 亿美元（+19%） |

来源：The Elec 与 IN Electronics & Design 报道的 SEMI 数据。[^S280][^S281]按这组数字计算，DRAM 设备占晶圆厂设备（WFE）的比重将从 2025 年的 23.9% 升至 2028 年的 32.9%。[^S280]

各设备厂商对市场的描述与此一致。泛林集团和 KLA 预计 2026 年 WFE 处于 1,500 亿美元区间的中段，2027 年超过 2,000 亿美元；泛林集团预计 2027 年 DRAM 的增幅居首，高于先进代工/逻辑和 NAND。[^S521][^S524]东京电子的数字略高，2026 年约 1,600 亿美元，2027 年超过 2,100 亿美元；其中 DRAM 在 2026 年处于 400 亿美元区间的高位，2027 年为 700 亿美元出头。[^S523]国际电气（Kokusai）预计，2027 年中国以外客户的 WFE 增长约 35%，中国本土客户增长约 10%。[^S526]

设备订单走在了存储器价格周期的前面。按 TrendForce 的基准情形，NAND 合约价将从 2027 年第一季度起下跌，常规 DRAM 合约价将从 2028 年第一季度起下跌；悲观情形下，DRAM 的拐点提前到 2027 年第四季度。[^S293][^S294]如果预测成立，为 2028 年订购的设备装机时将面对更疲软的价格环境。国际电气已给出订单可能见顶的早期信号：公司称上半财年订单含有特殊因素，不太可能在这一水平上再大幅上升。[^S526]

## WFE 为何对存储器重要

先进 DRAM 需要 EUV 与深紫外光刻（DUV）、电容模块、高介电常数介质、金属接触、严格的套刻精度和高标准的缺陷控制。HBM 以先进 DRAM 晶圆为起点，再增加硅通孔（TSV）、减薄、堆叠和封装级测试。3D NAND 对光刻的依赖低于逻辑芯片，对刻蚀和沉积的依赖却极高，因为每次增加层数，都需要更高的薄膜堆叠、更深的沟道孔，以及相应的阶梯接触、清洗、检测和应力控制。

哪类设备紧缺，取决于晶圆厂所处的爬坡阶段。建设阶段，进度受电力、供水、气体、排气和设备安装人力制约。首批硅片阶段，约束转向腔体匹配、套刻校准、颗粒和刻蚀形貌。量产爬坡阶段，约束又变为设备稼动率、备件、现场服务响应和工艺异常的控制。泛林集团表示，2027 年洁净室空间和零部件供应都会使芯片制造商和设备公司无法完全满足需求。[^S521]据报道，SK 海力士已把龙仁首个洁净室的启用时间提前三个月至 2027 年 2 月，设备交付因此成为下一道关口。[^S529]

因此，WFE 订单是领先指标，但并不能准确反映产出。SK 海力士向 ASML 下的订单预示先进 DRAM 晶圆产能的增加；应用材料与 SK 海力士、美光的合作则表明，工艺整合正在向上游延伸，进入与设备厂商的合作关系之中。[^S197][^S198]

## 厂商图谱

| 厂商 | WFE 核心角色 | 最新季度存储业务占比 | 中国占比 | 主要约束 |
|---|---|---|---|---|
| ASML | EUV、DUV、计算光刻、量测 | 2026 年第三季度占系统净销售额 46%；指引 2026 年存储系统销售额增长约 75% | 约占 2026 年销售额的 20% | 直至 2028 年的 EUV 与浸没式光刻机产量 |
| 应用材料 | 沉积、刻蚀、CMP、离子注入、量测、键合、工艺整合 | 截至 10 月 25 日的季度，DRAM 占半导体系统的 33%，闪存占 9% | 25% | 模块搭载率、晶圆厂就绪度 |
| 泛林集团 | 刻蚀、沉积、去胶/清洗、电镀、干式光刻胶 | 截至 9 月 27 日的季度，存储器占系统收入 46%：非易失性存储器 26%，DRAM 20% | 35% | 零部件、NAND 升级排期 |
| 东京电子 | 涂胶显影、刻蚀、沉积、清洗、探针台、键合 | 7 月至 9 月，DRAM 占新设备销售额的 34%，非易失性存储器占 10% | 36.4% | 零部件、加急交付成本 |
| KLA | 检测、量测、工艺控制软件 | 存储器占工艺控制系统收入的 28%；指引 12 月季度约 40%，其中 DRAM 占 84% | 34% | 长交期供应链、自家设备所用内存的成本 |
| ASM 国际 | 原子层沉积（ALD）、外延、等离子体增强化学气相沉积（PECVD） | 存储业务增长强劲，由 HBM 相关 DRAM 带动；占比未披露 | 未披露；中国是其成熟制程逻辑业务的主要动力 | 供应链紧张 |
| 国际电气 | 批式沉积与处理 | DRAM 强劲，NAND 产能投资回升 | 中国本土订单已排至截至 2029 年 3 月的财年 | 产能上限约对应 5,000 亿日元销售额 |

来源：公司新闻稿、业绩说明会和电话会议。[^S574][^S520][^S521][^S522][^S524][^S525][^S526]

## ASML：光刻机稀缺

最先进的光刻层只能用 ASML 的 EUV 系统量产，而在已导入 EUV 的晶圆厂里，其他层仍需要该公司的 DUV 系统。[^S196]其 NXE 系统可印制 13 nm 分辨率的图形；数值孔径为 0.55 的 EXE 系列 High-NA 系统可达 8 nm。[^S196]

2026 年第三季度销售额为 117 亿欧元，创历史新高。系统净销售额 84 亿欧元，其中 EUV 为 41 亿欧元，含一台 High-NA 系统；按客户划分，逻辑占 54%，存储器占 46%。ASML 指引 2026 年销售额为 440 亿至 450 亿欧元，比 2025 年的 327 亿欧元高约 36%，其中逻辑系统销售额增长约 10%，存储系统销售额增长约 75%。[^S574][^S195]管理层把存储业务的增长归因于客户扩产，以及先进 DRAM 节点提高 EUV 采用率。[^S574]

2027 年和 2028 年受产能限制。ASML 预计 2026 年交付约 65 台 low-NA EUV 系统，2025 年为 44 台；计划 2027 年把 low-NA EUV 和浸没式光刻机产能提高 30%，并正在研究 2028 年增幅超过 30% 的可行性。公司已在接受 2028 年的订单，也收到了 2029 年和 2030 年的意向。[^S574]有两个因素可为存储客户缓解压力：生产率升级能提高已装机光刻机的产出；标称每小时 260 片晶圆的 NXE:3800F 将从 2027 年初开始小批量出货。最关键产品的涨价已经谈定，对 2027 年有部分影响，2028 年全面体现。[^S574]

SK 海力士 2026 年 3 月采购了 11.9 万亿韩元的 EUV 设备，将在 2027 年底前交付，这是这轮争抢最早的公开证据；当时的报道估计约为 30 台。[^S197]韩国媒体现在报道，三星和 SK 海力士各自承诺投入 10 万亿至 20 万亿韩元，两家公司均未证实。[^S486]

High-NA 已从评估阶段进入有明确时间的计划。三星与 ASML 于 2026 年 9 月 8 日表示，三星打算最迟于 2028 年把 High-NA 导入 DRAM 大规模量产，两家公司称这是业界首次。[^S588]据报道，首次使用将在 1d 之后的 10 nm 以下“0a”代，用于一到两层。[^S486]可见，ASML 曾为 EXE 平台给出的 2025 年至 2026 年量产窗口并未覆盖 DRAM。[^S196]

中国的情况正好相反。ASML 预计该地区约占 2026 年销售额的 20%。[^S574]一家智库估计，长鑫存储（CXMT）拥有约 42 台浸没式光刻机，长江存储（YMTC）至少拥有 7 台 NXT:2050i；《金融时报》9 月报道称，中国存储厂商持有的光刻设备足够支撑三年扩产。[^S530]这些设备需要零部件和维修服务，而这正是 MATCH 法案瞄准的薄弱点。

## 应用材料：材料工程覆盖面广

应用材料的工艺组合在这几家公司中最全，覆盖 ALD、化学气相沉积（CVD）、CMP、电化学沉积（ECD）、外延、刻蚀、混合键合、离子注入、量测、物理气相沉积（PVD）和热处理。[^S199]DRAM 需要电容和接触工程，NAND 需要薄膜、刻蚀、CMP 和键合，HBM 则需要前道 DRAM 工艺，外加 TSV 和靠近封装的工艺模块。

截至 2026 年 10 月 25 日的第四财季收入为 104.1 亿美元，增长 53%，创历史新高。半导体系统业务贡献 80 亿美元，其中 DRAM 占 33%（上一季度为 26%），闪存占 9%，代工/逻辑占 58%。公司指引下一季度收入为 111 亿美元 ±5 亿美元，并预计系统业务在 2026 日历年增长 40% 以上，高于 5 月给出的“30% 以上”。[^S520][^S198]6 月，公司推出一款外延系统，把逻辑工艺中的源漏外延生长引入 DRAM 外围晶体管，同时发布用于 HBM 和逻辑堆叠的 CMP、沉积与电子束设备。[^S589]

应用材料也在通过收购进入封装环节。公司 5 月宣布收购 NEXX 面板沉积业务，10 月同意把对混合键合机厂商 Besi 的持股提高到约 20%，后者尚需通过美国反垄断审查。[^S198][^S699]铠侠、英特尔、Besi 和加州大学洛杉矶分校（UCLA）加入其 EPIC 研究中心，与 SK 海力士、美光、台积电等一起，使合作伙伴增至 15 家。[^S520]投资者要看的是，这些合作能否在 1d 及后续 DRAM 节点转化为量产基准工艺（process of record）的中选。

## 泛林集团：受益于存储刻蚀与沉积

泛林集团自称拥有最大的 NAND 设备装机量，在美国设备厂商中，它受存储工艺需求拉动最明显。[^S521]9 月季度收入为 82.2 亿美元，环比增长 22%，3 月季度为 58.4 亿美元。[^S521][^S200]存储系统收入同比增长 120%，创历史新高。其中，NAND 环比增长约 40%，来自向 256 层级及更高层数器件的转换，并首次出现 384 层级器件的支出；DRAM 支出则用于 1α、1β 和 1γ 升级。[^S521]公司指引 12 月季度收入为 86 亿美元 ±4 亿美元，并称若无供应限制，指引还会更高。[^S521]

有三项产品进展与存储器有关。Aether 干式光刻胶已配合 low-NA EUV 在 HBM 量产中放量，泛林集团把该产品到本十年末的累计收入预期上调至约 25 亿美元。Akara 导体刻蚀正被用于高深宽比的 DRAM 和逻辑结构。Syndion TSV 刻蚀和 Striker ALD 衬层赢得了更多 HBM 工艺份额。[^S521]

泛林集团还认为，除层数增加外，存储分层也会拉动 NAND 设备需求。据其测算，用于低延迟 AI 存储层的 SLC 类 NAND，单颗器件位元数比 TLC 少约三分之二，因此位元中每有一个百分点转向 SLC，晶圆产能就需要增加约 2%。[^S521]这一判断取决于客户是否采用该存储层。DRAM 方面，美光决定跳过 4F² 直接转向 3D DRAM，泛林集团认为这会使刻蚀和沉积强度更早上升；三星、SK 海力士和长鑫存储仍在推进 4F²。[^S521][^S299]

竞争风险很具体。东京电子称首次拿下 DRAM 导体刻蚀的量产基准工艺，用于电容掩模刻蚀，并已获得 NAND 沟道孔低温刻蚀的量产订单。[^S522]两者都与泛林集团的存储核心业务重叠。

## 东京电子：涂胶显影、刻蚀、清洗与键合

东京电子占涂胶显影设备市场 90% 以上，并几乎包揽 High-NA 配套的涂胶显影机，因此与 ASML 一起决定 EUV 层的产能。[^S523][^S202]公司还销售沉积、干法刻蚀、晶圆清洗、探针台以及键合/解键合设备，并称自己在干法刻蚀和清洗领域排名第二。[^S202]

2026 年 7 月至 9 月销售额为 9,350 亿日元。DRAM 客户占新设备销售额的 34%，环比增长 45%；非易失性存储器占 10%。[^S522]公司指引截至 2027 年 3 月的财年销售额为 3.7 万亿日元（+51.4%），营业利润为 1.169 万亿日元。[^S522]随着测试工序成倍增加，探针台出货量预计增长约 60%，客户已开始询问 2027 年和 2028 年的供货。[^S522][^S523]2026 年 7 月的一次地震波及生产涂胶显影和清洗设备的熊本工厂；公司称恢复迅速，但这一事件说明涂胶显影设备的供应有多集中。[^S522]

中国占季度销售额的比重升至 36.4%，预计全年占比略高于 30%。[^S522]管理层表示，与客户的沟通中没有看到 2028 年放缓的迹象。[^S523]

## KLA：良率、检测与工艺控制

KLA 销售面向晶圆、掩模版、封装和基板的工艺控制设备以及软件。[^S203]9 月季度收入为 41.4 亿美元，同比增长 29%。存储器仅占工艺控制系统收入的 28%，但 12 月季度 47 亿美元 ±2 亿美元的指引假设存储器占比约 40%，其中 DRAM 占 84%。[^S524]这一变化符合良率阶段来得较晚的规律：当足够多的 DRAM 设备装机完毕、客户开始解决套刻、波动和工艺异常问题时，工艺控制支出才会上升。

先进封装是第二个增长动力。KLA 预计 2026 年封装工艺控制系统收入约为 11 亿美元，增长 70% 以上。[^S524]HBM 提高了坏裸片的代价，因为只要一层失效就可能报废整个堆叠；混合键合界面、中介层和基板也增加了需要检测的表面。KLA 还提到一项产业链共同承担的成本：设备内图像处理计算机所用的内存价格高企，抵消了部分经营杠杆。[^S524]

## ASM 国际与国际电气

沉积设备专业厂商同时受益于逻辑和 DRAM。ASM 国际公布第三季度收入为 11.59 亿欧元，创历史新高，按固定汇率计算增长 44%，其中 HBM 相关 DRAM 带动存储销售强劲增长；公司预计 2027 年收入超过 57 亿欧元，这原本是其 2030 年的目标。[^S525]国际电气向 DRAM 和 NAND 厂商供应批式沉积设备，预计 2027 年 NAND 和 DRAM 设备支出各增长约 30%，下一财年公司销售额增长约 40%。部分订单对应截至 2029 年 3 月财年的收入，主要来自中国本土的 DRAM 和逻辑客户。[^S526]

## 各类存储产品的设备链条

```mermaid
flowchart LR
    DRAM["先进 DRAM 与 HBM 裸片"] --> EUV["ASML EUV、东京电子涂胶显影<br/>泛林干式光刻胶"]
    DRAM --> Mat["应用材料、ASM 国际、国际电气<br/>薄膜与外延"]
    DRAM --> EtchLam["泛林与东京电子<br/>电容与导体刻蚀"]
    NAND["3D NAND"] --> Dep["泛林、东京电子、应用材料<br/>国际电气沉积"]
    NAND --> HAR["泛林与东京电子<br/>低温沟道刻蚀"]
    NAND --> Bond["晶圆对晶圆键合"]
    HBM["HBM 堆叠"] --> Thin["TSV 刻蚀、衬层、电镀、减薄"]
    HBM --> Stack["热压或混合键合机<br/>见文件 02"]
    EUV --> KLA["KLA 与 ASML 检测和量测"]
    Mat --> KLA
    HAR --> KLA
    Thin --> KLA
    KLA --> Yield["已知良品裸片与堆叠良率"]
```

就先进 DRAM 和 HBM 裸片而言，价值最高的环节是光刻、涂胶显影、沉积、刻蚀、CMP、清洗和工艺控制。3D NAND 的价值则偏向沉积和高深宽比刻蚀，因为随着层数增加和键合阵列方案的采用，薄膜均匀性、沟道刻蚀、阶梯接触和键合良率成为决定位元成本的关键。[^S005]钼字线正在进入 SK 海力士的 375 层 NAND，除材料更换外，还带来沉积设备的更换。[^S580]热压键合机和混合键合机见 [02-substrate-interposer-osat.md](02-substrate-interposer-osat.md)。

## 交期与零部件瓶颈

设备交期已经拉长，原因在下一级供应商。质量流量控制器用于控制刻蚀和沉积腔体的气体流量，约占设备价值的 2%。HORIBA 约占 60% 的市场，MKS 约占 20%；HORIBA 部分型号的交期已达 100 周。[^S528]The Elec 报道称，三星正在所有工艺中评估 HORIBA 的替代品；供应商警告可能无法按期交货后，SK 海力士已派采购人员前往日本，2027 年 1 月起可能出现供应中断。[^S529]据报道，应用材料、泛林集团和东京电子已锁定大部分可供产量，韩国和中国设备厂商因此最为紧缺。[^S529]

这改变了解读业绩指引的方式。泛林集团或东京电子如果某一季度未达预期或下调指引，原因更可能是零部件和客户洁净室进度，而不是需求。这也意味着，零部件获取能力较弱的存储厂商，包括依赖韩国第二供应商设备的厂商，面临的延误不会体现在资本开支总额中。

## 竞争与地缘政治问题

**集中度。** 没有一家厂商能独自装备一座存储晶圆厂，但每家龙头都可能在某个关键模块上是唯一或近乎唯一的来源：ASML 在 EUV，东京电子在涂胶显影，KLA 则在以缺陷发现决定良率学习的环节。

**出口管制。** 《出口管制现代化法案》（Export Controls Modernization Act，S. 6088）于 2026 年 12 月 20 日在参议院通过，12 月 21 日在众议院通过。其中包含 MATCH 法案：要求商务部认定构成瓶颈的关键设备，给予盟国 150 天跟进，若盟国不跟进，则允许美国对外国设备及其维修服务主张管辖权。[^S289][^S291]点名的设备包括浸没式 DUV、热压键合机、混合键合机以及 TSV 刻蚀和沉积设备；低温刻蚀和静电吸盘被列为可能管制的对象。[^S291]特朗普总统 12 月 27 日表示不会签署该法案，但会让它自动成为法律。截至 12 月 28 日，尚未确认该法案已成为法律。[^S290]总部位于中国境外的公司在中国已拥有的晶圆厂，不受全国性管制约束，三星西安厂以及 SK 海力士无锡厂和大连厂可能因此获得豁免。[^S289][^S291]ASML 曾表示，该措施会削弱其在中国维修设备的能力。[^S530]

**敞口。** 即使占比下降，美元金额仍然很大。应用材料当季在中国销售 26.4 亿美元，同比增长 35%，占比却从 29% 降至 25%。[^S520]泛林集团的中国占比从 6 月的 26% 跃升至 35%，公司指引 12 月季度将明显下降；KLA 预计 2026 日历年的中国占比接近 30%。[^S521][^S524]泛林集团的数字包含跨国客户在中国的晶圆厂，因此国别总额会高估该法案可能消除的销售额。

**中国设备厂商。** 国内供应商手握的需求目前还无法全部交付。北方华创第三季度收入仅增长 1.31%，至 113.1 亿元人民币，而在手订单据估计约为 850 亿元人民币。[^S527][^S528]中微公司前九个月收入增长 28%，至 103.3 亿元人民币。拓荆科技当季净利润增长 135%，其晶圆对晶圆混合键合机已通过一家客户的认证。[^S527]受长江存储和长鑫存储扩产推动，存储器约占中微公司业务的 60%，占拓荆科技订单的 70% 以上。[^S528]光刻仍是短板：从上海微电子（SMEE）分拆出来的芯上微装（AMIES）在中国先进封装步进光刻机市场领先，但外界认为其经过验证的机型仅限约 90 nm 及以上。[^S531]长江存储的国产设备产线显示了发展方向；短期结果是两套体系并存，中国设备在刻蚀、沉积和清洗环节扩大份额，光刻和工艺控制仍使用外国设备。[^S187][^S188]

## 关键指标观察清单

- ASML low-NA EUV 出货量与 2026 年 65 台计划的对比、2028 年产能决定，以及三星之后是否有其他 DRAM 客户给出 High-NA 时间表。
- DRAM 在应用材料和东京电子系统销售额中的占比，以及 KLA 的存储占比能否达到指引的 40%。
- 管理层预计 200 层级器件的转换将在 2027 年完成，此后泛林集团的 NAND 收入走势如何，以及 SLC 存储层是否出现在客户产能规划中。
- 质量流量控制器交期，以及 2027 年第一季度 SK 海力士龙仁厂或三星平泽厂是否出现交付延误。
- 盟国对 MATCH 法案的回应，尤其是对已装机浸没式光刻机维修服务的态度。
- 2028 年订单的取消或延期。这将是设备端最早的信号，表明 NAND 和 DRAM 合约价下跌已开始影响资本开支。

跨厂商最关键的指标是设备转化为产出的效率。如果设备交付增加，而 HBM 或 DRAM 产出仍然紧张，说明瓶颈已转移到安装、厂务设施、工艺配方、良率、封装或测试。如果交付增加而合约价下跌，则说明行业已进入消化期，而目前的 WFE 预测尚未反映这一点。

## 数据库链接

阅读本文时可参考：晶圆厂时间表见 [03-hbm-deep-dive/03-hbm-vendor-roadmaps.md](../03-hbm-deep-dive/03-hbm-vendor-roadmaps.md)；中国设备替代见 [06-competitive-landscape/05-chinese-vendors-cxmt-yangtze.md](../06-competitive-landscape/05-chinese-vendors-cxmt-yangtze.md)；DRAM 工艺细节见 [08-manufacturing-process/01-dram-process-flow.md](../08-manufacturing-process/01-dram-process-flow.md)；NAND 设备强度见 [08-manufacturing-process/02-3d-nand-process-flow.md](../08-manufacturing-process/02-3d-nand-process-flow.md)；TSV、堆叠和封装步骤见 [08-manufacturing-process/03-hbm-packaging-process-flow.md](../08-manufacturing-process/03-hbm-packaging-process-flow.md)；相关立法见 [10-macro-drivers/03-geopolitics-export-controls.md](../10-macro-drivers/03-geopolitics-export-controls.md)。

## 来源

[^S005]: Kioxia and SanDisk start shipping BiCS9 3D NAND samples, Tom's Hardware, published 2025-07-27, https://www.tomshardware.com/pc-components/storage/kioxia-and-sandisk-start-shipping-bics9-3d-nand-samples-hybrid-design-combining-112-layer-bics5-with-modern-cba-and-ddr6-0-interface-for-higher-performance-and-cost-efficiency
[^S187]: China's YMTC moves to break free of U.S. sanctions by building production line with homegrown tools, Tom's Hardware, published 2025-07-21, https://www.tomshardware.com/pc-components/ssds/chinas-ymtc-moves-to-break-free-of-u-s-sanctions-by-building-production-line-with-homegrown-tools-aims-to-capture-15-percent-of-nand-market-by-late-2026
[^S188]: China's premier memory-maker YMTC plans two additional Wuhan fabs using homegrown chipmaking tools, Tom's Hardware, published 2026-05, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/semiconductors/ymtc-planms-two-additional-wuhan-fabs
[^S195]: Q4 2025 and full-year financial results, ASML, published 2026-01-28, https://www.asml.com/en/investors/financial-results/q4-2025
[^S196]: EUV lithography systems, ASML, accessed 2026-07-06, no stable page publish date listed, https://www.asml.com/en/products/euv-lithography-systems
[^S197]: SK hynix places record $8 billion order for ASML EUV lithography machines, Tom's Hardware, published 2026-03-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-places-record-8-billion-order-for-asml-euv-lithography-machines
[^S198]: Applied Materials Announces Second Quarter 2026 Results, Applied Materials, published 2026-05-14, https://ir.appliedmaterials.com/news-releases/news-release-details/applied-materials-announces-second-quarter-2026-results
[^S199]: Product Library, Applied Materials, accessed 2026-07-06, no stable page publish date listed, https://www.appliedmaterials.com/us/en/product-library.html
[^S200]: Lam Research Ends March Quarter Like A Lion, Investor's Business Daily, published 2026-04-22, https://www.investors.com/news/technology/lrcx-stock-lam-research-fiscal-q3-2026-earnings/
[^S201]: Products, Lam Research, accessed 2026-07-06, no stable page publish date listed, https://www.lamresearch.com/products/
[^S202]: Products and Services, Tokyo Electron, accessed 2026-07-06, no stable page publish date listed, https://www.tel.com/product/
[^S203]: Products, KLA, accessed 2026-07-06, no stable page publish date listed, https://www.kla.com/products
[^S215]: Sales of chip production equipment to reach $156 billion by 2027, Tom's Hardware, published 2026-01, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/semiconductors/sales-of-chip-production-equipment-to-reach-usd156-billion-by-2027-china-taiwan-and-korea-lead-intense-demand
[^S280]: SEMI Forecasts 35.1% Growth in Global Chip Equipment Market This Year, DRAM Tools Up 65%, The Elec, published 2026-12-16, https://www.thelec.net/news/articleView.html?idxno=16486
[^S281]: SEMI raises semiconductor equipment forecast to $279bn, IN Electronics & Design, published 2026-12-10, https://www.inelectronics.co.uk/semi-raises-semiconductor-equipment-forecast-to-279bn/
[^S289]: The Export Controls Modernization Act Passes Congress, Baker McKenzie, published 2026-12-24, https://sanctionsnews.bakermckenzie.com/the-export-controls-modernization-act-passes-congress-tighter-ai-chip-controls-chip-security-requirements-and-more/
[^S290]: Trump says he won't sign chip export control bill but will let it become law, ABC News, published 2026-12-28, https://abcnews.com/Politics/trump-sign-chip-export-control-bill-become-law/story?id=139199507
[^S291]: US Senate Passes Tighter Chip Equipment Export Controls on China, The Elec, published 2026-12-22, https://www.thelec.net/news/articleView.html?idxno=16622
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S299]: Micron's Technology Webinar Routes DRAM Scaling to 3D, Futurum Group, published 2026-10-26, https://futurumgroup.com/insights/micron-accelerates-3d-dram-from-a-fifth-consecutive-node-of-process-leadership/
[^S486]: Samsung, SK hynix Reportedly Race for ASML EUV Amid 2027–2028 Shortages, TrendForce News, published 2026-11-10, https://www.trendforce.com/news/2026/11/10/news-samsung-sk-hynix-reportedly-race-for-asml-euv-amid-2027-2028-shortages-orders-worth-up-to-krw-20t-each/
[^S520]: Applied Materials' revenue jumps 53% to a record $10.4 billion as DRAM tools climb to a third of chip equipment sales, MLQ.ai, published 2026-11-12, https://mlq.ai/news/applied-materials-revenue-jumps-53-to-a-record-104-billion-as-dram-tools-climb-to-a-third-of-chip-equipment-sales/
[^S521]: Q1 FY2027 Lam Research Earnings Call Transcript, LSEG via Lam Research Investor Relations, published 2026-10-21, https://filecache.investorroom.com/mr5ir_lamresearch2/1525/LRCX-USQ_Transcript_2026-10-21.pdf
[^S522]: FY2027 Q2 Earnings Briefing presentation transcript, Tokyo Electron, published 2026-10-30, https://www.tel.com/ir/library/report/i61j9u00000000gf-att/fy27q2transcript-e.pdf
[^S523]: Q2 FY2027 Earnings Briefing Q&A, Tokyo Electron, published 2026-11-04, https://www.tel.com/ir/library/report/i61j9u00000000gf-att/FY27Q2_EarningCall_QA_E.pdf
[^S524]: Letter to Shareholders Q1 Fiscal 2027, KLA, published 2026-10-28, https://d1io3yog0oux5.cloudfront.net/_3a034dffd9dd75e789bd5c0c859681ae/klatencor/db/1117/10679/letter_to_shareholders/KLA_Earnings_Shareholder_Letter_-_Q1_FY27.pdf
[^S525]: ASM reports third quarter 2026 results, ASM International, published 2026-10-27, https://www.asm.com/media/bebbzlnv/20261027-asm-reports-third-quarter-2026-results.pdf
[^S526]: FY2027/3 2Q Financial Briefings Q&A, Kokusai Electric, published 2026-11, exact day not listed on document, https://ssl4.eir-parts.net/doc/6525/ir_material_for_fiscal_ym8/217729/00.pdf
[^S527]: China's Chip Tool 3Q26 Earnings Diverge: NAURA Sales Up Just 1%, ACM Profit Sinks 86%, TrendForce News, published 2026-11-04, https://www.trendforce.com/news/2026/11/04/news-chinas-chip-tool-3q26-earnings-diverge-naura-sales-up-just-1-acm-profit-sinks-86-whats-behind-the-divide/
[^S528]: Chinese Chip Tool Makers' Order Visibility Reportedly Tops 80 Weeks, but Parts Shortages Stall Deliveries, TrendForce News, published 2026-12-04, https://www.trendforce.com/news/2026/12/04/news-chinese-chip-tool-makers-order-visibility-reportedly-tops-80-weeks-but-parts-shortages-stall-deliveries/
[^S529]: Samsung, SK hynix Reportedly Step In to Source MFCs as Shortages Threaten 2027 Chip Tool Deliveries, TrendForce News, published 2026-12-21, https://www.trendforce.com/news/2026/12/21/news-samsung-sk-hynix-reportedly-step-in-to-source-mfcs-as-component-shortages-may-delay-chip-tool-deliveries-in-2027/
[^S530]: MATCH Act Puts China's DUV Access in Focus: How Well Stocked Are CXMT and YMTC?, TrendForce News, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/deep-dive-match-act-puts-chinas-duv-access-in-focus-how-well-stocked-are-cxmt-and-ymtc/
[^S531]: AMIES Eyes 100 Lithography Shipments in 2026; Reported 90% Share in China's Advanced Packaging Steppers, TrendForce News, published 2026-12-02, https://www.trendforce.com/news/2026/12/02/news-amies-eyes-100-lithography-tool-deliveries-in-2026-reportedly-holds-90-of-chinas-advanced-packaging-stepper-market/
[^S574]: ASML Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-14, https://www.fool.com/earnings/call-transcripts/2026/10/14/asml-asml-q3-2026-earnings-call-transcript/
[^S580]: SK hynix to Mass Produce 375-Layer NAND by Year-End, Introduce Molybdenum, The Elec, published 2026-06-11, https://www.thelec.net/news/articleView.html?idxno=11210
[^S588]: Samsung Electronics and ASML Expand Strategic Collaboration for Next-Generation Semiconductor Manufacturing, Samsung Global Newsroom, published 2026-09-08, https://news.samsung.com/global/samsung-electronics-and-asml-expand-strategic-collaboration-for-next-generation-semiconductor-manufacturing
[^S589]: Applied Materials Introduces New Systems to Accelerate DRAM and Advanced Packaging for AI Chips, Applied Materials via Yahoo Finance, published 2026-06-25, https://finance.yahoo.com/technology/ai/articles/applied-materials-introduces-systems-accelerate-130000832.html
[^S699]: Applied Materials to Double BESI Stake to 20% on Hybrid Bonding Demand, Pending U.S. Antitrust Review, TrendForce News, published 2026-10-27, https://www.trendforce.com/news/2026/10/27/news-applied-materials-to-double-besi-stake-to-20-on-hybrid-bonding-demand-pending-u-s-antitrust-review/
