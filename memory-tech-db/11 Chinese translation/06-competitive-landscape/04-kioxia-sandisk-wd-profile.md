# 铠侠、闪迪与西部数据概况：NAND 合资规模、AI 存储与分拆后的估值

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../06-competitive-landscape/04-kioxia-sandisk-wd-profile.md)

## 核心要点

- 2026 年 7 月至 9 月，铠侠营收 2.48 万亿日元，非 GAAP 营业利润 1.9883 万亿日元，利润率 80%。单季营收超过 2025 财年全年。[^S286]
- 闪迪在截至 2026 年 10 月 2 日的季度营收 110.3 亿美元，非 GAAP 毛利率 85.1%，数据中心营收环比增长 61%，约为 48 亿美元。[^S285][^S402]
- 在 TrendForce 的 2026 年第三季度 NAND 营收排名中，两家合资伙伴合计约占 26%，接近三星的 27.9%。[^S276]
- 股权结构已经改变。贝恩已退出铠侠，东芝正在减持，SK 海力士正把债券转换为约 14% 的间接持股，成为最大单一股东。[^S429][^S424]
- 铠侠计划在 2027 年 3 月前回购最多 25% 的股份，并已提交在美上市的注册文件草案。如果完成回购且不重新发行股份，SK 海力士持股载体的比例将升至约 19%，超过 15% 的上限；除非铠侠同意，该上限在 2028 年之前一直有效。[^S425][^S428]
- 需求已有合约保障，价格却在转向。铠侠 2027 年产出已售罄，闪迪 2028 财年三分之二的位元已签约，而 TrendForce 预计 NAND 合约价从 2027 年第一季度起下跌。[^S286][^S427][^S419]

铠侠与闪迪是 AI 存储周期中最重要的 NAND 合作关系。两家公司不生产高带宽内存（HBM）或 DRAM，而是供应其下的闪存层，用来存放训练检查点、检索语料、向量存储、持久化键值缓存（KV cache）和 AI 数据湖。西部数据曾是闪迪的母公司，如今只销售机械硬盘，服务于闪存之下更冷的层级。从铠侠的账目可以清楚看出上行周期的速度：截至 2026 年 3 月的财年营收为 2.3376 万亿日元，而仅 2026 年 9 月当季就达到 2.48 万亿日元。[^S172][^S286]

![铠侠第九代 BiCS FLASH 产品图](https://www.kioxia.com/content/dam/kioxia/shared/business/memory/bics/img/bics_img_026.jpg)

![铠侠 LC9 大容量企业级 SSD](https://www.kioxia.com/content/dam/kioxia/shared/business/ssd/enterprise-ssd/img/lc9_img_001.png)

![铠侠 CM9-V 企业级 SSD](https://www.kioxia.com/content/dam/kioxia/shared/business/ssd/enterprise-ssd/img/cm9_img_001.png)

![铠侠四日市工厂](https://www.kioxia.com/content/dam/kioxia/en-jp/about/yokkaichi/img/yokkaichi_hero_001_en_pc.png)

![铠侠北上工厂](https://www.kioxia.com/content/dam/kioxia/en-jp/about/kitakami/img/kitakami_hero_001_en_pc.png)

[BiCS FLASH 3D 闪存迁移策略](https://www.youtube-nocookie.com/embed/X_7xYCP6hGs?autoplay=0&enablejsapi=1&mute=1) - 铠侠官方产品视频，解释 BiCS 各代为何分成密度与性能两条路径。

[互联工厂：以技术与人为本](https://www.youtube-nocookie.com/embed/EaC62LUZ7nM?autoplay=0&enablejsapi=1&mute=1) - 四日市工厂官方视频，介绍铠侠采用 AI 的智能工厂运营。

[铠侠岩手株式会社介绍影片](https://www.youtube-nocookie.com/embed/f_Go7qZEbRg?autoplay=0&enablejsapi=1&mute=1) - 北上工厂官方视频，介绍岩手县的制造基地。

```mermaid
flowchart TB
    AI["AI 数据增长"] --> eSSD["企业级 SSD 需求"]
    AI --> HDDd["近线硬盘需求"]
    eSSD --> Kioxia["铠侠<br/>工艺研发、晶圆厂、SSD"]
    eSSD --> Sandisk["闪迪<br/>SSD、控制器、合约"]
    Kioxia --> JV["合资企业<br/>延续至 2034 年底"]
    Sandisk --> JV
    JV --> Y7["四日市，含 Fab7"]
    JV --> K2["北上 Fab1 与 Fab2"]
    K2 -. "场地准备" .-> K3["北上 Fab3<br/>2029 财年投产"]
    HYNIX["SK 海力士<br/>间接持股约 14%"] --> Kioxia
    TOSH["东芝<br/>约 10%，减持中"] --> Kioxia
    Sandisk --> HBF["与 SK 海力士合作 HBF<br/>2027 日历年送样"]
    HDDd --> WD["西部数据<br/>2025 年起只做 HDD"]
```

## 战略定位

铠侠与闪迪最适合看作一个由两家公司组成的 NAND 平台。铠侠是日本制造与工艺开发的重心。闪迪则拥有在美国上市的闪存业务，具备自有 SSD、控制器、消费品牌和客户合约。2026 年 1 月，双方把四日市合资协议从 2029 年底延长至 2034 年 12 月 31 日，与北上协议保持一致。闪迪同意在 2026 至 2029 年间向铠侠支付 11.65 亿美元，金额从 2026 年 4 月的 1.75 亿美元逐步增至 2029 年 12 月的 3 亿美元。[^S173]

这份协议是理解两家公司的基础。它让铠侠对晶圆厂产能利用有了能见度，也让闪迪获得长期的晶圆供应。它还解答了西部数据分拆以来一直困扰业界的问题，即这一合作关系会被合并、重组还是削弱。

其结果是规模。按 TrendForce 排名，铠侠 2026 年第三季度位列第三，单季增长 40%，营收份额为 15%；闪迪位列第五，份额为 11.0%。[^S276]增长来自价格和产品结构。Counterpoint 测算，铠侠的位元出货量同比仅增长 4.1%，闪迪为 8.7%，而长江存储（YMTC）增长 49.8%，位元出货量已超过铠侠。[^S302]

## 股权与资本结构

一年之内，铠侠的股东名册已经重写。

| 持有人 | 持股情况 | 变动方向 |
|---|---|---|
| SK 海力士，通过 BCPE Pangea Cayman2（SPC2） | 2026 年 8 月该载体持有 14.19%[^S428] | 11 月 20 日宣布将把 1,290 亿日元债券转换为 SPC2 股份，并从贝恩购入 1,001 股 SPC2 股份。该公司称不会增持或出售，也不谋求管理角色[^S424] |
| 东芝 | 2026 年 11 月初为 10.46%，低于 8 月的 14.12%[^S424][^S428] | 分批出售 |
| 贝恩资本 | 2026 年 7 月称已不再持股[^S429] | 已退出 |
| 公众流通股 | 其余部分 | 比重上升；计划在美国上市[^S425] |

SK 海力士的持股需要准确描述。它在 2018 年分两部分建立。SK 海力士已在 2026 年 6 月前售出第一个载体 SPC1 的全部持股，并正通过特别股息返还大部分收益。[^S424]第二部分即 SPC2 债券，才是战略性持股。按照 2018 年的交易约定，在 2028 年之前，除非铠侠同意提高比例，SK 海力士持有的铠侠投票权不得超过 15%；铠侠也把这一关系列为潜在利益冲突。[^S428]

回购使这一上限成为现实问题。铠侠在 12 月 4 日表示，将在 2026 年 12 月 21 日至 2027 年 3 月 31 日期间回购约 4 亿股，最多占已发行股份的 25%，金额最高 2.2 万亿日元。[^S425]如果计划全部完成且股份不再重新发行，14.19% 的持股即使不作任何购买，也会变为约 19%。届时，要么铠侠同意，要么 SK 海力士出售股份或限制其投票权，要么发行新股。计划中的美国存托股份发行是重新发行股份的一种方式，铠侠已为此提交 F-1 表格草案。[^S425]

这是继 8 月 8,000 亿日元回购之后的年内第二次回购。9 月底，铠侠净现金为 8,127 亿日元，其政策是在中长期内返还全部超额现金。[^S286]股价则反映出另一面：12 月 7 日，股价较 6 月高点低 70% 以上。[^S425]

闪迪没有控股股东。该公司在 9 月当季回购了 50 亿美元股票，持有 51 亿美元现金，没有债务，并在 11 月实施 1 拆 8 的股票拆分。[^S285][^S402]它还录得 5.13 亿美元的股权证券收益，主要来自对 DRAM 厂商南亚科技的投资。[^S402]

## 产品组合

| 平台 | 归属 | 2026 年 12 月状态 | 战略含义 |
|---|---|---|---|
| 第八代 BiCS FLASH | 合资企业 | 主力量产节点；铠侠目标是到 2027 年 3 月占产出的 80% 以上[^S286] | TLC 与 2Tb QLC 采用 CMOS 键合阵列（CBA）和 OPS 架构 |
| 第九代 BiCS FLASH | 合资企业 | 性能路径。闪迪的 BiCS9 QLC 把 BiCS8 阵列与 BiCS10 CMOS 晶圆相结合[^S427] | 不需要新的存储堆叠即可提高接口速率 |
| 第十代 BiCS FLASH | 合资企业 | 332 层；1Tb TLC 自 2026 年 7 月起送样；2Tb QLC 于 8 月发布[^S423][^S402] | 位元密度比第八代高 59% 至 60%[^S423][^S427] |
| LC9 企业级 SSD | 铠侠 | 245.76TB 版本已量产[^S422][^S416] | 用于数据湖和向量存储的 QLC 容量 |
| CM10 企业级 SSD | 铠侠 | PCIe 6.0，BiCS10 TLC，自 7 月起送样[^S416] | KV cache 与 GPU 本地存储 |
| CM9-V 企业级 SSD | 铠侠 | PCIe 5.0 混合用途；读取最高 340 万 IOPS[^S176] | 当前 TLC 主力产品 |
| 采用 XL-FLASH 的 GP 系列 | 铠侠 | GP1 展示 1,000 万 IOPS；GP2 超过 1,800 万，2027 年底前送样[^S416] | 英伟达（NVIDIA）Storage-Next 计划下的 GPU 内存扩展 |
| 数据中心 SSD（TLC、QLC） | 闪迪 | QLC 自 2026 年年中起贡献营收；已发布 128TB 和 256TB 型号[^S402][^S416] | 数据中心增长的主要动力 |
| 高带宽闪存（HBF） | 闪迪与 SK 海力士 | 首款裸片已流片；2027 日历年送样；未计入财务模型[^S402] | 面向 2028 年及以后的期权 |
| 近线 HDD | 西部数据 | 最高 40TB 的 ePMR 正在放量；HAMR 于 2027 年上半年批量出货[^S420] | 与闪存互补，存放冷数据 |

铠侠目前的第八代 QLC 在一个封装中装入 32 颗 2Tb 裸片，每封装容量 8TB，245TB SSD 由此得以实现。[^S422]两家伙伴共用芯片，但在 SSD 市场相互竞争，近期企业级业务的增长都来自北美云需求。[^S417]

## 制造布局

铠侠的制造重心在日本。四日市工厂占地 694,000 平方米，2022 年秋季新增 Fab7。[^S177]位于岩手县的北上工厂，Fab1 于 2020 年投产，Fab2 于 2025 年 9 月投产。[^S178]BiCS10 计划在北上 Fab2 生产。[^S423]

扩产有清晰的顺序。铠侠将先填满四日市 Fab7 和北上 Fab2 的剩余空间。该公司正在为北上第三座晶圆厂做场地准备，计划 2029 财年投产，并根据市场需求分阶段推进。[^S286]因此，新增洁净室带来可观产出还要数年，近期的位元增长主要靠把晶圆转向更新的代际。

资本开支从低基数上升。铠侠计划 2026 至 2028 财年平均每年投入约 4,700 亿日元，高于 2025 财年的 2,837 亿日元，并预计今年支出 4,700 亿日元。[^S422][^S286]按 9 月当季的水平计算，这还不到单季营收的五分之一。闪迪支出 3.78 亿美元，占营收的 3.4%，并预计全年占比为中个位数百分比。[^S402]两家公司都没有追逐出货量。铠侠预计其 2027 年位元增长与市场持平；闪迪维持百分之十几中高段的增速，并称不会加快节点转换。[^S286][^S402]

SSD 组装正在转为自营。2026 年 12 月，铠侠同意收购东芝菲律宾子公司的企业级 SSD 制造业务，该业务目前已在为铠侠组装数据中心 SSD。交易预计 2027 年 11 月完成，日经估计价格为 300 亿日元或以上。这项收购使铠侠掌控了一个已知瓶颈，但不会增加闪存产出。[^S426]

这一结构不同于美光或三星。资本开支时点、晶圆分配和节点选择，都需要两家股东、税务状况和客户名单各不相同的上市公司达成一致。这种安排已经历多个周期而未瓦解，但会拖慢任何突然的计划调整。

## 财务与合约模式

```mermaid
xychart-beta
    title "铠侠季度营收（亿日元）"
    x-axis ["25 年 6 月", "25 年 9 月", "25 年 12 月", "26 年 3 月", "26 年 6 月", "26 年 9 月", "12 月指引"]
    y-axis "亿日元" 0 --> 26000
    bar [3428, 4483, 5436, 10029, 17671, 24800, 25000]
```

铠侠营收在一年内增至 5.5 倍，而位元出货量仅增长约 4%，因此增长几乎全部来自价格和产品结构。[^S286][^S302]仅在 9 月当季，综合平均售价就上涨 25% 左右，位元增长百分之十出头。SSD 与存储贡献 1.616 万亿日元，占营收的 65%，其中数据中心与企业客户占 65% 左右。智能设备贡献 7,889 亿日元。[^S286]

12 月当季指引首次显示出增长见顶的迹象：营收 2.5 万亿日元，营业利润 2 万亿日元，在消化 550 亿日元的汇率影响后，各增长约 1%。[^S286]

| 指标 | 铠侠，2026 年 7 月至 9 月[^S286] | 闪迪，截至 2026 年 10 月 2 日的季度[^S285][^S402] |
|---|---|---|
| 营收 | 2.48 万亿日元，环比 +40% | 110.31 亿美元，环比 +23% |
| 毛利率（非 GAAP） | 84%，未计研发费用 | 85.1% |
| 营业利润率（非 GAAP） | 80% | 80.4% |
| 自由现金流 | 1.438 万亿日元 | 调整后 57 亿美元 |
| 下季指引 | 营收 2.5 万亿日元 | 营收 122 亿至 126 亿美元 |
| 合约覆盖 | 2027 日历年已售罄；2028 日历年远超出货量的 50% | 2027 财年位元约 50%，2028 财年三分之二 |

闪迪在更短的时间内取得了更大进展。2026 年 3 月当季营收为 59.5 亿美元，6 月当季为 89.7 亿美元。[^S179][^S285]9 月当季，60% 的增长来自出货量，40% 来自价格，与铠侠的情况相反，原因是闪迪把供应转向数据中心。数据中心达到 48 亿美元，边缘（Edge）业务为 58 亿美元，消费类业务则下降 29% 至 3.97 亿美元，因为买家不愿接受更高的价格。[^S402]

变化最大的是商业模式。闪迪的新商业模式（NBM）协议把承诺采购量、最低财务担保和结构化定价结合在一起。已有八家客户签约，其中包括三家美国超大规模云厂商。[^S427][^S403]管理层称，直到本十年末，洽谈中的需求都超过其供应能力。[^S402]其 2028 至 2030 财年框架假定营收增速处于百分之十几的中高段，毛利率约 80%。[^S427]铠侠也在作同样的转变，从一年期协议转向多年期协议。[^S422]

这些合约尚未在下行市场中经受考验。合约规定了数量和担保，但两家公司都没有披露价格在合约内可以变动多大幅度，也没有披露客户退出需要付出什么代价。

## AI 存储逻辑

HBM 决定加速器的计算速度。NAND 决定加速器附近能保存多少上下文、数据和历史。其逻辑在于，推理已使闪存从被动存储进入工作路径。TrendForce 把 2026 年第三季度的 NAND 增长归因于 KV cache 和检索数据库，两者都需要高速 TLC SSD 和大容量 QLC SSD。[^S276]

面对同一变化，两家伙伴的押注不同。铠侠用三条产品线对应三类任务：TLC SSD 用于英伟达的 CMX 上下文层，XL-FLASH SSD 用于 GPU 内存扩展和向量搜索，QLC SSD 用于生成数据。[^S422]11 月，铠侠与英伟达共同展示了 GB200 NVL72 机架中可由 GPU 读取的 1.1PB 闪存。[^S416]闪迪则借助 HBF 向更高层级推进，并预计到本十年末，KV cache 将约占 AI 数据中心闪存的三分之一。[^S402]

份额提升支持这一逻辑。2026 年第三季度，铠侠在企业级 SSD 中排名第四，份额 11%，闪迪排名第五，份额 8%，单季分别增长 42% 和 61%。[^S417]但两者的份额仍然偏低：合计占企业级 SSD 的 19%，而在全部 NAND 中约占 26%。[^S276]缩小这一差距，是闪迪为 2027 年公开设定的目标。[^S402]对这一层级的分析见 [04-ai-storage-kv-cache-essd.md](../04-hbf-emerging-tech/04-ai-storage-kv-cache-essd.md)。

## 技术路线图

铠侠的双轴策略把层数视为多种手段之一。容量轴从第八代经第十代延伸到第十一代，增加层数并缩小横向尺寸。性能轴经由第九代及其后续产品，把更新的 CMOS 接到现有单元堆叠上。[^S422]CBA 使这成为可能，因为逻辑晶圆与单元晶圆分别制造，随后键合。

第十代停在 332 层，而三星和美光已迈过 400 层。[^S408][^S271]铠侠认为，层数增加会推高资本成本、工艺步骤和功耗，并使单元变薄，以致损害数据保持能力。[^S422]与第八代相比，实测提升为：位元密度提高 59%，接口速率提高 33% 至 4.8 Gb/s，写入和读取能效分别提高 18% 和 30%。[^S423]TLC 裸片自 7 月起送样，铠侠的资本开支已涵盖第十代设备。[^S286]在本章所用资料中，两家公司都没有给出批量生产日期。

旧技术正在退出。铠侠接受 2D NAND 和第三代 BiCS 最后订单的截止日期为 2026 年 9 月 30 日，最终出货截至 2028 年底。[^S006]在洁净室空间紧张之际，由此释放的资源很有价值。

HBF 是走得最远的一步。闪迪已完成一款存储裸片的流片。铠侠在 3 月表示 HBF 正在研究中，并对成本表示担忧。[^S409]由于两家伙伴使用相同的芯片，一方的决定会影响另一方的选择。

## 竞争定位

与**三星和美光**相比，两家伙伴没有 DRAM 和 HBM，因而无缘价值最高的利润池，但在 NAND 领域，其利润率如今已不相上下。弱点会在下行周期显现，届时综合型对手可以依靠 DRAM。

与 **SK 海力士和 Solidigm** 的关系则直接而微妙。SK 海力士在企业级 SSD 上与铠侠竞争，在 HBF 上与闪迪合作，同时正成为铠侠最大的间接股东。Solidigm 的大容量 QLC SSD 帮助该集团的 eSSD 营收单季增长 56%。[^S417]SK 海力士还计划在 2027 年初推出 375 层企业级 SSD。[^S284]

与**长江存储**相比，问题在于出货量。长江存储的位元出货量已超过这两家伙伴，并正在新建第三座晶圆厂。[^S302][^S287]它目前主要面向中国消费市场，Counterpoint 预计到 2028 年，服务器产品将接近其营收的 39%。[^S288]两家伙伴的防线是已获得美国云厂商认证，而长江存储在这一市场受到美国限制。

**西部数据**如今是互补者。该公司在截至 2026 年 10 月 2 日的季度营收 44 亿美元，毛利率 58.1%，88% 的销售额来自云客户，出货 248 EB。每 TB 价格一年内上涨 28%，西部数据对下一季度的指引为 50 亿至 52 亿美元。[^S420]目前，HDD 紧缺有利于 QLC 卖家。如果 HAMR 在 2027 年顺利放量，则会对它们不利。

## 经营风险

**周期。** TrendForce 预测，2027 年第一季度 NAND 合约价下跌 0 至 5%，从第二季度起全品类下跌，原因是供应增长 25% 至 30%，且中国云厂商削减企业级 SSD 订单。[^S419]512Gb TLC 晶圆现货价从 22 美元跌至 12 月 21 日的 9.24 美元。[^S292]一家营业利润率达 80% 的纯 NAND 公司，在正常下行周期中损失最大。

**客户集中。** 合约增长把两家公司与少数美国云买家绑在一起。这些客户的资本计划一旦变化，很快就会传导到四日市。

**公司治理。** SK 海力士持股可能超过 15%、大规模回购和美国上市，三件事正同时处理。日本关注半导体主权，因此每一件都既是公司问题，也是政治问题。

**合资协调。** 协议延续至 2034 年，但闪迪对客户的确定承诺，取决于铠侠能否按时交付产能和节点。[^S173]

**知识产权。** MonolithIC 3D 于 2026 年 2 月就 DRAM 和 NAND 专利，在美国对 SK 海力士和铠侠提起贸易申诉。美国国际贸易委员会于 3 月启动调查，申诉方寻求的救济措施包括排除令。[^S273]

**产品结构。** QLC 适合读取密集型存储，写入寿命有限。如果 KV cache 的写入强度高于客户的规划，需求就会转向 TLC 和 SLC，两者每位元消耗的晶圆更多。[^S407]

## 对半导体设备的启示

第八代至第十代 BiCS 依赖高深宽比刻蚀、阶梯接触区成形、沉积、量测，以及用于 CBA 的晶圆对晶圆键合。[^S174]9 月当季的支出主要用于第八代和第十代设备。[^S286]在北上 Fab3 之前，模式以节点转换和填充现有空间为主，因此键合、刻蚀和沉积升级先于新厂基础设施受益。

低资本密集度有利有弊。铠侠 4,700 亿日元的计划对公司来说很大，对行业来说则很小，TrendForce 预计 2027 年行业 NAND 资本开支为 299 亿美元。[^S422][^S419]如果价格如预测般下跌，用于节点转换的支出很可能得以维持，最容易推迟的是 Fab3。

## KPI 跟踪表

| KPI | 最新读数 | 关注点 |
|---|---|---|
| 铠侠 12 月当季业绩 | 指引：营收 2.5 万亿日元，营业利润 2 万亿日元[^S286] | 3 月当季指引是否首次出现下降 |
| 闪迪数据中心营收 | 48 亿美元，环比 +61%[^S402] | TrendForce 预计 2026 年第四季度放缓，此后的增长[^S417] |
| 合约覆盖 | 闪迪 2028 财年三分之二；铠侠 2028 日历年远超一半[^S427][^S286] | 新签约、重新谈判、披露的担保 |
| BiCS8 占比与 BiCS10 爬坡 | 2027 年 3 月前超过 80%；TLC 送样中[^S286][^S423] | BiCS10 首批营收与 Fab2 产出 |
| SK 海力士投票权比例 | 约 14%[^S428] | 铠侠是否同意，或采取措施使其保持在 15% 以下 |
| 美国上市 | 已提交 F-1 表格草案[^S425] | 公开申报、规模、回购股份的用途 |
| HBF | 裸片制造中[^S402] | 2027 日历年送样与公开点名的客户 |
| 西部数据每 TB 价格 | 同比 +28%[^S420] | 2027 年第一季度 HAMR 认证 |

## 投资争论

看多的理由是，AI 已把 NAND 变成有合约保障的基础设施。铠侠与闪迪拥有领先的键合 NAND 架构、延续至 2034 年的合资企业、较低的资本密集度、净现金，以及承诺延伸至 2028 年及以后的客户。两家公司把几乎全部自由现金返还股东。其企业级份额仍低于 NAND 份额，因此即使价格走软，产品结构也有改善空间。[^S417][^S276]

看空的理由是，NAND 仍有周期性，而周期已经转向。现货价已跌去一半以上，合约价预计从 2027 年第一季度起下跌，供应增速将超过需求，长江存储还在增加产能。[^S292][^S419]80% 的利润率意味着下跌空间很大。合约或许能减缓下滑，却未必能阻止下滑，而股市已大幅下调铠侠的估值。[^S425]

能够平息争论的证据很快就会出现。如果 2027 年 3 月和 6 月当季显示，企业级价格在合约下保持稳定而消费类价格下跌，结构性增长的说法就会更可信。如果合约客户推迟提货或重新谈判，2026 年 9 月就会成为高点。

在本数据库中，铠侠、闪迪和西部数据是与 DRAM 和 HBM 公司概况相对应的存储部分。铠侠与闪迪定义闪存层，西部数据定义其下的硬盘层。投资者如今可以分别为三者估值，这在 2025 年分拆之前无法做到。[^S179]

## 来源

[^S172]: Consolidated Financial Results for the Fiscal Year Ended March 31, 2026, Kioxia Holdings, published 2026-05-15, https://ssl4.eir-parts.net/doc/285A/tdnet/2815628/00.pdf
[^S173]: Regarding Extension of Yokkaichi Joint Venture Agreement, Kioxia Holdings, published 2026-01-30, https://ssl4.eir-parts.net/doc/285A/tdnet/2745765/00.pdf
[^S174]: 3D Flash Memory BiCS FLASH product page, Kioxia, accessed 2026-07-06, no stable page publish date listed, https://www.kioxia.com/en-jp/business/memory/bics.html
[^S176]: CM9-V Series enterprise SSD product page, Kioxia, accessed 2026-07-06, no stable page publish date listed, https://www.kioxia.com/en-jp/business/ssd/enterprise-ssd/cm9-v.html
[^S177]: Yokkaichi Plant page, Kioxia, Accessed 2026-07-06, no stable page publish date listed, https://www.kioxia.com/en-jp/about/yokkaichi.html
[^S178]: Kitakami Plant page, Kioxia, Accessed 2026-07-06, no stable page publish date listed, https://www.kioxia.com/en-jp/about/kitakami.html
[^S179]: Sandisk Reports Fiscal Third Quarter 2026 Financial Results, Sandisk Investor Relations, published 2026-04-30, https://investor.sandisk.com/news-releases/news-release-details/sandisk-reports-fiscal-third-quarter-2026-financial-results
[^S006]: Kioxia discontinues 2D NAND products, Tom's Hardware, published 2026-03-31, https://www.tomshardware.com/pc-components/ssds/kioxia-discontinues-2d-nand-products-last-shipments-to-be-made-in-2028-1980s-planar-nand-memory-reaches-end-of-life
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S273]: SK hynix draft registration statement (Form DRS/A), U.S. SEC, submitted 2026-06-11, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526266801/filename1.htm
[^S276]: Global Top Five NAND Flash Suppliers' Combined Revenue Rose by 25.2% QoQ in 3Q26, TrendForce, published 2026-12-02, https://www.trendforce.com/presscenter/news/20261202-13336.html
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
[^S285]: Sandisk Reports Fiscal First Quarter 2027 Financial Results, Sandisk via Business Wire/Yahoo Finance, published 2026-10-29, https://finance.yahoo.com/markets/stocks/articles/sandisk-reports-fiscal-first-quarter-200500680.html
[^S286]: Kioxia Holdings FY2026 Q2 results presentation, Kioxia, published 2026-10-30, https://ssl4.eir-parts.net/doc/285A/ir_material_for_fiscal_ym4/216829/00.pdf
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S288]: YMTC Files for Landmark IPO After Climbing to No. 3 in Global NAND Race, With DRAM Next, Counterpoint Research, published 2026-10-13, https://counterpointresearch.com/en/insights/ymtc-files-for-landmark-ipo-after-climbing-to-no-3-in-global-nand-race-with-dram-next
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S302]: World NAND revenue of the top five listed suppliers rose 25.2% q/q (reproduces Counterpoint bit-shipment and LTA data), Custer Contexo Group, published 2026-12-03, https://custerconsulting.com/world-nand-flash-memory-revenue-of-the-top-five-listed-suppliers-rose-25-2-q-q-to-more-than-us-86-25-billion-in-the-third-quarter-of-2026-with-kioxia-up-40/
[^S402]: SanDisk (SNDK) Q1 2027 Earnings Call Transcript, The Motley Fool, published 2026-10-30, https://www.fool.com/earnings/call-transcripts/2026/10/30/sandisk-sndk-q1-2027-earnings-call-transcript/
[^S403]: Sandisk Reportedly Tapes Out First HBF Product, Targets 2027 Samples and 2028 Production, TrendForce News, published 2026-08-14, https://www.trendforce.com/news/2026/08/14/news-sandisk-reportedly-tapes-out-first-hbf-product-targets-2027-samples-and-2028-production/
[^S407]: HBF Sucks? A Full-Stack Characterization of High-Bandwidth Flash for KV-Centric LLM Serving, arXiv, published 2026-08-12 (v5 2026-12-06), https://arxiv.org/abs/2608.11668
[^S408]: Samsung Debuts New 3D HBM, Flash Memory Technologies, Mark LaPedus, published 2026-08-04, https://marklapedus.substack.com/p/samsung-debuts-new-3d-hbm-flash-memory
[^S409]: Kioxia eyes GPU memory stack with high-bandwidth flash push, Blocks & Files, published 2026-03-20, https://www.blocksandfiles.com/flash/2026/03/20/kioxia-eyes-gpu-memory-stack-with-high-bandwidth-flash-push/5210520
[^S416]: Enterprise SSD roadmaps examined: 245TB drives shipping now, 512TB dated for 2027, and the race to 100 million IOPS rests on PCIe 7.0, Tom's Hardware, published 2026-12-04, https://www.tomshardware.com/pc-components/ssds/enterprise-ssd-roadmaps-examined-245tb-drives-shipping-now-512tb-dated-for-2027-and-the-race-to-100-million-iops-rests-on-pcie-7-0
[^S417]: Combined Revenue of the Global Top Five Enterprise SSD Brands Grew by 48.2% QoQ in 3Q26, TrendForce, published 2026-12-07, https://www.trendforce.com/presscenter/news/20261207-13341.html
[^S419]: NAND Flash Prices Set to Decline in 2027 as Chinese CSP Order Cuts Outweigh North American Demand Growth, TrendForce, published 2026-11-19, https://www.trendforce.com/presscenter/news/20261119-13314.html
[^S420]: WDC (WDC) Q1 2027 Earnings Call Transcript, The Motley Fool, published 2026-10-22, https://www.fool.com/earnings/call-transcripts/2026/10/22/wdc-wdc-q1-2027-earnings-call-transcript/
[^S422]: Kioxia Investor Day 2026 presentation with script, Kioxia Holdings, published 2026-06-02, https://www.kioxia-holdings.com/content/dam/kioxia-hd/en-jp/ir/library/event/asset/Kioxia_Investor_Day_2026_en_script.pdf
[^S423]: Kioxia Commences Sample Shipments of 10th-Generation BiCS FLASH Devices, Kioxia, published 2026-07-03, https://apac.kioxia.com/en-apac/about/news/2026/20260703-1.html
[^S424]: SK hynix to convert Kioxia bonds to become Japanese NAND firm's largest indirect shareholder, Korea JoongAng Daily, published 2026-11-20, https://www.koreajoongangdaily.com/business/sk-hynix-to-convert-kioxia-bonds-to-become-japanese-nand-firms-largest-indirect-shareholder/12983073
[^S425]: Kioxia shares surge on $13.7 bln buyback, U.S. listing plans, Investing.com via Yahoo Finance, published 2026-12-07, https://finance.yahoo.com/markets/stocks/articles/kioxia-shares-surge-13-7-035243314.html
[^S426]: Kioxia to buy Toshiba's Philippine enterprise SSD assembly business, Tom's Hardware, published 2026-12-21, https://www.tomshardware.com/pc-components/ssds/kioxia-to-buy-the-toshiba-business-that-assembles-its-data-center-ssds-as-ai-demand-grows-toshiba-keeps-hard-drives-and-aims-to-nearly-double-production-capacity
[^S427]: Sandisk Details Growth Strategy and Long-Term Financial Model at 2026 Investor Day, Sandisk, published 2026-08-13, https://www.sandisk.com/company/newsroom/press-releases/2026/2026-08-13-sandisk-investor-day-2026
[^S428]: Kioxia says investment vehicle for SK Hynix is top shareholder, The Japan Times, published 2026-08-11, https://www.japantimes.co.jp/business/2026/08/11/companies/kioxia-sk-hynix-top-shareholder/
[^S429]: Bain Capital exits Kioxia after chip deal yields big returns, The Japan Times, published 2026-07-09, https://www.japantimes.co.jp/business/2026/07/09/companies/bain-exits-kioxia-big-returns/
