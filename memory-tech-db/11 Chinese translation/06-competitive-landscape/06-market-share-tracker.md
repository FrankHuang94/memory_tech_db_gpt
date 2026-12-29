# 存储器市场份额跟踪

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../06-competitive-landscape/06-market-share-tracker.md)

## 核心要点

- **DRAM 龙头易主。** 2025 年由 SK 海力士领先。按 TrendForce 数据，2026 年已公布的每个季度都由三星领先，第三季度三星为 37.8%，SK 海力士为 28.7%。[^S274][^S273]
- **三大厂商合计已跌破 DRAM 市场的 90%。** 2026 年第三季度三家合计份额为 87.1%。长鑫存储（CXMT）占 9.1%；按 Counterpoint 序列，其 2025 年年中的份额约为 4–5%。[^S274][^S275][^S474]
- **HBM 差距缩小到九个百分点。** Counterpoint 数据显示，2026 年第三季度 SK 海力士为 44%，三星 35%，美光 21%。TrendForce 预测三星将在 2027 年以 40% 居首。[^S277][^S295]
- **NAND 是集中度最低的市场。** 三星以 27.9% 领先，另有四家供应商的份额在 11% 至 18% 之间。长江存储（YMTC）按 Counterpoint 数据为 13%，未列入 TrendForce 的上市公司排名。[^S276][^S302]
- **口径不同，结论也不同。** 对同一时期，TrendForce、Counterpoint 和 IDC 的数据相差一至两个百分点；Counterpoint 还在三个月内修订了自己的 2026 年第二季度 HBM 份额，每家厂商变动一至两个百分点。[^S474]

本章是供应商份额的记分板。预测数据只在注明时才列入。每一行都保留测算日期、产品范围和发布机构，因为 DRAM、HBM 和 NAND 的变化节奏不同。常规 DRAM 份额随服务器 DDR5、LPDDR 和合约时点波动；HBM 份额取决于加速器认证和年度价格谈判；NAND 份额取决于企业级 SSD 占比和中国产能。

```mermaid
flowchart LR
    DRAM["DRAM 2026 年第三季度<br/>TrendForce，1,926 亿美元"] --> D1["三星 37.8%<br/>SK 海力士 28.7%<br/>美光 20.6%<br/>长鑫存储 9.1%"]
    HBM["HBM 2026 年第三季度<br/>Counterpoint，营收"] --> H1["SK 海力士 44%<br/>三星 35%<br/>美光 21%"]
    NAND["NAND 2026 年第三季度<br/>TrendForce，上市厂商"] --> N1["三星 27.9%<br/>SK 海力士集团 17.6%<br/>铠侠 15%<br/>美光 14.5%<br/>闪迪 11%"]
    D1 --> R["三大厂商合计低于 90%"]
    H1 --> R2["预计 2027 年龙头易主"]
    N1 --> R3["按 Counterpoint 口径<br/>长江存储 13%"]
```

## 当前份额快照

| 细分市场 | 时期 | 供应商 | 份额 | 营收 | 发布机构 |
|---|---|---|---:|---:|---|
| DRAM | 2026 年第三季度 | 三星 | 37.8% | 728 亿美元 | TrendForce[^S274] |
| DRAM | 2026 年第三季度 | SK 海力士 | 28.7% | 553 亿美元 | TrendForce[^S274] |
| DRAM | 2026 年第三季度 | 美光 | 20.6% | 398 亿美元 | TrendForce[^S274] |
| DRAM | 2026 年第三季度 | 长鑫存储 | 9.1% | 176 亿美元 | TrendForce 表格，转载[^S275] |
| DRAM | 2026 年第三季度 | 南亚科技 | 2.2% | 42 亿美元 | TrendForce[^S274][^S275] |
| DRAM | 2026 年第三季度 | 华邦电子 | 0.8% | 15 亿美元 | TrendForce[^S274][^S275] |
| HBM | 2026 年第三季度 | SK 海力士 | 44% | 无数据 | Counterpoint[^S277] |
| HBM | 2026 年第三季度 | 三星 | 35% | 无数据 | Counterpoint[^S277] |
| HBM | 2026 年第三季度 | 美光 | 21% | 无数据 | Counterpoint[^S277] |
| NAND | 2026 年第三季度 | 三星 | 27.9% | 280 亿美元 | TrendForce[^S276] |
| NAND | 2026 年第三季度 | SK 海力士与 Solidigm | 约 17.6% | 177 亿美元以上 | TrendForce 营收；份额为推算[^S276] |
| NAND | 2026 年第三季度 | 铠侠 | 15% | 150 亿美元以上 | TrendForce[^S276] |
| NAND | 2026 年第三季度 | 美光 | 14.5% | 145 亿美元 | TrendForce[^S276] |
| NAND | 2026 年第三季度 | 闪迪 | 11.0% | 110 亿美元以上 | TrendForce[^S276] |
| NAND | 2026 年第三季度 | 长江存储 | 13% | 无数据 | Counterpoint[^S475] |
| 企业级 SSD | 2026 年第二季度 | 三星 / SK 海力士集团 / 美光 | 35.1% / 21.1% / 17.1% | 无数据 | TrendForce[^S469] |

```mermaid
pie title DRAM 营收份额，2026 年第三季度（TrendForce）
    "三星" : 37.8
    "SK 海力士" : 28.7
    "美光" : 20.6
    "长鑫存储" : 9.1
    "南亚科技" : 2.2
    "华邦电子" : 0.8
    "其他" : 0.8
```

```mermaid
pie title HBM 营收份额，2026 年第三季度（Counterpoint）
    "SK 海力士" : 44
    "三星" : 35
    "美光" : 21
```

```mermaid
pie title NAND 营收份额，2026 年第三季度（TrendForce，上市厂商）
    "三星" : 27.9
    "SK 海力士集团" : 17.6
    "铠侠" : 15
    "美光" : 14.5
    "闪迪" : 11
    "其他（含长江存储）" : 14
```

## 季度历史

### DRAM 营收份额

| 季度 | 三星 | SK 海力士 | 美光 | 长鑫存储 | 发布机构 |
|---|---:|---:|---:|---:|---|
| 2025 年第二季度 | 32% | 38% | 23% | 无数据 | Counterpoint，2025 年发布值[^S021] |
| 2025 年第三季度 | 33% | 33% | 26% | 5% | Counterpoint[^S474] |
| 2025 年第四季度 | 36% | 32% | 22% | 8% | Counterpoint[^S474] |
| 2026 年第一季度 | 38% | 29% | 22% | 8% | Counterpoint[^S474] |
| 2026 年第二季度 | 38% | 25% | 24% | 10% | Counterpoint[^S474] |
| 2026 年第三季度 | 38% | 29% | 21% | 9% | Counterpoint[^S474] |
| 2026 年第二季度 | 39.4% | 24.9% | 23.3% | 9.5% | TrendForce[^S275] |
| 2026 年第三季度 | 37.8% | 28.7% | 20.6% | 9.1% | TrendForce[^S275] |
| 2025 财年 | 无数据 | 34.8% | 无数据 | 无数据 | IDC，引自 SK 海力士申报文件[^S273] |
| 2025 财年 | 34% | 35% | 无数据 | 6% | Counterpoint[^S479] |
| 2026 财年估计 | 38% | 28% | 22% | 9% | Counterpoint[^S479] |

Counterpoint 现行版本将 2025 年第二季度重述为 SK 海力士 39%、三星 33%、美光 22%、长鑫存储 4%。[^S474]2025 年 12 月时，这一市场被描述为三强垄断，合计占 93%，其他供应商均不超过 5%。[^S021]按营收计算，这一描述已不再成立。价格对这一变化的影响不亚于晶圆产能。2026 年上半年常规 DRAM 价格大幅上涨，而 HBM 价格滞后，这有利于三星，不利于 HBM 占比较高的 SK 海力士。[^S480]2026 年第三季度，服务器产品涨价帮助 SK 海力士回升 3.8 个百分点。[^S274][^S275]

### HBM 营收份额

| 时期 | SK 海力士 | 三星 | 美光 | 发布机构与口径 |
|---|---:|---:|---:|---|
| 2025 年 | 61% | 17% | 21% | Tom's Hardware 报道[^S023] |
| 2025 年 | 63.2% | 无数据 | 无数据 | IDC，营收[^S273] |
| 2025 年第三季度 | 56% | 23% | 21% | Counterpoint，营收[^S474] |
| 2025 年第四季度 | 57% | 22% | 21% | Counterpoint，营收[^S474] |
| 2026 年第一季度 | 58% | 21% | 21% | Counterpoint，营收[^S474] |
| 2026 年第二季度 | 52% | 31% | 17% | Counterpoint，营收，12 月修订值[^S474] |
| 2026 年第三季度 | 44% | 35% | 21% | Counterpoint，营收[^S277] |
| 2026 年估计 | 45% | 34% | 21% | TrendForce，营收[^S295] |
| 2026 年估计 | 46% | 31% | 无数据 | Counterpoint，出货量[^S480] |

Counterpoint 的页面仍保留较早的 2026 年第二季度版本，数据分别为 50%、33% 和 18%。[^S474]凡引用三星 2026 年第二季度为 33% 的章节，采用的都是该版本。

### 2027 年 HBM 份额预测

| 发布机构 | 三星 | SK 海力士 | 美光 | 口径 |
|---|---:|---:|---:|---|
| TrendForce，2026 年 12 月 24 日 | 40% | 32% | 23% | 营收预测[^S295] |
| Counterpoint，2026 年 12 月 26 日 | 40% | 37% | 无数据 | 出货量预测[^S480] |

以上均为预测，且衡量的对象不同。如果两者都准确，说明 SK 海力士的 HBM 出货量份额将高于营收份额，这与 TrendForce 的看法一致，即其与英伟达（NVIDIA）的合同定价略低于竞争对手。[^S295]TrendForce 对 2027 年的三项数据合计为 95%，2026 年则为 100%；新闻稿没有说明其余部分归属何方。

### NAND 营收份额

| 季度 | 三星 | SK 海力士集团 | 铠侠 | 美光 | 闪迪 | 长江存储 | 发布机构 |
|---|---:|---:|---:|---:|---:|---:|---|
| 2025 年第三季度 | 31% | 18% | 16% | 12% | 12% | 10% | Counterpoint[^S475] |
| 2025 年第四季度 | 27% | 22% | 15% | 12% | 12% | 12% | Counterpoint[^S475] |
| 2026 年第一季度 | 29% | 18% | 14% | 13% | 13% | 14% | Counterpoint[^S475] |
| 2026 年第二季度 | 28% | 19% | 14% | 15% | 11% | 14% | Counterpoint[^S475] |
| 2026 年第三季度 | 28% | 19% | 15% | 14% | 11% | 13% | Counterpoint[^S475] |
| 2026 年第三季度 | 27.9% | 约 17.6% | 15% | 14.5% | 11.0% | 无数据 | TrendForce[^S276] |
| 2025 财年 | 无数据 | 20.9% | 无数据 | 无数据 | 无数据 | 无数据 | IDC，引自 SK 海力士申报文件[^S273] |

长江存储的上升靠的是出货量。2026 年第三季度，其位元出货量同比增长 49.8%，排名第三；但由于很少销售企业级 SSD，营收仅排第五。[^S302][^S475]更早一篇媒体报道引用同一 Counterpoint 序列称，长江存储 2026 年第一季度份额为 13%，企业级 SSD 占 NAND 市场的 40%，并预测到 2026 年底将超过 60%。[^S022]

## 口径说明：TrendForce、Counterpoint 与 IDC

| 发布机构 | 引用前须知 |
|---|---|
| TrendForce | 以美元计的营收排名，按自定汇率折算。[^S275]NAND 新闻稿涵盖前五大上市供应商，因此长江存储只计入“其他”。DRAM 包含 HBM。 |
| Counterpoint | 四舍五入到整数百分点，因此各列合计可能为 99–101%。包含长江存储和长鑫存储。对以往季度的重述不另行通知。 |
| IDC | 自然年份额，引自 SK 海力士在美国的申报文件。DRAM 包含 HBM；SK 海力士的 NAND 包含 Solidigm。[^S273] |
| 公司表态 | 三星称其 2026 年第三季度 HBM 份额与整体 DRAM 份额持平，这与 35% 对 38% 的数据大体相符，但公司没有给出数字。[^S346] |

各公司财年不同也会造成干扰。TrendForce 的美光 2026 年第三季度 DRAM 营收为 397.5 亿美元，对应的是美光截至 2026 年 9 月 3 日的财季（398 亿美元）。[^S274][^S368]截至 12 月的财季为 465 亿美元，将计入 2026 年第四季度排名。[^S271]

## 解读规则

第一，优先采用营收份额，并注明口径。HBM 的每位元价格通常高于 DDR5，因此 HBM 营收份额一般会高估实物份额。2026 年这一关系发生逆转：韩国友进投资证券（Eugene Investment & Securities）估算，HBM 平均价格为每 Gb 1.61 美元，低于通用 DRAM 的 1.82 美元；到 2027 年，HBM 将以 3.52 美元重新高于通用 DRAM 的 2.36 美元。[^S480]

第二，区分市场份额与配额分配权。总份额较低的供应商如果掌握稀缺产品，影响力可能更大。长江存储占 NAND 的 13%，却并未因此对超大规模云厂商的存储采购形成影响力；SK 海力士的 HBM 份额虽在下降，营业利润率仍达 80%。[^S475][^S269]

第三，把份额与合同覆盖率结合起来看。SK 海力士 2027–2028 年一半以上的产能已签长期协议（LTA）；TrendForce 称，多数 NAND 供应商已分配出 2027 年约一半的产能。[^S269][^S276]已签约的数量使份额更稳定，也使现货价波动的参考意义下降。

第四，把份额与产能结合起来看。据报道，2026 年 DRAM 产能方面，三星约为 72 万–75 万片/月，SK 海力士为 59.5 万片/月，美光为 37 万片/月。[^S476][^S467]长鑫存储约为 32 万片/月。[^S485]也就是说，长鑫存储的晶圆产能接近美光，营收却不到美光的一半，这一差距反映了制程、密度和产品结构的不同。参见[晶圆厂产能与资本开支跟踪](07-fab-capacity-capex-tracker.md)。

## 季度更新模板

| 更新项目 | 必填字段 | 意义 |
|---|---|---|
| DRAM 份额 | 季度、发布机构、营收、份额、是否包含 HBM | 判断 SK 海力士 2026 年第三季度的回升能否延续 |
| HBM 份额 | 季度、营收或出货量口径、世代结构 | HBM4 与 HBM4E 定价决定 2027 年预测 |
| NAND 份额 | 季度、上市厂商或全部厂商、企业级 SSD 占比 | 只统计上市厂商的排名看不到长江存储 |
| 产能 | 各厂区投片量、来源标注 | 区分价格驱动与供应驱动的份额变化 |
| 价格 | DRAM、HBM、NAND 的合约价方向 | 把份额换算为营收 |
| 修订 | 新旧数值，均注明日期 | 避免混用同一序列的不同版本 |

## 关键指标观察清单

**三大厂商 DRAM 份额。** 本章此前采用的门槛是 90%，如今已经跌破：按 TrendForce 数据为 87.1%，按 Counterpoint 取整数据为 88%。[^S274][^S474]变化主要来自长鑫存储，其计划到 2027 年把产能从约 32 万片/月提高到 42 万片/月。[^S485]

**SK 海力士 HBM 份额。** 2026 年年中的检验标准是，HBM4 爬坡后能否保持在 50% 以上，结果未能做到。下一个检验标准是 TrendForce 对 2027 年的预测值 32%。[^S295]

**美光 HBM 份额。** 多数季度稳定在 21%。若 2027 年升至 23% 以上，将超出预测，并说明其赢得了 NVHBM 或 ASIC 订单。[^S295]

**企业级 SSD 占比。** 2026 年第二季度，三星以 35.1% 的份额居企业级 SSD 营收首位。[^S469]鉴于 NAND 合约价预计从 2027 年第一季度起下跌，企业级产品占比较高的供应商，营收份额损失应较小。[^S293]

**管制下的中国份额。** 长鑫存储和长江存储在常规 DRAM 和 NAND 市场已不容忽视。两家公司都未批量出货 HBM，据报道长鑫存储 HBM3E 的良率为 20–30%。[^S287]

**影响数据的法律风险。** 2026 年 6 月提起的美国 DRAM 供应集体诉讼仍在推进，法院已于 11 月 14 日驳回被告的撤案动议。法院认为指控具有合理性，并未认定存在合谋。[^S025][^S314]

## 维护说明

每个季度新增一行，旧行连同日期原样保留。发布机构重述某一季度时，同时记录两个数值。接下来的既定数据来源是 2027 年 1 月的公司业绩，随后是 TrendForce 和 Counterpoint 的 2026 年第四季度排名。SEMI 曾以晶圆厂建设需要数年为由，游说反对政府干预存储器供应；这也提醒我们，价格早在晶圆产能变化之前就能改变份额。[^S194]

## 来源

[^S021]: RAM is ruining everything, The Verge, published 2025-12-09, https://www.theverge.com/report/839506/ram-shortage-price-increases-pc-gaming-smartphones
[^S022]: NAND flash makers earned a record $46 billion in revenues over the first quarter of 2026, PC Gamer, published 2026-06-03, https://www.pcgamer.com/hardware/ssds/nand-flash-makers-earned-a-record-usd46-billion-in-revenues-over-the-first-quarter-of-2026-a-shocking-3-5-times-more-than-last-year/
[^S023]: SK hynix passes Samsung as South Korea's most valuable company, Tom's Hardware, published 2026-06-23, https://www.tomshardware.com/tech-industry/sk-hynix-passes-samsung-as-south-koreas-most-valuable-company-on-hbm-demand
[^S025]: Samsung, SK hynix, and Micron sued over alleged DRAM price fixing amid record memory costs, Tom's Hardware, published 2026-06-29, https://www.tomshardware.com/tech-industry/samsung-sk-hynix-and-micron-sued-over-alleged-dram-price-fixing-amid-record-memory-costs
[^S194]: SK hynix, Samsung, Micron among semiconductor industry group lobbying against government intervention on domestic memory chip supply, Tom's Hardware, published 2026-07-03, https://www.tomshardware.com/tech-industry/sk-hynix-samsung-micron-among-semiconductor-industry-group-lobbying-against-government-intervention-on-domestic-memory-chip-supply-says-move-would-worsen-situation-suggests-tax-deductions-on-consumer-electronics-instead
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S273]: SK hynix draft registration statement (Form DRS/A), U.S. SEC, submitted 2026-06-11, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526266801/filename1.htm
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S275]: SK hynix gains DRAM share as industry revenue jumps 24.5% to $192.6 billion (reproduces TrendForce ranking table), MLQ.ai, published 2026-12-01, https://mlq.ai/news/sk-hynix-gains-dram-share-as-industry-revenue-jumps-245-to-1926-billion/
[^S276]: Global Top Five NAND Flash Suppliers' Combined Revenue Rose by 25.2% QoQ in 3Q26, TrendForce, published 2026-12-02, https://www.trendforce.com/presscenter/news/20261202-13336.html
[^S277]: Gap between SK, Samsung in HBM market share narrows to single digits (Counterpoint data), The Korea Times, published 2026-12-13, https://www.koreatimes.co.kr/business/tech-science/20261213/gap-between-sk-samsung-in-hbm-market-share-narrows-to-single-digits
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S295]: Samsung Poised to Reclaim HBM Revenue Leadership in 2027, TrendForce, published 2026-12-24, https://www.trendforce.com/presscenter/news/20261224-13372.html
[^S302]: World NAND revenue of the top five listed suppliers rose 25.2% q/q (reproduces Counterpoint bit-shipment and LTA data), Custer Contexo Group, published 2026-12-03, https://custerconsulting.com/world-nand-flash-memory-revenue-of-the-top-five-listed-suppliers-rose-25-2-q-q-to-more-than-us-86-25-billion-in-the-third-quarter-of-2026-with-kioxia-up-40/
[^S346]: Samsung Electronics Q3 2026 Earnings Call Transcript, ROIC AI, published 2026-10-29, https://www.roic.ai/quote/KRX-005930/transcripts/2026-year/3-quarter
[^S467]: Samsung's slow start in the HBM race may pay off, Aju Press, published 2026-12-22, https://www.ajupress.com/view/20261222162622116
[^S469]: Samsung Reportedly to Complete Xi'an Fab Upgrade for V9 NAND by Late 2027 amid Rising AI SSD Demand, TrendForce News, published 2026-11-24, https://www.trendforce.com/news/2026/11/24/news-samsung-reportedly-to-complete-xian-fab-upgrade-for-v9-nand-by-late-2027-amid-rising-ai-ssd-demand/
[^S314]: U.S. Judge Rejects Samsung, SK hynix, Micron's DRAM Price-Fixing Dismissal Bid, Citing Plausible Collusion, TrendForce News, published 2026-11-16, https://www.trendforce.com/news/2026/11/16/news-u-s-judge-rejects-samsung-sk-hynix-microns-dram-price-fixing-dismissal-bid-citing-plausible-collusion/
[^S474]: Global DRAM and HBM Market Share: Quarterly, Counterpoint Research, published 2026-12-10, https://counterpointresearch.com/en/insights/global-dram-and-hbm-market-share
[^S475]: Global NAND Memory Market Share: Quarterly, Counterpoint Research, published 2026-12-10, https://counterpointresearch.com/en/insights/global-nand-memory-market-share
[^S476]: Perennial No. 3 bets big on US chip revival to close gap with Samsung, SK hynix, The Herald Business, published 2026-12-02, https://biz.heraldcorp.com/article/10956983
[^S479]: Samsung to retake DRAM crown (Counterpoint data), Electronics Weekly, published 2026-12-28, https://www.electronicsweekly.com/news/business/samsung-to-retake-dram-crown-2026-12/
[^S480]: Samsung Set to Overtake SK hynix in HBM After DRAM Reversal (Counterpoint data), Seoul Economic Daily, published 2026-12-26, https://en.sedaily.com/business/2026/12/26/samsung-set-to-overtake-sk-hynix-in-hbm-after-dram-reversal
[^S368]: Micron FQ4 2026 Financial Results presentation, Micron Technology, published 2026-09-30, https://s25.q4cdn.com/621799436/files/doc_financials/2026/q4/Q4-26-Earnings-Deck.pdf
[^S485]: CXMT, YMTC Ramp Memory Capacity, but China's AI, Cloud Boom Could Soak Up New Supply Through 2027, TrendForce News, published 2026-09-24, https://www.trendforce.com/news/2026/09/24/news-cxmt-ymtc-ramp-memory-capacity-but-chinas-ai-cloud-boom-could-soak-up-new-supply-through-2027/
