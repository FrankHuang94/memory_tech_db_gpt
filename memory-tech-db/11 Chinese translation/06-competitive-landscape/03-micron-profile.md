# 美光：美国存储供应支点、HBM4 执行与 AI 存储产品广度

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../06-competitive-landscape/03-micron-profile.md)

## 核心要点

- **已签约订单超过全年营收。** 截至 2026 年 12 月 3 日，按最低价格计算的剩余履约义务（RPO）达到 1,720 亿美元，而 2026 财年营收为 1,332 亿美元。其中约四分之一在 12 个月内到期。[^S272][^S368]
- **季度业绩创纪录，但涨价放缓。** 2027 财年第一季度营收 636 亿美元，非 GAAP 毛利率 87.0%。DRAM 价格环比上涨约 10%，低于上一季度接近 20% 的涨幅。[^S271][^S368]
- **2027 年 HBM 已按固定价格和数量售罄**，美光还在与英伟达（NVIDIA）合作开发 NVHBM，并为一家未具名的大客户开发首款定制 HBM5。[^S271]
- **新增晶圆产能从 2027 年年中开始释放。** 爱达荷州（Idaho）ID1 和铜锣（Tongluo）厂都在这一时段启动。ID2 目前的目标是 2028 年底洁净室就绪，而 9 月的指引曾说届时产出晶圆。[^S272][^S368]
- **台湾是集中风险所在。** 美光大部分 DRAM 在台湾生产；2026 年底，一场劳资争议使公司暂停了桃园（Taoyuan）厂扩建工程。[^S272][^S484]
- **美光已退出两个消费类市场：** Crucial 零售品牌和手机用托管型 NAND（managed NAND）。[^S483]

美光是 DRAM 三大厂商中唯一总部设在美国的公司，也是与美国本土存储器供应主张关联最直接的厂商。在 2026 年 6 月公布的 2026 财年第三季度业绩中，其营收为 415 亿美元。[^S158]两个季度后，营收达到 636 亿美元，环比增长 17%，同比增长 366%。[^S271]更大的变化在合同方面。客户支付了预付定金，并签订了照付不议协议，其中数份的期限超过 2030 年；以往由存储厂商独自承担的价格风险，如今有一部分转移给了客户。[^S271][^S272]

本章的产品和厂区图片取自美光官方的 HBM4、产品和厂区图库。根据图库条款，美光明确允许公开发布这些图片。[^S169][^S170]

![美光 HBM4 封装正面](https://assets.micron.com/adobe/assets/urn%3Aaaid%3Aaem%3A41b03aac-62d2-4a2e-b43d-d6f0f2985d5f/renditions/original/as/product-hbm4-front-black.jpg)

![美光 HBM4 封装侧面](https://assets.micron.com/adobe/assets/urn%3Aaaid%3Aaem%3Ada3bb152-feb5-4331-a1b4-3e09687572f0/renditions/original/as/product-hbm4-left-black.jpg)

![美光爱达荷州博伊西园区](https://www.micron.com/content/dam/micron/connectedassets/micron/global/locations/location-boise-idaho-site-03.jpg)

![美光日本广岛厂区](https://www.micron.com/content/dam/micron/connectedassets/micron/global/locations/location-hiroshima-japan-site-03.jpg)

![美光 9650 PCIe Gen6 SSD 产品系列](https://assets.micron.com/adobe/assets/urn%3Aaaid%3Aaem%3A8685fd91-07c8-4070-80ab-7e36f8bd2dff/renditions/original/as/product-9650-group-02-right-black.jpg)

[美光 HBM3E 产品视频](https://www.youtube.com/watch?v=bzwPZD1w7UY) - 美光官方视频，介绍面向 AI 负载的 HBM3E。

[美光爱达荷晶圆厂建设视频](https://www.micron.com/us-expansion/id) - 官方美国扩产页面，提供爱达荷州工程进展视频。

[美光科技 YouTube 频道](https://www.youtube.com/@MicronTechnology) - 美光官方频道，发布产品、技术和公司视频。

```mermaid
flowchart TB
    AI["AI 训练与推理需求"] --> HBM["目前 HBM4，HBM4E 送样中<br/>NVHBM 开发中"]
    AI --> LP["SOCAMM2、256GB RDIMM"]
    AI --> SSD["数据中心 SSD<br/>2027 财年一季度 130 亿美元"]
    HBM --> TW["台湾：台中、桃园、铜锣"]
    HBM --> JP["日本广岛<br/>新洁净室 2028 年下半年"]
    HBM --> SGP["新加坡 HBM 封装<br/>2027 年初"]
    LP --> ID["博伊西：ID1 2027 年年中<br/>ID2 洁净室 2028 年底"]
    SSD --> SG["新加坡 NAND<br/>新厂 2028 年下半年"]
    ID --> US["美国供应保障"]
    VA["弗吉尼亚州马纳萨斯<br/>2028 年起为苹果生产 LPDDR5X"] --> US
    NY["纽约州克莱：2030 年产出晶圆<br/>纽约州马西：2031 年封装"] --> US
    US --> Customers["英伟达、超大规模云厂商、苹果、汽车"]
```

## 战略地位

美光的作用是在合同保障下实现供应链多元化。SK 海力士引领 HBM 执行节奏，三星把存储与代工结合起来，美光则在 DRAM、HBM、NAND 和 SSD 上提供与美国战略一致的供应。AI 客户需要的是单颗加速器的带宽、单个机架的内存容量，以及一家韩国以外的供应商。

按营收计算，美光 2026 年第三季度在 DRAM 中排名第三，份额 20.6%，低于第二季度的 23.3%；在 NAND 中排名第四，份额 14.5%。[^S274][^S275][^S276]DRAM 份额下降，是因为该季度增速低于 SK 海力士。其 HBM 份额为 21%，与一年前持平；三星同期则从 SK 海力士手中夺得 12 个百分点。[^S277][^S474]TrendForce 预测美光 2027 年的份额为 23%。[^S295]

美光接受上行收益封顶，以换取业绩能见度。管理层表示，在已明确定价方式的协议中，多数设有价格下限和上限，即使按下限价格计算，毛利率也高于以往任何周期的峰值。[^S272]部分价格上限已低于市场价格。[^S300]

## 产品组合

| 产品系列 | 2026 年底状态 | 战略含义 |
|---|---|---|
| 12 层 36GB HBM4 | 2026 年第一季度起为英伟达 Vera Rubin 批量供货；位元量将在 2027 年初超过 HBM3E[^S159][^S271] | 每个堆叠超过 2.8 TB/s |
| 16 层 48GB HBM4 | 2026 年 3 月起送样[^S159] | 若高层数堆叠需求回升，可作为大容量选项 |
| HBM4E | 向多家客户送样；1γ、32Gb 裸片，代工逻辑基底裸片，最高 16 Gbps[^S271] | 计划 2027 年量产[^S158] |
| NVHBM 与定制 HBM5 | 与英伟达及一家未具名客户合作开发[^S271] | 客户转换成本更高，基底裸片 IP 由双方共同掌控 |
| SOCAMM2、256GB RDIMM | 面向 AI 服务器的 1γ 产品[^S158][^S162] | CPU 侧容量 |
| 数据中心 SSD | 2027 财年第一季度近 130 亿美元，占 NAND 营收四分之三以上[^S271] | 键值缓存（KV cache）卸载与温数据 |
| 调制解调器用 LPDDR5X | 苹果项目，2028 年起在马纳萨斯以 1α 生产[^S271] | 美国首次生产 LPDDR5X |
| vHBM、vEIM | 已公布；前者将内存堆叠在处理器上，后者用于边缘推理[^S271] | 梅赫罗特拉（Mehrotra）称垂直堆叠 HBM 的时间为 2028–2029 年[^S476] |

HBM4 规格由美光提供。其 2026 年 3 月的新闻稿宣称，每个堆叠带宽超过 2.8 TB/s，引脚速率高于 11 Gb/s，能效比自家 12 层 HBM3E 提高 20% 以上。[^S159]HBM4E 的设计目标是，引脚速率比自家 HBM4 提高 45% 以上，单颗裸片容量增加 33%。[^S271]

### 退出的业务

美光于 2025 年底宣布终止 Crucial 消费类产品销售，并于 2025 年 8 月宣布停止开发移动 NAND，包括 UFS 5.0。[^S483]2026 年 12 月，CEO 表示公司“基本已退出移动 NAND”。[^S483]公司仍销售移动 DRAM。腾出的晶圆转向有合同保障的数据中心产品。代价是当数据中心需求放缓时，可依托的业务基础变小；DRAM 反垄断案的原告也把关闭 Crucial 作为论据之一。[^S314]

## HBM 执行

美光最初推广 HBM 时，主打能效和快速爬坡。公司至今仍宣称，其 HBM3E 功耗比竞品最多低 30%。[^S161]到了 HBM4，重点转为平台就绪的批量供应，并点名与 Vera Rubin 挂钩。[^S159]

2026 年 12 月披露的三点信息最为重要：

- **数量已锁定。** 2027 自然年的全部 HBM 已售出，价格和数量均已敲定。管理层预计，2027 年行业 HBM 营收将增至三倍，接近 2,000 亿美元。[^S271]
- **晶圆消耗比上升。** 美光估计，按每位元计算，HBM3E 消耗的晶圆约为标准 DRAM 的三倍，HBM4E 接近四倍，HBM5 超过五倍。[^S271]因此 HBM 增长会挤占常规产品供应，从而支撑美光其他所有产品的价格。
- **定制项目从最大客户开始。** NVHBM 把英伟达自家的内存控制器放入基底裸片。[^S298]美光称其为首个定制 HBM4E，另有首个定制 HBM5 项目，采用自家 1δ 节点。[^S271]

规模是主要短板。TrendForce 援引韩国《电子新闻》（ETNews）的估计称，美光 HBM 晶圆产能在 2025 年为 4 万–5 万片/月，到 2026 年底约为 10 万片/月，而三星和 SK 海力士各为 15 万–20 万片/月。[^S482]封装是下一个制约因素，这也是新加坡和马西（Marcy）项目的由来。

## AI 机架中的内存与存储

美光的产品覆盖整个存储层级：HBM 用于热数据，LPDDR 和 DDR 用作系统内存，SSD 用于持久化键值缓存和数据湖。[^S162]2026 年，存储部分的规模开始变得可观。2027 财年第一季度 NAND 营收为 166 亿美元，数据中心 SSD 营收环比增长约 30%。[^S271]9650 PCIe Gen6 SSD 标称顺序读取速度最高 28 GB/s，已为英伟达 BlueField-4 存储架构量产供货。[^S159]

NAND 的近期前景弱于 DRAM。美光称，出口许可、数据中心监管与融资以及消费疲软，对 NAND 需求的近期影响更大，并预计自身 2027 年 NAND 位元增速低于行业。[^S271]TrendForce 的判断更为悲观，预测 NAND 合约价从 2027 年第一季度起下跌。[^S293]

## 技术路线图

| 节点或产品 | 状态 | 来源 |
|---|---|---|
| 1γ DRAM，首个极紫外光刻（EUV）节点 | 占 DRAM 位元的三分之二以上 | 美光[^S271] |
| 1δ DRAM | 2027 年下半年爬坡，EUV 用量增加 | 美光[^S271] |
| 1ε 及以后的 DRAM | 以晶圆键合延续 6F² 单元，随后转向 3D DRAM；跳过 4F² | Futurum 对美光 10 月网络研讨会的报道[^S299] |
| G9 NAND，276 层 | 占 NAND 位元的一半以上 | 美光[^S271] |
| G11 NAND，400 层以上 | 晶圆对晶圆键合；2027 年下半年爬坡；位元密度约为 G9 的两倍 | 美光[^S271] |

美光跳过 4F²，与正在开发该技术的三星、SK 海力士和长鑫存储（CXMT）不同。[^S299]如果键合技术能在 DRAM 量产规模上成功，美光就可以少经历一次架构变革。如果进度推迟，竞争对手将在密度上领先一步。

## 制造布局

| 地点 | 用途 | 状态与下一个里程碑 |
|---|---|---|
| 博伊西（Boise）ID1 | 先进 DRAM | 首批设备已搬入；2027 年年中产出首批晶圆[^S271] |
| 博伊西 ID2 | 先进 DRAM | 2026 年开工；洁净室 2028 年底就绪[^S272] |
| 纽约州克莱（Clay） | 最多四座 DRAM 晶圆厂 | 2026 年 1 月动工；2030 年产出首批晶圆；两项法律申诉待决[^S272] |
| 纽约州马西 | HBM、vHBM 和 vEIM 封装，投资 250 亿美元 | 2028 年起租用 Wolfspeed 洁净室；自有厂房约 2031 年[^S271] |
| 弗吉尼亚州马纳萨斯（Manassas） | 1α DDR4，后续生产 LPDDR5X | DDR4 于 2026 年投产；苹果 LPDDR5X 自 2028 年起[^S272][^S271] |
| 台湾台中（Taichung）与桃园 | DRAM 与 HBM 主要基地 | 桃园扩建因劳资争议暂停[^S484] |
| 台湾铜锣 | 收购自力积电的晶圆厂 | 2026 年 3 月完成交割；2027 年年中出货；第二个洁净室在建[^S272] |
| 日本广岛（Hiroshima） | 先进 DRAM | 新洁净室 2026 年 7 月动工；2028 年下半年产出[^S272] |
| 新加坡 | NAND；HBM 封装 | 封装 2027 年初；新 NAND 厂 2028 年下半年[^S272] |
| 印度古吉拉特邦（Gujarat） | 封装与测试 | 2026 年开始商业出货[^S272] |

美国项目已公布的制造与研发投资合计 2,500 亿美元，马西项目另计。[^S271]《芯片法案》（CHIPS Act）的直接资助仍以 64 亿美元为上限，另有 35% 的投资税收抵免和纽约州最多 55 亿美元的支持。[^S272]爱达荷州项目页面仍列出两座晶圆厂和 17,000 多个就业岗位，纽约州的长期规划则是在 20 年或更长时间内建设四座晶圆厂。[^S165][^S166]克莱项目的施工合作方是柏克德（Bechtel）。[^S164]

有一个里程碑已经放宽。9 月的业绩演示材料称 ID2 将于 2028 年底开始产出晶圆，12 月的申报文件则改为 2028 年底洁净室就绪，而洁净室就绪通常比产出早几个季度。[^S368][^S272]广岛的产出时间，9 月演示材料为 2028 年底，申报文件为 2028 年下半年。[^S368][^S272]新加坡 NAND 晶圆厂项目为期十年、投资 240 亿美元，目前仍按原计划推进。[^S167]铜锣厂的收购价约为 18 亿美元。[^S076]

《先驱经济》（The Herald Business）称，美光 2026 年 DRAM 产能约为 37 万片/月，SK 海力士为 59.5 万片/月，三星为 72 万片/月。[^S476]各厂区明细见[晶圆厂产能与资本开支跟踪](07-fab-capacity-capex-tracker.md)。

## 客户生态

截至 2026 年 12 月，美光已签订 29 份战略客户协议（SCA），高于 9 月下旬的 26 份。[^S300][^S368]协议结构比数量更重要：

- **条款。** 采购量在多年内实行照付不议。多数定价设有最低价和最高价。[^S272]
- **担保。** 客户的财务承诺总额约 410 亿美元，以现金定金为主。[^S300]资产负债表上的合同负债为 267 亿美元，另有 66.5 亿美元的信用证。[^S272]
- **可退还性。** 客户达到最低采购量后，定金将予退还，时间多在 2028 年至 2033 年之间，因此其性质更接近担保而非营收。[^S272]
- **覆盖率。** 管理层称，到 2030 年，这些协议接近覆盖营收的 40%，高于 9 月的约 35%。[^S300][^S368]

12 月 16 日公布的苹果协议新增约 85 亿美元的直接承诺，采购用于苹果调制解调器的 LPDDR5X。[^S271]Anthropic 于 2026 年 6 月签署了供应与架构协议，其中包括美光参与其 H 轮融资；通用汽车于 7 月 1 日签订了车用存储器协议。[^S163][^S171]

客户集中度有所下降。2027 财年第一季度没有客户的营收占比达到 10%，而一年前有一家占 17%。[^S272]数据中心终端市场仍占 2026 财年营收的约 60%。[^S272]

## 与 SK 海力士和三星的竞争对比

与 SK 海力士相比，美光的 HBM 规模较小，但定价受到的约束较少。TrendForce 认为，美光 2027 年的 HBM 报价处于市场高端。[^S295]2026 年 12 月 SK 海力士开始量产 HBM4E 时，美光仍处于送样阶段。[^S282][^S271]

与三星相比，美光没有可与之匹敌的自有代工厂。它向代工伙伴采购先进逻辑基底裸片，做法与 SK 海力士相同。[^S271]三星 1,330 亿美元的得克萨斯州计划也缩小了美光在逻辑和封装方面的美国本土优势，不过三星并未计划在美国生产 DRAM。[^S466]

与长鑫存储相比，压力来自常规 DRAM 和产能。美光在申报文件中把长鑫存储和长江存储（YMTC）都列为竞争对手。[^S272]长鑫存储 2026 年第三季度的 DRAM 营收份额为 9.1%，不到美光的一半。[^S275]

## 财务与资本配置

| 亿美元 | 2025 财年 | 2026 财年 | 2026 财年第四季度 | 2027 财年第一季度 | 2027 财年第二季度指引 |
|---|---:|---:|---:|---:|---:|
| 营收 | 374 | 1,332 | 542 | 636 | 680 ± 15 |
| DRAM 营收 | 286 | 1,007 | 398 | 465 | 无数据 |
| NAND 营收 | 85 | 318 | 141 | 166 | 无数据 |
| 非 GAAP 毛利率 | 41% | 81% | 87% | 87.0% | 约 87% |
| 资本开支净额 | 138 | 274 | 108 | 117 | 与第一季度相近 |

来源：美光 2026 财年第四季度和 2027 财年第一季度业绩演示材料。[^S368][^S271]

各业务部门的利润率显示出本轮周期的不同寻常。

| 业务部门，2027 财年第一季度 | 营收（亿美元） | 环比增长 | 毛利率 |
|---|---:|---:|---:|
| 云端存储（含全部 HBM） | 209 | 28% | 83% |
| 核心数据中心 | 209 | 16% | 90% |
| 移动与客户端 | 135 | 3% | 90% |
| 汽车与嵌入式 | 83 | 22% | 85% |

来源：美光 2027 财年第一季度业绩演示材料；部门范围取自 10-Q 报告。[^S271][^S272]

包含 HBM 的部门毛利率反而最低，因为 2026 年按年签订的 HBM 合同没有跟上常规 DRAM 的涨价。2027 年 HBM 新价格应会缩小这一差距。这也意味着，常规产品一旦降价，利润率较高的部门会首先受到冲击。这些部门的终端需求已经疲软：美光预计，2026 年智能手机出货量降幅接近 20%，PC 出货量在 2026 年和 2027 年都将下降低两位数百分比。[^S271]

资本开支将再次上升。美光预计 2027 财年上半年约为 240 亿美元，下半年更高。[^S272]9 月时，公司对上半年的指引约为 250 亿美元。[^S368]《先驱经济》报道称，全年计划为 550 亿美元，其中近一半用于建设。[^S476]厂房建设所占的比例很重要：厂房投入已经确定，设备采购则可以按需求调整节奏，管理层表示也打算这样做。[^S271]

现金回报起步较晚，但随后迅速加大。2027 财年第一季度没有回购；12 月 9 日至 17 日之间，美光回购了 191 亿美元股票，剩余授权额度为 520 亿美元。[^S272]回购须遵守其《芯片法案》协议中的条件。[^S272]

不应把当前利润率视为常态。87% 的毛利率反映的是供应紧缺。与以往周期相比，合同下限为下行空间提供了更好的参照，但下限只覆盖已签约的数量，而且合同可以重新谈判。

## 关键指标看板

| 指标 | 最新读数 | 观察要点 |
|---|---|---|
| 剩余履约义务 | 1,720 亿美元[^S272] | 能否在不降低价格下限的情况下增长 |
| HBM4 交叉时点 | 2027 自然年年初[^S271] | Vera Rubin 出货量与更多客户认证 |
| HBM4E 与 NVHBM | 送样与合作开发中[^S271] | 首次量产日期 |
| ID1 首批晶圆 | 2027 年年中[^S271] | 若推迟，美国 DRAM 产出将延至 2028 年 |
| 数据中心 SSD 营收 | 每季约 130 亿美元[^S271] | 2027 年 NAND 降价的影响 |
| 台湾劳资谈判 | 最新报道显示尚未解决 | 罢工投票或和解成本 |
| 资本开支 | 2027 财年上半年约 240 亿美元[^S272] | 下半年增幅与已签约需求的对比 |

## 运营风险

**台湾。** 美光的 10-Q 报告称，其 2026 年 DRAM 产出的大部分来自台湾。[^S272]DatacenterDynamics 11 月援引彭博社报道称，美光暂停了桃园 Fab 11E 的建设。该项目投资 45 亿美元，原定 2028 年完工；暂停之前，当地近 70% 的工会成员否决了一项利润分享方案。[^S484]暂停影响的是未来产能，相关报道未提及现有生产停产。

**工程建设。** 美光在五个国家有在建项目。公司警告称，设备交期正在延长，部分封装材料供应受限；公司已向 ASML 预付款，以锁定到本十年末的深紫外（DUV）和 EUV 光刻设备供应。[^S271]

**法律。** 社区团体于 2026 年 1 月和 7 月提出申诉，要求撤销克莱厂址的审批。[^S272]一项针对 DRAM 供应的拟议美国集体诉讼在 11 月未被驳回；法院并未认定存在违法行为。[^S314]

**合同信用。** 若客户违约退出，定金可以保护美光。但定金无法保护未签约部分的价格，而下行周期会最先在这里显现。

## 对半导体设备的启示

美光涉及前道 DRAM、3D NAND、HBM 封装和新建厂房。1δ 提高 EUV 用量。G11 使 NAND 新增晶圆对晶圆键合。HBM4E 和定制 HBM 增加基底裸片测试、减薄、堆叠和散热材料的需求。马西项目为美国封装设备厂商提供了有明确时间表的订单机会，但放量要到 2031 年前后。[^S271]对测试环节的影响见 [07-semicap-ecosystem/03-testing-equipment.md](../07-semicap-ecosystem/03-testing-equipment.md)。

## 投资争议

看多理由：按最低价格计算的未交付订单达 1,720 亿美元，HBM 售罄，客户集中度下降；在韩国竞争对手面临本地化政治压力之际，美国产能陆续到位。管理层认为 2027 年和 2028 年 DRAM 供应将比 2026 年更紧张。[^S271]

看空理由：TrendForce 预计 DRAM 合约价将在 2027 年下半年走平，2028 年下跌，而此时 ID1、铜锣、广岛、新加坡和 ID2 正随行业整体扩产一同增加供应。[^S294]NAND 可能最先转向。价格上限意味着美光放弃了部分峰值收益，而价格下限的保护作用尚未经过下行周期的检验。

存储器能否作为签约型基础设施来销售，美光是一个检验案例。目前的证据充分证明了客户的承诺，但尚不能说明价格下跌时各方会如何行动。

## 来源

[^S158]: Micron Technology, Inc. Reports Record Results for the Third Quarter of Fiscal 2026, Micron Investor Relations, published 2026-06-24, https://investors.micron.com/news-releases/news-release-details/micron-technology-inc-reports-record-results-third-quarter
[^S159]: Micron in High-Volume Production of HBM4 Designed for NVIDIA Vera Rubin, PCIe Gen6 SSD and SOCAMM2, Micron Investor Relations, published 2026-03-16, https://investors.micron.com/news-releases/news-release-details/micron-high-volume-production-hbm4-designed-nvidia-vera-rubin
[^S161]: HBM3E product page, Micron Technology, Accessed 2026-07-06, no stable page publish date listed, https://www.micron.com/products/memory/hbm/hbm3e
[^S162]: Micron Powers AI Everywhere at COMPUTEX 2026, Micron Investor Relations, published 2026-06-01, https://investors.micron.com/news-releases/news-release-details/micron-powers-ai-everywhere-computex-2026
[^S163]: Micron and Anthropic Announce Strategic Agreement to Scale Next-Generation AI Infrastructure, Micron Investor Relations, published 2026-06-22, https://investors.micron.com/news-releases/news-release-details/micron-and-anthropic-announce-strategic-agreement-scale-next
[^S164]: Micron Selects Bechtel as Construction Partner for Historic New York Semiconductor Project, Micron Investor Relations, published 2026-06-10, https://investors.micron.com/news-releases/news-release-details/micron-selects-bechtel-construction-partner-historic-new-york
[^S165]: Micron Idaho expansion page, Micron Technology, Accessed 2026-07-06, no stable page publish date listed, https://www.micron.com/us-expansion/id
[^S166]: Micron New York expansion page, Micron Technology, Accessed 2026-07-06, no stable page publish date listed, https://www.micron.com/us-expansion/ny
[^S167]: Micron starts building new 3D NAND fab in Singapore, Tom's Hardware, published 2026-01-28, https://www.tomshardware.com/pc-components/ssds/micron-starts-building-new-3d-nand-fab-in-singapore-fab-10b-promises-to-more-than-double-the-companys-local-flash-production-capacity
[^S076]: Micron signs deal to acquire PSMC Tongluo foundry, PC Gamer, published 2026-01-19, https://www.pcgamer.com/hardware/memory/micron-signs-a-deal-to-acquire-a-chip-foundry-in-taiwan-for-usd1-8-billion-though-it-wont-make-a-dent-in-the-memory-supply-crisis-until-2027-at-the-earliest/
[^S169]: Micron HBM4 image gallery, Micron Technology, Accessed 2026-07-06, no stable page publish date listed, https://www.micron.com/about/press/image-gallery/products-technology/hbm/hbm4
[^S170]: Micron locations image gallery, Micron Technology, Accessed 2026-07-06, no stable page publish date listed, https://www.micron.com/about/press/image-gallery/locations
[^S171]: Micron and General Motors Sign Strategic Agreement to Secure Supply and Accelerate Innovation, Micron Investor Relations, published 2026-07-01, https://investors.micron.com/news-releases/news-release-details/micron-and-general-motors-sign-strategic-agreement-secure-supply
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S272]: Micron Technology Form 10-Q for the quarter ended December 3, 2026, U.S. SEC, dated 2026-12-17, https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000044/mu-20261203.htm
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S275]: SK hynix gains DRAM share as industry revenue jumps 24.5% to $192.6 billion (reproduces TrendForce ranking table), MLQ.ai, published 2026-12-01, https://mlq.ai/news/sk-hynix-gains-dram-share-as-industry-revenue-jumps-245-to-1926-billion/
[^S276]: Global Top Five NAND Flash Suppliers' Combined Revenue Rose by 25.2% QoQ in 3Q26, TrendForce, published 2026-12-02, https://www.trendforce.com/presscenter/news/20261202-13336.html
[^S277]: Gap between SK, Samsung in HBM market share narrows to single digits (Counterpoint data), The Korea Times, published 2026-12-13, https://www.koreatimes.co.kr/business/tech-science/20261213/gap-between-sk-samsung-in-hbm-market-share-narrows-to-single-digits
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S295]: Samsung Poised to Reclaim HBM Revenue Leadership in 2027, TrendForce, published 2026-12-24, https://www.trendforce.com/presscenter/news/20261224-13372.html
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S299]: Micron's Technology Webinar Routes DRAM Scaling to 3D, Futurum Group, published 2026-10-26, https://futurumgroup.com/insights/micron-accelerates-3d-dram-from-a-fifth-consecutive-node-of-process-leadership/
[^S300]: Micron Q1 FY 2027 Earnings: $172B Backlog, Futurum Group, published 2026-12-18, https://futurumgroup.com/insights/micron-q1-fy-2027-contracted-backlog-reaches-172-billion/
[^S466]: Samsung Electronics raises Texas chip investment to 180 trillion won, The Kyunghyang Shinmun, published 2026-12-17, https://www.khan.co.kr/en/article/202612171728027/
[^S314]: U.S. Judge Rejects Samsung, SK hynix, Micron's DRAM Price-Fixing Dismissal Bid, Citing Plausible Collusion, TrendForce News, published 2026-11-16, https://www.trendforce.com/news/2026/11/16/news-u-s-judge-rejects-samsung-sk-hynix-microns-dram-price-fixing-dismissal-bid-citing-plausible-collusion/
[^S474]: Global DRAM and HBM Market Share: Quarterly, Counterpoint Research, published 2026-12-10, https://counterpointresearch.com/en/insights/global-dram-and-hbm-market-share
[^S476]: Perennial No. 3 bets big on US chip revival to close gap with Samsung, SK hynix, The Herald Business, published 2026-12-02, https://biz.heraldcorp.com/article/10956983
[^S368]: Micron FQ4 2026 Financial Results presentation, Micron Technology, published 2026-09-30, https://s25.q4cdn.com/621799436/files/doc_financials/2026/q4/Q4-26-Earnings-Deck.pdf
[^S482]: Micron Reportedly to Add 60K HBM Wafers/M, Reaching 100K by Year-End, TrendForce News, published 2026-09-04, https://www.trendforce.com/news/2026/09/04/news-micron-reportedly-to-add-60k-hbm-wafersm-reaching-100k-by-year-end-to-narrow-gap-with-samsung-sk-hynix/
[^S483]: Micron "Pretty Much Out" of Mobile NAND, Pivots to AI Storage as Rivals Push Ahead, TrendForce News, published 2026-12-03, https://www.trendforce.com/news/2026/12/03/news-micron-pretty-much-out-of-mobile-nand-pivots-to-ai-storage
[^S484]: Ongoing labor dispute sees Micron pause construction at its $4.5bn memory fab in Taoyuan Taiwan, DatacenterDynamics, published 2026-11-06, https://www.datacenterdynamics.com/en/news/ongoing-labor-dispute-sees-micron-pause-construction-at-its-45bn-memory-fab-in-taoyuan-taiwan-report/
