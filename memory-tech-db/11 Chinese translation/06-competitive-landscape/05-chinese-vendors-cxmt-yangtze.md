# 中国存储厂商：长鑫存储、长江存储、出口管制与国产替代

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../06-competitive-landscape/05-chinese-vendors-cxmt-yangtze.md)

2026 年，中国存储产业成长为具备规模的竞争者。2026 年第三季度，长鑫存储（CXMT）占全球 DRAM 营收的 9.1%，长江存储（YMTC）的 NAND 位元出货量位居第三。[^S275][^S302]两家公司都盈利丰厚，都在新建晶圆厂，如今也都面对迄今最严厉的美国设备管制。高带宽内存（HBM）仍是短板。长鑫存储成立于 2016 年，生产用于手机、PC、平板电脑、服务器和消费类设备的 DRAM。[^S182]长江存储是中国唯一一家实现商业化规模生产 NAND 的企业，其基础是 Xtacking（晶栈）晶圆键合架构。[^S288]

## 核心要点

- 2026 年前九个月，长鑫存储营收 2,690 亿元人民币，净利润 1,320 亿元人民币，上年同期则亏损 52.8 亿元人民币。但其 DRAM 份额在 2026 年第三季度仍从 9.5% 降至 9.1%，当季增长由北美云厂商订单拉动，而这些订单主要流向规模更大的竞争对手。[^S287][^S275][^S274]
- 长鑫存储的技术进展快于预期。LPDDR6 截至 9 月已进入量产，G5 节点在不使用极紫外光刻（EUV）的情况下实现了 11.95nm 的有源区半节距。[^S508][^S507]
- 长江存储 330 亿元的上市计划已暂缓。路透社消息人士预计上市将在 2027 年上半年，这推迟了一项目标约 50 万片/月的建厂计划所需的资金。[^S510][^S288]
- HBM3E 处于低良率的早期生产阶段。各方报道的良率从 20–30% 到 40% 不等；摩根士丹利估计，2027 年国内供应可支持约 80 万颗加速器，而华为的目标是 200 万颗。[^S287][^S530][^S514]
- 五角大楼于 2026 年 12 月 28 日将长鑫存储移出 1260H 清单（中国军事企业清单），但第 5949 条针对长鑫存储和长江存储产品的联邦采购禁令仍将于 2027 年 12 月 23 日生效。[^S512][^S513]
- 更大的约束在于设备维护服务。长鑫存储估计拥有 42 台浸没式光刻机，而尚待生效的《出口管制现代化法案》（Export Controls Modernization Act）将要求维护此类设备须取得美国许可证。[^S530]

![长鑫存储 DDR5 产品图](https://www.cxmt.com/uploadfile/2025/1125/20251125051001441.png)

![长鑫存储 LPDDR5X 产品图](https://www.cxmt.com/uploadfile/2025/1028/20251028105342570.png)

![长鑫存储在 2025 年 IC China 的展台](https://www.cxmt.com/uploadfile/2025/1123/20251123124815950.jpg)

[长鑫存储产品页面](https://www.cxmt.com/en/product.html) - 长鑫存储官方产品页面，介绍 DDR5、LPDDR5/5X、DDR4 和 LPDDR4X 的产品定位。

[长鑫存储新闻中心](https://www.cxmt.com/en/news.html) - 长鑫存储官方页面，发布 DRAM 产品公告与公司动态。

[长江存储 PCIe 5.0 SSD 报道](https://www.tomshardware.com/pc-components/ssds/chinese-ssd-maker-ymtc-lists-first-commercial-pcie-5-0-ssd-as-worldwide-shortage-intensifies-xtacking-4-0-nand-powers-speeds-of-up-to-10-500-mb-s) - 第三方报道，介绍长江存储 PC550 SSD 与 Xtacking 4.0 NAND。

```mermaid
flowchart TB
    Policy["自主可控政策<br/>与科创板资金"] --> CXMT["长鑫存储<br/>DRAM，营收份额 9.1%"]
    Policy --> YMTC["长江存储<br/>NAND，营收份额 13%"]
    CXMT --> DDR5["DDR5 最高 8000 MT/s<br/>规划 4F² RDIMM"]
    CXMT --> LPDDR["G5 节点 LPDDR5X<br/>供小米的 LPDDR6"]
    CXMT --> HBM["HBM3E<br/>早期生产，良率低"]
    YMTC --> SSD["客户端与企业级 SSD<br/>Xtacking 4.0"]
    YMTC --> YDRAM["LPDDR5 研发中<br/>三期拟用 VCT 4F² 单元"]
    Huawei["华为自研 HBM<br/>制造商未披露"] --> Ascend["昇腾加速器"]
    HBM --> Ascend
    Controls["美国对设备、HBM<br/>和维护服务的管制"] --> CXMT
    Controls --> YMTC
    DDR5 --> Cloud["中国云厂商合约<br/>腾讯、字节跳动"]
    SSD --> Cloud
```

## 战略地位

长鑫存储与长江存储的处境并不对称。长鑫存储进攻的是 DRAM，三星、SK 海力士和美光在这一市场仍占约 87% 的营收。[^S275]长江存储进攻的是 NAND，按位元计已居第三，仅次于三星和 SK 海力士，但按营收计仅列第五，份额为 13%。这一差距反映出其产品结构仍偏重消费类闪存，控制器技术的短板也拖慢了企业级 SSD 的进展。[^S302]

本章早先版本认为，两家公司只威胁存储器层级的底层。这一判断有一处需要修正：服务器 DRAM 现在是长鑫存储增长最快的业务。TrendForce 预计它将成为该公司最大的产品线，据报道腾讯和字节跳动已签署多年期合约。[^S631][^S651]因此，长鑫存储已进入中国的 AI 数据中心，但尚未批量进入加速器封装，也未进入西方云厂商的服务器。

对市场的影响取决于需求由谁主导。当北美云厂商决定边际价格时，中国供应商影响甚微。当中国买家削减订单时，如 2026 年第四季度的情形，长鑫存储和长江存储会在新产能到来的同时失去主要客户。[^S294][^S419]The Information 报道称，阿里巴巴、字节跳动和腾讯已要求这两家公司以及三星、SK 海力士缩减承诺采购量，部分情况下还要求降价。上述公司均未证实。[^S515]

## 长鑫存储：DRAM 规模扩张

### 上市与业绩

长鑫存储于 2026 年 7 月 27 日在上海科创板上市，发行价每股 8.66 元，募资至少 579 亿元；如超额配售选择权全额行使，则增至 666 亿元。这是科创板历史上规模最大的上市，长鑫存储也在首日成为中国大陆市值最高的上市公司。[^S631]上半年营收 1,503 亿元，净利润 776 亿元，主营业务毛利率 84.84%。[^S287]按前九个月数据推算，2026 年第三季度营收约 1,187 亿元，净利润 544 亿元，净利率接近 46%。[^S287]

### 节点与产品

| 平台或产品 | 状态 | 依据 |
|---|---|---|
| G4（16nm 级） | 量产；TechInsights 测得最小有源区半节距为 14.8nm | 独立拆解[^S287] |
| G5 | 2026 年 9 月宣布量产；采用四重图形化，半节距 11.95nm；每片晶圆的裸片数比 G4 至少多 50%；高介电金属栅（HKMG） | 公司宣称；TechInsights 尚未分析[^S507][^S287] |
| 第六代平台 | 已完成工程样品验证 | 公司声明[^S287] |
| LPDDR5X | 基于 G5 的 24Gb 裸片量产；此前的 12Gb 和 16Gb 裸片速率最高 10,667 MT/s | 公司[^S507][^S184] |
| LPDDR6 | 量产；峰值 12,800 MT/s，搭配小米 18 Fold 处理器时为 10,667 MT/s；16GB 封装采用 16Gb 裸片 | 公司数据，内部测试[^S508] |
| DDR5 | 最高 8,000 MT/s，16Gb 和 24Gb 裸片；RDIMM、MRDIMM 及客户端模组 | 公司[^S183][^S185] |
| 4F² DRAM | 首款产品为服务器 DDR5 RDIMM，计划 2026 年底前推出 | 公司总裁讲话；未给出速率、密度或产量[^S568] |

4F² 计划是其中最缺乏验证的一项。若能实现，长鑫存储将成为首家销售该单元设计的供应商；三星和 SK 海力士计划在后续节点采用这一设计，美光则已决定跳过。[^S299]韩国媒体报道称，首款产品可能只是部分采用 4F²；截至 12 月 28 日，所查阅的资料均未证实产品发布。[^S568]

2025 年 7 月时 DDR5 爬坡延迟、良率低于 50% 的情况已成历史。[^S190]不过，84.84% 的毛利率更多反映 2026 年的价格水平，而非成本。与使用 EUV 的竞争对手相比，长鑫存储每一层需要更多图形化步骤，其成本地位要到价格下跌时才会真正受到检验。

### 产能

长鑫存储在合肥有两座晶圆厂，在北京有一座，每座约 10 万片/月。公司正在上海和合肥建厂，并讨论在北京建设第二座晶圆厂，合计可将产能提高到 60 万片/月以上。上海基地预计规模为合肥基地的两到三倍，2026 年下半年搬入设备，2027 年量产。[^S287]多家机构估计其 2026 年底产能接近 35 万片/月，与美光相近。[^S657]据报道，北京第二座晶圆厂还包括一条 3D NAND 研发线，这将使长鑫存储进入长江存储的市场。[^S287]

## 长江存储：NAND、Xtacking 与进军 DRAM

长江存储披露，2026 年第一季度营收 470.4 亿元，净利润 333.8 亿元，NAND 毛利率 78.73%。[^S509]据 Counterpoint 数据，其 NAND 营收份额 2025 年第一季度为 9%，2026 年第一季度为 14%，2026 年第三季度为 13%；2026 年第三季度位元出货量同比增长 49.8%，三星为 1.5%。[^S288][^S302]

其技术优势建立在键合之上。Xtacking 把存储阵列和逻辑电路分别制作在不同晶圆上，再将两者键合，使长江存储得以用成熟光刻工艺增加层数。三星于 2025 年 2 月取得了相关键合专利的许可。[^S288]第五代 Xtacking 4.0 裸片有 294 层栅极，按 TechInsights 统计，其中 267 层为有效字线。长江存储目前出货的大部分仍是 160 层和 232 层产品。[^S287]其首款商用 PCIe 5.0 固态硬盘 PC550 于 2026 年 3 月上架，顺序读取速度最高 10,500 MB/s。[^S189]

三个项目将决定未来两年的走向：

- **武汉三期晶圆厂。** 长江存储现有两座晶圆厂，合计约 20 万片/月。三期定于 2026 年底或 2027 年投产，2027 年达到约 5 万片/月，满产为 10 万片/月，约一半产出预留给 DRAM。[^S287]2026 年 5 月的报道称，三期一半以上的设备将采用国产设备，公司另计划再建两座 10 万片/月的晶圆厂。[^S188]
- **DRAM。** 二期每月投片约 5,000 片，生产用于研发的 16Gb LPDDR5，没有量产计划。一款采用垂直沟道 4F² 单元、速率 9,600 MT/s 的产品如通过认证，将在三期生产。[^S288]
- **企业级 SSD。** Counterpoint 预计，在控制器合作伙伴和华为的助力下，服务器营收占比将从 2024 年的几乎为零升至 2028 年的约 39%。[^S288]

融资进度已经推迟。长江存储母公司于 8 月 21 日提交申请，拟募资 330 亿元，其中 208 亿元用于产线升级，122 亿元用于研发。[^S287][^S509]路透社 11 月 4 日报道称，由于市场下跌、监管机构放缓芯片企业上市，股票发行已暂缓。申请仍处于问询阶段，上市可能在 2027 年上半年。[^S510]

## HBM：长鑫存储、华为与封装产业链

自 2024 年 12 月以来，美国规则几乎禁止了所有对华 HBM 销售；截至 2026 年底，没有国内厂商证明具备批量供货能力。[^S518][^S287]现有依据由公司声明和未注明来源的报道拼凑而成。

| 企业 | 2026 年 12 月的报道情况 | 可信度 |
|---|---|---|
| 长鑫存储 | 向华为送样基于 G4 的 HBM3；向多家设计公司送样 HBM3E。一则报道称年底前小批量生产，良率 20–30%；另一则称 11 月起量产，良率 40%。实测性能更接近 SK 海力士的 HBM3 | 中；招股书未列出 HBM 项目[^S287][^S530] |
| 长鑫存储上海封装厂 | 投资至少 171 亿元；目标年底建成；约 3 万颗/月 | 中；媒体报道[^S287] |
| 华为 | HiBL 1.0 自 2026 年 3 月起随 Atlas 350 出货，容量 112GB；HiZQ 2.0 定于 2026 年第四季度用于昇腾 950DT，容量 144GB，带宽 4TB/s | 产品已确认；存储器制造商未披露[^S287] |
| 武汉新芯（XMC） | 3,000 片/月的 HBM 产线自 2024 年 2 月起建设。公司于 2026 年 7 月脱离长江存储控制 | 尚未确认投产[^S287] |
| 通富微电 | 据报道有 HBM2 样品，并与长鑫存储合作 | 低；公告文件仅提及 DRAM 和闪存封装[^S287] |

短缺从客户行为中可见一斑。路透社 12 月报道称，华为要求部分客户自带 HBM，并建议部分产品使用较早的 HBM2 或 HBM2E。[^S514]The Information 描述了一种交易：三星和 SK 海力士的 HBM 与廉价处理器连在一起发货，随后在深圳的作坊拆下，以每个堆叠约 4,000 美元的价格转售。[^S650]

原因在于物理和工艺层面。除了优质的 DRAM 裸片，HBM 还需要硅通孔（TSV）、晶圆减薄、堆叠、散热控制、堆叠级测试和客户认证。2025 年 9 月有报道称，长江存储与长鑫存储正在结合各自的键合与 DRAM 技术，但至今未见联合产品。[^S255]尚待生效的美国法律还点名了热压键合机、硅通孔刻蚀与沉积设备以及混合键合机，这些正是该项工作所需的设备。[^S291]按目前的良率，中国晶圆厂在 2028 年之前批量供应 HBM 的可能性不大。

## 其他在华晶圆厂

福建晋华以 25nm 工艺生产定制 DDR4，产能 4 万–5 万片/月，据报道约 90% 供应华为。昇维旭（SwaySure）正在深圳建设一条 28nm DRAM 产线。[^S287]规模最大的几座外资工厂对全球供应更为重要。三星西安厂约占其 NAND 产量的 40%，正在转向 286 层。SK 海力士无锡厂占其 DRAM 产量的 30–40%，大连厂正从 192 层转向 240 层。[^S287]三座工厂都依赖美国的年度设备许可证，这些许可证将于 2026 年 12 月 31 日到期，详见[地缘政治与出口管制](../10-macro-drivers/03-geopolitics-export-controls.md)。

## 出口管制与法律地位

| 公司 | BIS 实体清单 | 五角大楼 1260H 清单 | 第 5949 条采购禁令 |
|---|---|---|---|
| 长鑫存储 | 未列入[^S287] | 2025 年 1 月列入，2026 年 6 月清单中保留，2026 年 12 月 28 日发布的通知将其移出[^S512][^S659] | 点名；2027 年 12 月 23 日生效[^S513] |
| 长江存储 | 2022 年 12 月起列入[^S287] | 在 2026 年 6 月清单中[^S659] | 点名；2027 年 12 月 23 日生效[^S513] |
| 福建晋华 | 2018 年起列入[^S287] | 本章未核查 | 未点名 |
| 昇维旭 | 2024 年 12 月起列入[^S287] | 本章未核查 | 未点名 |

移出 1260H 清单的实际影响小于新闻标题给人的印象。此举发生在 8 月法院作出有利于激光雷达厂商禾赛科技的裁决之后，五角大楼仍可再次将长鑫存储列入清单。[^S512]第 5949 条是另一项独立的法律规定，禁止联邦机构采购含有受限的长鑫存储或长江存储芯片的产品或服务；美国政府于 2026 年 2 月提出了实施该条款的合同规则草案。[^S513]对于同时向五角大楼供货的跨国终端厂商，移出清单确实消除了一个障碍。

真正起约束作用的是设备。TrendForce 援引一家智库的统计称，长鑫存储约有 42 台浸没式光刻机，其中 33 台为 NXT:1980i；长江存储有 7 台 NXT:2050i，其余设备情况不明。9 月有报道称，中国存储厂商持有的 ASML 设备足以支撑三年扩产。中国国家发展改革委于 12 月约见两家公司，核查设备和备件库存。[^S530]已安装的光刻机需要零部件和工程师，因此维护服务禁令会比销售禁令更早产生影响。备件能维持多久，外界尚不得知。

## 国产替代

替代已从模组品牌延伸到合约供货。到 2026 年年中，中国模组厂商已在使用长鑫存储的 24Gb DDR5 裸片，采用长江存储产品的固态硬盘也已进入零售的联想笔记本电脑。[^S191][^S193]此后，据报道惠普、华硕和宏碁已开始少量使用长鑫存储的 DRAM，价格与三星持平。[^S657]没有折扣，说明长鑫存储是在短缺市场中销售，无须以低价换取份额。

合约是更持久的变化。路透社报道称，长鑫存储与腾讯签订了价值超过 200 亿元的协议，与字节跳动签订了为期五年、价值超过 70 亿美元的协议。[^S651][^S631]

产品导入可分为四个层级。第一层是国内消费类设备，在这里价格和供货比全球认证更重要。第二层是中国的企业、云和政府系统，也是目前的主要增长层。第三层是在中国组装的跨国品牌产品，制裁筛查和质保风险是关键考量。第四层是西方超大规模云厂商和受监管的采购，目前仍未开放。

## 竞争影响

对三星、SK 海力士和美光而言，威胁在于 HBM 以下各层产品的销量和价格。NAND 的风险更近。TrendForce 预计，2027 年中国供应商将占全球 NAND 位元产出的近 19%，而该机构已预测当年价格下跌。[^S668][^S419]只要北美买家继续吸收中国客户释放的供应，DRAM 受到的影响就较小。[^S274]

下行周期会放大这一影响。长鑫存储和长江存储有政策目标、新的公开融资渠道和地方政府建厂伙伴，利润率下降时，它们减产的可能性低于竞争对手。大部分调整将由外国供应商承担。

起制衡作用的是客户认证。服务器买家看重错误表现、生命周期支持和供应连续性。企业级 SSD 买家看重耐久度、固件和延迟。美光 12 月披露，公司与中国客户没有战略协议，预计来自中国的营收占比为个位数，因此其直接风险敞口小于韩国供应商。[^S669]

## 技术差距

长鑫存储最重要的差距，是在没有 EUV 的条件下达到良率后的单位良品位元成本。G5 缩小了密度差距，但四重图形化增加了工序、设备时间和工艺波动。[^S507]有分析师估计中国在 DRAM 上落后两到三个节点，美光首席执行官于 12 月认可了这一估计。对 G5 的独立拆解尚未检验这一判断。[^S664]

长江存储的差距在于设备链的韧性。层数增加提高了对刻蚀、沉积、量测和应力控制的要求。据 2025 年的报道，其国产设备试验线朝自主化迈进了一步，但全本土流程的良率尚未得到验证。[^S187]TrendForce 援引 TechNews 的报道补充说，关键图形化工序、Xtacking 所用的 CMOS 晶圆以及任何 DRAM 项目，仍然依赖先进光刻。[^S530]

HBM 是差距最大的领域，工艺原因已如上述。此外还有生态差距。控制器固件、验证设备、模组合作伙伴、失效数据库和现场退回数据都需要多年积累，无法在短期内买到。

## 对半导体设备行业的启示

对外国设备厂商而言，中国晶圆厂既是大市场，也是政策风险。它们还为国内设备厂商提供了最好的练兵场，长江存储三期的目标是以国产设备为主。[^S188]如果维护服务限制生效，采购可能先提前释放，随后停止。对精度要求较低的工序比光刻、高深宽比刻蚀、过程控制和检测更容易本土化。厂商详情见[晶圆厂设备厂商](../07-semicap-ecosystem/01-wafer-fab-equipment-vendors.md)。

## 关键指标看板

| 指标 | 最新读数 | 观察点 |
|---|---|---|
| 长鑫存储 DRAM 营收份额 | 2026 年第三季度 9.1%，此前为 9.5%[^S275] | 恢复增长，还是连续第二个季度下滑 |
| 长鑫存储晶圆产能 | 约 30 万片/月，估计年底接近 35 万片/月[^S657] | 上海厂 2027 年设备搬入与首批晶圆 |
| 长鑫存储 4F² RDIMM | 计划 2026 年底前推出[^S568] | 发布、独立拆解、客户名称 |
| 长鑫存储 HBM3E 良率 | 20–40%，因来源而异[^S287][^S530] | 超过 50%，并有具名加速器客户 |
| 长江存储上市 | 暂缓；可能在 2027 年上半年[^S510] | 审批、定价与资本开支披露 |
| 长江存储三期 | 2026 年底或 2027 年投产[^S287] | DRAM 与 NAND 的比例、国产设备占比 |
| 光刻机维护服务 | 现行规则允许[^S644] | 新法生效后商务部出台的规则 |
| 中国云厂商采购承诺 | 寻求缩减[^S515] | 任何合约修订或降价 |

## 投资争议

看多的理由是规模、现金和政策。长鑫存储和长江存储 2026 年的盈利足以为多座晶圆厂提供资金。国内云厂商出于供应安全的考虑，有理由签订长期合约。两家公司都用较早的光刻设备取得了工艺进展，而五角大楼的移出决定也为外国终端厂商消除了一个障碍。

看空的理由是时机。按价格高点订购的产能将在 2027 年释放，而届时 NAND 合约价预计下跌，DRAM 涨势预计减弱。加速器供应被切断后，中国云需求走弱。新法生效后数月内，设备维护服务就可能受限；长江存储眼下也已错过上市窗口。HBM 仍落后数年。

本数据库的判断是市场分层，且中国厂商的分量不断上升。长鑫存储和长江存储将获得中国 HBM 以外大部分新增 DRAM 和 NAND 需求，首先对全球 NAND 价格形成压力，并主要在下行周期影响 DRAM 价格。能够改变这一判断的证据，是 HBM3E 良率超过 50%，或者长期失去设备维护服务。

## 来源

[^S182]: About CXMT, ChangXin Memory Technologies, Accessed 2026-07-06, no stable page publish date listed, https://www.cxmt.com/en/about.html
[^S183]: Products and Services, ChangXin Memory Technologies, Accessed 2026-07-06, no stable page publish date listed, https://www.cxmt.com/en/product.html
[^S184]: CXMT Announces LPDDR5X Mass Production, ChangXin Memory Technologies, published 2025-10-28, https://www.cxmt.com/en/news/info_19.html
[^S185]: CXMT Debuts Latest DDR5 & LPDDR5X Portfolio at IC China, ChangXin Memory Technologies, published 2025-11-23, https://www.cxmt.com/en/news/info_20.html
[^S187]: China's YMTC moves to break free of U.S. sanctions by building production line with homegrown tools, Tom's Hardware, published 2025-07-21, https://www.tomshardware.com/pc-components/ssds/chinas-ymtc-moves-to-break-free-of-u-s-sanctions-by-building-production-line-with-homegrown-tools-aims-to-capture-15-percent-of-nand-market-by-late-2026
[^S188]: China's premier memory-maker YMTC plans two additional Wuhan fabs using homegrown chipmaking tools, Tom's Hardware, published 2026-05, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/semiconductors/ymtc-planms-two-additional-wuhan-fabs
[^S189]: Chinese SSD maker YMTC lists its first commercial PCIe 5.0 SSD, Tom's Hardware, published 2026-03-08, https://www.tomshardware.com/pc-components/ssds/chinese-ssd-maker-ymtc-lists-first-commercial-pcie-5-0-ssd-as-worldwide-shortage-intensifies-xtacking-4-0-nand-powers-speeds-of-up-to-10-500-mb-s
[^S190]: China's CXMT reportedly delays mass production of DDR5 chips to late 2025, Tom's Hardware, published 2025-07-23, https://www.tomshardware.com/pc-components/dram/chinas-cxmt-reportedly-delays-mass-production-of-ddr5-chips-to-late-2025-state-backed-manufacturer-could-still-be-disruptive-market-force
[^S191]: Chinese memory brands ditch Samsung and Micron for homegrown CXMT and YMTC silicon, Tom's Hardware, published 2026-06, exact day not captured in accessed search result, https://www.tomshardware.com/pc-components/ram/chinese-memory-vendors-snub-industry-giants-in-favor-of-homegrown-ram-chips-samsung-micron-and-sk-hynix-face-a-chinese-supply-chain-revolt
[^S193]: Chinese YMTC SSDs make their way into retail Lenovo laptops, Tom's Hardware, published 2026-07-05, https://www.tomshardware.com/pc-components/ssds/chinese-ymtc-ssds-make-their-way-into-retail-lenovo-laptops-media-outlet-slams-ymtc-pcie-4-0-drive-for-below-average-for-an-ssd-in-an-office-laptop-in-review
[^S255]: YMTC and CXMT team up to accelerate Chinese domestic HBM production, Tom's Hardware, published 2025-09, exact day not captured in accessed search result, https://www.tomshardware.com/pc-components/ram/ymtc-partners-with-cxmt-for-hbm
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S275]: SK hynix gains DRAM share as industry revenue jumps 24.5% to $192.6 billion (reproduces TrendForce ranking table), MLQ.ai, published 2026-12-01, https://mlq.ai/news/sk-hynix-gains-dram-share-as-industry-revenue-jumps-245-to-1926-billion/
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S288]: YMTC Files for Landmark IPO After Climbing to No. 3 in Global NAND Race, With DRAM Next, Counterpoint Research, published 2026-10-13, https://counterpointresearch.com/en/insights/ymtc-files-for-landmark-ipo-after-climbing-to-no-3-in-global-nand-race-with-dram-next
[^S291]: US Senate Passes Tighter Chip Equipment Export Controls on China, The Elec, published 2026-12-22, https://www.thelec.net/news/articleView.html?idxno=16622
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S299]: Micron's Technology Webinar Routes DRAM Scaling to 3D, Futurum Group, published 2026-10-26, https://futurumgroup.com/insights/micron-accelerates-3d-dram-from-a-fifth-consecutive-node-of-process-leadership/
[^S302]: World NAND revenue of the top five listed suppliers rose 25.2% q/q (reproduces Counterpoint bit-shipment and LTA data), Custer Contexo Group, published 2026-12-03, https://custerconsulting.com/world-nand-flash-memory-revenue-of-the-top-five-listed-suppliers-rose-25-2-q-q-to-more-than-us-86-25-billion-in-the-third-quarter-of-2026-with-kioxia-up-40/
[^S419]: NAND Flash Prices Set to Decline in 2027 as Chinese CSP Order Cuts Outweigh North American Demand Growth, TrendForce, published 2026-11-19, https://www.trendforce.com/presscenter/news/20261119-13314.html
[^S507]: CXMT G5 DRAM Enters Mass Production with 50%+ Higher Dies Per Wafer; SAQP Enables 11.95nm Half-Pitch, TrendForce News, published 2026-09-21, https://www.trendforce.com/news/2026/09/21/news-cxmt-g5-dram-enters-mass-production-with-50-higher-dies-per-wafer-saqp-enables-11-95nm-half-pitch/
[^S508]: CXMT Starts LPDDR6 Mass Production at 12,800Mbps; Open to Global Customers as Apple Ties Draw Attention, TrendForce News, published 2026-09-08, https://www.trendforce.com/news/2026/09/08/news-cxmt-starts-lpddr6-mass-production-at-12800mbps-open-to-global-customers-as-apple-ties-draw-attention/
[^S509]: YMTC Eyes Record RMB 33B STAR Market IPO Fundraising; 1Q26 NAND Gross Margin Surges to 78.73%, TrendForce News, published 2026-08-24, https://www.trendforce.com/news/2026/08/24/news-ymtc-eyes-record-rmb-33b-star-market-ipo-fundraising-1q26-nand-gross-margin-surges-to-78-73/
[^S510]: Chinese chipmaker YMTC puts IPO on hold as weaker markets weigh, sources say, Reuters via The Standard, published 2026-11-04, https://www.thestandard.com.hk/finance/article/347524/Chinese-chipmaker-YMTC-puts-IPO-on-hold-as-weaker-markets-weigh-sources-say
[^S512]: US removes ban from China's premiere memory chip maker to allow more DRAM to flow to federal contractors, Tom's Hardware, published 2026-12-28, https://www.tomshardware.com/pc-components/dram/us-removes-ban-from-chinas-premiere-memory-chip-maker-to-allow-more-dram-to-flow-to-federal-contractors-cxmt-removed-from-list-of-barred-chinese-military-companies
[^S513]: Federal Acquisition Regulation: Prohibition on Certain Semiconductor Products and Services (proposed rule, Section 5949), Federal Register, published 2026-02-17, https://www.federalregister.gov/documents/2026/02/17/2026-03065/federal-acquisition-regulation-prohibition-on-certain-semiconductor-products-and-services
[^S514]: China's Huawei asks customers to bring their own HBM memory as Nvidia pauses shipments, Tom's Hardware, published 2026-12-18, https://www.tomshardware.com/tech-industry/semiconductors/chinas-huawei-asks-customers-to-bring-their-own-hbm-memory-as-nvidia-pauses-shipments-targets-2-million-ai-chip-deliveries-but-chinas-homegrown-hbm3e-production-only-enough-for-800-000
[^S515]: Chinese AI hyperscalers seek to reduce memory purchases under long-term commitments, Tom's Hardware, published 2026-12-18, https://www.tomshardware.com/pc-components/dram/chinese-ai-hyperscalers-seek-to-reduce-memory-purchases-under-long-term-commitments-3d-nand-and-dram-demand-sinks-due-to-tight-us-chip-export-restrictions
[^S518]: Foreign-Produced Direct Product Rule Additions, and Refinements to Controls for Advanced Computing and Semiconductor Manufacturing Items (interim final rule), Bureau of Industry and Security, Federal Register, published 2024-12-05, https://www.federalregister.gov/documents/2024/12/05/2024-28270/foreign-produced-direct-product-rule-additions-and-refinements-to-controls-for-advanced-computing
[^S530]: MATCH Act Puts China's DUV Access in Focus: How Well Stocked Are CXMT and YMTC?, TrendForce News, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/deep-dive-match-act-puts-chinas-duv-access-in-focus-how-well-stocked-are-cxmt-and-ymtc/
[^S568]: CXMT president says company's first 4F² DRAM will be a server DDR5 RDIMM due by year-end, Tom's Hardware, published 2026-10-13, https://www.tomshardware.com/pc-components/dram/cxmt-president-says-companys-first-4f2-dram-will-be-a-server-ddr5-rdimm-due-by-year-end-vertical-transistors-cut-each-memory-cells-footprint-by-a-third-on-paper-but-no-speeds-or-capacities-yet
[^S631]: CXMT's 471% STAR Debut Makes It China's Top Listed Firm, TrendForce News, published 2026-07-27, https://www.trendforce.com/news/2026/07/27/news-cxmts-471-star-debut-makes-it-chinas-top-listed-firm-reshaping-global-memory-dynamics/
[^S644]: ASML and EU condemn new US bans on chipmaking equipment for China, Tom's Hardware, published 2026-12-22, https://www.tomshardware.com/tech-industry/semiconductors/asml-and-eu-condemn-new-us-bans-on-chipmaking-equipment-for-china-warn-servicing-curbs-could-worsen-chip-shortages-and-put-ip-at-risk
[^S650]: AI chip smugglers exploit trade control loophole to bring banned HBM from South Korea into China, Tom's Hardware, published 2026-11-03, https://www.tomshardware.com/tech-industry/semiconductors/ai-chip-smugglers-exploit-trade-control-loophole-to-bring-banned-hbm-from-south-korea-into-china-expensive-memory-chips-packaged-with-cheap-unsanctioned-processors-to-become-legal-exports
[^S651]: China's CXMT wins 20 billion yuan memory supply deal with Tencent, sources say, Reuters via The Standard, published 2026-06-29, https://www.thestandard.com.hk/innovation/article/335878/Chinas-CXMT-wins-20-billion-yuan-memory-supply-deal-with-Tencent-sources-say
[^S657]: CXMT Reportedly Eyes Second Beijing 12-inch DRAM Fab; HP, Asus, and Acer Said to Begin Limited Use, TrendForce News, published 2026-08-04, https://www.trendforce.com/news/2026/08/04/news-cxmt-reportedly-eyes-second-beijing-12-inch-dram-fab-hp-asus-and-acer-said-to-begin-limited-use/
[^S659]: Notice of Availability of Designation of Chinese Military Companies, Department of Defense, Federal Register, published 2026-06-10, https://www.federalregister.gov/documents/2026/06/10/2026-11571/notice-of-availability-of-designation-of-chinese-military-companies
[^S664]: Micron Echoes Analyst's View of 2–3-Node DRAM Lead Over China; Construction to Near Half of FY27 CapEx, TrendForce News, published 2026-12-02, https://www.trendforce.com/news/2026/12/02/news-micron-claims-2-3-node-dram-and-nand-lead-over-chinese-rivals-construction-to-near-half-of-fy27-capex/
[^S668]: NAND Flash Supply Growth to Outpace Demand in 2027, Easing Supply Constraints in 2H27, TrendForce, published 2026-07-21, https://www.trendforce.com/presscenter/news/20260721-13148.html
[^S669]: Micron says it holds zero strategic agreements with Chinese firms, Tom's Hardware, published 2026-12-21, https://www.tomshardware.com/tech-industry/semiconductors/micron-says-it-holds-zero-strategic-agreements-with-chinese-firms-company-says-china-expected-to-account-for-less-than-10-percent-of-2027-revenue
