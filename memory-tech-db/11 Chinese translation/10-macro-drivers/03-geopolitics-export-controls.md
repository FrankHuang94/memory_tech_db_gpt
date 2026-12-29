# 地缘政治与出口管制：存储器成为战略瓶颈环节

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../10-macro-drivers/03-geopolitics-export-controls.md)

存储器本身就是受管制的技术。美国规则限制对华销售高带宽内存（HBM）、限制制造先进 DRAM 和 NAND 的设备，也限制对外资在华晶圆厂的维护服务。内存带宽还是决定一款 AI 芯片能否出口的参数之一。美国国会于 2026 年 12 月通过了迄今范围最广的一揽子法案，中国威胁采取反制措施，而维持韩国在华晶圆厂设备供应的许可证将于年底到期。

## 核心要点

- 截至 2026 年 12 月 28 日，《出口管制现代化法案》（Export Controls Modernization Act，S. 6088）已获国会通过，但尚未成为法律。特朗普总统表示既不签署也不否决，预计该法案将在 2027 年 1 月 1 日前后成为法律。[^S290][^S649]
- 其中的 MATCH 法案部分给盟国约 150 天时间，在浸没式光刻机、热压键合机与混合键合机以及硅通孔（TSV）设备方面与美国管制保持一致，并把范围延伸到已安装设备的维护服务。总部设在中国以外的公司所拥有的现有晶圆厂，不受这些全境管制约束。[^S291][^S289]
- 豁免不能取代许可证。三星和 SK 海力士在西安、无锡和大连的年度批准将于 2026 年 12 月 31 日到期，截至 12 月 28 日尚无 2027 年续期的报道。[^S623][^S291]
- 目前没有专门针对存储芯片的 232 条款关税。2026 年 1 月的关税只覆盖少数几类先进处理器，范围更广的第二阶段尚未公告。[^S517][^S647]
- 中国确有筹码，但大多处于暂停状态。贸易休战延续至 2027 年 7 月 10 日，其范围最广的稀土规则因此继续暂停；但路透社称，法案通过两天后，中国政府正在权衡全面禁止稀土出口。[^S641][^S640]
- 首批商业影响已经显现：中国云厂商削减了存储器订单，Solidigm 放弃了 450 亿美元的纽约州 NAND 项目，英伟达（NVIDIA）停止向中国出货数款已获许可的芯片。[^S419][^S643][^S642]

```mermaid
flowchart TD
    US["美国管制<br/>HBM、芯片、设备、远程访问"] --> HBM["禁止对华销售 HBM"]
    US --> Tools["设备销售与维护服务"]
    US --> Compute["AI 芯片与租用算力"]
    Tools --> KR["韩国在华晶圆厂<br/>年度许可证"]
    Tools --> CN["长鑫存储、长江存储<br/>及其他中资晶圆厂"]
    HBM --> Dom["国产 HBM 研发<br/>与走私"]
    Compute --> Orders["中国云厂商削减<br/>DRAM 与 SSD 订单"]
    Orders --> Price["NAND 价格下行"]
    KR --> Supply["全球 NAND 与 DRAM<br/>供应风险"]
    China["中国的应对"] --> Min["稀土、镓、锗、锑"]
    China --> Local["对美光的限制<br/>与技术出口规则"]
    Min --> Global["全球设备厂商与材料供应"]
```

## 管制逻辑

美国政策瞄准的是中国最难替代的投入品。2024 年 12 月的规则将约 140 家公司列入实体清单，并首次限制 HBM。[^S186]HBM 的判定标准是技术性的。出口管制分类编号（ECCN）3A090.c 涵盖内存带宽密度超过每平方毫米 2 GB/s 的任何堆叠；美国商务部工业与安全局（BIS）称，当时在产的所有 HBM 堆叠都超过这一数值。对于低于每平方毫米 3.3 GB/s 的产品，另有一项范围很窄的许可例外，适用于直接发货至封装厂的合格供应商。[^S518]

该规则不包括以处理功能为主的合封器件。[^S518]这一排除条款已成为漏洞。The Information 描述了一名经销商的做法：把三星和 SK 海力士的 HBM 与廉价处理器连在一起发货，随后在深圳拆下堆叠，以每个约 4,000 美元的价格转售。[^S650]

内存带宽也用于对处理器分类。自 2026 年 1 月起，如总处理性能低于 21,000 且 DRAM 总带宽低于 6,500 GB/s，BIS 对 H200 级芯片的对华出口实行逐案审查。[^S648]新法案采用类似阈值，区分不得发放对华许可证的“受限”（restricted）芯片，以及在通知国会后可发放许可证的“涵盖”（covered）芯片。[^S291][^S290]因此，处理器设计公司可以通过改变内存配置，使产品从一个法律类别转入另一个类别。

## 主要措施的状态（2026 年 12 月 28 日）

| 措施 | 法律状态 | 对存储器的意义 |
|---|---|---|
| HBM 出口管制（ECCN 3A090.c） | 有效；自 2024 年 12 月 31 日起须合规[^S518] | 禁止几乎所有对华 HBM 销售 |
| 三星和 SK 海力士在华工厂的经验证最终用户（VEU）资格 | 已撤销，2025 年 12 月 31 日生效[^S658] | 改为年度许可证 |
| 2026 年度设备许可证 | 有效期至 2026 年 12 月 31 日；尚无 2027 年续期报道[^S265][^S623] | 西安 NAND、无锡 DRAM、大连 NAND |
| H200 级芯片许可政策 | 自 2026 年 1 月 15 日起生效[^S648] | 间接带来 HBM3E 需求；出货已停止 |
| 远程访问与代工规则 | 临时最终规则，自 2026 年 11 月 19 日起生效[^S516] | 削减中国 AI 产能及其存储器订单 |
| 关联方规则（50% 规则） | 依规则暂停至 2027 年 1 月 10 日；预计延续至 2027 年 7 月的休战会将暂停期延长，尚未见正式公告[^S645][^S641] | 将覆盖清单所列企业的子公司 |
| 《出口管制现代化法案》 | 国会已通过；截至 12 月 28 日尚未成为法律；预计在 2027 年 1 月 1 日前后[^S290][^S649] | 设备、维护服务、HBM 键合机、芯片许可 |
| 232 条款半导体关税 | 自 2026 年 1 月 15 日起对少数先进芯片征收 25%；第二阶段尚未公告[^S517] | 没有专门针对存储器的关税 |
| 1260H 清单（中国军事企业清单） | 长鑫存储（CXMT）于 2026 年 12 月 28 日移出；长江存储（YMTC）在 2026 年 6 月清单中[^S512][^S659] | 仅涉及五角大楼采购 |
| 第 5949 条采购禁令 | 2027 年 12 月 23 日生效；实施规则于 2026 年 2 月提出[^S513] | 点名长鑫存储和长江存储 |

## 《出口管制现代化法案》

参议院于 12 月 20 日以一致同意方式通过该法案，众议院于 12 月 21 日以 331 比 0 通过。法案合并了 AI OVERWATCH 法案、《芯片安全法案》（Chip Security Act）和 MATCH 法案。[^S289]特朗普 12 月 24 日表示将签署，12 月 27 日又表示不签署，但会让其成为法律。[^S290]据报道，生效日期为 2027 年 1 月 1 日。[^S649]在得到确认之前，下列各项条款均应视为待定。

| 条款 | 内容 | 自颁布起的期限 |
|---|---|---|
| MATCH 法案设备管制 | 对关键瓶颈设备实行覆盖目标国全境的管制：浸没式深紫外光刻（DUV）、热压键合机、硅通孔刻蚀与沉积、混合键合。低温刻蚀、钴沉积和静电卡盘被列为可能管制的对象[^S291] | 150 天内 |
| 维护服务 | 维修、软件更新、远程支持、培训和工艺调试均须取得许可证[^S291] | 同上 |
| 域外管辖后备机制 | 如盟国拖延构成安全风险，商务部必须适用美国管辖权；相关条款五年后失效[^S289] | 评估之后 |
| 芯片许可 | “受限”芯片不发放许可证；其他芯片对中国和澳门的销量不得超过美国销量的 50%[^S289][^S291] | 不适用 |
| 远程访问 | 对美国管辖芯片适用的许可规则，范围比 11 月规则更广[^S289] | 60 天 |
| 处罚 | 民事罚款上限由每次违规 30 万美元提高至 120 万美元；特定违规的追诉时效为十年[^S289] | 颁布时 |

对存储器而言，有三点最为重要。第一，热压键合机和混合键合机被点名，中国的 HBM 研发成为直接目标，韩美半导体和韩华 Semitech 等韩国供应商也进入盟国协调程序。[^S291]第二，维护服务受到管制，不仅新晶圆厂，长鑫存储和长江存储的已装机产能也受到威胁。第三，现有晶圆厂豁免涵盖出口、再出口、境内转移和维护服务，但只适用于已经存在且继续由合格所有者持有的设施。[^S623][^S291]

## 远程访问与代工规则

BIS 在 11 月改变了需求端。按照 11 月 19 日的临时最终规则，位于任何地点的数据中心，如向总部设在中国或其他所列国家的公司提供总计超过 1,200 万单位的总处理性能，须取得许可证。该规则还把许可要求扩大到运往印度尼西亚、马来西亚、新加坡、泰国和巴西的先进芯片，但对总部设在美国的公司予以宽免。规则同时收窄了代工厂和封装厂证明中国设计不受规则约束的途径。[^S516]

几周之内，存储器市场就受到影响。据报道，台积电和三星代工业务暂停了为中国设计公司在 16/14nm 及以下节点的相关晶圆投片和出货。[^S515]英伟达于 11 月停止 H200 出货，12 月又停止了至少四款可合法销售的型号：L20、RTX Pro 5000、RTX Pro 5500 和 RTX Pro 6000D。[^S515][^S642]随着可获得的加速器减少，中国云厂商对 DRAM 和闪存的需求也随之下降。TrendForce 将 GPU 短缺列为企业级 SSD 订单削减的主要原因之一，正是这些削减使其 NAND 预测转为负值。[^S419]该机构还将 2027 年 AI 服务器增速预测下调至 28–29%，并点名远程访问规则是原因之一。[^S296]

由此可见，出口管制不仅改变供应流向，也开始减少存储器需求。三星、SK 海力士、长鑫存储和长江存储受到的冲击大于美光，因为美光与中国客户没有战略协议。[^S669]

## 韩国企业在华晶圆厂

三星约 40% 的 NAND 在西安生产。SK 海力士 30–40% 的 DRAM 在无锡生产，在大连的 NAND 产能约为 10 万片/月。[^S287]两家公司此前持有无期限授权，直至 BIS 将其撤销，2025 年 12 月 31 日生效。[^S658]此后改为 2026 年的一年期许可证，附有数量限制和年度设备计划要求。[^S265][^S623]

BIS 在撤销原有资格时表示，将为维持工厂运转所需的设备发放许可证，但无意批准扩大产能或技术升级。[^S291]尽管如此，两家公司都在升级。三星正把西安厂部分产能转向 286 层 NAND，从 2026 年 12 月的 5,000 片/月增至 2027 年 12 月的 4 万片/月。SK 海力士正把大连厂转向 240 层，这是其在当地获准生产的最高层数。[^S287]三星称其做法符合美国规定。[^S287]

| 2027 年许可证的结果 | 可能性判断 | 对存储器的影响 |
|---|---|---|
| 按 2026 年条款续期，可能延迟 | 可能性最大 | 变化不大；升级计划仍有争议 |
| 仅为维持运转而续期 | 有可能 | 西安 V9 转换放缓；NAND 位元增长略有下降 |
| 中断数周或更久 | 可能性低，影响大 | 规模居前的两家 NAND 厂商产出面临风险；在疲弱年份支撑 NAND 价格 |

可能性一栏为本数据库的判断。Solidigm 一事表明，这一问题与对美投资相互关联。由于大连厂新增设备的许可证未获批准，SK 海力士的美国子公司于 12 月 3 日放弃了纽约州一处场址的选择权，原计划投资 450 亿美元建设两座 NAND 晶圆厂。NAND 市场走软也是所列原因之一。[^S643]

## 关税与产业政策

2026 年 1 月 14 日的 232 条款公告规定，自 1 月 15 日起对特定先进计算芯片及衍生产品征收 25% 的关税，用于美国数据中心、研究、维修及其他若干用途的芯片除外。[^S517]公告还提到第二阶段，即范围更广的“大幅”关税，并为投资美国生产的公司配套抵减计划。9 月，美国商务部长霍华德·卢特尼克（Howard Lutnick）表示，将对不在美国建厂的企业征收定向关税；据报道，官员们正在考虑把笔记本电脑、游戏主机和服务器纳入其中。[^S647]截至 12 月 28 日，《联邦公报》索引中未见第二份公告。

存储器容易受到影响，因为美国本土的晶圆产量很小。SK 海力士的印第安纳工厂将用韩国生产的晶圆封装 HBM，三星的泰勒厂则是逻辑代工厂。[^S647]韩国得到承诺，其待遇将“不低于”（no less favorable）芯片贸易规模相当的经济体。[^S647]美光相对受益，其爱达荷州、纽约州和弗吉尼亚州项目可获得最高 64 亿美元拨款和 35% 的投资税收抵免。[^S272]SK 海力士的印第安纳项目可获得最高 4.58 亿美元拨款和 5.7 亿美元贷款。[^S273]

美国政府还入股了芯片公司。卢特尼克于 2025 年 8 月证实，政府正寻求取得英特尔 10% 的无投票权股份；路透社报道称，他正在探讨对包括三星和美光在内的其他拨款获得者采取类似做法。[^S660]就本章查阅的内容而言，美光 2026 年 12 月的申报文件和 SK 海力士的注册文件均未提到政府持股。美光则披露，其拨款协议限制股票回购。[^S272]

## 中国的国产替代

管制为长鑫存储和长江存储创造了受保护的市场，短缺时期的价格则为它们的扩张提供了资金。2026 年第三季度，长鑫存储占全球 DRAM 营收的 9.1%，长江存储的 NAND 位元出货量位居第三。[^S275][^S302]长鑫存储不在实体清单上，五角大楼也于 12 月 28 日将其移出 1260H 清单。[^S512]长江存储仍在实体清单上。[^S287]长江存储一直在用国产设备试产，并计划在第三座晶圆厂以国产设备为主。[^S187][^S188]

两种影响方向相反。光刻和维护服务条款威胁其增长速度，中国存储厂商已为此囤积光刻机。[^S530]而韩国企业的许可证一旦中断，国内份额就会转向它们。包括 HBM 研发在内的厂商详情，见[中国存储厂商](../06-competitive-landscape/05-chinese-vendors-cxmt-yangtze.md)。

## 材料反制

中国的筹码在于材料和市场准入。2026 年底的情况如下。

- **稀土。** 17 种元素中有七种须取得许可证。2025 年 10 月公布的规则原本将覆盖中国稀土成分按价值计低至 0.1% 的外国制造商品，包括芯片制造设备。这些规则目前暂停实施。[^S640]
- **镓、锗和锑。** 中国政府于 2024 年 12 月禁止对美国出口。[^S266]根据休战安排，中国同意为美国最终用户发放通用许可证。[^S641]
- **威胁。** 路透社 12 月 23 日报道称，中国政府正在考虑限制措施，最严可至全面禁止，并考虑管制含有中国稀土的外国制造设备。中国政府还警告欧洲设备厂商，遵守美国规则将承担后果。当时尚未作出决定。[^S640]
- **休战。** 同日，美国政府宣布休战延长六个月，至 2027 年 7 月 10 日。[^S641]
- **技术出口。** 中国的一份目录草案将新增 40 项限制类技术，据报道包括部分存储芯片设计。[^S287]
- **市场准入。** 自 2023 年 5 月起，中国关键基础设施的运营者不得采购美光产品。[^S272]

有一起争端可以说明此类措施如何扩散。荷兰政府于 2025 年 9 月介入安世半导体（Nexperia）后，中国限制其中国业务的出口，随后又允许豁免。该公司此后在运营上一分为二，荷兰和中国的法院作出了相互冲突的裁定。[^S646]安世半导体不生产 DRAM 或 NAND。此案的意义在于，它为外资在华工厂提供了先例。

氦气是另一项供应冲击，但成因不同。战争破坏和霍尔木兹海峡周边的航运中断，使全球约三分之一的产量自 2026 年 3 月起停供。韩国此前一年约三分之二的氦气购自卡塔尔。[^S223]在本章查阅的资料中，没有存储厂商报告因此损失产量。

## 盟国的瓶颈环节

```mermaid
flowchart LR
    US["美国"] -->|"成为法律后 150 天倒计时"| NL["荷兰<br/>ASML 浸没式 DUV"]
    US -->|"成为法律后 150 天倒计时"| JP["日本<br/>刻蚀、沉积、涂胶设备"]
    US -->|"可能纳入"| KR["韩国<br/>HBM 键合机"]
    US -->|"年度许可证"| KF["三星与 SK 海力士<br/>在华晶圆厂"]
    China["中国"] -->|"稀土与市场威胁"| NL
    China -->|"稀土与市场威胁"| JP
    China -->|"警告设备厂商"| EU["欧洲供应商"]
    NL --> CNF["中资晶圆厂"]
    JP --> CNF
    KR --> CNF
```

**荷兰与欧盟。** 荷兰首相罗布·耶滕（Rob Jetten）称该法案是一项“非常非常糟糕的法案”（bad, bad bill）。欧盟委员会反对其域外效力。[^S640][^S644]ASML 出口 NXT:1970i 及更新的光刻机须取得荷兰许可证，较早的浸没式机型一般无须许可证即可出货。ASML 警告称，维护服务限制可能危及其知识产权，并加快中国替代产品的发展。该公司维持 2027 年将浸没式产能提高 30% 的计划。[^S644]

**日本。** 日本经济产业大臣就出口决定的国家自主权表达了关切。[^S640]

**韩国。** 韩国产业通商部于 12 月 22 日与芯片厂商开会评估影响，并审视《瓦森纳安排》下范围更广的出口管制。[^S661]韩国的处境最为复杂。其芯片厂商获得豁免，键合机厂商面临新的限制，材料供应商则可能失去中国客户。[^S623]

各方利益只有部分重合。鉴于各方已公开表示反对，与在 150 天内顺利协调一致相比，美国启用后备机制的可能性更值得重视。

## 市场影响

第一项影响是市场割裂。同一颗 DRAM 芯片，中国云厂商可以接受，跨国 PC 厂商有所顾虑，而美国政府机构在 2027 年 12 月之后则不能使用。第二项影响是产地溢价，因为位于美国、韩国、日本、台湾和新加坡的产能可避开许可证风险。第三项影响是中国需求走弱，NAND 首当其冲。

第四项影响是适应。2026 年发表的学术研究认为，管制提高了中国的研发成本，同时也促进了自力更生和开源 AI 模型。[^S267][^S268]商业证据与这两种观点都相符：在中国 AI 公司缺少 HBM 的同一年，中国存储厂商实现了创纪录的利润。[^S287][^S514]

## 管制能做到什么，不能做到什么

管制对集中度高、学习曲线长的投入最为有效：HBM 级堆叠、浸没式光刻、高深宽比刻蚀和过程控制。对 DDR5、LPDDR5X 和客户端 SSD 则效果较差，中国已能批量生产这些产品。

维护服务是尚未动用过的最强手段。晶圆厂可以囤积光刻机，却难以囤积现场工程师。它也是最可能招致报复、并催生中国本土维护服务业的手段。

管制的持久性也在变化。据报道，该法案限制政府在至少 18 个月内放松管制的能力。[^S649]这使政策迅速逆转的可能性下降，长期对抗的可能性上升。

## 对存储厂商的影响

- **三星**的单项风险敞口最大，来自西安厂，此外还有据报道客户希望缩减的中国云厂商合约。其代工业务也暂停了部分中国先进节点订单。[^S515]
- **SK 海力士**在中国有 DRAM 和 NAND 业务敞口，其美国子公司失去了纽约州项目。HBM 业务受影响不大，因为中国市场此前已对其关闭。
- **美光**在中国的潜在损失最小，而与美国晶圆挂钩的关税将使其受益最大。
- **铠侠和闪迪**受中国订单削减和长江存储增长带来的 NAND 价格影响。
- **长鑫存储和长江存储**保有受保护的国内市场，同时面临最大的设备风险。

## 关键指标观察清单

| 日期或触发事件 | 关注内容 | 意义 |
|---|---|---|
| 2026 年 12 月 31 日 | 西安、无锡和大连的 2027 年许可证 | 一旦中断，将是 NAND 近期最大的供应风险 |
| 2027 年 1 月 1 日前后 | S. 6088 成为法律的确认消息 | 启动 60 天和 150 天的期限 |
| 2027 年 1 月 10 日 | 关联方规则暂停期的正式延长 | 若未延长，管制将扩大到清单所列公司的子公司 |
| 2027 年 3 月初 | 商务部依据该法案制定的远程访问规则 | 决定有多少中国需求永久流失 |
| 2027 年 5 月底至 6 月初 | 盟国协调一致情况的评估 | 触发对设备和维护服务的域外管制 |
| 2027 年 7 月 10 日 | 休战到期 | 稀土规则可能恢复 |
| 任何时间 | 232 条款第二阶段公告 | 可能成为首个点名存储器或服务器的关税 |
| 2027 年 12 月 23 日 | 第 5949 条生效 | 联邦供应链对长鑫存储和长江存储的产品关闭 |

取决于颁布时间的各个日期，均假定该法案于 2027 年 1 月 1 日成为法律。

基准情景是可控的升级：韩国企业的许可证以更严格的条件续期，盟国只在部分领域协调一致，中国政府在休战维持期间以定向措施回应。中资晶圆厂将依靠囤积的设备在 2027 年全年维持运转，存储器价格主要通过中国需求走弱感受到管制的影响。对现有龙头厂商而言，乐观情景是严格的维护服务限制与韩国晶圆厂豁免同时出现，这将在 NAND 供给增长成为行业主要问题之际，放慢长江存储和长鑫存储的步伐。悲观情景是许可证中断或稀土禁令扰乱全球设备和材料供应，而客户此时已在削减订单。

## 来源

[^S186]: US expands list of Chinese technology companies under export controls, Associated Press, published 2024-12-03, https://apnews.com/article/8f8ab1ab49b5bb57e5a290a3937fa939
[^S187]: China's YMTC moves to break free of U.S. sanctions by building production line with homegrown tools, Tom's Hardware, published 2025-07-21, https://www.tomshardware.com/pc-components/ssds/chinas-ymtc-moves-to-break-free-of-u-s-sanctions-by-building-production-line-with-homegrown-tools-aims-to-capture-15-percent-of-nand-market-by-late-2026
[^S188]: China's premier memory-maker YMTC plans two additional Wuhan fabs using homegrown chipmaking tools, Tom's Hardware, published 2026-05, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/semiconductors/ymtc-planms-two-additional-wuhan-fabs
[^S223]: Air Liquide opens Taiwan factory as helium shortage tightens around chip makers, Tom's Hardware, published 2026-04, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/semiconductors/air-liquide-opens-taiwan-factory-as-helium-shortage-tightens-around-chip-makers
[^S265]: U.S. grants Samsung and SK hynix 2026 licenses for chipmaking tool shipments to China, Tom's Hardware, published 2025-12-30, https://www.tomshardware.com/tech-industry/us-grants-samsung-and-sk-hynix-2026-licenses-for-chipmaking-tool-shipments-to-china
[^S266]: China bans exports to US of gallium, germanium, antimony in response to chip sanctions, Associated Press, published 2024-12-03, https://apnews.com/article/6b4216551e200fb719caa6a6cc67e2a4
[^S267]: Strategic Stalemates: The Paradox of Export Controls in the U.S.-China AI Race, arXiv, published 2026-05-22, https://arxiv.org/abs/2605.23475
[^S268]: U.S. Policies Unintentionally Accelerated China's Open AI Ecosystems, arXiv, published 2026-06-14, https://arxiv.org/abs/2606.15999
[^S272]: Micron Technology Form 10-Q for the quarter ended December 3, 2026, U.S. SEC, dated 2026-12-17, https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000044/mu-20261203.htm
[^S273]: SK hynix draft registration statement (Form DRS/A), U.S. SEC, submitted 2026-06-11, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526266801/filename1.htm
[^S275]: SK hynix gains DRAM share as industry revenue jumps 24.5% to $192.6 billion (reproduces TrendForce ranking table), MLQ.ai, published 2026-12-01, https://mlq.ai/news/sk-hynix-gains-dram-share-as-industry-revenue-jumps-245-to-1926-billion/
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S289]: The Export Controls Modernization Act Passes Congress, Baker McKenzie, published 2026-12-24, https://sanctionsnews.bakermckenzie.com/the-export-controls-modernization-act-passes-congress-tighter-ai-chip-controls-chip-security-requirements-and-more/
[^S290]: Trump says he won't sign chip export control bill but will let it become law, ABC News, published 2026-12-28, https://abcnews.com/Politics/trump-sign-chip-export-control-bill-become-law/story?id=139199507
[^S291]: US Senate Passes Tighter Chip Equipment Export Controls on China, The Elec, published 2026-12-22, https://www.thelec.net/news/articleView.html?idxno=16622
[^S296]: 2027 AI Server Shipment Growth Forecast Cut to 28–29%, TrendForce, published 2026-12-23, https://www.trendforce.com/presscenter/news/20261223-13370.html
[^S302]: World NAND revenue of the top five listed suppliers rose 25.2% q/q (reproduces Counterpoint bit-shipment and LTA data), Custer Contexo Group, published 2026-12-03, https://custerconsulting.com/world-nand-flash-memory-revenue-of-the-top-five-listed-suppliers-rose-25-2-q-q-to-more-than-us-86-25-billion-in-the-third-quarter-of-2026-with-kioxia-up-40/
[^S419]: NAND Flash Prices Set to Decline in 2027 as Chinese CSP Order Cuts Outweigh North American Demand Growth, TrendForce, published 2026-11-19, https://www.trendforce.com/presscenter/news/20261119-13314.html
[^S512]: US removes ban from China's premiere memory chip maker to allow more DRAM to flow to federal contractors, Tom's Hardware, published 2026-12-28, https://www.tomshardware.com/pc-components/dram/us-removes-ban-from-chinas-premiere-memory-chip-maker-to-allow-more-dram-to-flow-to-federal-contractors-cxmt-removed-from-list-of-barred-chinese-military-companies
[^S513]: Federal Acquisition Regulation: Prohibition on Certain Semiconductor Products and Services (proposed rule, Section 5949), Federal Register, published 2026-02-17, https://www.federalregister.gov/documents/2026/02/17/2026-03065/federal-acquisition-regulation-prohibition-on-certain-semiconductor-products-and-services
[^S514]: China's Huawei asks customers to bring their own HBM memory as Nvidia pauses shipments, Tom's Hardware, published 2026-12-18, https://www.tomshardware.com/tech-industry/semiconductors/chinas-huawei-asks-customers-to-bring-their-own-hbm-memory-as-nvidia-pauses-shipments-targets-2-million-ai-chip-deliveries-but-chinas-homegrown-hbm3e-production-only-enough-for-800-000
[^S515]: Chinese AI hyperscalers seek to reduce memory purchases under long-term commitments, Tom's Hardware, published 2026-12-18, https://www.tomshardware.com/pc-components/dram/chinese-ai-hyperscalers-seek-to-reduce-memory-purchases-under-long-term-commitments-3d-nand-and-dram-demand-sinks-due-to-tight-us-chip-export-restrictions
[^S516]: Addressing Remote Access to Advanced Semiconductors (interim final rule), Bureau of Industry and Security, Federal Register, published 2026-11-19, https://www.federalregister.gov/documents/2026/11/19/2026-23529/addressing-remote-access-to-advanced-semiconductors
[^S517]: Adjusting Imports of Semiconductors, Semiconductor Manufacturing Equipment, and Their Derivative Products Into the United States (proclamation), Federal Register, published 2026-01-20, https://www.federalregister.gov/documents/2026/01/20/2026-01052/adjusting-imports-of-semiconductors-semiconductor-manufacturing-equipment-and-their-derivative
[^S518]: Foreign-Produced Direct Product Rule Additions, and Refinements to Controls for Advanced Computing and Semiconductor Manufacturing Items (interim final rule), Bureau of Industry and Security, Federal Register, published 2024-12-05, https://www.federalregister.gov/documents/2024/12/05/2024-28270/foreign-produced-direct-product-rule-additions-and-refinements-to-controls-for-advanced-computing
[^S530]: MATCH Act Puts China's DUV Access in Focus: How Well Stocked Are CXMT and YMTC?, TrendForce News, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/deep-dive-match-act-puts-chinas-duv-access-in-focus-how-well-stocked-are-cxmt-and-ymtc/
[^S623]: Samsung, SK hynix face tougher fight to sustain China operations, The Korea Times, published 2026-12-22, https://www.koreatimes.co.kr/business/tech-science/20261222/samsung-sk-hynix-face-tougher-fight-to-sustain-china-operations
[^S640]: China weighs broader rare earth export curbs in showdown over US chip bill, sources say, Reuters via American Journal of Transportation, published 2026-12-23, https://www.ajot.com/news/exclusive-china-weighs-broader-rare-earth-export-curbs-in-showdown-over-us-chip-bill-sources-say
[^S641]: US-China trade truce extension dispels fears of rare earth ban, Asia Times, published 2026-12-24, https://asiatimes.com/2026/12/us-china-trade-truce-extension-dispels-fears-of-rare-earth-ban/
[^S642]: Nvidia halts shipments of 4 AI chip models to China amid US export scrutiny: sources, South China Morning Post, published 2026-12-15, https://scmp.com/tech/tech-war/article/3378176/nvidia-halts-shipments-four-ai-chip-models-china-amid-us-export-scrutiny-sources
[^S643]: Solidigm has scrapped its $45 billion NAND plant in New York, TechSpot, published 2026-12-07, https://www.techspot.com/news/114852-sk-hynix-solidigm-scraps-45-billion-new-york.html
[^S644]: ASML and EU condemn new US bans on chipmaking equipment for China, Tom's Hardware, published 2026-12-22, https://www.tomshardware.com/tech-industry/semiconductors/asml-and-eu-condemn-new-us-bans-on-chipmaking-equipment-for-china-warn-servicing-curbs-could-worsen-chip-shortages-and-put-ip-at-risk
[^S645]: BIS Extends Suspension of the "Affiliates Rule" Through January 10, 2027, Baker McKenzie, published 2026-11-05, https://sanctionsnews.bakermckenzie.com/bis-extends-suspension-of-the-affiliates-rule-through-january-10-2027/
[^S646]: New Dutch court orders in the Nexperia dispute, Squire Patton Boggs, published 2026-11, exact day not listed, https://www.squirepattonboggs.com/insights/publications/new-dutch-court-orders-in-the-nexperia-dispute/
[^S647]: "Build in America or pay," Lutnick warns chipmakers again, Aju Press, published 2026-09-03, https://www.ajupress.com/view/20260903090448069
[^S648]: Revision to License Review Policy for Advanced Computing Commodities (final rule), Bureau of Industry and Security, Federal Register, published 2026-01-15, https://www.federalregister.gov/documents/2026/01/15/2026-00789/revision-to-license-review-policy-for-advanced-computing-commodities
[^S649]: Donald Trump says he won't sign or veto new AI chip restrictions on China, but it's set to become law anyway, Tom's Hardware, published 2026-12-28, https://www.tomshardware.com/tech-industry/artificial-intelligence/donald-trump-says-he-wont-sign-or-veto-new-ai-chip-restrictions-on-china-but-its-set-to-become-law-anyway-bundled-ai-legislation-will-pass-in-2027-with-veto-proof-majority
[^S650]: AI chip smugglers exploit trade control loophole to bring banned HBM from South Korea into China, Tom's Hardware, published 2026-11-03, https://www.tomshardware.com/tech-industry/semiconductors/ai-chip-smugglers-exploit-trade-control-loophole-to-bring-banned-hbm-from-south-korea-into-china-expensive-memory-chips-packaged-with-cheap-unsanctioned-processors-to-become-legal-exports
[^S658]: Revocation of Validated End-User Authorizations in the People's Republic of China, Bureau of Industry and Security, Federal Register, published 2025-09-02, https://www.federalregister.gov/documents/2025/09/02/2025-16735/revocation-of-validated-end-user-authorizations-in-the-peoples-republic-of-china
[^S659]: Notice of Availability of Designation of Chinese Military Companies, Department of Defense, Federal Register, published 2026-06-10, https://www.federalregister.gov/documents/2026/06/10/2026-11571/notice-of-availability-of-designation-of-chinese-military-companies
[^S660]: U.S. Reportedly Mulls Stakes in CHIPS Act Recipients after Intel, Raising Risks for TSMC, Samsung, TrendForce News, published 2025-08-20, https://www.trendforce.com/news/2025/08/20/news-u-s-reportedly-mulls-stakes-in-chips-act-recipients-after-intel-raising-risks-for-tsmc-samsung/
[^S661]: S. Korea, chipmakers weigh response to US export curbs, Aju Press, published 2026-12-22, https://www.ajupress.com/view/20261222145941566
[^S669]: Micron says it holds zero strategic agreements with Chinese firms, Tom's Hardware, published 2026-12-21, https://www.tomshardware.com/tech-industry/semiconductors/micron-says-it-holds-zero-strategic-agreements-with-chinese-firms-company-says-china-expected-to-account-for-less-than-10-percent-of-2027-revenue
