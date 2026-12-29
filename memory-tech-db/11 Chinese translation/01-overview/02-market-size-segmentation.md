# 存储器市场规模与细分

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../01-overview/02-market-size-segmentation.md)

## 核心要点

- 世界半导体贸易统计组织（WSTS）秋季预测显示，2026 年存储芯片销售额为 1.02 万亿美元，较 2025 年的 2,300 亿美元增长约 345%，2027 年为 1.53 万亿美元。而 2026 年 6 月的预测中，2027 年存储器销售额仅为 1.06 万亿美元。[^S278][^S279]
- 三星重回 DRAM 首位：2026 年第三季度收入份额为 37.8%，SK 海力士 28.7%，美光 20.6%，长鑫存储（CXMT）9.1%。前三大供应商合计约 87%，低于 2025 年第二季度报道的 93%。[^S274][^S275][^S021]
- 增长几乎全部来自价格。美光预计 2026 年行业 DRAM 位元出货量增幅仅处于 20%–30% 区间的高段；收入增至四倍以上，意味着平均售价约为 2025 年的 3.5 倍。[^S271][^S279]
- 周期首次出现裂痕。12 月初至 12 月 22 日，DDR5 16Gb 现货价下跌 16%；512Gb TLC 晶圆从约 22 美元跌至 9.24 美元；TrendForce 预计 NAND 合约价将从 2027 年第一季度开始下跌。[^S292][^S293]
- 供应商与预测机构对后续走势看法不一。TrendForce 的基准情景是 DRAM 各品类合约价从 2028 年第一季度起全面下跌；美光和 SK 海力士则表示，供不应求将分别持续到 2028 年和 2030 年。[^S294][^S271][^S269]
- 多年期合同已成为市场细分的主要变量。SK 海力士 2027–2028 年产能的一半以上已签订长期协议（LTA）；美光披露，按最低价格计算的已签约订单储备为 1,720 亿美元。[^S269][^S300]

2026 年上半年，存储器表现为整体性短缺。到 12 月，它已分化为出清价格各不相同的几个市场：已签约的服务器 DRAM 和 HBM 依然紧张，常规 DRAM 的合约价涨幅正在放缓，NAND 合约价即将转跌，现货市场则已经下跌。各细分市场的瓶颈也不相同：DRAM 产出取决于投片量和节点迁移，HBM 取决于晶圆消耗比和堆叠良率，企业级 SSD 取决于 NAND 配额、控制器和客户认证。[^S274][^S292][^S293][^S297]

## 自上而下的潜在市场规模

自上而下的基准是 WSTS/SIA 的产品类别数据。WSTS 于 2026 年 12 月 1 日发布秋季预测，把 2026 年半导体销售额上调至 1.80 万亿美元（+126.6%），2027 年上调至 2.60 万亿美元（+44.1%）。上调部分大多来自存储器，存储器也已大幅超过逻辑芯片。[^S278][^S279]美国半导体行业协会（SIA）公布的 2026 年 10 月销售额为 1,827 亿美元，环比增长 5.9%，同比增长 149.9%，为连续第二十个月环比增长。[^S278]

| WSTS 类别（亿美元） | 2025 年 | 2026 年预测 | 2027 年预测 | 2026 年增速 | 2027 年增速 |
|---|---:|---:|---:|---:|---:|
| 半导体合计 | 约 7,960 | 18,030 | 25,990 | +126.6% | +44.1% |
| 存储器 | 2,300 | 10,230 | 15,350 | 约 +345% | +50% |
| 逻辑芯片 | 3,000 | 4,640 | 6,910 | +55% | +49% |
| 存储器占比 | 约 29% | 约 57% | 约 59% | | |

来源：SIA 和 MLQ.ai 报道的 WSTS 2026 年秋季预测；2025 年合计值与占比一行根据公布的增速推算。[^S278][^S279]

与较早数据比较时，有两点口径问题需要注意。SIA 2026 年 2 月的总结显示，2025 年存储器销售额为 2,231 亿美元，总销售额为 7,917 亿美元，略低于 WSTS 目前的基数，因此跨两个版本计算的增速不会完全一致。[^S019][^S279]2 月曾预计 2026 年全部芯片销售额约为 1 万亿美元，如今仅存储器一项就大致达到这一数字。[^S019][^S279]美光采用的数字相近：2026 日历年 DRAM 与 NAND 行业收入合计约 1 万亿美元，占半导体行业一半以上。[^S271]

| 细分市场 | 当前市场基准 | 实际可服务市场（SAM） | 需要建模的约束 |
|---|---|---|---|
| 全部存储器 | 2026 年预测 1.02 万亿美元，2027 年预测 1.53 万亿美元[^S279] | DRAM、HBM、NAND、NOR 和利基存储器 | 驱动收入的是价格，而非位元 |
| DRAM（含 HBM） | 2026 年第三季度 1,926 亿美元，环比 +24.5%[^S274] | DDR5、LPDDR、图形 DRAM、HBM、旧制式 DDR4/DDR3 | 投片量、节点迁移、HBM 晶圆消耗比 |
| HBM | 行业潜在市场规模（TAM）预计 2027 年增至三倍，接近 2,000 亿美元[^S271] | AI 加速器配套、定制基底裸片 | 堆叠良率、封装、客户认证 |
| NAND 闪存 | 2026 年第三季度前五大上榜供应商合计 862.5 亿美元，环比 +25.2%[^S276] | 企业级 SSD、客户端 SSD、移动、嵌入式 | 企业级 SSD 配额、控制器、层数迁移 |
| 终端设备拉动 | 2026 年 PC 出货量 −13.9%，智能手机出货量 −14.0%[^S313] | 客户端与移动 DRAM/NAND | 物料清单中的存储成本 |

美光的 HBM 数字可用来交叉验证。2027 年市场接近 2,000 亿美元且为上年的三倍，意味着 2026 年约为 650 亿美元，约占 WSTS 2026 年存储器总额的 6%，2027 年升至约 13%。与此同时，HBM 在 2026 年约占 DRAM 晶圆投入的 23%，2027 年约占 30%，而 2027 年预计仅贡献约 13% 的位元。[^S271][^S279][^S297]因此，HBM 的经济影响不仅在于自身收入，它从常规 DRAM 中抽走的供应至少同样重要。

## 厂商收入与份额

### DRAM

自本数据库首个快照以来，DRAM 排名已两度变化。2025 年第二季度，SK 海力士以 38% 领先，三星为 32%，美光为 23%，其他供应商均未超过 5%。[^S021]按 IDC 统计，SK 海力士仍以 34.8% 的份额居 2025 年全年首位。[^S273]凭借常规 DRAM 涨价，三星在 2026 年第一季度已重回第一，并保持至今。[^S312][^S274]

| DRAM 供应商 | 2026 年第一季度收入/份额 | 2026 年第二季度份额 | 2026 年第三季度收入/份额 | 走向 |
|---|---|---:|---|---|
| 三星 | 373 亿美元 / 38.5% | 39.4% | 728 亿美元 / 37.8% | 服务器 DRAM 领先；HBM4 放量推高平均售价 |
| SK 海力士 | 280 亿美元 / 28.8% | 24.9% | 553 亿美元 / 28.7% | 2026 年第三季度平均售价涨幅居三家之首 |
| 美光 | 218 亿美元 / 22.4% | 23.3% | 398 亿美元 / 20.6% | 第二季度表现强劲，随后份额回落 |
| 长鑫存储 | 新闻稿未列出 | 9.5% | 176 亿美元 / 9.1% | 第四大厂商；2026 年 7 月上市 |
| 南亚科技 | 16 亿美元 | 不适用 | 42 亿美元 / 2.2% | DDR4 和 DDR3 紧缺 |
| 华邦电子 | 6 亿美元 | 不适用 | 15 亿美元 / 0.8% | 利基型 DRAM |
| **行业合计** | **970 亿美元** | **合计 1,547 亿美元** | **1,926 亿美元** | 2026 年第三季度环比 +24.5% |

来源：TrendForce 2026 年第一季度和第三季度新闻稿；第二季度份额与长鑫存储数据来自转载的第三季度排名。[^S312][^S274][^S275]

```mermaid
pie title 2026 年第三季度全球 DRAM 收入份额（TrendForce）
    "三星" : 37.8
    "SK 海力士" : 28.7
    "美光" : 20.6
    "长鑫存储" : 9.1
    "南亚科技" : 2.2
    "华邦电子" : 0.8
    "其他" : 0.8
```

结构性变化来自长鑫存储。该公司约占全球 DRAM 收入的 9%，拥有三座月产能各约 10 万片晶圆的晶圆厂，2026 年前九个月收入为 2,690 亿元人民币，已不能再归入“其他”。[^S287]TrendForce 把 2028 年的部分下行风险归因于全行业位元供应增长；而中国厂商的新增产能，并不受三大老牌厂商 2023 年之后所表现出的供给纪律约束。[^S294]

```mermaid
xychart-beta
    title "DRAM 行业季度收入（亿美元）"
    x-axis ["2025Q4", "2026Q1", "2026Q2", "2026Q3"]
    y-axis "亿美元" 0 --> 2000
    bar [536, 970, 1547, 1926]
```

2025 年第四季度数值根据 TrendForce 公布的 2026 年第一季度环比增长 81% 推算，其他季度为公布值。[^S312][^S274][^S275]

### NAND

| NAND 供应商 | 2026 年第三季度收入 | 2026 年第三季度份额 | 说明 |
|---|---:|---:|---|
| 三星 | 280 亿美元 | 27.9% | 对手增长更快，份额下降 |
| SK 海力士（含 Solidigm） | 177 亿美元 | 约 17.6%（推算） | 位元出货量环比略降，平均售价上升 |
| 铠侠 | 超过 150 亿美元 | 15.0% | 环比 +40%；按收入重回第三 |
| 美光 | 145 亿美元 | 14.5% | 数据中心 SSD 收入同比增至十倍以上 |
| 闪迪 | 超过 110 亿美元 | 11.0% | 环比 +23% |
| 长江存储（YMTC） | 未进入 TrendForce 前五 | 13%（Counterpoint） | 按位元居第三，位元同比 +49.8% |

来源：五家上榜供应商来自 TrendForce；长江存储来自 Custer Contexo 引用的 Counterpoint 数据。两家机构的总量口径不同，长江存储一行不应与其他各行相加。[^S276][^S302]

长江存储的位元排名与收入排名存在差距，原因在于产品结构。其产出仍偏重价格较低的非服务器产品，控制器方面的短板也限制了企业级 SSD 业务。[^S302]较早的快照只有注明日期才有参考价值：2026 年 6 月依据 Counterpoint 数据的报道显示，2026 年第一季度 NAND 行业收入为 460 亿美元，长江存储占 13%。[^S022]

### HBM

HBM 的份额变化快于任何其他细分市场。Counterpoint 数据显示，2026 年第三季度 SK 海力士收入份额为 44%（一年前为 56%），三星为 35%（一年前为 23%），美光为 21%。[^S277]2026 年 6 月报道的 2025 年全年份额依次为 61%、17% 和 21%。[^S023]TrendForce 估计 2026 年全年为 45/34/21，并预计三星 2027 年将以 40% 领先，SK 海力士为 32%，美光为 23%，原因是 SK 海力士的合约以英伟达（NVIDIA）为主，HBM4 价格略低。[^S295]以 SK 海力士长期占据 HBM 过半份额为前提的投资逻辑，已与数据不符。

## 按产品类型划分的经济性

**常规 DRAM** 贡献了 2026 年大部分利润增长。其背后的产品系列，从 RDIMM、MRDIMM 到 SOCAMM2 和 GDDR7，见[模组系列章节](../05-other-emerging-memory/05-lpddr-gddr-ddr-module-families.md)。仅 2026 年第一季度，常规 DRAM 合约价环比就上涨约 93–98%。[^S312]按 TrendForce 的描述，边际买家是签署多年期协议后追加 RDIMM 订单的北美云服务商，而 PC 和智能手机厂商已接近承受极限。[^S274]

**HBM** 按年定价，涨幅滞后。TrendForce 给出的 2026 年 HBM4 价格为每 Gb 2.05 美元，预计 2027 年为每 Gb 3.00–5.50 美元，其中 HBM4E 高于 5 美元，8 层堆叠每 Gb 溢价 10–20%。[^S297]作为对比，12 月下旬 8Gb DDR4-3200 芯片的现货报价为 38.56 美元，折合每 Gb 约 4.80 美元。[^S292]现货价与年度合约价性质不同，但这一对比可以解释两件事：供应商在 2026 年为何有动力偏向常规服务器 DRAM，以及 2027 年 HBM 合约价为何大幅上调。美光称其 2027 年 HBM 已售罄，价格和数量均已锁定。[^S271]

**NAND** 收入已向企业级 SSD 转移。2026 年第三季度，AI 服务器对 TLC 和 QLC 企业级硬盘的需求抵消了消费类应用的下滑；企业级 SSD 也是 TrendForce 预计 2026 年第四季度唯一涨价提速的品类。[^S276][^S310]截至 12 月 3 日的季度，美光数据中心 SSD 收入接近 130 亿美元，占其 NAND 收入的四分之三以上。[^S271]消费端进一步走弱：PC 厂商正在削减单机 SSD 容量，智能手机品牌则在消化库存。[^S310]

```mermaid
flowchart LR
    W["存储器晶圆产能"] --> D["常规 DRAM"]
    W --> H["HBM 裸片路径"]
    W --> N["3D NAND"]
    D --> SRV["服务器 RDIMM 与 SOCAMM2<br/>长期协议价格区间"]
    D --> CLI["PC、移动、消费类<br/>高价抑制需求"]
    H --> AI["AI 加速器<br/>年度合约，2027 年重新定价"]
    N --> ES["企业级 SSD<br/>供应紧张，但中国 2027 年订单遭削减"]
    N --> CS["客户端与移动 NAND<br/>现货价与合约价下跌"]
    CLI -. "领先指标" .-> SPOT["现货市场"]
    CS -. "领先指标" .-> SPOT
```

## 合约价、现货价与双轨市场

2026 年年中以来最重要的变化，是合约价与现货价走势背离。DRAM 合约价仍在上涨，但涨幅逐季放缓；NAND 合约价预测已被下调；两者的现货价都在下跌。

| 时期 | 常规 DRAM 合约价环比 | NAND 合约价环比 |
|---|---|---|
| 2026 年第一季度 | +93–98%[^S312] | 不适用 |
| 2026 年第二季度 | 约 +60%[^S264] | 约 +60%[^S264] |
| 2026 年第三季度 | +13–18%（预测）[^S264] | +10–15%（预测）[^S264] |
| 2026 年第四季度 | +10–15%；含 HBM 为 +15–20%[^S274] | 9 月预测 +15–20%，11 月下调至 +8–13%[^S310][^S293] |
| 2027 年第一季度 | TrendForce 11 月 18 日表格为 +5–10%；媒体对其 11 月 27 日报告的报道为 +3–8%[^S297][^S293] | 0 至 −5%[^S293] |
| 2027 年下半年 | 基准情景持平[^S294] | 2027 年第二季度起全面下行[^S293] |
| 2028 年第一季度 | 基准情景各品类全面下跌；悲观情景从 2027 年第四季度开始下跌[^S294] | 不适用 |

现货市场率先变化。TrendForce 于 12 月 23 日报告称，DDR5 16Gb（2Gx8）价格自 12 月初以来已下跌 16%，即使大幅让价也难以吸引买盘。512Gb TLC 晶圆 12 月 21 日报 9.236 美元，较接近 22 美元的高点跌去一半以上，不过卖方态度已趋于坚挺，TrendForce 看到了初步的见底迹象。[^S292]现货量相对合约量较小，年底清库存又放大了跌幅。但它仍是唯一每日出清的价格，而且这一次比 NAND 合约价更早转向。

两种价格之所以能比以往背离得更久，原因在于长期协议。DRAM 采购量中有近一半受协议中价格上限的约束。[^S274]

| 供应商 | 已披露的合同覆盖 | 价格机制 |
|---|---|---|
| SK 海力士 | 14 家客户；2027–2028 年产能的 50% 以上；期限通常为五年[^S269] | 在约定区间内随市场浮动[^S269] |
| 美光 | 29 份照付不议协议；剩余履约义务约 1,720 亿美元，此前约为 1,000 亿美元；客户资金承诺 410 亿美元[^S300] | 订单储备按最低价格列示；部分上限价已低于市场价[^S300] |
| 闪迪 | 八家客户，约占 2028 财年位元的三分之二[^S302] | 公司自有的“新商业模式”协议[^S285] |
| 铠侠 | 2027 日历年产能已全部分配[^S302] | 未披露 |
| 三星 | 称有多年期协议，未给出占比[^S302] | 未披露 |

这些安排是双刃剑。价格区间和上限在 2026 年限制了供应商的上行收益；如果现货价继续下跌，价格下限和照付不议条款应能减缓公司所报平均售价的下滑。但它们无法保护未签约的另一半产出，而且在下行期的价值取决于客户是否履行最低承诺而不要求重新谈判。本轮周期中，还没有供应商经受过这一考验。

## 2026–2028 年情景框架

直到 2026 年年中，市场共同的基准情景仍是供应紧张持续到 2027 年底，与 SK 海力士的指引一致。[^S021]此后的事态已部分改变这一判断：服务器 DRAM 依然紧张，但 NAND 的拐点已提前到 2027 年第一季度，预测机构也给出了 DRAM 下跌的时间。[^S293][^S294]

| 情景 | 价格路径 | 驱动因素 | 可证实该情景的证据 |
|---|---|---|---|
| 基准（TrendForce） | DRAM 合约价涨幅在 2027 年逐步收窄，2027 年下半年持平，2028 年第一季度起下跌；NAND 从 2027 年第一季度起下跌[^S294][^S293] | 位元供应增长，加上 2028 年服务器出货放缓 | 2027 年年中前，DRAM 合约价季度涨幅低于 5% |
| 供应商观点 | 2027–2028 年 DRAM 比 2026 年更紧张；到 2030 年需求持续高于供应[^S271][^S269] | HBM 晶圆消耗比从约 3:1 升至 5:1 以上；企业采用 AI[^S271] | 长期协议以更高的价格下限续签；服务器 DRAM 合约价涨幅再度扩大 |
| 悲观（TrendForce） | DRAM 合约价从 2027 年第四季度开始下跌，2028 年跌速加快[^S294] | 服务器 OEM 削减库存、新兴算力云厂商收缩、出口管制收紧[^S294] | 客户要求推迟长期协议提货；北美云厂商下调资本开支指引 |

WSTS 对 2027 年 1.53 万亿美元的预测，并不像表面看来那么苛刻。2026 年第三季度 DRAM 收入为 1,926 亿美元，NAND 收入约 1,000 亿美元（按三星 280 亿美元、份额 27.9% 推算），合计接近 2,930 亿美元。假设位元持平，套用 TrendForce 对 2026 年第四季度的价格预测，约为 3,370 亿美元，年化 1.35 万亿美元。要达到该预测，还需增加约 14%；在价格持平的情况下，20% 出头的年度位元增长就接近能够补足这一缺口。[^S274][^S276][^S293][^S279][^S271]这也说明了风险所在：如果 2027 年合约价出现与近期现货价相当的跌幅，这一数字便无法实现。

需求指标好坏参半。美国五家大型买家 2026 年第三季度资本开支合计约 2,270 亿美元，2026 年合计指引为 8,030–8,280 亿美元，并预示 2027 年将继续增加。[^S301]然而，TrendForce 仍把 2027 年 AI 服务器出货增速预测下调至 28–29%，并预计 2028 年约为 8%，理由是出口管制、数据中心政策和零部件短缺。[^S296]中国云服务商从 2026 年第四季度初开始减少服务器 DRAM 需求，并削减了 2027 年企业级 SSD 订单。[^S294][^S293]

## 2016–2026 年价格周期回顾

存储器周期遵循反复出现的顺序：需求超预期、供应商获得定价权、资本开支跟进、位元增长、库存调整。2025–2026 年的不同之处在于价格反应的幅度，以及 2023 年亏损之后新增供应的滞后。

```mermaid
timeline
    title 2016–2026 年存储器价格周期
    2016 年 : 2015 年价格疲弱之后，DRAM 开始复苏
    2017 年 : 服务器与智能手机需求使 DRAM 供应趋紧
    2018 年 : 存储器利润率见顶，年底转向
    2019 年 : 库存调整，价格下跌
    2020 年 : 疫情改变需求结构，云与 PC 需求提前释放
    2021 年 : 物流紧张与电子产品需求支撑价格
    2022 年 : PC 疲软，库存累积
    2023 年 : 严重下行，供应商亏损并削减资本开支
    2024 年 : AI 加速器需求拉动 HBM 与高端 DRAM
    2025 年 : HBM 与企业级 SSD 需求消化产能，第四季度价格飙升
    2026 年上半年 : 合约价第一季度接近翻倍，第二季度上涨约 60%
    2026 年下半年 : 合约价涨幅放缓，现货价下跌，长期协议普及
```

上行阶段，零售价率先变动。一套 32GB 芝奇（G.Skill）DDR5-6000 内存从 2025 年 9 月的 124.99 美元涨至 12 月的 389.99 美元。[^S021]对终端设备的影响超出早期预测。2026 年 3 月，Gartner 预计 2026 年 PC 出货量下降 10.4%。[^S024]到 12 月，IDC 预测 PC 出货量 2026 年下降 13.9%、2027 年下降 11.2%，智能手机分别下降 14.0% 和 12.6%；2027 年智能手机销量将降至 9.53 亿部，为 2012 年以来首次低于 10 亿部。IDC 预计 2028 年下半年之前不会缓解。[^S313]

涨价还引发了诉讼。2026 年 6 月 25 日提交的一份拟议集体诉讼，指控三星、SK 海力士和美光串通限制 DRAM 供应。[^S025]11 月中旬，加利福尼亚北区联邦地区法院法官 Noël Wise 否决了三家公司提出的驳回起诉动议，认为新的指控足以支持存在共谋的合理推断。这是诉答阶段的裁定，并不等于认定存在违法行为。首次案件管理会议定于 2027 年 1 月 12 日举行，证据开示可能涉及配额分配标准和产能决策。[^S314]

## 当前短缺与 2027–2028 年展望

短缺背后的机制没有变化。按美光估算，每位元所需晶圆与标准 DRAM 相比，HBM3E 约为三倍，HBM4E 接近四倍，HBM5 超过五倍，因此 HBM 每次换代都会减少常规供应。[^S271]新洁净室空间投产缓慢：美光爱达荷州首座晶圆厂目标是 2027 年年中产出首批晶圆，SK 海力士龙仁一期目标是 2027 年第一季度，要再过几个季度才能形成可观产出。[^S272][^S273]

发生变化的是需求弹性。2026 年上半年，云服务商接受了涨价，其他客户为保住配额也只能跟进。[^S312]到 2026 年第四季度，这些其他客户已减少采购：消费类和移动需求正在收缩，中国云需求在出口管制下走弱，而 NAND 将最早面临供过于求，其 2027 年资本开支增长 26.7% 至 299 亿美元，位元增长 25–30%。[^S293][^S294][^S313]从更长周期看，设备支出也指向同一方向：SEMI 预计 2026 年 DRAM 设备销售额为 461 亿美元，增长 65%，2027 年再增长 43.2%。[^S280]

因此，保守的模型应当对各细分市场分别处理：NAND 合约价在 2027 年逐步走低；常规 DRAM 到 2027 年下半年持平，2027 年底至 2028 年初可能下跌；HBM 收入则凭借已签合约在 2027 年继续增长。

## 对数据库建模的启示

1. 把 HBM 视为 DRAM 加封装，并对其晶圆消耗单独建模，因为它对常规供应的影响超过其收入份额。
2. 把位元与价格分开。美光对 2027 年和 2028 年 DRAM 位元增长的展望均为 20% 出头，较为稳定；收入区间的差异来自价格。[^S271]
3. 每个份额数据都要记录来源和季度。TrendForce、Counterpoint 和 IDC 的统计范围不同，且 TrendForce 公布的 NAND 排名只包括前五大上榜供应商。[^S276][^S302][^S273]
4. 按供应商跟踪合同覆盖率和价格区间，因为公司所报平均售价在上涨和下跌时都会滞后于现货价。
5. 区分不同的统计口径。WSTS 的 1.02 万亿美元是年度产品类别预测，TrendForce 的 1,926 亿美元是季度供应商收入估算，美光的 HBM 数字则是厂商对潜在市场规模的看法。[^S279][^S274][^S271]

## 来源

[^S019]: Semiconductor industry on track to hit $1 trillion in sales in 2026, SIA predicts, Tom's Hardware, published 2026-02-06, https://www.tomshardware.com/tech-industry/semiconductors/semiconductor-industry-on-track-to-hit-usd1-trillion-in-sales-in-2026-sia-predicts-bumper-forecast-follows-usd791-7-billion-haul-for-2025
[^S021]: RAM is ruining everything, The Verge, published 2025-12-09, https://www.theverge.com/report/839506/ram-shortage-price-increases-pc-gaming-smartphones
[^S022]: NAND flash makers earned a record $46 billion in revenues over the first quarter of 2026, PC Gamer, published 2026-06-03, https://www.pcgamer.com/hardware/ssds/nand-flash-makers-earned-a-record-usd46-billion-in-revenues-over-the-first-quarter-of-2026-a-shocking-3-5-times-more-than-last-year/
[^S023]: SK hynix passes Samsung as South Korea's most valuable company, Tom's Hardware, published 2026-06-23, https://www.tomshardware.com/tech-industry/sk-hynix-passes-samsung-as-south-koreas-most-valuable-company-on-hbm-demand
[^S024]: Gartner predicts sub-$500 entry-level PC segment will disappear by 2028, PC Gamer, published 2026-03-02, https://www.pcgamer.com/hardware/gaming-pcs/top-analyst-firm-gartner-predicts-the-sub-usd500-entry-level-pc-segment-will-disappear-by-2028-along-with-worldwide-pc-shipment-decline-of-10-4-percent-in-2026/
[^S025]: Samsung, SK hynix, and Micron sued over alleged DRAM price fixing amid record memory costs, Tom's Hardware, published 2026-06-29, https://www.tomshardware.com/tech-industry/samsung-sk-hynix-and-micron-sued-over-alleged-dram-price-fixing-amid-record-memory-costs
[^S264]: Memory price surge begins to cool as consumers hit affordability limit, Tom's Hardware, published 2026-07-04, https://www.tomshardware.com/pc-components/ram/memory-price-surge-begins-to-cool-as-consumers-hit-affordability-limit-ai-demand-still-keeps-dram-and-nand-prices-climbing-through-q3-2026
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S272]: Micron Technology Form 10-Q for the quarter ended December 3, 2026, U.S. SEC, dated 2026-12-17, https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000044/mu-20261203.htm
[^S273]: SK hynix draft registration statement (Form DRS/A), U.S. SEC, submitted 2026-06-11, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526266801/filename1.htm
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S275]: SK hynix gains DRAM share as industry revenue jumps 24.5% to $192.6 billion (reproduces TrendForce ranking table), MLQ.ai, published 2026-12-01, https://mlq.ai/news/sk-hynix-gains-dram-share-as-industry-revenue-jumps-245-to-1926-billion/
[^S276]: Global Top Five NAND Flash Suppliers' Combined Revenue Rose by 25.2% QoQ in 3Q26, TrendForce, published 2026-12-02, https://www.trendforce.com/presscenter/news/20261202-13336.html
[^S277]: Gap between SK, Samsung in HBM market share narrows to single digits (Counterpoint data), The Korea Times, published 2026-12-13, https://www.koreatimes.co.kr/business/tech-science/20261213/gap-between-sk-samsung-in-hbm-market-share-narrows-to-single-digits
[^S278]: Global Semiconductor Sales Increase 5.9% Month-to-Month in October, Semiconductor Industry Association, published 2026-12-04, https://www.semiconductors.org/global-semiconductor-sales-increase-5-9-month-to-month-in-october/
[^S279]: WSTS lifts its 2027 chip market forecast to $2.6 trillion as memory tops $1 trillion, MLQ.ai, published 2026-12-02, https://mlq.ai/news/wsts-lifts-its-2027-chip-market-forecast-to-26-trillion-as-memory-tops-1-trillion/
[^S280]: SEMI Forecasts 35.1% Growth in Global Chip Equipment Market This Year, DRAM Tools Up 65%, The Elec, published 2026-12-16, https://www.thelec.net/news/articleView.html?idxno=16486
[^S285]: Sandisk Reports Fiscal First Quarter 2027 Financial Results, Sandisk via Business Wire/Yahoo Finance, published 2026-10-29, https://finance.yahoo.com/markets/stocks/articles/sandisk-reports-fiscal-first-quarter-200500680.html
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S295]: Samsung Poised to Reclaim HBM Revenue Leadership in 2027, TrendForce, published 2026-12-24, https://www.trendforce.com/presscenter/news/20261224-13372.html
[^S296]: 2027 AI Server Shipment Growth Forecast Cut to 28–29%, TrendForce, published 2026-12-23, https://www.trendforce.com/presscenter/news/20261223-13370.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S300]: Micron Q1 FY 2027 Earnings: $172B Backlog, Futurum Group, published 2026-12-18, https://futurumgroup.com/insights/micron-q1-fy-2027-contracted-backlog-reaches-172-billion/
[^S301]: AI hyperscalers are expected to finish the year spending $828 billion on capex, Business Insider via Yahoo Finance, published 2026-10-30, https://finance.yahoo.com/technology/ai/articles/ai-hyperscalers-expected-finish-spending-081101595.html
[^S302]: World NAND revenue of the top five listed suppliers rose 25.2% q/q (reproduces Counterpoint bit-shipment and LTA data), Custer Contexo Group, published 2026-12-03, https://custerconsulting.com/world-nand-flash-memory-revenue-of-the-top-five-listed-suppliers-rose-25-2-q-q-to-more-than-us-86-25-billion-in-the-third-quarter-of-2026-with-kioxia-up-40/
[^S310]: AI Server Demand Sustains Memory Contract Price Increases in 4Q26, While Consumer-Side Pressure Persists, TrendForce, published 2026-09-30, https://www.trendforce.com/presscenter/news/20260930-13258.html
[^S312]: Rapid Contract Price Surge Drives 1Q26 DRAM Industry Up 81% QoQ, TrendForce, published 2026-06-01, https://www.trendforce.com/presscenter/news/20260601-13070.html
[^S313]: Smartphones and PCs Forecast to Drop by Double Digits in 2027 as Memory Crisis Deepens, IDC, published 2026-12-02, https://www.idc.com/resource-center/blog/smartphones-and-pcs-forecast-to-drop-by-double-digits-in-2027/
[^S314]: U.S. Judge Rejects Samsung, SK hynix, Micron's DRAM Price-Fixing Dismissal Bid, Citing Plausible Collusion, TrendForce News, published 2026-11-16, https://www.trendforce.com/news/2026/11/16/news-u-s-judge-rejects-samsung-sk-hynix-microns-dram-price-fixing-dismissal-bid-citing-plausible-collusion/
