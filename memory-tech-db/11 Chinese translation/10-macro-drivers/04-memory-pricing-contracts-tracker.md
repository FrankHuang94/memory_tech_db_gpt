# 存储器价格与合约跟踪：合约价、现货价、HBM 每 Gb 单价与长期协议

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../10-macro-drivers/04-memory-pricing-contracts-tracker.md)

本章是[供需周期](02-supply-demand-cycle.md)的数据配套，记录存储器逐季价格、2026 年 12 月现货市场发出的信号、新型多年期协议的结构，以及哪些指标应会领先于下一次转折。除另有说明外，合约价数据均来自 TrendForce 发布的资料。TrendForce 公布的是区间，通常为季度开始前或季度中发布的预测，只对部分季度确认实际结果，因此表格将两者分开列示。

## 核心要点

- 至少自 2025 年第三季度以来，常规 DRAM 合约价每个季度都在上涨。涨幅最大的是 2026 年第一季度，达 93–98%；此后涨势放缓，2026 年第四季度预计为 10–15%。[^S312][^S274]
- NAND 率先转向。TrendForce 将 2026 年第四季度 NAND 合约价预测从 +15–20% 下调至 +8–13%，并预计 2027 年第一季度下跌 0–5%，第二季度起 NAND 各品类全面下跌。[^S310][^S419]
- 现货价已经破位下跌。512Gb TLC 晶圆从 22 美元的高点跌至 2026 年 12 月 21 日的 9.236 美元，低于一年前 13.055 美元的水平；DDR5 16Gb 芯片在 12 月前三周下跌 16%。[^S292][^S502]
- 近一半的 DRAM 采购量受设有价格上限的长期协议（LTA）约束，这在当前减缓合约价上涨，日后也应能减缓下跌。[^S274]
- 合约担保差异很大。美光披露合同负债 266.9 亿美元，其中大部分为客户押金，另有信用证 66.5 亿美元；三星、SK 海力士和中国厂商披露的信息要少得多。[^S272]
- 高带宽内存（HBM）的定价节奏自成一体。TrendForce 估计 HBM4 在 2026 年为每 Gb 2.05 美元，2027 年为 3.00–5.50 美元，因此在 NAND 合约价下跌的同时，HBM 价格应会上涨。[^S297]

## 季度合约价变动（2025 年第一季度至 2027 年第四季度）

| 季度 | 常规 DRAM，环比 | 含 HBM 的 DRAM，环比 | NAND 闪存，环比 | 状态与来源 |
|---|---|---|---|---|
| 2025 年第一季度 | −8% 至 −13% | 0% 至 −5% | −10% 至 −15% | 2024 年 12 月的预测[^S497][^S498] |
| 2025 年第二季度 | 0% 至 −5% | +3% 至 +8% | 无综合数据；晶圆 +10–15%，客户端 SSD +3–8%，企业级 SSD 持平 | 2025 年 3 月的预测[^S496][^S662] |
| 2025 年第三季度 | +10% 至 +15% | +15% 至 +20% | +5% 至 +10% | 2025 年 7 月的预测[^S494][^S495] |
| 2025 年第四季度 | +45% 至 +50% | +50% 至 +55% | 无数据；早期预测 +5–10% 已被实际走势超越 | DRAM 为实际结果；NAND 为 2025 年 9 月的预测[^S493][^S663] |
| 2026 年第一季度 | +93% 至 +98% | +80% 至 +85%（预测） | +85% 至 +90%（预测） | 常规 DRAM 为实际结果[^S312][^S493][^S492] |
| 2026 年第二季度 | +58% 至 +63% | 无数据 | +70% 至 +75% | 2026 年 3 月的预测[^S491] |
| 2026 年第三季度 | +13% 至 +18% | 无数据 | +10% 至 +15% | 2026 年 7 月的预测[^S490] |
| 2026 年第四季度 | +10% 至 +15% | +15% 至 +20% | +8% 至 +13% | 2026 年 11 月至 12 月的预测[^S274][^S419] |
| 2027 年第一季度（预测） | +5% 至 +10%，或 +3% 至 +8% | 无数据 | 0% 至 −5% | 见下文关于数据分歧的说明[^S297][^S293][^S419] |
| 2027 年第二季度（预测） | +3% 至 +8% | 无数据 | 各品类均下跌；未公布区间 | [^S297][^S419] |
| 2027 年第三季度（预测） | 0% 至 +5% | 无数据 | 跌幅可能扩大；未公布区间 | [^S297][^S419] |
| 2027 年第四季度（预测） | 0% 至 +5%；悲观情景转为下跌 | 无数据 | 跌幅可能扩大；未公布区间 | [^S297][^S294][^S419] |

2027 年第一季度的两个 DRAM 数据来自 11 月的不同时点。5–10% 的区间出自 TrendForce 11 月 18 日的首尔巡回研讨会。[^S297]3–8% 的区间由媒体引自 TrendForce 11 月 27 日的报告，而该报告公开发布的版本没有给出百分比。[^S293][^S294]修正的方向比两者的差距更重要：每一次新的预测都低于前一次。IDC 对短期更为乐观，预计 2026 年第四季度存储器价格上涨 20–30%，并认为 2028 年下半年之前不会企稳。[^S313]

按各区间中点复合计算，可以大致了解价格水平。到 2026 年第四季度末，常规 DRAM 合约价约为 2025 年第三季度水平的 6.0 倍，NAND 合约价约为 2025 年第四季度水平的 4.0 倍。以上为本数据库根据上表所作的计算，其中混合了实际结果与预测，也未考虑产品结构，因此只宜用于判断数量级。

在上涨阶段，TrendForce 的预测明显落后于市场。2025 年第四季度常规 DRAM 的预测在 2025 年 10 月从 +8–13% 上调至 +18–23%，实际结果为 +45–50%。[^S666][^S493]2026 年第一季度的预测从 +55–60% 上调至 +90–95%，实际结果为 +93–98%。[^S665][^S312]可见在本轮周期中，主流预测捕捉转折点的速度较慢，读者应当预期下跌阶段也会存在同样的滞后。

### 平均数之下的产品分化

| 细分品类 | 最新合约价情况 | 说明的问题 |
|---|---|---|
| 服务器 DRAM | 2026 年第三季度 +13–18%（预测）；第四季度供应紧张，部分供应商的涨幅因长期协议定价而低于平均水平[^S656][^S310] | 价格增长已转向没有长期协议的买家，以及超出协议配额的采购量 |
| PC DRAM | 2026 年第四季度 +13–18%（预测）[^S500] | PC 厂商此前超额下单，正在重新谈判 2027 年产品组合 |
| PC DDR4 8Gb 固定交易价 | 2026 年 11 月为 28.0 美元，创纪录，但环比仅 +1.8%[^S652] | 连续第八个月上涨，为本轮最小涨幅 |
| 企业级 SSD | 2026 年第三季度上涨近 20%；第四季度因中国订单下降而放缓[^S417] | 最后一个转跌的 NAND 细分品类 |
| 客户端 SSD | 2026 年第四季度低于 +5%（预测）[^S500] | 买家有库存，正在抵制涨价 |
| 128Gb MLC NAND 固定交易价 | 2026 年 11 月为 28.2 美元，环比 −8.0%，为 2024 年 12 月以来首次下跌[^S652] | 买家转用其他产品，替代传统 NAND |

## 现货价格快照

| 日期 | DDR4 8Gb（1Gx8）3200 | 512Gb TLC 晶圆 | 背景 |
|---|---|---|---|
| 2025 年 12 月下旬 | 23.746 美元 | 13.055 美元 | 2026 年第一季度合约谈定前的上涨行情[^S502] |
| 2026 年 10 月 19–20 日 | 46.357 美元 | 18.592 美元 | DRAM 接近高点；NAND 已从 22 美元峰值回落[^S503][^S292] |
| 2026 年 12 月 7–8 日 | 40.80 美元 | 10.069 美元 | TLC 晶圆因被迫抛售单周下跌 20.46%[^S501] |
| 2026 年 12 月 21–22 日 | 38.56 美元 | 9.236 美元 | DRAM 抛售蔓延至 DDR5；NAND 初现触底迹象[^S292] |

服务器模组成品的跌速快于芯片。Tom's Hardware 引用的 TrendForce 数据显示，32GB DDR5 RDIMM 现货价从秋季的约 2,200 美元跌至 12 月 7 日的略高于 1,300 美元。[^S440]成交量很小，TrendForce 称即使报价下调，买家也不活跃，因此成交价高估了在这些价位上能够买到的产品数量。[^S292]

现货价与合约价的价差更有参考价值。按本数据库根据这两组数据的计算，12 月初 DDR4 8Gb 现货价约为 11 月固定交易价的 1.5 倍，三周后约为 1.4 倍。[^S501][^S652][^S292]现货价高于合约价时，仍会拉动合约价上涨。如果该比值跌破 1.0，没有长期协议的买家就有了更便宜的选择，合约价继续上涨的理由也会减弱。NAND 晶圆离这一临界点更近：中国闪存市场（China Flash Market）11 月底报道称，大多数 NAND 晶圆的现货成交价比供应商官方价格低 30% 以上。[^S287]

## HBM 每 Gb 单价

| 产品与时期 | 价格 | 来源与状态 |
|---|---|---|
| HBM3E，2026 年 | 约 1.50 美元/Gb | 韩国媒体报道的三星价格，由 Tech Times 转述；公司未披露[^S297] |
| HBM4，2026 年 | 2.05 美元/Gb | TrendForce 估计[^S297] |
| HBM4，2027 年 | 3.00–5.50 美元/Gb | TrendForce 预测[^S297] |
| HBM4，2027 年，三星报价 | 4 美元/Gb 区间的中高段 | 韩国媒体报道的报价[^S297] |
| HBM4E，2027 年 | 高于 5 美元/Gb | TrendForce 预测[^S297] |
| HBM 综合平均售价（ASP），2027 年 | 同比 +121% | TrendForce 预测，2026 年 9 月上调[^S499] |
| 8 层相对 12 层的溢价 | 每 Gb +10–20% | TrendForce；基底裸片成本分摊到更少的 DRAM 层[^S499] |

HBM 按年定价，常规 DRAM 按月或按季定价，这在 2026 年造成了少见的倒挂。2026 年 HBM 合约价下跌，而常规 DRAM 在两个季度内上涨到约三倍；HBM 占比最高的 SK 海力士，2026 年第一季度的价格涨幅反而低于同行。[^S312]2027 年重新定价将修正这一倒挂。美光称其 2027 日历年的 HBM 已全部售出，价格和数量均已谈定；三星称其 2027 年 HBM 已售罄；美光管理层表示，此次重新定价缩小了 HBM 与常规 DRAM 的盈利差距，但未能完全弥合。[^S271][^S346][^S300]各厂商的价格也会有所不同。TrendForce 称，SK 海力士因与英伟达（NVIDIA）长期合作而接受略低的 HBM4 价格，三星和美光则按高端报价。[^S295]

非法渠道提供了另一个稀缺信号。深圳一名中间商告诉 The Information，2026 年秋季单个 HBM3E 堆叠在中国的售价约为 4,000 美元，而一年前为数百美元。[^S650]这一价格反映的是出口管制，不应类推到合约市场。

## 各家长期协议对比

目前的协议远不止年度采购量承诺。协议期限长达数年，设有价格限制，有几家还收取客户的现金。

| 供应商与协议形式 | 期限 | 已披露的覆盖范围 | 价格机制 | 客户担保 | 披露质量 |
|---|---|---|---|---|---|
| 美光战略客户协议（SCA） | 多年期，每年可展期；积压订单在七年内确认 | 29 份协议；占截至 2030 年营收的近 40%；连同年度协议，覆盖 2027 财年剩余产量的 80% 以上和 2028 财年的近一半 | 多数设有最低和最高价格区间；部分协议的上限低于市场价 | 照付不议；合同负债 266.9 亿美元，信用证 66.5 亿美元，承诺总额 410 亿美元 | 高：美国证券交易委员会（SEC）申报文件[^S272][^S271][^S300] |
| SK 海力士长期协议 | 通常为五年；正在商谈延长 | 14 家客户；2027–2028 年产能的 50% 以上 | 价格在约定区间内随市场变动；条款因客户和产品而异 | 押金和采购承诺；金额未披露 | 中：公司声明[^S269][^S345] |
| 三星多年期合约 | 滚动式，通过年度谈判展期 | 已签约 10 家，洽谈中 10 家；目标为中长期产能的 60–70% | 大宗产品设有价格下限；美国银行（BofA）称季度降幅上限为 5%，且几乎没有价格上限 | 据报道已收取约四分之一的合约押金 | 低：业绩电话会表述以及券商和媒体报道[^S346][^S504] |
| 闪迪新商业模式（NBM）协议 | 多年期；洽谈中的协议延伸至 2030 年及以后 | 2027 财年约 50% 的位元和 2028 财年三分之二的位元；八家客户 | 结构化的数量与定价；价格区间未公布 | 预付款和押金；95% 的协议对手方为投资级客户 | 中：公司声明[^S402][^S302][^S285] |
| 铠侠长期协议 | 多年期 | 2027 日历年产能已全部分配；远超 2028 日历年位元出货量的 50% | 未披露 | 未披露 | 中：投资者演示材料[^S286] |
| 长鑫存储（CXMT）供货协议 | 腾讯：三年或五年，因来源而异；字节跳动：五年 | 与腾讯超过 200 亿元人民币，与字节跳动超过 70 亿美元 | 未披露 | 未披露 | 低：路透社消息人士，协议各方未证实[^S651][^S631] |
| 长江存储（YMTC） | 未披露 | 未披露 | 未披露 | 未披露 | 无：NAND 出货量前三名中唯一没有类似声明的厂商[^S302] |

```mermaid
flowchart LR
    Spot["现货价下跌"] --> Open["合约外的量先重新定价"]
    Spot --> Band{"市场价与长期协议<br/>价格区间的关系"}
    Band -->|"高于上限"| Cap["客户按上限付款<br/>供应商放弃上涨收益"]
    Band -->|"区间之内"| Float["价格随市场变动"]
    Band -->|"低于下限"| Floor["承诺采购量<br/>客户须按下限付款"]
    Floor --> Pay["客户履行合约"]
    Floor --> Reneg["客户要求减量或降价"]
    Reneg --> Sec["供应商动用押金<br/>或信用证"]
    Reneg --> Amend["供应商修订合约<br/>以保住客户"]
    Amend --> Spot
```

## 合约能保护什么

美光的 10-Q 季报最清楚地说明了其中的机制。达到最低采购量的客户可收回押金，几乎全部押金计划在 2028 年至 2033 年间退还。如果客户未达标，美光可以扣留全部或部分押金，并确认为营收。[^S272]1,720 亿美元的剩余履约义务（RPO）按承诺数量和最低价格计算，其中约四分之一将在十二个月内到期。[^S272]只要市场价高于价格下限，实际营收就应超过这一数字。

这些协议在三个方面保护供应商。一是为承诺位元设定价格下限。二是降低新晶圆厂投产时缺少客户的风险，SK 海力士和美光在提高资本开支时都以此为理由。[^S269][^S271]三是把部分库存风险转移给买家，买家要么提货，要么承担损失。

买家得到的是配额和交货日期，在美光和 SK 海力士的协议中还有价格上限。这类上限覆盖近一半的 DRAM 采购量，足以拖慢行业均价的涨幅。[^S274]

## 合约不能保护什么

- **协议以外的产量。** 美光 2028 财年约一半的产量、SK 海力士 2027–2028 年最多一半的产能，以及闪迪 2028 财年三分之一的位元，仍未签约。这部分将最先重新定价。[^S300][^S269][^S402]
- **一年以后的 HBM 价格。** 美光的 HBM 合约每年 1 月 1 日重新定价，不在多年期价格区间之内。[^S300]
- **价格下限与市场价之间的差距。** 2026 年年中签订的下限，可能远低于目前入账的价格。在下限发挥作用之前，营收可能已大幅下滑。按最低价格计算的积压订单显示了受保护的金额，而韩国供应商均未公布类似数据。
- **交易对手的行为。** The Information 12 月报道称，阿里巴巴、字节跳动和腾讯正试图减少对三星、SK 海力士、长鑫存储和长江存储的 DRAM 与 NAND 采购承诺，其中部分公司还希望降价。上述公司均未证实。[^S515]当买家需求变化时，新协议能否守住，这是首次公开检验。
- **较小买家的信用质量。** 押金和信用证只能在其金额范围内提供保障。依赖借款的新兴算力云厂商是最弱的交易对手，而英伟达是否愿意继续支持其融资，目前也存在疑问。[^S294][^S655]
- **法律风险。** 稳定营收的这些协议，同时也在接受法庭审查，详见下一节。

## 诉讼与价格审查

2026 年 6 月 25 日，一宗拟议集体诉讼在美国加利福尼亚北区联邦地区法院提起，指控美光、三星和 SK 海力士自 2022 年 10 月 26 日起合谋限制 DRAM 供应并操纵价格。7 月 17 日，夏威夷联邦地区法院也收到类似起诉。11 月 14 日，加州法院驳回了被告的撤案动议。[^S272]法官诺埃尔·怀斯（Noël Wise）认定，相关指控足以支持存在合谋的合理推断。该裁定并未认定存在违法行为，也尚未认证任何集体。被告须在 12 月 7 日前答辩，首次案件管理会议定于 2027 年 1 月 12 日举行。[^S314]

法院认为，仅凭产能转向 HBM 不足以支持指控。法院重视的是多项被指控行为的组合，包括拒绝与常规 DRAM 客户签订长期协议、几乎同时宣布退出 DDR4，以及 2026 年 1 月采用类似的客户筛查问题。[^S314]这对定价有两方面影响：证据开示可能暴露供应商内部的配额与产能决策；供应商也有了新的理由，为减产留存独立商业依据的记录。两者都不会直接改变 2027 年的价格。

在本章查阅的资料中，未发现针对 DRAM 或 NAND 供应商的价格管制命令或政府执法案件。需要关注的风险来自政治层面。TrendForce 估计，DRAM 和 NAND 将占主要云厂商资本开支的 47%（2026 年）和 68%（2027 年）；IDC 目前预计，由于存储器成本上升，2027 年智能手机出货量将低于 10 亿部。[^S505][^S313]影响销货成本的专利和解见 [HBM 关键技术、专利与知识产权](../03-hbm-deep-dive/04-hbm-key-tech-patents-ip.md)。

## 领先指标看板

| 指标 | 2026 年 12 月 28 日读数 | 当前信号 | 什么会改变判断 |
|---|---|---|---|
| DDR4 8Gb 现货价与合约价之比 | 约 1.4 倍 | 走弱 | 连续四周低于 1.1 倍 |
| 512Gb TLC 晶圆现货价 | 9.236 美元，初现企稳迹象[^S292] | 负面 | 持续高于 11 美元，或跌破 8 美元 |
| DDR5 16Gb 现货价 | 三周下跌 16%[^S292] | 负面 | 农历新年补库存之后仍继续下跌 |
| 2027 年第一季度 NAND 合约价 | 预测 0% 至 −5%[^S419] | 负面 | 实际跌幅超过 5%，或企业级 SSD 也开始下跌 |
| 2027 年第一季度 DRAM 合约价 | 各项预测为 +3% 至 +10%[^S293][^S297] | 正面，放缓 | 服务器 DRAM 持平或下跌 |
| 受长期协议价格上限约束的采购量占比 | 近一半的 DRAM 采购量[^S274] | 起稳定作用 | 出现豁免最低采购量或退还押金的证据 |
| 美光合同负债与 RPO | 266.9 亿美元和 1,720 亿美元[^S272] | 正面 | 任何一项环比下降 |
| 中国云厂商订单 | 服务器 DRAM 和企业级 SSD 均削减[^S294][^S419] | 负面 | 许可政策明朗后恢复下单 |
| 北美云厂商订单 | 吸收中国释放的数量[^S274] | 正面 | 任何一家大型云厂商下调 2027 年资本开支 |
| PC 与手机渠道库存 | PC 厂商库存上升；渠道进货量高于终端销量[^S500][^S313] | 负面 | 库存周数连续两个季度下降 |
| 2027 年 HBM 价格 | 美光和三星已谈定重新定价[^S271][^S346] | 正面 | 年中重新谈判，或 Rubin Ultra 放量放缓 |

最后一栏的阈值是本数据库的工作触发点，用于促使重新评估，并非有来源依据的预测。

```mermaid
flowchart TD
    A["NAND 晶圆现货价<br/>2026 年秋季起下跌"] --> B["客户端 SSD 合约价<br/>2026 年四季度涨幅低于 5%"]
    B --> C["NAND 综合合约价<br/>2027 年一季度转负"]
    C --> D["NAND 各品类<br/>2027 年二季度起下跌"]
    E["DDR4 与 DDR3 现货价<br/>2026 年 11 月起下跌"] --> F["DDR5 与 RDIMM 现货价<br/>2026 年 12 月下跌"]
    F --> G["DRAM 合约价涨幅<br/>2027 年逐步收窄"]
    G --> H["基准情景<br/>2028 年一季度起下跌"]
    G --> I["悲观情景<br/>2027 年四季度起下跌"]
    D -.-> G
```

## 如何使用本跟踪表

遵循四条规则有助于避免常见错误。第一，同口径比较：在多数季度，TrendForce 的常规 DRAM 数据与综合 DRAM 数据相差 5 至 10 个百分点。第二，把数据放入模型之前，先确认它是预测还是实际结果。第三，把厂商公布的价格涨幅看作受产品结构影响的数字。截至 2026 年 12 月初的季度，美光常规 DRAM 价格环比上涨约 10%，NAND 价格上涨百分之二十出头；7 月至 9 月，铠侠综合价格涨幅在百分之二十几的中段，同类产品价格上涨百分之三十出头。[^S300][^S286]第四，只有申报文件明确说明时，才能把积压订单换算为按价格下限计算的营收。美光有此说明，其他厂商公布的是产能或位元占比，彼此之间不可比较。

供应商与预测机构之间的分歧，比本轮上行周期中的任何时候都大。TrendForce 的基准情景认为，各类 DRAM 从 2028 年第一季度起全面下跌。[^S294]美光称 2027 年和 2028 年的 DRAM 供应将比 2026 年更紧，SK 海力士预计需求超过供给的局面将持续到 2030 年，三星预计 2028 年供应仍将紧张。[^S271][^S269][^S346]供应商掌握着 TrendForce 看不到的订单簿，同时与结果的利益关系也更大。要判断孰是孰非，成本最低的办法是观察长期协议外的服务器 DRAM 价格，因为它既没有下限，也没有上限。

## 来源

[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S272]: Micron Technology Form 10-Q for the quarter ended December 3, 2026, U.S. SEC, dated 2026-12-17, https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000044/mu-20261203.htm
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S285]: Sandisk Reports Fiscal First Quarter 2027 Financial Results, Sandisk via Business Wire/Yahoo Finance, published 2026-10-29, https://finance.yahoo.com/markets/stocks/articles/sandisk-reports-fiscal-first-quarter-200500680.html
[^S286]: Kioxia Holdings FY2026 Q2 results presentation, Kioxia, published 2026-10-30, https://ssl4.eir-parts.net/doc/285A/ir_material_for_fiscal_ym4/216829/00.pdf
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S295]: Samsung Poised to Reclaim HBM Revenue Leadership in 2027, TrendForce, published 2026-12-24, https://www.trendforce.com/presscenter/news/20261224-13372.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S300]: Micron Q1 FY 2027 Earnings: $172B Backlog, Futurum Group, published 2026-12-18, https://futurumgroup.com/insights/micron-q1-fy-2027-contracted-backlog-reaches-172-billion/
[^S302]: World NAND revenue of the top five listed suppliers rose 25.2% q/q (reproduces Counterpoint bit-shipment and LTA data), Custer Contexo Group, published 2026-12-03, https://custerconsulting.com/world-nand-flash-memory-revenue-of-the-top-five-listed-suppliers-rose-25-2-q-q-to-more-than-us-86-25-billion-in-the-third-quarter-of-2026-with-kioxia-up-40/
[^S310]: AI Server Demand Sustains Memory Contract Price Increases in 4Q26, While Consumer-Side Pressure Persists, TrendForce, published 2026-09-30, https://www.trendforce.com/presscenter/news/20260930-13258.html
[^S312]: Rapid Contract Price Surge Drives 1Q26 DRAM Industry Up 81% QoQ, TrendForce, published 2026-06-01, https://www.trendforce.com/presscenter/news/20260601-13070.html
[^S313]: Smartphones and PCs Forecast to Drop by Double Digits in 2027 as Memory Crisis Deepens, IDC, published 2026-12-02, https://www.idc.com/resource-center/blog/smartphones-and-pcs-forecast-to-drop-by-double-digits-in-2027/
[^S314]: U.S. Judge Rejects Samsung, SK hynix, Micron's DRAM Price-Fixing Dismissal Bid, Citing Plausible Collusion, TrendForce News, published 2026-11-16, https://www.trendforce.com/news/2026/11/16/news-u-s-judge-rejects-samsung-sk-hynix-microns-dram-price-fixing-dismissal-bid-citing-plausible-collusion/
[^S345]: SK hynix Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-28, https://www.fool.com/earnings/call-transcripts/2026/10/28/sk-hynix-skhy-q3-2026-earnings-call-transcript/
[^S346]: Samsung Electronics Q3 2026 Earnings Call Transcript, ROIC AI, published 2026-10-29, https://www.roic.ai/quote/KRX-005930/transcripts/2026-year/3-quarter
[^S402]: SanDisk (SNDK) Q1 2027 Earnings Call Transcript, The Motley Fool, published 2026-10-30, https://www.fool.com/earnings/call-transcripts/2026/10/30/sandisk-sndk-q1-2027-earnings-call-transcript/
[^S417]: Combined Revenue of the Global Top Five Enterprise SSD Brands Grew by 48.2% QoQ in 3Q26, TrendForce, published 2026-12-07, https://www.trendforce.com/presscenter/news/20261207-13341.html
[^S419]: NAND Flash Prices Set to Decline in 2027 as Chinese CSP Order Cuts Outweigh North American Demand Growth, TrendForce, published 2026-11-19, https://www.trendforce.com/presscenter/news/20261119-13314.html
[^S440]: Finished 32GB DDR5 RDIMM spot prices fall roughly 38%, Tom's Hardware, published 2026-12-17, https://www.tomshardware.com/pc-components/ddr5/finished-32gb-ddr5-rdimm-spot-prices-fall-roughly-38-percent-signaling-possible-downstream-relief-while-contract-pricing-remains-stubbornly-high
[^S490]: AI Server Demand Continues to Support Memory Prices in 3Q26, but Gains Moderate as Consumer Demand Weakens and High Base Effects Take Hold, TrendForce, published 2026-07-03, https://www.trendforce.com/presscenter/news/20260703-13134.html
[^S491]: AI Server Demand to Drive Memory Contract Price Increases in 2Q26 as CSPs Secure Supply via Long-Term Agreements, TrendForce, published 2026-03-31, https://www.trendforce.com/presscenter/news/20260331-12995.html
[^S492]: AI Server Storage Demand Surges; Top Five NAND Flash Suppliers Post 23.8% QoQ Revenue Growth in 4Q25, TrendForce, published 2026-03-03, https://www.trendforce.com/presscenter/news/20260303-12943.html
[^S493]: Price Rally Drives 4Q25 DRAM Revenue Up 29.4%; Samsung Regains No. 1 Market Share, TrendForce, published 2026-02-26, https://www.trendforce.com/presscenter/news/20260226-12937.html
[^S494]: Transition between DRAM Generations Drives Diverging 3Q25 Price Trends; Consumer DDR4 Prices Expected to Surge Over 40%, TrendForce, published 2025-07-07, https://www.trendforce.com/presscenter/news/20250707-12633.html
[^S495]: 3Q25 NAND Flash Contract Prices Projected to Rise 5–10%; Weak Smartphone Demand Limits eMMC and UFS Growth, TrendForce, published 2025-07-09, https://www.trendforce.com/presscenter/news/20250709-12638.html
[^S496]: Downstream Inventory Reduction Eases DRAM Price Decline in 2Q25, TrendForce, published 2025-03-25, https://www.trendforce.com/presscenter/news/20250325-12528.html
[^S497]: Passive Buyer Strategies Drive DRAM Contract Prices Down Across the Board in 1Q25, TrendForce, published 2024-12-30, https://www.trendforce.com/presscenter/news/20241230-12424.html
[^S498]: Rising Inventories and Weak Seasonal Demand May Push 1Q25 NAND Flash Prices Down by Over 10%, TrendForce, published 2024-12-31, https://www.trendforce.com/presscenter/news/20241231-12427.html
[^S499]: HBM Supply Constraints Persist, 2027 Price Outlook Revised Upward with Blended ASP Forecast to Rise 121% YoY, TrendForce, published 2026-09-29, https://www.trendforce.com/presscenter/news/20260929-13255.html
[^S500]: Mounting Finished-Goods Inventories Prompt Some PC OEMs to Adjust Memory Procurement Plans for 2027, TrendForce, published 2026-11-11, https://www.trendforce.com/presscenter/news/20261111-13303.html
[^S501]: Memory Spot Price Update: 512Gb TLC NAND Wafer Spot Prices Tumble 20.46% Amid Inventory Sell-Offs, TrendForce, published 2026-12-09, https://www.trendforce.com/news/2026/12/09/insights-memory-spot-price-update-512gb-tlc-nand-wafer-spot-prices-tumble-20-46-amid-inventory-sell-offs
[^S502]: Memory Spot Price Update: DDR4 Spot Prices Climb as Samsung Holds EOL Line, TrendForce, published 2025-12-31, https://www.trendforce.com/news/2025/12/31/insights-memory-spot-price-update-ddr4-spot-prices-climb-as-samsung-holds-eol-line/
[^S503]: Memory Spot Price Update: DDR5 Supply Tight, DDR4 Trading Weak Despite 0.84% Gain in Mainstream Prices, TrendForce, published 2026-10-21, https://www.trendforce.com/news/2026/10/21/insights-memory-spot-price-update-ddr5-supply-tight-ddr4-trading-subdued-despite-0-84-gain-in-mainstream-prices/
[^S504]: Samsung's Superior Bargaining Power Locks In Best Memory Supply Terms, Seoul Economic Daily, published 2026-08-03, https://en.sedaily.com/finance/2026/08/03/samsungs-superior-bargaining-power-locks-in-best-memory
[^S505]: Memory Prices Soar; DRAM and NAND Flash to Account for 68% of Major CSP CapEx in 2027, TrendForce, published 2026-08-25, https://www.trendforce.com/presscenter/news/20260825-13198.html
[^S515]: Chinese AI hyperscalers seek to reduce memory purchases under long-term commitments, Tom's Hardware, published 2026-12-18, https://www.tomshardware.com/pc-components/dram/chinese-ai-hyperscalers-seek-to-reduce-memory-purchases-under-long-term-commitments-3d-nand-and-dram-demand-sinks-due-to-tight-us-chip-export-restrictions
[^S631]: CXMT's 471% STAR Debut Makes It China's Top Listed Firm, TrendForce News, published 2026-07-27, https://www.trendforce.com/news/2026/07/27/news-cxmts-471-star-debut-makes-it-chinas-top-listed-firm-reshaping-global-memory-dynamics/
[^S650]: AI chip smugglers exploit trade control loophole to bring banned HBM from South Korea into China, Tom's Hardware, published 2026-11-03, https://www.tomshardware.com/tech-industry/semiconductors/ai-chip-smugglers-exploit-trade-control-loophole-to-bring-banned-hbm-from-south-korea-into-china-expensive-memory-chips-packaged-with-cheap-unsanctioned-processors-to-become-legal-exports
[^S651]: China's CXMT wins 20 billion yuan memory supply deal with Tencent, sources say, Reuters via The Standard, published 2026-06-29, https://www.thestandard.com.hk/innovation/article/335878/Chinas-CXMT-wins-20-billion-yuan-memory-supply-deal-with-Tencent-sources-say
[^S652]: NAND Prices Fall for the First Time in 23 Months; DRAM Price Gains Also Slow (DRAMeXchange data), Edaily, published 2026-12-01, https://en.edaily.co.kr/news/eda202612015613/
[^S655]: 'That Nvidia guarantee is not worth what it was worth a week ago': What Jensen Huang's exit means for neoclouds, Fortune, published 2026-11-12, https://fortune.com/2026/11/12/nvidia-neoclouds-jensen-huang-resignation/
[^S656]: Long-Term Agreements Cap Price Increases; Server DRAM Contract Prices Expected to Rise 13-18% QoQ in 3Q26, TrendForce, published 2026-07-09, https://www.trendforce.com/presscenter/news/20260709-13140.html
[^S662]: NAND Flash Prices Begin to Recover in 2Q25 as Production Cuts and Inventory Rebuilding Take Effect, TrendForce, published 2025-03-26, https://www.trendforce.com/presscenter/news/20250326-12530.html
[^S663]: NAND Flash Prices to Rise 5–10% in 4Q25, Driven by Spillover Demand for QLC Products, TrendForce, published 2025-09-25, https://www.trendforce.com/presscenter/news/20250925-12736.html
[^S665]: Memory Price Outlook for 1Q26 Sharply Upgraded; QoQ Increases of All Product Categories to Hit Record Highs, TrendForce, published 2026-02-02, https://www.trendforce.com/presscenter/news/20260202-12911.html
[^S666]: Tight DRAM Supply to Boost DDR5 Contract Prices—Profitability in 2026 Expected to Surpass HBM3e, TrendForce, published 2025-10-29, https://www.trendforce.com/presscenter/news/20251029-12758.html
