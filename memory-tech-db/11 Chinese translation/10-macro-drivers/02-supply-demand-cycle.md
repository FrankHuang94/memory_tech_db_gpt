# 供需周期：AI 存储器为何持续紧缺，而消费类存储器已开始松动

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../10-macro-drivers/02-supply-demand-cycle.md)

始于 2025 年下半年的存储器上行周期，使 2026 年行业营收增至上年的四倍以上，但到第四季度首次出现松动迹象。[^S279]合约价仍在上涨。现货价正在下跌，中国云厂商削减了订单，消费类设备需求萎缩。预计 NAND 将在 2027 年进入下行周期，DRAM 则在 2027 年大部分时间保持坚挺，2028 年走弱。[^S419][^S294]行业如今拥有创纪录规模的多年期合约来缓冲周期转折，但这些合约尚未经受价格下跌的考验。本章依据的价格序列和合约条款见[价格与合约跟踪](04-memory-pricing-contracts-tracker.md)。

## 核心要点

- WSTS 估计 2026 年存储器营收约为 1.02 万亿美元，增长约 345%，并预测 2027 年为 1.53 万亿美元。2027 年约 50% 的增长依靠 DRAM 和 HBM，因为 NAND 价格预计下跌。[^S279][^S419]
- DRAM 与 NAND 已经分化。TrendForce 预计 NAND 合约价在 2027 年第一季度下跌 0–5%，并从第二季度起所有品类全面下跌。在其 DRAM 基准情景下，涨幅到 2027 年底收窄至零，2028 年第一季度起转为下跌。[^S419][^S294]
- 转折由中国云厂商引发。它们从 2026 年第四季度初开始削减服务器 DRAM 需求，企业级 SSD 订单的削减量也超过了北美云厂商的增量。[^S294][^S419]
- 高价正在摧毁消费类需求。IDC 预测，智能手机出货量 2026 年下降 14.0%，2027 年下降 12.6%；PC 出货量分别下降 13.9% 和 11.2%。[^S313]
- 供应商与预测机构看法不一。美光预计 2027 年和 2028 年的 DRAM 供应比 2026 年更紧，SK 海力士预计需求超过供给的局面将持续到 2030 年。[^S271][^S269]
- 本数据库的基准情景是：2027 年出现由 NAND 引领的下行周期，DRAM 价格在 2027 年下半年走平。更差结果的主要传导路径是信用：新兴算力云厂商的融资、合约重新谈判以及数据中心建设放缓。

```mermaid
flowchart TD
    AI["AI 训练与推理需求"] --> Premium["HBM、服务器 DRAM<br/>与 eSSD 短缺"]
    Premium --> LTA["多年期合约<br/>价格下限、上限、押金"]
    Premium --> Crowd["手机、PC 与零售供应减少"]
    Crowd --> Price["合约价创纪录<br/>2026 年一季度至四季度"]
    Price --> Destroy["消费类需求被破坏<br/>单机容量与销量双降"]
    Price --> Capex["资本开支创纪录<br/>产出多在 2028 年及以后"]
    Export["美国出口管制"] --> China["中国云厂商削减订单<br/>2026 年四季度"]
    China --> NAND["NAND 供过于求<br/>2027 年合约价下跌"]
    Destroy --> NAND
    China --> NA["北美云厂商吸收 DRAM"]
    NA --> DRAM["2027 年大部分时间<br/>DRAM 保持坚挺"]
    Capex --> Risk["2028 年起供过于求风险"]
    Credit["新兴算力云厂商融资压力"] --> Risk
    LTA --> Cushion["合约内位元<br/>价格下跌较慢"]
    DRAM --> Cushion
```

## 2026 年 12 月周期所处位置

| 指标 | 读数 | 方向 |
|---|---|---|
| 常规 DRAM 合约价，2026 年第四季度 | 环比 +10–15%[^S274] | 上涨，为 2025 年第三季度以来最慢 |
| NAND 合约价，2026 年第四季度 | 环比 +8–13%，由 +15–20% 下调[^S419][^S310] | 上涨，动能减弱 |
| DDR5 16Gb 现货价 | 12 月初至 12 月 22 日下跌 16%[^S292] | 下跌 |
| 512Gb TLC 晶圆现货价 | 12 月 21 日为 9.236 美元，高点为 22 美元[^S292] | 下跌，初现触底迹象 |
| DRAM 行业营收，2026 年第三季度 | 1,926 亿美元，环比 +24.5%[^S274] | 创纪录 |
| 前五大 NAND 厂商营收，2026 年第三季度 | 862.5 亿美元，环比 +25.2%[^S276] | 创纪录 |
| 2027 年 AI 服务器出货增速 | 28–29%，由 36% 分次下调[^S296][^S634] | 下降 |
| 笔记本电脑出货量，2026 年第三季度 | 环比 −15.8%[^S500] | 下降 |

营收和合约价是滞后指标，现货价和订单计划是领先指标。表中所有领先序列都在 10 月至 12 月间转向。有两个特征表明此次回落会比以往下行周期更慢：2026 年年中供应商自身库存偏低，而且大部分产出已有合约。[^S312][^S668][^S274]

## 分化的周期，而非全面短缺

DRAM、NAND 和 HBM 已不再由同一个市场出清。HBM 和大容量服务器模组按年度或多年期条款供给少数云厂商和加速器买家。HBM 在 2026 年约占 DRAM 晶圆投片量的 23%，预计 2027 年占 30%，而对应的位元占比约为 13%；因此，即使常规需求走软，HBM 仍会挤占常规 DRAM 供应。[^S297]NAND 没有类似的消化渠道。其最大的 AI 产品企业级 SSD 与客户端 SSD 使用相同的晶圆。

地域是第二重分化。北美云厂商在 2026 年第三季度签订多年期协议，随后又追加服务器模组订单，成为价格上涨的主要来源。[^S274]中国云厂商从 2026 年第四季度初开始削减协议外的服务器 DRAM 需求，并在第四季度中期削减企业级 SSD 计划。TrendForce 将其归因于 GPU 短缺、库存高企以及中国 AI 服务之间的价格竞争。[^S653][^S419]在 DRAM 方面，北美买家接过了释放出来的数量；在 NAND 方面则没有。TrendForce 将 2027 年 DRAM 营收预测下调至 1.15 万亿美元，NAND 下调至 4,193 亿美元，但仍分别增长 69% 和 29%。[^S653]

2026 年 4 月有关短缺将延续到 2027 年及以后的判断，对 HBM 和服务器 DRAM 仍然成立，[^S077]对 NAND 则已不再成立。

## 价格信号及其局限

常规 DRAM 合约价在 2025 年第四季度上涨 45–50%，2026 年第一季度上涨 93–98%；此后的预测涨幅为第二季度 58–63%、第三季度 13–18%、第四季度 10–15%。[^S493][^S312][^S491][^S490][^S274]涨势放缓有两个原因。一是消费类设备厂商已达到支付能力的极限，7 月的调查已显示这一点。[^S264]二是合约价格上限开始发挥约束作用，目前适用于近一半的 DRAM 采购量。[^S274]

解读现货价须谨慎。现货市场规模较小，以模组厂商、中间商和分销商清理年底库存为主。TrendForce 将 12 月 TLC 晶圆单周下跌 20.46% 归因于贸易商为筹集现金而抛售。[^S501]这很难说明云厂商实际支付的价格，但能反映谁持有过剩库存，以及消费需求有多疲弱。在 NAND 方面，现货还领先于合约市场：现货价自秋季开始下跌，客户端 SSD 合约价涨幅在 2026 年第四季度降至 5% 以下，综合合约价预计在 2027 年第一季度下跌。[^S292][^S500][^S419]

DRAM 晚了一步。DDR4 和 DDR3 现货价从 11 月开始走弱，DDR5 坚持到 12 月初；32GB 服务器模组成品从约 2,200 美元跌至约 1,300 美元。[^S501][^S440]如果合约外服务器 DRAM 价格下跌，将是高端市场转向的首个证据。

```mermaid
flowchart LR
    Spot["现货市场<br/>自秋季起下跌"] --> Module["模组厂商与中间商"]
    Module --> Client["客户端 SSD 与 PC DRAM 合约<br/>涨幅放缓"]
    Client --> Blend["NAND 综合合约价<br/>2027 年一季度起转负"]
    Blend --> ESSD["企业级 SSD 合约<br/>下一个转向"]
    Spot -.-> RDIMM["服务器模组现货<br/>下跌约 40%"]
    RDIMM -.-> Open["长期协议外服务器 DRAM<br/>需关注的信号"]
    Open -.-> LTA["长期协议部分<br/>由价格下限支撑"]
```

## 供给响应：为何需要数年

供应商投资力度很大，但 2028 年之前能进入市场的很少。SEMI 预测 2026 年 DRAM 设备销售额为 461 亿美元，增长 65%，2027 年再增长 43.2%；2026 年 NAND 设备销售额预计为 166 亿美元，增长 56.3%。[^S280]三星告诉投资者，2027 年行业新增投资的很大一部分将用于新建空间、更高的建设成本和设备预付款，不太可能在 2028 年明显提高位元产出。[^S346]

| 新增产能 | 时间 | 含义 |
|---|---|---|
| SK 海力士 M15X | 2026 年底达到最大产能[^S269] | 用于 HBM4，已有承诺订单 |
| SK 海力士龙仁首座晶圆厂一期 | 目标 2027 年第一季度[^S273] | 本轮周期首个大型新建 DRAM 产能 |
| 美光爱达荷一厂 | 2027 年年中首批晶圆[^S272] | 2028 年形成有意义的产出 |
| 美光台湾铜锣厂 | 2027 年年中起出货[^S272] | 收购的晶圆厂，比新建更快 |
| 长鑫存储（CXMT）上海厂 | 2026 年下半年搬入设备，2027 年量产[^S287] | 面向中国市场的 DRAM |
| 长江存储（YMTC）三期 | 2026 年底或 2027 年投产[^S287] | NAND 和部分 DRAM，投产时 NAND 市场正在下跌 |

位元增长比资本开支显示的更平稳。美光预计，行业 DRAM 位元出货量 2026 年增长百分之二十几的高段，2027 年和 2028 年增长百分之二十出头；NAND 2026 年增长百分之二十出头，此后增长百分之二十几的中低段。[^S271]TrendForce 对 NAND 的预测更高，2027 年为 25–30%。[^S419]这一差异很重要，因为 NAND 供给增速相差几个百分点，就足以决定市场是平衡还是过剩。

2026 年 7 月韩国公布的投资计划，包括约 5,200 亿美元的国家计划以及 SK 海力士在清州和龙仁的自有计划，决定了 2028–2030 年可能释放的供给规模。[^S156][^S064]这些承诺首先是建设厂房主体和基础设施。三星和 SK 海力士都表示将根据需求安排设备安装时间，资本纪律将在这一环节受到考验。[^S346][^S269]

## NAND 受 AI 拉动，但仍然脆弱

NAND 在 2027 年的前景迅速恶化。7 月时，TrendForce 预计供应将在 2027 年下半年转松。[^S668]到 11 月 19 日，该机构已把转折点提前到 2027 年第一季度，理由包括中国订单削减、位元增长 25–30%、资本开支增长 26.7% 至 299 亿美元，以及单机存储容量下降。[^S419]

北美的企业级需求依然强劲。2026 年第三季度，五大企业级 SSD 供应商营收 556.9 亿美元，单季增长 48.2%，得益于合约价上涨近 20%，以及中国客户补库存，而后者此后已经逆转。[^S417]智能手机和笔记本电脑仍占 NAND 位元的近 40%，因此这两个设备市场的两位数下滑会抵消其中很大一部分增长。[^S668][^S313]

NAND 供应商有三道防线。合约目前覆盖闪迪 2027 财年约一半的位元和 2028 财年三分之二的位元，铠侠则称其 2027 年产能已全部分配完毕。[^S402][^S286]供应商还在把产能转向 DRAM 和 HBM。[^S276]长江存储是主要例外：其 2026 年第三季度位元出货量同比增长 49.8%，并有一座新晶圆厂即将投产。[^S302]

## 需求破坏与替代

存储器的价格已高到足以使自身市场萎缩。IDC 在 12 月 2 日的预测中称，2027 年智能手机出货量将降至 9.53 亿部，为 2012 年以来首次低于 10 亿部；PC 降至 2.27 亿台。该机构把 2027 年 200 美元以下手机的出货量估计下调至约 1.8 亿部，而 2025 年实际出货 5.33 亿部。IDC 还报告称，2026 年下半年渠道进货量超过了对消费者的销量。[^S313]

买家不仅在减少采购量，也在改变产品设计：

- PC 厂商在 2026 年上半年超额下单，如今 DRAM 库存上升，正在重新谈判 2027 年需求，转向更低规格。[^S500]
- 云厂商将部分服务器配置从 96GB 和 128GB 模组改为 32GB 和 64GB。[^S656]
- 英伟达（NVIDIA）将一款 Vera Rubin 模组的 SOCAMM 容量减半，并开始为 Rubin Ultra 评估层数更少的 HBM 堆叠。其出发点是供应，结果是每颗加速器使用的位元减少。[^S349]
- Meta 通过定制 CXL 设备重新利用 DDR4，以避免采购新的 DDR5。[^S104]

如果价格下跌缓慢，前两项将使需求永久减少，因为产品设计会沿用数年。第三项只是推迟需求，若 HBM 供应充裕便会恢复。

## 库存与信用

过剩库存位于存储厂商的下游，集中在 PC 厂商、模组厂商、分销商和中国云厂商手中。[^S500][^S292][^S419]其中一些持有者已在抛售以筹集现金。[^S501]

信用是较新的风险。新兴算力云厂商借款购买加速器和内存，往往还有英伟达的支持。英伟达参与了一个 5,000 亿美元的融资平台，可能为其中最高 1,250 亿美元提供兜底；黄仁勋于 11 月 12 日辞职后，外界对这一支持的疑问增多。[^S655]TrendForce 对 2028 年 DRAM 需求持谨慎态度，主要理由之一是英伟达可能调整对新兴算力云厂商的融资安排，此外还有美国中期选举后的数据中心政策和电力制约。[^S294]11 月出台的远程访问规则构成第三重压力，它限制了亚洲数据中心可向中国客户出租的算力。[^S296]

大型云厂商的信用状况则不同。亚马逊、Alphabet、Meta、微软和 SpaceX 在 2026 年第三季度共支出约 2,270 亿美元，并指引 2027 年支出更高。[^S301]存储器占这一预算的比重不断上升，估计 2026 年为 47%，2027 年为 68%。[^S505]因此，在最大买家的计划中，存储器价格与服务器数量直接争夺预算。

## 供应商利润率与资本纪律

利润率仍接近峰值。美光截至 12 月 3 日的季度非 GAAP 毛利率为 87.0%，并指引下一季度约为 87%。[^S271]SK 海力士 2026 年第三季度营业利润率为 80%，闪迪非 GAAP 毛利率为 85.1%。[^S269][^S285]作为比较，美光在其财年第三季度的毛利率为 84.9%，当时短缺已十分严重。[^S158]

利润率处于这一水平，下行空间大于上行空间，这也解释了供应商为何签订合约。SK 海力士与 14 家客户签有协议，在约定价格区间内覆盖 2027–2028 年一半以上的产能。美光有 29 份照付不议协议，按最低价格计算的积压订单为 1,720 亿美元。三星已与 10 家客户签约，目标是覆盖中长期产能的 60–70%。[^S269][^S300][^S346]

长期协议（LTA）的价格上限和下限改变了周期形态。上限削去了 2026 年价格的部分峰值，美光称市场价已超过部分协议的限价。[^S300]下限应能减缓跌势，但也会把调整集中到合约外的部分，因此长期协议外的价格下跌可能比以往周期更快。首次压力测试已经开始：The Information 报道称，阿里巴巴、字节跳动和腾讯希望削减承诺采购量，但各方均未证实。[^S515]

## 周期情景

| 情景 | 触发因素 | DRAM | NAND | 设备与封装 | 权重 |
|---|---|---|---|---|---|
| 乐观：供应短缺持续到 2028 年 | 北美 2028 年资本开支再度上升；HBM4E 以 12 层堆叠放量；对华许可证恢复发放 | 合约价 2027 年小幅上涨，2028 年持平 | 跌势仅限于 2027 年上半年，企业级 SSD 在下半年恢复 | 晶圆厂设备（WFE）支出达到或超过 SEMI 对 2027 年 2,069 亿美元的预测[^S281] | 25% |
| 基准：NAND 下行，DRAM 高位走平 | 现有订单计划维持；长期协议得到履行；消费需求疲弱 | 涨幅到 2027 年下半年收窄至 0–5%，2028 年第一季度起下跌 | 合约价自 2027 年第一季度起全年下跌 | HBM、测试和封装坚挺；NAND 设备订单推迟 | 45% |
| 悲观：DRAM 提前转向 | 服务器厂商去库存；新兴算力云厂商倒闭或整合；出口规则收紧；2027 年下半年数据中心延期 | 2027 年第四季度开始下跌，2028 年跌幅扩大 | 季度跌幅达两位数，包括企业级 SSD | 2027 年下半年 DRAM 设备推迟交付，厂房主体闲置 | 30% |

基准和悲观情景中的 DRAM 走势沿用 TrendForce 公布的两种情景。[^S294]乐观情景的走势反映供应商指引。[^S271][^S269]权重为本数据库的判断。悲观情景的权重高于通常水平，因为它的三个触发因素在 12 月已部分显现：新兴算力云厂商的融资压力、出口规则收紧，以及中国买家要求重新谈判。

HBM 是本轮与以往周期的主要区别。TrendForce 上调了 2027 年 HBM 价格展望，预计综合平均售价（ASP）上涨 121%；供应商已按约定价格售出 2027 年的产量。[^S499][^S271]除非加速器产量大幅削减，HBM 在各情景下都应能支撑 2027 年全年的 DRAM 营收。HBM 价格按年重新确定，因此 2028 年的价格将在 2027 年下半年谈判，届时常规 DRAM 价格可能持平或下跌。

## 关键指标观察清单

| 指标 | 最新情况 | 会改变情景权重的阈值 |
|---|---|---|
| 长期协议外服务器 DRAM 合约价 | 仍在上涨[^S656][^S274] | 首次出现季度下跌，权重移向悲观 |
| 2027 年第一季度 NAND 合约结算价 | 预测 0% 至 −5%[^S419] | 跌幅超过 5%，权重移向悲观 |
| 中国企业级 SSD 订单 | 2027 年订单已削减[^S419] | 恢复下单，权重移向乐观 |
| 2027 年 DRAM 资本开支计划 | 三大厂商均在增加[^S346][^S269][^S272] | 任何削减都表明供应商看到疲弱迹象 |
| 五大云买家 2027 年资本开支 | 指引上调[^S301] | 一家削减是警告，两家削减意味着格局改变 |
| 长期协议履约情况 | 中国买家寻求缩减[^S515] | 豁免最低采购量，或动用押金 |
| 新兴算力云厂商融资 | 自 11 月以来承压[^S655] | 再融资失败或取消部署 |
| PC 厂商的 DRAM 库存周数 | 2026 年第三季度和第四季度上升[^S500] | 连续两个季度下降，表明去库存结束 |
| 2027 年 AI 服务器出货预测 | 28–29%[^S296] | 低于 20% 意味着悲观情景 |

与 2026 年年中相比，实际要回答的问题已经改变。当时的问题是短缺会持续多久。现在的问题是：NAND 会跌多深，买家想退出时合约能否守住，北美需求能否继续吸收其他买家释放的 DRAM。在长期协议外服务器 DRAM 价格转向之前，现有证据支持分化的周期，尚不支持全面下行。

## 来源

[^S077]: Samsung and SK hynix warn AI-driven memory shortages could last until 2027 and beyond, Tom's Hardware, published 2026-04-30, https://www.tomshardware.com/tech-industry/artificial-intelligence/samsung-and-sk-hynix-warn-ai-driven-memory-shortages-could-last-until-2027-and-beyond-as-hbm-demand-explodes-customers-already-reserving-supply-years-ahead-while-the-wider-dram-market-begins-to-tighten
[^S104]: Meta reuses old DDR4 server memory in new DDR5 servers using Vistara CXL 2.0 ASIC, Tom's Hardware, published 2026-06-30, exact day inferred from relative publication age, https://www.tomshardware.com/pc-components/dram/meta-fights-soaring-hardware-costs-by-reusing-old-ddr4-server-memory-in-new-ddr5-only-servers-custom-cxl-2-0-chip-marries-legacy-ddr4-2400-with-cutting-edge-ddr5-6400
[^S064]: SK hynix to invest $712.5 billion in South Korean operations, Tom's Hardware, published 2026-07-02, https://www.tomshardware.com/pc-components/dram/sk-hynix-to-invest-usd712-5-billion-in-south-korean-operations-cheongju-nand-expansion-yongin-semiconductor-cluster-for-dram-detailed
[^S156]: South Korea unveils $520 billion Samsung/SK hynix memory investment plan, Tom's Hardware, published 2026-06-29, https://www.tomshardware.com/tech-industry/semiconductors/south-korea-unveils-usd520-billion-investment-plan-with-samsung-and-sk-hynix-to-expand-memory-chip-dominance-plan-includes-four-new-fabs-and-hbm-facilities-amid-strong-government-support
[^S158]: Micron Technology, Inc. Reports Record Results for the Third Quarter of Fiscal 2026, Micron Investor Relations, published 2026-06-24, https://investors.micron.com/news-releases/news-release-details/micron-technology-inc-reports-record-results-third-quarter
[^S264]: Memory price surge begins to cool as consumers hit affordability limit, Tom's Hardware, published 2026-07-04, https://www.tomshardware.com/pc-components/ram/memory-price-surge-begins-to-cool-as-consumers-hit-affordability-limit-ai-demand-still-keeps-dram-and-nand-prices-climbing-through-q3-2026
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S272]: Micron Technology Form 10-Q for the quarter ended December 3, 2026, U.S. SEC, dated 2026-12-17, https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000044/mu-20261203.htm
[^S273]: SK hynix draft registration statement (Form DRS/A), U.S. SEC, submitted 2026-06-11, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526266801/filename1.htm
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S276]: Global Top Five NAND Flash Suppliers' Combined Revenue Rose by 25.2% QoQ in 3Q26, TrendForce, published 2026-12-02, https://www.trendforce.com/presscenter/news/20261202-13336.html
[^S279]: WSTS lifts its 2027 chip market forecast to $2.6 trillion as memory tops $1 trillion, MLQ.ai, published 2026-12-02, https://mlq.ai/news/wsts-lifts-its-2027-chip-market-forecast-to-26-trillion-as-memory-tops-1-trillion/
[^S280]: SEMI Forecasts 35.1% Growth in Global Chip Equipment Market This Year, DRAM Tools Up 65%, The Elec, published 2026-12-16, https://www.thelec.net/news/articleView.html?idxno=16486
[^S281]: SEMI raises semiconductor equipment forecast to $279bn, IN Electronics & Design, published 2026-12-10, https://www.inelectronics.co.uk/semi-raises-semiconductor-equipment-forecast-to-279bn/
[^S285]: Sandisk Reports Fiscal First Quarter 2027 Financial Results, Sandisk via Business Wire/Yahoo Finance, published 2026-10-29, https://finance.yahoo.com/markets/stocks/articles/sandisk-reports-fiscal-first-quarter-200500680.html
[^S286]: Kioxia Holdings FY2026 Q2 results presentation, Kioxia, published 2026-10-30, https://ssl4.eir-parts.net/doc/285A/ir_material_for_fiscal_ym4/216829/00.pdf
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S296]: 2027 AI Server Shipment Growth Forecast Cut to 28–29%, TrendForce, published 2026-12-23, https://www.trendforce.com/presscenter/news/20261223-13370.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S300]: Micron Q1 FY 2027 Earnings: $172B Backlog, Futurum Group, published 2026-12-18, https://futurumgroup.com/insights/micron-q1-fy-2027-contracted-backlog-reaches-172-billion/
[^S301]: AI hyperscalers are expected to finish the year spending $828 billion on capex, Business Insider via Yahoo Finance, published 2026-10-30, https://finance.yahoo.com/technology/ai/articles/ai-hyperscalers-expected-finish-spending-081101595.html
[^S302]: World NAND revenue of the top five listed suppliers rose 25.2% q/q (reproduces Counterpoint bit-shipment and LTA data), Custer Contexo Group, published 2026-12-03, https://custerconsulting.com/world-nand-flash-memory-revenue-of-the-top-five-listed-suppliers-rose-25-2-q-q-to-more-than-us-86-25-billion-in-the-third-quarter-of-2026-with-kioxia-up-40/
[^S310]: AI Server Demand Sustains Memory Contract Price Increases in 4Q26, While Consumer-Side Pressure Persists, TrendForce, published 2026-09-30, https://www.trendforce.com/presscenter/news/20260930-13258.html
[^S312]: Rapid Contract Price Surge Drives 1Q26 DRAM Industry Up 81% QoQ, TrendForce, published 2026-06-01, https://www.trendforce.com/presscenter/news/20260601-13070.html
[^S313]: Smartphones and PCs Forecast to Drop by Double Digits in 2027 as Memory Crisis Deepens, IDC, published 2026-12-02, https://www.idc.com/resource-center/blog/smartphones-and-pcs-forecast-to-drop-by-double-digits-in-2027/
[^S346]: Samsung Electronics Q3 2026 Earnings Call Transcript, ROIC AI, published 2026-10-29, https://www.roic.ai/quote/KRX-005930/transcripts/2026-year/3-quarter
[^S349]: DRAM Supply to Remain Tight in 2027, Prompting NVIDIA to Lower HBM Configurations for Rubin Ultra, TrendForce via DRAMeXchange, published 2026-08-04, https://www.dramexchange.com/WeeklyResearch/Post/2/12789.html
[^S402]: SanDisk (SNDK) Q1 2027 Earnings Call Transcript, The Motley Fool, published 2026-10-30, https://www.fool.com/earnings/call-transcripts/2026/10/30/sandisk-sndk-q1-2027-earnings-call-transcript/
[^S417]: Combined Revenue of the Global Top Five Enterprise SSD Brands Grew by 48.2% QoQ in 3Q26, TrendForce, published 2026-12-07, https://www.trendforce.com/presscenter/news/20261207-13341.html
[^S419]: NAND Flash Prices Set to Decline in 2027 as Chinese CSP Order Cuts Outweigh North American Demand Growth, TrendForce, published 2026-11-19, https://www.trendforce.com/presscenter/news/20261119-13314.html
[^S440]: Finished 32GB DDR5 RDIMM spot prices fall roughly 38%, Tom's Hardware, published 2026-12-17, https://www.tomshardware.com/pc-components/ddr5/finished-32gb-ddr5-rdimm-spot-prices-fall-roughly-38-percent-signaling-possible-downstream-relief-while-contract-pricing-remains-stubbornly-high
[^S490]: AI Server Demand Continues to Support Memory Prices in 3Q26, but Gains Moderate as Consumer Demand Weakens and High Base Effects Take Hold, TrendForce, published 2026-07-03, https://www.trendforce.com/presscenter/news/20260703-13134.html
[^S491]: AI Server Demand to Drive Memory Contract Price Increases in 2Q26 as CSPs Secure Supply via Long-Term Agreements, TrendForce, published 2026-03-31, https://www.trendforce.com/presscenter/news/20260331-12995.html
[^S493]: Price Rally Drives 4Q25 DRAM Revenue Up 29.4%; Samsung Regains No. 1 Market Share, TrendForce, published 2026-02-26, https://www.trendforce.com/presscenter/news/20260226-12937.html
[^S499]: HBM Supply Constraints Persist, 2027 Price Outlook Revised Upward with Blended ASP Forecast to Rise 121% YoY, TrendForce, published 2026-09-29, https://www.trendforce.com/presscenter/news/20260929-13255.html
[^S500]: Mounting Finished-Goods Inventories Prompt Some PC OEMs to Adjust Memory Procurement Plans for 2027, TrendForce, published 2026-11-11, https://www.trendforce.com/presscenter/news/20261111-13303.html
[^S501]: Memory Spot Price Update: 512Gb TLC NAND Wafer Spot Prices Tumble 20.46% Amid Inventory Sell-Offs, TrendForce, published 2026-12-09, https://www.trendforce.com/news/2026/12/09/insights-memory-spot-price-update-512gb-tlc-nand-wafer-spot-prices-tumble-20-46-amid-inventory-sell-offs
[^S505]: Memory Prices Soar; DRAM and NAND Flash to Account for 68% of Major CSP CapEx in 2027, TrendForce, published 2026-08-25, https://www.trendforce.com/presscenter/news/20260825-13198.html
[^S515]: Chinese AI hyperscalers seek to reduce memory purchases under long-term commitments, Tom's Hardware, published 2026-12-18, https://www.tomshardware.com/pc-components/dram/chinese-ai-hyperscalers-seek-to-reduce-memory-purchases-under-long-term-commitments-3d-nand-and-dram-demand-sinks-due-to-tight-us-chip-export-restrictions
[^S634]: Tighter US Chip Export Controls and Midterm Election Outcomes Introduce Uncertainties in Data Center Construction, TrendForce, published 2026-12-04, https://www.trendforce.com/presscenter/news/20261204-13338.html
[^S653]: Cuts to Chinese CSP Demand Weigh on Price Outlook, Slowing Memory Industry Revenue Growth in 2027, TrendForce, published 2026-11-25, https://www.trendforce.com/presscenter/news/20261125-13321.html
[^S655]: 'That Nvidia guarantee is not worth what it was worth a week ago': What Jensen Huang's exit means for neoclouds, Fortune, published 2026-11-12, https://fortune.com/2026/11/12/nvidia-neoclouds-jensen-huang-resignation/
[^S656]: Long-Term Agreements Cap Price Increases; Server DRAM Contract Prices Expected to Rise 13-18% QoQ in 3Q26, TrendForce, published 2026-07-09, https://www.trendforce.com/presscenter/news/20260709-13140.html
[^S668]: NAND Flash Supply Growth to Outpace Demand in 2027, Easing Supply Constraints in 2H27, TrendForce, published 2026-07-21, https://www.trendforce.com/presscenter/news/20260721-13148.html
