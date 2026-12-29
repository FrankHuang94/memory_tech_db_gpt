# SK 海力士：AI 存储器龙头、HBM 瓶颈环节的掌控者与韩国产能支柱

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../06-competitive-landscape/01-sk-hynix-profile.md)

## 核心要点

- **盈利处于高位，并有合同保障。** 2026 年第三季度营收 104.6 万亿韩元，营业利润 83.3 万亿韩元，营业利润率 80%。公司与 14 家客户签订的长期协议（LTA）目前覆盖 2027–2028 年一半以上的产能，价格在约定区间内浮动。[^S269]
- **HBM 领先优势正在缩小。** 按 Counterpoint 数据，SK 海力士 2026 年第三季度占 HBM 营收的 44%，低于一年前的 56%。TrendForce 预测其 2027 年份额为 32%，落后于三星的 40%，原因是与英伟达（NVIDIA）的供货条款使 SK 海力士的 HBM4 价格低于竞争对手。[^S277][^S295]
- **DRAM 龙头地位已经失去。** 按 IDC 数据，SK 海力士 2025 年以 34.8% 的份额居全球 DRAM 营收首位。TrendForce 数据显示，其 2026 年第三季度以 28.7% 位居第二，三星为 37.8%。[^S273][^S274]
- **率先量产 HBM4E，采用层数较少的堆叠。** 8 层、32 GB 的 HBM4E 于 2026 年 12 月 27 日开始量产。DRAM 产出有限，客户希望用同样的产量换取更多 HBM 堆叠。[^S282]
- **产能释放集中在 2027–2031 年。** M15X 将在 2026 年底达到最大产能；龙仁（Yongin）首个洁净室定于 2027 年第一季度启用，P&T7 为 2027 年底，美国印第安纳州（Indiana）工厂为 2028 年下半年，M17 为 2028 年 12 月，龙仁 Y2 为 2029 年 6 月。[^S269][^S273][^S465]
- **NAND 战略收缩。** Solidigm 以市场疲弱为由终止了 IPO 评估；大连厂的出口许可未能到位后，又取消了计划投资 450 亿美元的纽约州晶圆厂。[^S345][^S471]

在存储厂商中，SK 海力士的业绩与 AI 加速器周期的关联最为直接。它并非规模最大的综合性半导体厂商，但凭借产品结构以及在 HBM3E 和 HBM4 上的执行力，它成为上市公司中最能直接反映高价值 DRAM 紧缺的标的。两个数字足以说明变化之大：2025 财年在当时已创纪录，营收 97.1 万亿韩元，营业利润 47.2 万亿韩元；而 2026 年第三季度单季的两项数据都超过了 2025 年全年。[^S144][^S269]展望 2027 年，悬而未决的问题是：在三星 HBM 业务恢复、整个存储周期出现首批降温迹象之际，SK 海力士还能保住多少份额和定价能力。

![SK 海力士 CES 2026 AI 存储器展台](https://d36ae2cxtn9mcr.cloudfront.net/wp-content/uploads/2026/01/05223820/CES-2026_1-1.jpg)

![SK 海力士 16 层 48GB HBM4、SOCAMM2 与 LPDDR6 产品展示](https://d36ae2cxtn9mcr.cloudfront.net/wp-content/uploads/2026/01/05223845/SK-hynix-CES-2026-showcase-products-2.jpg)

![SK 海力士 GTC 2026 AI 存储器展台效果图](https://d36ae2cxtn9mcr.cloudfront.net/wp-content/uploads/2026/03/17024846/GTC-2026_TML_680x400_NEW.png)

[2025 财年业绩视频](https://www.youtube.com/embed/7RJOjYtI7Q0) - SK 海力士官方业绩视频，随创纪录的 2025 财年业绩一同发布。

[321 层 QLC NAND 客户端 SSD 视频](https://www.youtube.com/watch?v=wvxoHiA_QNc/) - 官方新闻中心链接的产品视频，介绍 SK 海力士在 AI PC 与存储领域的定位。

[SK 海力士新闻中心 YouTube 频道](https://www.youtube.com/@SKhynixNewsroom) - 发布产品、高管和技术动态的官方视频频道。

```mermaid
flowchart TB
    AI["AI 基础设施需求"] --> HBM["HBM4 与 8 层 HBM4E"]
    AI --> ServerDRAM["1c 服务器 DDR5 / SOCAMM"]
    AI --> NAND["321 层 TLC 与 QLC 企业级 SSD"]
    HBM --> M15X["清州 M15X<br/>2026 年底达最大产能"]
    HBM --> Y1["龙仁一厂<br/>2027 年一季度首个洁净室"]
    ServerDRAM --> Icheon["利川 M14 / M16"]
    ServerDRAM --> Wuxi["中国无锡<br/>美国年度许可"]
    M15X --> PT["清州封装<br/>P&T7 洁净室 2027 年底"]
    Y1 --> PT
    Y1 --> Indiana["印第安纳 HBM 封装<br/>洁净室 2028 年下半年"]
    NAND --> M17["清州 M17<br/>洁净室 2028 年 12 月"]
    NAND --> Dalian["大连（Solidigm）<br/>升级许可待批"]
    PT --> Customers["英伟达、超大规模云厂商、ASIC 设计公司"]
    Indiana --> Customers
```

## 2026 年第三季度后的财务状况

| 指标 | 2025 财年 | 2026 年第二季度 | 2026 年第三季度 | 来源说明 |
|---|---:|---:|---:|---|
| 营收（万亿韩元） | 97.1 | 79.3 | 104.6 | 公司业绩[^S144][^S269] |
| 营业利润（万亿韩元） | 47.2 | 60.5 | 83.3 | 公司业绩[^S144][^S269] |
| 营业利润率 | 49% | 76% | 80% | 公司业绩；2026 年第二季度为推算值[^S144][^S269] |
| 净利润（万亿韩元） | 42.9 | 无数据 | 39.8 | 公司业绩[^S144][^S269] |
| 净现金（万亿韩元） | 无数据 | 无数据 | 98.7 | 公司业绩[^S269] |

2026 年第三季度净利润不到营业利润的一半，原因是当季净营业外支出达 32.6 万亿韩元，主要包括 22.9 万亿韩元的投资资产估值损失和 11.6 万亿韩元的汇兑损失。[^S345]进行季度对比时，应以营业利润为准。

增长更多来自价格而非出货量。DRAM 位元出货量环比增长约 10%，平均售价（ASP）涨幅接近 30%；NAND 位元出货量小幅下滑，价格上涨约 25%。[^S345]服务器 DDR5 出货量增长超过 40%。[^S345]对于 2026 年第四季度，管理层指引 DRAM 位元出货量增长约 25%，由 1c 节点转换和 M15X 推动；NAND 位元增长为中个位数百分比。[^S345]

## 战略地位

SK 海力士的优势在于 HBM 良率经验的积累、客户认证、封装执行力，以及把稀缺的 DRAM 位元分配给 AI 系统的能力。HBM 须按平台逐一认证，早期的成功会不断累积成优势。SK 海力士于 2025 年 9 月完成 HBM4 量产准备，2026 年第三季度转入全面出货，并预计 2026 年第四季度 HBM4 的出货量和营收都将超过 HBM3E。[^S144][^S269]

同样的先发地位如今也带来了代价。TrendForce 预测 SK 海力士将失去 HBM 营收龙头地位，并将其归因于它与英伟达长期以来的供货安排：这些安排使其 HBM4 价格略低于竞争对手，也拖慢了 HBM 综合均价的上涨。[^S295]三星和美光起步较晚，如今是在供应更紧张的市场中报价。Counterpoint 的 2027 年预测以出货量计，同样认为三星将以 40% 领先，但 SK 海力士差距较小，为 37%。[^S480]两家机构判断的方向一致，分歧在于差距大小。

业务较为集中有利也有弊。SK 海力士没有大规模的代工、智能手机或显示面板业务来缓冲存储下行周期，但也没有这些业务与存储争夺资本。

## 产品组合

| 产品系列 | 2026 年底状态 | 战略含义 |
|---|---|---|
| HBM4 | 2026 年第三季度起全面出货；第四季度起成为 HBM 主力产品[^S269] | 价值最高的 DRAM 产能去向；2027 年的数量和价格已与主要客户谈定[^S345] |
| HBM4E | 8 层 32 GB 产品自 2026 年 12 月 27 日起量产；12 层 48 GB 产品于 2026 年 6 月送样[^S282] | 每片晶圆可产出更多堆叠；放量取决于加速器进度 |
| 定制 HBM | 与主要客户合作开发[^S345] | 可能受到 NVHBM 等客户自有基底裸片的影响[^S298] |
| SOCAMM / LPDDR5X、LPDDR6 | 1c LPDDR6 于 2026 年 3 月完成开发；AI 服务器用 SOCAMM 销售扩大[^S147][^S269] | 紧邻 CPU 的低功耗系统内存 |
| 服务器 DDR5 | 1c 产品爬坡中；采用 32 Gb 裸片的 256 GB RDIMM[^S144][^S345] | 2026 年 HBM 以外最大的利润来源 |
| 321 层 NAND / 企业级固态硬盘（eSSD） | 2026 年第四季度占韩国本土 NAND 产能一半以上[^S269] | 用于键值缓存（KV cache）和数据湖存储 |
| 高带宽闪存（HBF） | 2026 年 8 月与闪迪共同推出首个 OCP 规范[^S284] | 布局 HBM 与 SSD 之间的新层级 |

HBM4E 是最新进展。据公司介绍，该产品单引脚速率超过 16 Gbps，能效较 HBM4 提高 20% 以上，采用 1c DRAM、12 nm 基底裸片和 Advanced MR-MUF（先进批量回流模制底部填充）封装。[^S282]率先推出 8 层产品，是对供应紧张的回应。管理层告诉投资者，客户降低堆叠层数，是希望从有限的 DRAM 中获得更多堆叠；而且由于单颗裸片密度更高，从 12 层 HBM4 改用 8 层 HBM4E 只损失部分容量。[^S345]在位元量相同的情况下，层数较少的堆叠需要更多基底裸片和更多后道工序，封装产能因此更加重要。

CES 2026 的展品仍是了解其相关布局的最佳公开窗口：16 层 48 GB HBM4、定制 HBM、基于 PIM（存内计算）的 AiMX、利用 DRAM 计算（Compute-using-DRAM）、带计算功能的 CXL 内存模组，以及计算型存储。[^S146]在 10 月的业绩电话会上，管理层又介绍了两项产品：SALT-KV 是一种把键值缓存分布到 HBM、DRAM 和 SSD 的软件；CMM-hybrid 是一种 CXL 设备，将完整的键值缓存保存在 SSD 上，并预加载到 DRAM。[^S345]这些产品目前都未形成可观的营收。

## HBM 与封装执行

HBM 的执行有三个瓶颈：DRAM 裸片良率、堆叠组装良率和客户认证。SK 海力士称，HBM4 良率已超过原定计划，目标随之上调；HBM3E 也已超过成熟良率目标，但未披露具体百分比。[^S345]2026 年初的独立报道称，其 16 层 HBM4 为 48 GB 堆叠，采用 2,048 位接口，信号速率最高 10 GT/s，并强调了批量回流模制底部填充（MR-MUF）在控制热应力和结构应力方面的作用。[^S149]

需求仍远超供应。管理层表示，客户的 HBM 需求量是公司供应能力的两倍以上，2027 年的数量和价格已与主要客户敲定。[^S345]管理层还预计 HBM 与常规 DRAM 之间的盈利差距将收窄。[^S345]差距源于 2026 年常规 DRAM 的涨价速度超过按年签约的 HBM：韩国友进投资证券（Eugene Investment & Securities）以三星产品为基础估算，今年 HBM 每 Gb 价格为 1.61 美元，通用 DRAM 为 1.82 美元。[^S480]

因此，HBM 份额不同于 DRAM 晶圆份额。即使晶圆充足，只要堆叠良率、散热设计、基底裸片集成或测试产能跟不上，厂商仍会失去份额。SK 海力士的 HBM4 基底裸片由台积电制造，三星则使用自家的 4 nm 代工工艺。[^S480]英伟达的 NVHBM 计划把内存控制器移入基底裸片，将检验定制 HBM 的价值有多少能留在存储厂商手中。[^S298]

## DRAM 节点与常规内存

2026 年的利润激增由常规 DRAM 支撑。在龙仁投产之前，向 1c 节点转换是增加产量的主要手段，管理层正在快速提高 1c 在服务器产品中的占比。[^S345]2026 年 3 月，公司宣布推出 16 Gb 1c LPDDR6，速度较 LPDDR5X 提高 33%，能效提高 20% 以上。[^S147]

在单元架构上，SK 海力士打算借助极紫外光刻（EUV）延续现有的 6F² 单元，直到经济上不再可行，然后转向 4F² 或 3D DRAM。[^S345]公司把两者视为并行选项，尚未给出商用时间。

## NAND 与 Solidigm

受价格上涨和企业级 SSD 占比提高推动，SK 海力士与 Solidigm 合计在 2026 年第三季度位居 NAND 供应商第二，营收超过 177 亿美元，环比增长 24.1%。[^S276]IDC 数据显示，该集团占 2025 年 NAND 营收的 20.9%。[^S273]

2026 年第四季度的三件事改变了 NAND 前景：

- **放弃 IPO。** 10 月 28 日，CEO 表示，由于市场波动和半导体股回调，Solidigm 已终止对上市前融资（pre-IPO）和 IPO 方案的评估。[^S345]
- **取消纽约州晶圆厂。** 12 月初，Solidigm 撤回了在纽约州马西（Marcy）建设两座 NAND 晶圆厂的计划，该计划耗资约 450 亿美元或更多。DatacenterDynamics 援引路透社报道称，这一决定与大连厂设备未获美国出口许可有关，而大连厂的产出原本要为该项目提供部分资金。[^S471]
- **本土 NAND 扩产转向清州（Cheongju）。** 董事会批准投资 19.1 万亿韩元建设 M17 晶圆厂，首个洁净室定于 2028 年 12 月启用。[^S465]

TrendForce 预计 NAND 合约价将从 2027 年第一季度开始下跌，2027 年位元供应增长 25–30%。[^S293]SK 海力士则认为，键值缓存卸载将形成新的存储层级。[^S345]对 NAND 业务建模时，应以价格下行为基准假设，把键值缓存需求作为上行空间。

### 所持铠侠权益

SK 海力士于 2018 年随贝恩资本（Bain Capital）财团入股铠侠。贝恩的基金载体 SPC 1 已于 2026 年 6 月售出所余铠侠股份。[^S460]第二个载体 BCPE Pangea Cayman2 则为 SK 海力士持有可转换债券。11 月 20 日，公司披露 1,290 亿日元债券将转换为该载体的 129,000 股股份，定于 12 月 4 日完成；转换后公司间接持有铠侠 14.1% 的股权。[^S472]早在 8 月东芝减持时，该载体已成为铠侠登记在册的最大股东。[^S615]截至 12 月 28 日，未找到交易已完成的独立证实。SK 海力士委派董事的权利受到限制，因此这笔持股只带来财务收益和战略选择权，并不带来控制权。[^S472]

## 制造布局

注册声明清楚列出了各厂分工。DRAM 在利川（Icheon，M10、M14、M16）和无锡（C2、C2F）生产；NAND 在清州（M11、M12、M15）和大连生产；清州 M15X 于 2026 年第一季度开始投片，生产 HBM 和先进 DRAM。[^S273]

| 项目 | 用途 | 已披露投资 | 下一个里程碑 |
|---|---|---:|---|
| 清州 M15X | HBM 与先进 DRAM | 无数据 | 2026 年底达到最大产能[^S269] |
| 龙仁一厂 | DRAM，六个洁净室 | 31.0 万亿韩元，仅含厂房 | 第一期 2027 年第一季度；第二至第六期 2030 年底前[^S273][^S460] |
| 清州 P&T7 | AI 存储器封装 | 19.0 万亿韩元，含设备 | 首个洁净室 2027 年底[^S273][^S460] |
| 清州 M17 | NAND | 已批准 19.1 万亿韩元 | 首个洁净室 2028 年 12 月[^S465] |
| 龙仁 Y2 | DRAM | 已批准 35.2 万亿韩元 | 首个洁净室 2029 年 6 月[^S465] |
| 印第安纳州 | HBM 封装与研发 | 5.9 万亿韩元，含设备 | 首个洁净室 2028 年下半年[^S273] |

公司公布的目标是在五年内将晶圆产能翻倍。[^S273]The Elec 报道了该计划面向供应商的版本：2026 年年中 DRAM 产能约 55 万片/月，其中无锡约 20 万片/月；到 2030–2031 年提高到约 100 万片/月，龙仁每个洁净室每六个月增加 6 万片/月。[^S464]媒体对 M15X 产能的估计在 5 万至 8 万片/月之间。[^S470][^S464]SK 海力士未证实上述任何晶圆产能数字。完整的晶圆厂清单和对比见[晶圆厂产能与资本开支跟踪](07-fab-capacity-capex-tracker.md)。

中国业务仍受监管制约。三星和 SK 海力士获得了 2026 年度的美国设备许可，截至 10 月中旬尚无 2027 年度许可的报道。[^S265][^S287]《出口管制现代化法案》（Export Controls Modernization Act）已于 12 月 21 日由国会通过，截至资料截止日尚未确认成为法律。该法案豁免总部位于受关注国家以外的企业所拥有的现有晶圆厂。无锡和大连可能符合条件，但设备出货仍需美国许可。[^S289][^S291]

## 客户生态

英伟达是最重要的标杆客户。2026 年 7 月，SK 集团与英伟达签署意向书，双方称这一合作的价值超过 5,000 亿美元，内容包括长期存储器供应，以及计划在韩国建设的 2 GW AI 数据中心。[^S366]意向书并不等于采购订单。

随着常规 DRAM 涨价，公司报告的客户集中度有所下降。2025 年最大客户占营收的 23.9%。[^S273]2026 年前九个月，最大客户（外界普遍认为是英伟达）占 14.8%，第二大客户占 10.1%；美国销售额占营收的 62.5%，中国占 23.7%。[^S478]从这一结构可以看出，美国超大规模云厂商放缓支出的影响，会大于失去任何单一加速器订单。

客户如今也分担风险。长期协议通常为期五年，包含预付定金，并设定价格区间，合约价在区间内随市场浮动。[^S345]管理层称，按已签约和谈判中的数量计算，DRAM 和 HBM 到 2029 年实际上已售罄；这一说法包含尚未签约的数量。[^S345]

## 与三星和美光的竞争对比

三星的优势在于规模和垂直整合，如今已转化为实际交付。Counterpoint 数据显示，其 HBM 份额一年内从 23% 升至 35%。[^S277]SK 海力士的应对手段是：加快 HBM4E 进度，发挥成熟的 MR-MUF 封装技术，并借助外部代工伙伴制造逻辑裸片。

美光的优势在于美国本土制造和合同覆盖面。它已按固定价格和数量售出 2027 年全部 HBM 产出，并与英伟达共同开发 NVHBM。[^S271]SK 海力士的印第安纳工厂为其 HBM 业务提供了美国后道据点，但它在美国没有前道晶圆厂。

长鑫存储（CXMT）是常规 DRAM 领域的新变量。按 TrendForce 数据，它占 2026 年第三季度 DRAM 营收的 9.1%。[^S275]长鑫存储在 DDR5 和 LPDDR 领域参与竞争，尚未批量出货 HBM。[^S287]

## 产能与执行风险

支出正在加速。2026 年前九个月，物业、厂房和设备新增投入达到 31.2 万亿韩元，超过 2025 年全年的 30.2 万亿韩元；管理层指引全年处于 40 万亿至 50 万亿韩元区间的上段。[^S478]公司预计 2027 年将大幅增加。[^S345]按前九个月数据计算，资本开支约占营收的 13%，远低于公司政策允许的约 35% 的三年平均水平。[^S273][^S478]真正的制约因素是洁净室、EUV 交付和封装产能。

2026 年 7 月的美国上市正是针对这些制约而设计的。SK 海力士以每股 149 美元的价格，在纳斯达克发行 1.779 亿股美国存托股份（ADS），代码 SKHY，净募资约 262 亿美元。[^S460]招股书将募集资金分配给龙仁一厂、P&T7，以及约 11.9 万亿韩元的 EUV 光刻机，后者将在 2027 年 12 月前交付。[^S460]

管理层表示，新厂房将提前完工，洁净室和设备则分阶段投用，因此需求不及预期时可以放慢产出。[^S345]这种灵活性只适用于设备。厂房、公用设施和设备定金的投入更早就已确定。

其他风险更为具体：

- **价格周期。** 在 TrendForce 的基准情景中，常规 DRAM 各品类合约价从 2028 年第一季度起全面下跌；悲观情景则从 2027 年第四季度开始。[^S294]龙仁后续各期、M17 和 Y2 恰好在这一时期投产。
- **反垄断。** 11 月 14 日，一名美国法官拒绝驳回一项拟议的集体诉讼，该诉讼指控 SK 海力士、三星和美光限制 DRAM 供应。裁决认为相关指控具有合理性，但并未认定存在违法行为。[^S314]
- **当地诉讼。** 西拉法叶（West Lafayette）居民就印第安纳工厂用地的规划变更提出了法律挑战。[^S273]

## 关键指标看板

| 指标 | 最新读数 | 什么会改变判断 |
|---|---|---|
| HBM 营收份额 | 2026 年第三季度 44%（Counterpoint）[^S277] | 若 2027 年份额保持在 40% 以上，将与两项预测都相悖 |
| HBM4 占比 | 2026 年第四季度将超过 HBM3E[^S269] | 若交叉时点推迟，说明良率或认证遇到问题 |
| 长期协议覆盖率 | 2027–2028 年产能的 50% 以上[^S269] | 现货价下跌时重新谈判或重设价格区间 |
| M15X 产出 | 2026 年底达到最大[^S269] | 任何延误都会抵消 2027 年大部分 HBM 增量 |
| 龙仁首个洁净室 | 2027 年第一季度[^S273] | 决定 2028 年位元产量的是设备搬入速度，而非启用日期 |
| 大连和无锡许可 | 2027 年状态未确认 | 若被拒绝，大连厂将停留在 192 层[^S287] |
| 资本开支 | 2026 年处于 40 万亿至 50 万亿韩元区间的上段[^S478] | 若 2027 年增幅超出已签约需求，2029 年供应风险将上升 |

单项指标中最有用的是高端位元转化率，即可用 DRAM 产出中，有多少转化为已通过认证并签有合同的 HBM 或大容量服务器模组。

## 估值视角

应把 SK 海力士视为带有周期尾部风险的瓶颈环节供应商来建模。近期变量是 HBM 实现价格、受长期协议价格上限约束的数量占比，以及封装产能利用率。中期变量是 HBM4E 和定制 HBM 的条款，以及 2027 年下半年常规 DRAM 价格的走势。长期变量是 2028–2030 年各家厂商会同时释放多少供应。

乐观情景认为，由于合同设定了价格下限，且 HBM 占用的晶圆比例不断上升，80% 的利润率只会缓慢回落。基准情景认为，2027 年利润高于 2026 年，但价格上涨带来的推动减弱。悲观情景则是合约价提前下跌、HBM 份额流失与新增产能同时出现。投资者不应把 2026 年第三季度的盈利视为稳态来估值：TrendForce、Counterpoint 和 SK 海力士自己都指出，当前的市场定价取决于供应受限。

自 2025 财年业绩公布以来，最明显的变化是资本回报，当时的股息总额为 2.1 万亿韩元。[^S144]2026 财年，公司计划回报约 100 万亿韩元：至少 30 万亿韩元股息，至少 60 万亿韩元用于回购和注销，其中 40 万亿韩元的回购已于 10 月完成。[^S269]2026 年第三季度每股派息 20,000 韩元，其中 10,000 韩元为特别股息，资金来自铠侠投资收益。[^S269]

## 在半导体设备链中的作用

SK 海力士的资本开支结构对设备厂商有指示意义。HBM 和 1c DRAM 拉动 EUV、高深宽比刻蚀、沉积、量测、硅通孔（TSV）、晶圆减薄、键合、塑封和测试设备的需求。321 层 NAND 则支撑沟道孔刻蚀和沉积设备。转向 8 层堆叠后，每出货一个位元所需的堆叠数、基底裸片数和最终测试次数都会增加，因此更有利于键合机和测试机的数量增长，而非增加堆叠层数所需的设备升级。

EUV 是最稀缺的设备。SK 海力士已披露的订单排到 2027 年底，ASML 也警告称 2027 年和 2028 年供应都将低于需求。[^S486]HBM 测试是另一个独立的瓶颈，详见 [07-semicap-ecosystem/03-testing-equipment.md](../07-semicap-ecosystem/03-testing-equipment.md)。

## 投资争议

看多理由：签约量覆盖至 2028 年，2027 年 HBM 已售罄，首个 HBM4E 已投产，净现金 98.7 万亿韩元，晶圆产能翻倍的资金已有着落。公司预计到 2030 年需求都将超过供应。[^S269]

看空理由：公司已失去 DRAM 龙头地位，并被预测将失去 HBM 龙头地位；最大客户谈下的价格落后于市场；NAND 合约价正在转向；DDR5 现货价在 12 月上旬至下旬之间下跌了 16%。[^S292]带来 80% 利润率的经营杠杆，在下行时同样会反向放大。

## 观察要点

1. HBM4E 批量订单，以及 Rubin Ultra 的最终内存配置（截至资料截止日尚未公布）。
2. 龙仁首个洁净室的启用，以及随后的设备安装速度。
3. 无锡和大连的 2027 年美国许可，以及 Solidigm 取消纽约州项目后的替代方案。
4. 合约价停止上涨后，长期协议的价格区间能否维持。
5. 2027 年资本开支数字，预计随 2026 财年业绩公布。

SK 海力士仍是 AI 存储器执行力的标杆。2026 年的情况表明，当全行业都通过认证且供应紧缺时，执行力领先与份额领先可能不再同步。

## 来源

[^S144]: SK hynix Announces FY25 Financial Results, SK hynix Newsroom, published 2026-01-28, https://news.skhynix.com/sk-hynix-announces-fy25-financial-results/
[^S146]: SK hynix Showcases Next-Generation AI Memory Innovations at CES 2026, SK hynix Newsroom, published 2026-01-05, https://news.skhynix.com/sk-hynix-showcases-next-generation-ai-memory-innovations-at-ces-2026/
[^S147]: SK hynix Develops 1c LPDDR6, 6th-Generation 10nm-Class DRAM, SK hynix Newsroom, published 2026-03-10, https://news.skhynix.com/1c-lpddr6-development-2026/
[^S149]: SK hynix shows 16-Hi HBM4 memory for AI accelerators, Tom's Hardware, published 2026-02, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/sk-hynix-shows-16-hi-hbm4-memory-for-ai-accelerators-48-gb-at-10-gt-s-over-a-2-048-interface
[^S265]: U.S. grants Samsung and SK hynix 2026 licenses for chipmaking tool shipments to China, Tom's Hardware, published 2025-12-30, https://www.tomshardware.com/tech-industry/us-grants-samsung-and-sk-hynix-2026-licenses-for-chipmaking-tool-shipments-to-china
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S273]: SK hynix draft registration statement (Form DRS/A), U.S. SEC, submitted 2026-06-11, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526266801/filename1.htm
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S275]: SK hynix gains DRAM share as industry revenue jumps 24.5% to $192.6 billion (reproduces TrendForce ranking table), MLQ.ai, published 2026-12-01, https://mlq.ai/news/sk-hynix-gains-dram-share-as-industry-revenue-jumps-245-to-1926-billion/
[^S276]: Global Top Five NAND Flash Suppliers' Combined Revenue Rose by 25.2% QoQ in 3Q26, TrendForce, published 2026-12-02, https://www.trendforce.com/presscenter/news/20261202-13336.html
[^S277]: Gap between SK, Samsung in HBM market share narrows to single digits (Counterpoint data), The Korea Times, published 2026-12-13, https://www.koreatimes.co.kr/business/tech-science/20261213/gap-between-sk-samsung-in-hbm-market-share-narrows-to-single-digits
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S289]: The Export Controls Modernization Act Passes Congress, Baker McKenzie, published 2026-12-24, https://sanctionsnews.bakermckenzie.com/the-export-controls-modernization-act-passes-congress-tighter-ai-chip-controls-chip-security-requirements-and-more/
[^S291]: US Senate Passes Tighter Chip Equipment Export Controls on China, The Elec, published 2026-12-22, https://www.thelec.net/news/articleView.html?idxno=16622
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S295]: Samsung Poised to Reclaim HBM Revenue Leadership in 2027, TrendForce, published 2026-12-24, https://www.trendforce.com/presscenter/news/20261224-13372.html
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S460]: SK hynix Inc. prospectus (Form 424B4), U.S. SEC, dated 2026-07-09, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526299963/d32785d424b4.htm
[^S345]: SK hynix Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-28, https://www.fool.com/earnings/call-transcripts/2026/10/28/sk-hynix-skhy-q3-2026-earnings-call-transcript/
[^S464]: SK hynix Plans to Double DRAM Wafer Capacity by 2030-2031, The Elec, published 2026-06-05, https://www.thelec.net/news/articleView.html?idxno=11059
[^S465]: AI bust? Korea presses on with chip republic despite Huang setback, Aju Press, published 2026-11-13, https://www.ajupress.com/view/20261113111917578
[^S470]: Samsung, SK chip investment timelines leave room for adjustment, The Korea Times, published 2026-06-30, https://www.koreatimes.co.kr/business/companies/20260630/samsung-sk-chip-investment-timelines-leave-room-for-adjustment
[^S471]: Solidigm cancels planned $45bn memory chip fab in Marcy New York, DatacenterDynamics, published 2026-12, exact day not listed on page, https://www.datacenterdynamics.com/en/news/solidigm-cancels-planned-45bn-memory-chip-fab-in-marcy-new-york/
[^S472]: SK hynix converts Kioxia bonds into shares, becoming de facto top shareholder, The Herald Business, published 2026-11-20, https://biz.heraldcorp.com/article/10944382
[^S314]: U.S. Judge Rejects Samsung, SK hynix, Micron's DRAM Price-Fixing Dismissal Bid, Citing Plausible Collusion, TrendForce News, published 2026-11-16, https://www.trendforce.com/news/2026/11/16/news-u-s-judge-rejects-samsung-sk-hynix-microns-dram-price-fixing-dismissal-bid-citing-plausible-collusion/
[^S366]: Nvidia and SK Group enter $500 billion AI partnership, Tom's Hardware, published 2026-07-25, https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-and-sk-group-enter-usd500-billion-ai-partnership-plan-to-supercharge-ai-infrastructure-with-next-gen-memory-and-massive-ai-factories
[^S478]: Six in 10 SK hynix sales dollars came from U.S. in 2026, Aju Press, published 2026-11-16, https://www.ajupress.com/view/20261116195120572
[^S480]: Samsung Set to Overtake SK hynix in HBM After DRAM Reversal (Counterpoint data), Seoul Economic Daily, published 2026-12-26, https://en.sedaily.com/business/2026/12/26/samsung-set-to-overtake-sk-hynix-in-hbm-after-dram-reversal
[^S486]: Samsung, SK hynix Reportedly Race for ASML EUV Amid 2027–2028 Shortages, TrendForce News, published 2026-11-10, https://www.trendforce.com/news/2026/11/10/news-samsung-sk-hynix-reportedly-race-for-asml-euv-amid-2027-2028-shortages-orders-worth-up-to-krw-20t-each/
[^S615]: SK hynix effectively becomes Kioxia's top shareholder, The Korea Herald, published 2026-08-12, https://www.koreaherald.com/article/10838975
