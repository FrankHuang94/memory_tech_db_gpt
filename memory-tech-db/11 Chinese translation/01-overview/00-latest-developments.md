# 最新进展：2026 年 7 月至 12 月

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../01-overview/00-latest-developments.md)

本章汇总 2026 年 7 月版之后的变化，建议先读。每一条都链接到提供细节的章节。

## 核心要点

- 按金额计算，存储器已占芯片行业一半以上。WSTS 预测 2026 年存储器销售额约为 1.02 万亿美元，同比增长约 345%；2027 年为 1.53 万亿美元。[^S279]
- 三星重回 DRAM 第一，并被预测将夺回 HBM 第一。第三季度三星占 DRAM 营收的 37.8%，SK 海力士为 28.7%；TrendForce 预计 2027 年 HBM 营收中三星占 40%，SK 海力士占 32%。[^S274][^S295]
- 价格周期出现分化。第四季度合约价仍在上涨，但 12 月 DDR5 现货价下跌 16%，512Gb NAND 晶圆价格从 22 美元跌至约 9 美元。[^S274][^S292]
- HBM 的竞争焦点已转向基底裸片和堆叠数量。由于客户希望获得更多堆叠，SK 海力士于 12 月 27 日开始量产 8 层、32GB 的 HBM4E；英伟达（NVIDIA）、美光等公司则在开发定制版本。[^S282][^S271]
- 政策风险在 12 月急剧上升。美国国会通过《出口管制现代化法案》（Export Controls Modernization Act），管制范围延伸至盟国设备厂商以及在华设备维护服务。[^S289]

## 哪些数字变了

| 指标 | 2026 年 7 月版 | 2026 年 12 月版 |
|---|---|---|
| 2026 年半导体销售额 | 预计约 1 万亿美元（SIA，2 月） | 预测 1.80 万亿美元（WSTS，12 月）[^S278] |
| 2026 年存储器销售额 | 当时最近的完整年度为 2025 年，2,231 亿美元 | 预测约 1.02 万亿美元[^S279] |
| DRAM 营收第一 | SK 海力士，38%（2025 年第二季度，Counterpoint） | 三星，37.8%（2026 年第三季度，TrendForce）[^S274] |
| DRAM 三大厂商合计份额 | 93%（2025 年第二季度） | 87.1%（2026 年第三季度）；长鑫存储（CXMT）为 9.1%[^S275] |
| HBM 营收第一 | SK 海力士，61%（2025 年） | SK 海力士 44%，三星 35%，美光 21%（2026 年第三季度，Counterpoint）[^S277] |
| NAND 季度营收 | 460 亿美元（2026 年第一季度，全市场） | 前五大厂商合计超过 862.5 亿美元（2026 年第三季度）[^S276] |
| 美光季度营收 | 414.6 亿美元（截至 2026 年 5 月的季度） | 636.1 亿美元（截至 2026 年 12 月 3 日的季度）[^S271] |
| 2026 年半导体设备销售额 | 数据库未收录 | 预测 1,820 亿美元，其中 DRAM 设备增长 65%[^S280] |

DRAM 和 HBM 两行在两版之间采用了不同研究机构的数据和定义，因此变化方向比具体幅度更可靠。完整序列见[市场份额跟踪](../06-competitive-landscape/06-market-share-tracker.md)。

## 时间线

```mermaid
timeline
    title 2026 年下半年存储器大事
    7 月 : SK 海力士在纳斯达克募资 265 亿美元 : JEDEC 发布 SPHBM4 : 英伟达与 SK 集团签署意向书 : 长鑫存储在上海上市
    8 月 : 首个 HBF 规范发布 : 英伟达发布 NVHBM : SK 海力士投资的特殊目的公司成为铠侠最大股东 : 长江存储提交上市申请
    9 月至 10 月 : 美光公布不采用 4F² 的 DRAM 路线图 : SK 海力士与三星公布创纪录季度业绩 : 闪迪与铠侠公布创纪录季度业绩
    11 月 : TrendForce 预测 NAND 于 2027 年、DRAM 于 2028 年降价 : UCIe 4.0 发布，DDR6 预览公布 : BIS 出台远程访问规则 : 操纵价格案未被驳回
    12 月 : 美光 2027 年 HBM 售罄 : 国会通过出口管制现代化法案 : SK 海力士量产 HBM4E : 长鑫存储被移出五角大楼清单
```

## 技术

**HBM4 已成为主力量产产品，HBM4E 也已启动。** SK 海力士称，HBM4 在第三季度进入全面量产，第四季度的出货量和营收都将超过 HBM3E。[^S269]其 HBM4E 单引脚速率超过 16 Gb/s，能效比自家 HBM4 提高 20% 以上，采用 1c DRAM 和 12nm 基底裸片。[^S282]美光正在送样 HBM4E，并预计 2027 年初 HBM4 的位元出货量将超过 HBM3E。[^S271]参见 [HBM 代际](../03-hbm-deep-dive/02-hbm-generations.md)和 [HBM4E、定制 HBM 与基底裸片](../03-hbm-deep-dive/06-hbm4e-custom-hbm-base-die.md)。

**客户用堆叠高度换取堆叠数量。** 8 层堆叠的容量较小，但消耗的良品裸片也更少，因此同样的 DRAM 供给可以产出更多 HBM 堆叠。由于基底裸片的成本分摊到更少的层数，TrendForce 预计 2027 年 8 层产品的每 Gb 单价将高出 10–20%。[^S297]英伟达尚未公布 Rubin Ultra 的最终内存配置。

**基底裸片是争夺的焦点。** 英伟达的 NVHBM 把自家内存控制器移入 HBM 基底裸片，并通过 NVLink Fusion 向合作伙伴开放。英伟达宣称，与 HBM4E 相比，带宽最多提高 30%，HBM 功耗降低 15%。[^S298]美光表示，NVHBM 是首个定制 HBM4E 方案，公司还与一家未具名客户签订了定制 HBM5 项目。[^S271]

**闪存向处理器靠近。** 首个 HBF 规范涵盖最高 512GB 的堆叠，采用 UCIe 接口，Google 和 Tenstorrent 已加入联盟。[^S284]截至 12 月下旬，未发现样品出货的确认消息。参见 [HBF 标准化](../04-hbf-emerging-tech/02-hbf-standardization.md)。

**DRAM 微缩路线出现分歧。** 美光将把 6F² 单元沿用至 1-delta 节点，在 1-epsilon 节点引入晶圆键合，并跳过 4F²；三星、SK 海力士和长鑫存储则推进 4F²。[^S299]参见 [DRAM 微缩：4F² 与 3D DRAM](../09-research-frontier/04-dram-scaling-4f2-3d-dram.md)。

## 公司

| 公司 | 最近季度 | 主要变化 |
|---|---|---|
| 三星 | 营收 195.3 万亿韩元，营业利润 107.4 万亿韩元（2026 年第三季度）[^S270] | HBM4 销售放量；基底裸片带动代工业务盈利改善；泰勒晶圆厂将于 2027 年投产 |
| SK 海力士 | 营收 104.6 万亿韩元，营业利润 83.3 万亿韩元（2026 年第三季度）[^S269] | 在纳斯达克上市；长期协议覆盖 2027–2028 年一半以上产能；三星增长更快，SK 海力士的 HBM 份额下降 |
| 美光 | 营收 636.1 亿美元，非 GAAP 毛利率 87.0%（截至 12 月 3 日的季度）[^S271] | 2027 年 HBM 售罄；在纽约州马西（Marcy）投资 250 亿美元建设封装基地；与苹果签订协议 |
| 铠侠 | 营收 2.48 万亿日元，非 GAAP 营业利润率 80%（7 月至 9 月）[^S286] | 重回 NAND 第三；贝恩资本退出 |
| 闪迪 | 营收 110.3 亿美元，非 GAAP 毛利率 85.1%（截至 10 月 2 日的季度）[^S285] | 数据中心销售额环比增长 61% |
| 长鑫存储 | 营收 2,690 亿元人民币，净利润 1,320 亿元人民币（前九个月）[^S287] | 在上海上市；约占全球 DRAM 营收的 9%；被移出五角大楼 1260H 清单[^S622] |
| 长江存储（YMTC） | NAND 位元出货量第三，营收第五（2026 年第三季度）[^S302] | 在上海提交上市申请，11 月暂缓发行[^S510]；正在开发 DRAM |

## 市场与周期

对于 2027 年和 2028 年，供应商与预测机构看法不一。SK 海力士预计需求超过供给的局面将持续到 2030 年，美光预计 2027 年和 2028 年的 DRAM 供应比 2026 年更紧。[^S269][^S271]TrendForce 则预计，NAND 合约价将在 2027 年第一季度小幅下滑，并从第二季度起全面下跌；常规 DRAM 在基准情景下从 2028 年第一季度开始下跌，在悲观情景下从 2027 年第四季度开始下跌。[^S293][^S294]

10 月以来有四项变化支持较为谨慎的判断：

- 中国云厂商削减了服务器 DRAM 和企业级 SSD 订单。[^S294][^S293]
- TrendForce 将 2027 年 AI 服务器出货增速预测从 36% 下调至 28–29%，并预计 2028 年约为 8%。[^S296][^S634]
- DDR5 和 NAND 现货价下跌，合约价仍然坚挺。[^S292]
- 近一半的 DRAM 采购量受长期协议的价格上限约束，进一步涨价的空间有限。[^S274]

另一方面，超大规模云厂商在 10 月表示 2027 年将继续增加支出，合约价格下限和客户预付款也为供应商提供了以往周期所没有的保护。[^S301][^S300]各情景见[供需周期](../10-macro-drivers/02-supply-demand-cycle.md)，价格序列见[价格与合约跟踪](../10-macro-drivers/04-memory-pricing-contracts-tracker.md)。

## 政策

《出口管制现代化法案》于 12 月 20 日在参议院通过，12 月 21 日在众议院以 331 比 0 通过。法案要求盟国政府与美国的设备管制保持一致，把管制延伸到设备维护服务，并豁免总部设在其他国家的公司在中国已有的晶圆厂。[^S289]总统于 12 月 27 日表示不会签署，但会让法案自动成为法律；据报道，生效时间约为 2027 年 1 月 1 日。[^S290][^S624]法案点名的管制对象包括浸没式光刻机、热压键合机和混合键合设备。[^S291]

三星和 SK 海力士面临更近的期限。两家公司向中国晶圆厂运入美国设备的年度许可证将于 2026 年 12 月 31 日到期，截至 12 月 28 日尚无 2027 年续期的报道。[^S624]参见[地缘政治与出口管制](../10-macro-drivers/03-geopolitics-export-controls.md)。

## 本版新增章节

| 章节 | 回答的问题 |
|---|---|
| [HBM4E、定制 HBM 与基底裸片](../03-hbm-deep-dive/06-hbm4e-custom-hbm-base-die.md) | 谁控制 DRAM 堆叠下方的逻辑层 |
| [AI 存储与键值缓存](../04-hbf-emerging-tech/04-ai-storage-kv-cache-essd.md) | 推理如何把 SSD 变成内存层级的一环 |
| [LPDDR、GDDR、DDR 与模组系列](../05-other-emerging-memory/05-lpddr-gddr-ddr-module-families.md) | 哪些主流 DRAM 产品在争夺 AI 服务器 |
| [晶圆厂产能与资本开支跟踪](../06-competitive-landscape/07-fab-capacity-capex-tracker.md) | 新增位元来自哪里，何时释放 |
| [DRAM 微缩：4F² 与 3D DRAM](../09-research-frontier/04-dram-scaling-4f2-3d-dram.md) | 1c 之后的路线 |
| [价格与合约跟踪](../10-macro-drivers/04-memory-pricing-contracts-tracker.md) | 价格如何形成，合约能保护什么 |
| [术语表](../11-reference/01-glossary.md)、[标准跟踪](../11-reference/02-standards-tracker.md)、[交易与催化事件](../11-reference/03-deals-litigation-catalysts.md) | 参考资料 |

## 来源

[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S270]: Samsung Electronics Announces Third Quarter 2026 Results, Samsung Global Newsroom, published 2026-10-29, https://news.samsung.com/global/samsung-electronics-announces-third-quarter-2026-results
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S275]: SK hynix gains DRAM share as industry revenue jumps 24.5% to $192.6 billion (reproduces TrendForce ranking table), MLQ.ai, published 2026-12-01, https://mlq.ai/news/sk-hynix-gains-dram-share-as-industry-revenue-jumps-245-to-1926-billion/
[^S276]: Global Top Five NAND Flash Suppliers' Combined Revenue Rose by 25.2% QoQ in 3Q26, TrendForce, published 2026-12-02, https://www.trendforce.com/presscenter/news/20261202-13336.html
[^S277]: Gap between SK, Samsung in HBM market share narrows to single digits (Counterpoint data), The Korea Times, published 2026-12-13, https://www.koreatimes.co.kr/business/tech-science/20261213/gap-between-sk-samsung-in-hbm-market-share-narrows-to-single-digits
[^S278]: Global Semiconductor Sales Increase 5.9% Month-to-Month in October, Semiconductor Industry Association, published 2026-12-04, https://www.semiconductors.org/global-semiconductor-sales-increase-5-9-month-to-month-in-october/
[^S279]: WSTS lifts its 2027 chip market forecast to $2.6 trillion as memory tops $1 trillion, MLQ.ai, published 2026-12-02, https://mlq.ai/news/wsts-lifts-its-2027-chip-market-forecast-to-26-trillion-as-memory-tops-1-trillion/
[^S280]: SEMI Forecasts 35.1% Growth in Global Chip Equipment Market This Year, DRAM Tools Up 65%, The Elec, published 2026-12-16, https://www.thelec.net/news/articleView.html?idxno=16486
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
[^S285]: Sandisk Reports Fiscal First Quarter 2027 Financial Results, Sandisk via Business Wire/Yahoo Finance, published 2026-10-29, https://finance.yahoo.com/markets/stocks/articles/sandisk-reports-fiscal-first-quarter-200500680.html
[^S286]: Kioxia Holdings FY2026 Q2 results presentation, Kioxia, published 2026-10-30, https://ssl4.eir-parts.net/doc/285A/ir_material_for_fiscal_ym4/216829/00.pdf
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S289]: The Export Controls Modernization Act Passes Congress, Baker McKenzie, published 2026-12-24, https://sanctionsnews.bakermckenzie.com/the-export-controls-modernization-act-passes-congress-tighter-ai-chip-controls-chip-security-requirements-and-more/
[^S290]: Trump says he won't sign chip export control bill but will let it become law, ABC News, published 2026-12-28, https://abcnews.com/Politics/trump-sign-chip-export-control-bill-become-law/story?id=139199507
[^S291]: US Senate Passes Tighter Chip Equipment Export Controls on China, The Elec, published 2026-12-22, https://www.thelec.net/news/articleView.html?idxno=16622
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S295]: Samsung Poised to Reclaim HBM Revenue Leadership in 2027, TrendForce, published 2026-12-24, https://www.trendforce.com/presscenter/news/20261224-13372.html
[^S296]: 2027 AI Server Shipment Growth Forecast Cut to 28–29%, TrendForce, published 2026-12-23, https://www.trendforce.com/presscenter/news/20261223-13370.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S299]: Micron's Technology Webinar Routes DRAM Scaling to 3D, Futurum Group, published 2026-10-26, https://futurumgroup.com/insights/micron-accelerates-3d-dram-from-a-fifth-consecutive-node-of-process-leadership/
[^S300]: Micron Q1 FY 2027 Earnings: $172B Backlog, Futurum Group, published 2026-12-18, https://futurumgroup.com/insights/micron-q1-fy-2027-contracted-backlog-reaches-172-billion/
[^S301]: AI hyperscalers are expected to finish the year spending $828 billion on capex, Business Insider via Yahoo Finance, published 2026-10-30, https://finance.yahoo.com/technology/ai/articles/ai-hyperscalers-expected-finish-spending-081101595.html
[^S302]: World NAND revenue of the top five listed suppliers rose 25.2% q/q (reproduces Counterpoint bit-shipment and LTA data), Custer Contexo Group, published 2026-12-03, https://custerconsulting.com/world-nand-flash-memory-revenue-of-the-top-five-listed-suppliers-rose-25-2-q-q-to-more-than-us-86-25-billion-in-the-third-quarter-of-2026-with-kioxia-up-40/
[^S622]: Pentagon removes Chinese RAM manufacturer CXMT from its blacklist, Engadget, published 2026-12-29, https://engadget.com/2358525/pentagon-removes-cxmt-blacklist
[^S624]: Trump Won't Sign Chip Export Law; Samsung, SK hynix China Fab Licenses Expire Day Before It Starts, Tech Times, published 2026-12-28, https://www.techtimes.com/articles/333086/20261228/trump-wont-sign-chip-export-law-samsung-sk-hynix-china-fab-licenses-expire-day-before-it-starts.htm
[^S634]: Tighter US Chip Export Controls and Midterm Election Outcomes Introduce Uncertainties in Data Center Construction, TrendForce, published 2026-12-04, https://www.trendforce.com/presscenter/news/20261204-13338.html
[^S510]: Chinese chipmaker YMTC puts IPO on hold as weaker markets weigh, sources say, Reuters via The Standard, published 2026-11-04, https://www.thestandard.com.hk/finance/article/347524/Chinese-chipmaker-YMTC-puts-IPO-on-hold-as-weaker-markets-weigh-sources-say
