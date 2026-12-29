# 测试设备：爱德万测试、泰瑞达、HBM 已知良品裸片与 AI 封装验证

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../07-semicap-ecosystem/03-testing-equipment.md)

## 核心要点

- 测试在半导体资本开支中的占比正在上升。SEMI 预测，2026 年测试设备销售额为 177 亿美元（增长 50.8%），2027 年再增长 33%；泰瑞达称，2026 年前八个月测试占半导体资本开支的 8.1%，高于 2025 年的 6.4%。[^S280][^S554]
- 存储测试机仍是规模较小的一块。爱德万测试估计，2026 年存储测试机市场接近 25 亿至 30 亿美元区间的中值，SoC 测试机市场则约为 115 亿美元。[^S552]
- HBM 从 12 层转向 8 层堆叠，推高了堆叠测试需求。泰瑞达和 FormFactor 都表示，每片 DRAM 晶圆产出的成品堆叠增多，有利于最终性能测试。[^S554][^S558]
- SK 海力士正采用韩国供应商的设备做 HBM4 晶圆测试。2026 年已披露的与 Unitest 和 DI 旗下 Digital Frontier 的七份合同，总额约 2.77 亿美元，其中包含部分其他设备。[^S555]
- 探针卡厂商产能已满。Micronics Japan 的季度探针卡销售额增长 91%；Technoprobe 计划到 2027 年底建成约 20 亿欧元的产能；FormFactor 得克萨斯州新厂已于 10 月出货首件产品。[^S559][^S670][^S558]
- 测试机厂商自己也缺内存。爱德万测试称，其下半财年营业利润率将低于上半财年，DRAM 涨价是主要原因之一。[^S553]

HBM 以通过认证的堆叠形式，销往经客户批准的加速器平台。供应链必须在堆叠前筛选裸片，在组装后测试堆叠，在贴装中介层和基板后验证封装，并在 GPU、ASIC 或 TPU 出货前做系统级可靠性筛选。随着 HBM4、HBM4E、定制基底裸片、2.5D 封装和大容量企业级固态硬盘（SSD）同时放量，测试时间本身已成为一项制约。[^S059][^S206][^S532]

```mermaid
flowchart TB
    Wafer["DRAM、NAND 或逻辑晶圆"] --> Probe["晶圆探针测试与晶圆级老化"]
    Probe --> KGD["已知良品裸片分档<br/>切割后裸片探针测试"]
    KGD --> Stack["HBM 堆叠组装"]
    Stack --> StackTest["堆叠性能与热测试"]
    StackTest --> Package["贴装中介层、基板与封装"]
    Package --> PackageTest["封装测试、X 射线检测、老化测试"]
    PackageTest --> System["板级与系统验证"]
    System --> Ship["通过认证的 AI 服务器出货"]
    Probe --> Scrap["尽早报废，避免昂贵的封装损失"]
    PackageTest --> FA["失效分析结果反馈给工艺与设计"]
```

## 存储器测试为何不同以往

通用 DRAM 和 NAND 的测试，一向要求大批量、低单颗测试成本，并完成修复、速度分档和可靠性筛选。HBM 改变了漏检的代价：一颗不良裸片可能毁掉整个堆叠；一个处于临界状态的堆叠，可能使装有昂贵逻辑裸片的封装报废；漏过的缺陷还可能在 AI 集群中演变为现场失效。

简单计算就能看出影响。假设进入组装的每颗裸片各自有 99% 的概率是良品，那么 8 层堆叠全部由良品裸片组成的概率约为 92%，12 层约为 89%，16 层约为 85%。这只是示例，并非行业良率数据。它说明了供应商为什么愿意在堆叠前增加筛选投入，也说明了为什么层数较少的堆叠更容易做出良率。

HBM 流程至少有四道测试关口。晶圆探针测试筛选 DRAM 裸片和基底裸片，并修复缺陷。已知良品裸片（KGD）管理负责跟踪每颗裸片的身份、分档、修复状态和能否进入堆叠。堆叠测试筛查硅通孔（TSV）连通性、热表现、数据保持和高速接口质量。封装与系统测试则在供电、散热、信号完整性、固件和工作负载条件下验证加速器。SK 海力士一位负责人 8 月表示，HBM4 的测试时间比 HBM3E 更长，检查项目也更多，因此同样的产量需要更多测试机；公司称正提前增加产能，以免测试成为瓶颈。[^S555]

```mermaid
flowchart LR
    Short["内存短缺"] --> Low["客户从 12 层转向 8 层"]
    Low --> More["每片 DRAM 晶圆产出更多堆叠"]
    More --> Perf["最终堆叠性能测试增多"]
    More --> Sock["封装贴装位与测试插座增多"]
    Speed["HBM4 高于 11 Gb/s，HBM4E 高于 16 Gb/s"] --> Perf
    Custom["定制基底裸片，控制器移入基底裸片"] --> Vec["测试状态与测试向量增多"]
    Vec --> Perf
    Perf --> Cap["测试机与探针卡需求"]
    Sock --> Cap
```

## 市场规模

SEMI 2026 年 12 月的预测显示，2026 年测试设备销售额为 177 亿美元，2027 年增长 33%，2028 年增长 18.6%。[^S280]一年前，该协会预计测试设备销售额将在 2025 年 112 亿美元的基础上，2026 年增长 12%，2027 年增长 7.1%。[^S215]测试设备的增速是组装与封装设备（增长 25.8%）的两倍，驱动力首先是 AI 计算，其次才是存储器。

| 指标 | 最新数据 | 含义 |
|---|---|---|
| SEMI 测试设备销售额，2026 年 | 177 亿美元，增长 50.8% | 测试设备增速快于晶圆厂设备（增长 34.1%） |
| 爱德万测试对 SoC 测试机市场的判断，2026 年 | 约 115 亿美元 | GPU、定制 ASIC 和服务器 CPU 占主导 |
| 爱德万测试对存储测试机市场的判断，2026 年 | 25 亿至 30 亿美元区间的中值 | HBM、DDR5 和 NAND 均有贡献 |
| 泰瑞达存储测试收入，2026 年第三季度 | 3.01 亿美元，创纪录 | HBM 与 DRAM 需求，加上 NAND 复苏 |
| SK 海力士 HBM4 晶圆测试机订单，2026 年 | 两家韩国供应商合计约 2.77 亿美元，部分为其他设备 | HBM4 专用测试机取代改装的 DRAM 设备 |

资料来源：SEMI、公司说明会和韩国公告。[^S280][^S552][^S554][^S555]

## 爱德万测试：存储与 AI 测试的核心

爱德万测试供应存储测试机、SoC 测试机、分选机、器件接口和系统级测试设备。[^S213]截至 2026 年 9 月的季度，公司 SoC 测试销售额为 3,533 亿日元，存储测试销售额为 534 亿日元，环比均有增长。[^S552]全财年营业利润率预测上调至 51.9%。公司预计，下半财年存储业务的增长主要来自 DRAM 后道测试机，非易失性存储器测试也会增长。[^S552]

管理层称，近年来测试机市场每年增长约 50% 或略高，目前未见放缓迹象。公司将在 1 月给出 2027 年的市场数字。[^S553]据其自行估计，公司在 SoC 测试机市场的份额从 2024 年的 56% 升至 2025 年的 66%。[^S553]行业媒体估计，其存储测试机份额超过 50%。[^S556]

有两项制约值得关注。一是产能：爱德万测试目前每年可生产 5,000 多台 SoC 测试系统，目标是远早于原定的 2028 财年达到 10,000 台，并在研究 20,000 台的方案；存储测试机产量也在同步扩大。[^S552][^S553]二是成本：测试机内含大量 DRAM，内存短缺因此推高了爱德万测试自身的物料成本。[^S553]

## 泰瑞达：受益于存储与第二供应商策略

泰瑞达 2026 年第三季度收入为 13.06 亿美元，其中存储测试贡献 3.01 亿美元，创下纪录，也是连续第四个季度超过 2 亿美元。[^S554]作为对照，公司第一季度总收入为 12.83 亿美元，当时约 70% 与 AI 基础设施有关。[^S211]公司预计将连续第四个季度收入超过 12.5 亿美元。[^S554]

公司看好存储业务，依据的是一个具体机制。管理层称，内存供应极为紧张，加速器厂商因此选用层数较少的 HBM，以便用同样多的 DRAM 晶圆获得更多堆叠。这扩大了 HBM 性能测试的需求，而泰瑞达称自己在这一环节的份额高于晶圆测试（CP）。[^S554]新款 Magnum V2 DRAM 测试机面向速度更高的新一代 HBM、DDR 和 LPDDR。[^S554]

在计算芯片方面，客户正同时认证两家测试机供应商，以确保产能。泰瑞达介绍，一家超大规模云厂商的双供应商体系已经成熟，将在 2027 年年中放量；一家商用 GPU 客户处于跟进阶段；其后还有两家超大规模云厂商。[^S554]因此，爱德万测试 SoC 测试份额的上升，与泰瑞达预期的份额增长相互冲突。

## 韩国 HBM4 测试设备供应商

HBM4 为韩国本土测试机厂商打开了空间，因为存储厂商如今需要专用设备。SK 海力士最初用改装的 DRAM 设备对 HBM 做抽样测试，从 HBM4 起开始要求使用 HBM 专用晶圆测试机。[^S555]

| 供应商 | 产品 | 最新进展 |
|---|---|---|
| Digital Frontier（DI） | HBM4 晶圆测试机、晶圆级老化设备 | 12 月 21 日披露与 SK 海力士签订 492 亿韩元合同，执行期至 2027 年 6 月 |
| Unitest | HBM4 晶圆级老化测试机 | 与 SK 海力士签订 356.4 亿韩元合同，为其 2026 年最大的 HBM4 订单；2 月通过认证 |
| Techwing | 用于切割后 HBM 裸片的 Cube Prober 探针台；存储测试分选机 | 2026 年第三季度收入约 878 亿韩元，增长 110%；向三大 HBM 厂商供应 HBM 测试设备 |
| Exicon | 用于老化后 DRAM 的低频温箱测试机；接口板 | 继 3 月签订 302 亿韩元测试机合同后，2026 年 5 月获得三星 96.9 亿韩元接口板订单 |

资料来源：Tech Times 和 The Elec 报道的韩国公告。[^S555][^S557][^S550]Techwing 的 Cube Prober 可在 −40 至 150 °C 之间同时测试 256 颗裸片，并与后端的爱德万测试或泰瑞达测试机配合使用。[^S557]切割后测试能发现晶圆测试看不到的损伤，因此这一设备用在晶圆测试与堆叠之间。

有两点需要注意。与爱德万测试和泰瑞达相比，这些订单规模很小；而且 SK 海力士在交货时付款，不付预付款，供应商要自行垫付营运资金。[^S555]此外，已披露的订单大多来自 SK 海力士。在 SK 海力士转向 HBM4E 之际，DI 和 Unitest 都受制于单一客户的 HBM4 进度。

中国仍依赖进口。在中国存储器后道测试的装机量中，国外设备占 80% 以上。供应 DRAM 晶圆测试机和成品测试机的悦芯科技（TBSTest）已获得 300 多台订单，预计 2026 年将占中国存储自动测试设备（ATE）市场近 15%。[^S556]

## 探针卡、接口与探针台产能

每款探针卡都针对特定芯片设计，因此产品组合的变化会很快影响供应商收入。FormFactor 第三季度收入为 2.805 亿美元，创下纪录，但由于客户把投片转向价格更高的 DDR5，其 HBM 收入下降，DDR5 收入上升。公司预计，只要位元供应受限，这类波动就会持续，同时仍预测 HBM4E 和 HBM5 设计将带动 HBM 业务强劲增长。[^S558]公司还表示，堆叠层数减少对自己有利，因为最终堆叠测试是其差异化优势最大的环节。[^S558]

| 供应商 | 最新业绩 | 产能计划 |
|---|---|---|
| FormFactor | 2026 年第三季度收入 2.805 亿美元；2026 年全年收入首次超过 10 亿美元 | 得克萨斯州 Farmers Branch：2027 年底具备约 4 亿美元的年收入能力 |
| Technoprobe | 前九个月收入 7.874 亿欧元，增长 68.8%；EBITDA 利润率 47.8% | 到 2027 年底建成约 20 亿欧元的产能 |
| Micronics Japan | 7–9 月探针卡销售额 323 亿日元，增长 91%；受 DRAM 和 HBM 带动，订单大增 | 为配合扩产，部分销售提前实现 |

资料来源：公司公告和电话会。[^S558][^S670][^S559]接口环节正在向测试机厂商靠拢。泰瑞达已是 Technoprobe 的合作伙伴，又同意向 FormFactor 投资 3 亿美元；FormFactor 与爱德万测试也有多年期合作关系。[^S558][^S554]

探针台是晶圆测试单元的另一半。东京电子预计，本财年探针台出货量将增长约 60%。[^S522]器件接口板、引脚电子和电源则位于测试机内部：亚德诺半导体（Analog Devices）称，其数据中心与测试业务合计年收入超过 20 亿美元，其中测试约占 40%，单台测试机的价值量达数万美元。[^S214]

## 老化与热测试

老化测试通过加热和加压，使早期失效提前暴露。把老化测试移到晶圆级，可以在裸片进入堆叠前找出薄弱品，代价是单次测试占机时间很长。Unitest 和 Digital Frontier 为 HBM4 提供这一工序的设备。[^S555]从 Aehr Test Systems 可以看出，同样的思路在逻辑芯片领域推广得有多快：公司季度收入达到创纪录的 3,300 万美元，在手订单为 1.009 亿美元，2027 财年收入指引为 1.5 亿美元。[^S671]公司点名的驱动因素是 AI 处理器、光子器件和功率器件。公告没有提到任何存储器量产项目，因此在建模时不应把 Aehr 视为 HBM 供应商。

热测试硬件是另一项限制。HBM 堆叠必须在实际工作温度范围内筛选，而液冷加速器模组的表现可能与风冷测试治具不同。供应商即使有足够的电性测试机，仍可能缺少分选机、温箱和温控头。

## HBM 换代如何改变测试

每一代 HBM 增加测试负担的环节都不同。HBM4 采用 2,048 个数据信号，美光的产品单引脚速率超过 11 Gb/s，每个堆叠超过 2.8 TB/s。[^S059][^S283]SK 海力士的 HBM4E 超过 16 Gb/s，因此全速测试需要更快的通道和更严格的信号完整性。[^S282]

定制基底裸片增加了测试状态。英伟达（NVIDIA）的 NVHBM 把内存控制器放进基底裸片，这意味着在堆叠与加速器结合之前，必须一并验证控制器逻辑、物理层（PHY）、修复、遥测和 DRAM 行为。[^S298]通用测试向量能覆盖的内容减少，测试内容也成为客户关系的一部分。当存储厂商、代工厂和加速器设计商各自负责堆叠的一部分时，部件失效的责任归属也会变得模糊。

SPHBM4 需要自己的测试方案。它保留 HBM4 的 DRAM 裸片，但把数据信号串行化为 512 个，因此在吞吐量相同时，单引脚速率要提高到四倍。[^S283]

## 封装与系统测试

2026 年 6 月一篇关于 CoWoS X 射线检测的论文认为，2.5D 和 3D 封装难以做无损检测，需要制定有助于提高缺陷检出率的设计规则。[^S206]电性测试也有同样的问题：没有任何一项通过/不通过的筛选能证明长期表现。封装测试必须覆盖信号与电源完整性、热梯度、中介层布线、HBM 与逻辑裸片之间的链路以及高速 SerDes。系统级测试还要加上固件、互连链路、散热和遥测。

测试时间是可以量化的表现。野村估计，Blackwell 的最终测试时间约为 Hopper 的四倍，Rubin 可能达到七倍。[^S532]日月光第三季度的设备支出中，略多于一半投向测试，并把晶圆测试置于成品测试之上。[^S534]测试过多后移，可能导致昂贵的组件报废；过多前移，又会拖慢裸片流转。最好的流程是在早期采用低成本筛选，把最昂贵的高速、热和系统测试留给最有可能出货的产品。

## SSD 与 NAND 测试

企业级 SSD 需要做耐久度建模、固件验证、掉电行为测试、尾延迟表征以及控制器与 NAND 的配对。2026 年第一季度，企业级 SSD 约占 NAND 市场的 40%，当时预测到年底将超过 60%。[^S022]第三季度业绩支持这一方向：闪迪的数据中心收入达到约 48 亿美元，环比增长 61%。[^S285]

层数增加会带来垂直方向的单元串差异、接触缺陷、数据保持特性离散和读干扰。泰瑞达提到 NAND 测试需求回升。[^S554]这里的周期风险比 DRAM 更近：预测显示，NAND 合约价 2027 年第一季度持平至下跌 5%，第二季度起下跌面扩大，而位元供应增长 25–30%。[^S293]

## 竞争格局与风险

看多的理由是，HBM4E、定制基底裸片、多芯粒封装、光学器件和 AI 服务器 CPU 会使测试强度的增速持续高于出货量增速。看空的理由有三点：

- **消化期。** 客户在短缺时期可能过度采购。TrendForce 已把 2027 年 AI 服务器出货增速预测下调至 28–29%，并预计 2028 年约为 8%。[^S296]
- **产品组合。** HBM 测试需求会随 DDR5 价格波动，FormFactor 第三季度的情况就是例证。
- **双供应商。** 第二供应商计划有利于增加产能，也有利于泰瑞达，但会削弱现有龙头的定价能力。

## KPI 观察清单

- 爱德万测试 2027 年 1 月发布的 SoC 与存储测试机市场预测，以及 SoC 测试机年产 10,000 台目标的进展。
- 泰瑞达存储业务季度收入能否超过 3 亿美元，以及是否披露 HBM4E 性能测试订单。
- HBM 堆叠高度组合。进一步转向 8 层或更低，有利于最终测试和测试插座；重回 16 层，则有利于晶圆测试和晶圆级老化。
- SK 海力士、三星和美光的 HBM4E 专用测试机订单，以及 Techwing 与美光的业务能否扩大到 Cube Prober 批量订单。
- FormFactor 和 Technoprobe 在 2027 年增加产能后的探针卡交期。
- 测试机交期与 DRAM 价格回落的关系，因为元器件成本如今会影响利润率。

## 相关章节

本章相关内容包括 [HBM 基础](../03-hbm-deep-dive/01-hbm-fundamentals.md)、[HBM 厂商路线图](../03-hbm-deep-dive/03-hbm-vendor-roadmaps.md)，介绍封测代工产能和键合机的[基板、中介层与封测代工](02-substrate-interposer-osat.md)，介绍基底裸片验证的 [EDA 与设计工具](05-eda-design-tools.md)，以及 [HBM 封装工艺流程](../08-manufacturing-process/03-hbm-packaging-process-flow.md)。

## 来源

[^S022]: NAND flash makers earned a record $46 billion in revenues over the first quarter of 2026, PC Gamer, published 2026-06-03, https://www.pcgamer.com/hardware/ssds/nand-flash-makers-earned-a-record-usd46-billion-in-revenues-over-the-first-quarter-of-2026-a-shocking-3-5-times-more-than-last-year/
[^S059]: Micron enters high-volume production of HBM4 for Nvidia Vera Rubin, Tom's Hardware, published 2026-03-16, https://www.tomshardware.com/pc-components/dram/micron-enters-high-volume-production-of-hbm4-for-nvidia-vera-rubin
[^S206]: Design Guidelines for In-line X-ray Inspection in Advanced Packaging Technology: A CoWoS Case Study, arXiv, published 2026-06-24, https://arxiv.org/abs/2606.26430
[^S211]: Chip Testing Stock Sees More Red, Yet Wall Street Has High Profit Hopes, Investor's Business Daily, published 2026-06-09, https://www.investors.com/research/chip-robotics-company-semiconductor-memory-testing-ter/
[^S213]: Advantest overview, Wikipedia, Crawled 2025-11, no stable page publish date listed, https://en.wikipedia.org/wiki/Advantest
[^S214]: Why This 60-Year-Old Chipmaker's Stock Just Hit A Record High, Investor's Business Daily, published 2026-05-15, https://www.investors.com/research/the-new-america/analog-devices-artificial-intelligence-data-centers/
[^S215]: Sales of chip production equipment to reach $156 billion by 2027, Tom's Hardware, published 2026-01, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/semiconductors/sales-of-chip-production-equipment-to-reach-usd156-billion-by-2027-china-taiwan-and-korea-lead-intense-demand
[^S280]: SEMI Forecasts 35.1% Growth in Global Chip Equipment Market This Year, DRAM Tools Up 65%, The Elec, published 2026-12-16, https://www.thelec.net/news/articleView.html?idxno=16486
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S283]: New JEDEC SPHBM4 Standard Enables HBM4-Class Bandwidth on Organic Substrates, JEDEC via Business Wire/Yahoo Finance, published 2026-07-13, https://finance.yahoo.com/technology/ai/articles/jedec-sphbm4-standard-enables-hbm4-150000348.html
[^S285]: Sandisk Reports Fiscal First Quarter 2027 Financial Results, Sandisk via Business Wire/Yahoo Finance, published 2026-10-29, https://finance.yahoo.com/markets/stocks/articles/sandisk-reports-fiscal-first-quarter-200500680.html
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S296]: 2027 AI Server Shipment Growth Forecast Cut to 28–29%, TrendForce, published 2026-12-23, https://www.trendforce.com/presscenter/news/20261223-13370.html
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S522]: FY2027 Q2 Earnings Briefing presentation transcript, Tokyo Electron, published 2026-10-30, https://www.tel.com/ir/library/report/i61j9u00000000gf-att/fy27q2transcript-e.pdf
[^S532]: TSMC Reportedly Eyes 20% CoWoS Price Hike, Skips Equipment Price Renegotiations Amid AI Demand Surge, TrendForce News, published 2026-10-27, https://www.trendforce.com/news/2026/10/27/news-tsmc-reportedly-eyes-20-cowos-price-hike-skips-equipment-price-renegotiations-amid-ai-demand-surge/
[^S534]: ASE Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-29, https://www.fool.com/earnings/call-transcripts/2026/10/29/ase-asx-q3-2026-earnings-call-transcript/
[^S550]: Exicon Wins First CIB Order of 2026 From Samsung Electronics, The Elec, published 2026-05-07, https://www.thelec.net/news/articleView.html?idxno=10220
[^S552]: Q2 FY2026 Financial Briefing presentation notes, Advantest, published 2026-10-28, https://www.advantest.com/document/en/investors/ir-library/result/JE_BIZ_261028_note.pdf
[^S553]: Q2 FY2026 Financial Briefing Q&A Summary, Advantest, published 2026-10-28, https://www.advantest.com/document/en/investors/ir-library/result/JE_BIZ_261028_QA.pdf
[^S554]: Teradyne Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-28, https://www.fool.com/earnings/call-transcripts/2026/10/28/teradyne-ter-q3-2026-earnings-call-transcript/
[^S555]: SK hynix Hands Unitest Its Biggest HBM4 AI Memory Chip Tester Order So Far, Tech Times, published 2026-12-22, https://www.techtimes.com/articles/332854/20261222/sk-hynix-hands-unitest-its-biggest-hbm4-ai-memory-chip-tester-order-so-far.htm
[^S556]: AI, HBM Drive Memory Testing Demand: How China's Suppliers Are Challenging an 80%-Import Market, TrendForce News, published 2026-10-05, https://www.trendforce.com/news/2026/10/05/news-ai-hbm-drive-memory-testing-demand-how-chinas-suppliers-are-challenging-an-80-import-market/
[^S557]: Techwing's Third-Quarter Revenue More Than Doubles on Memory Chip Boom, The Elec, published 2026-10-16, https://www.thelec.net/news/articleView.html?idxno=14624
[^S558]: FormFactor Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-29, https://www.fool.com/earnings/call-transcripts/2026/10/29/formfactor-form-q3-2026-earnings-call-transcript/
[^S559]: Quarterly Financial Result Supplementary Materials, three months ended September 30 2026, Micronics Japan, published 2026-11-12, https://tdnet-pdf.kabutan.jp/20261112/140120261112575386.pdf
[^S670]: The Board of Directors approves the consolidated results as of September 30, 2026, Technoprobe, published 2026-11-11, https://www.technoprobe.com/wp-content/uploads/2026/11/PR-9M-2026.pdf
[^S671]: Aehr Test Systems Reports Record First Quarter Fiscal 2027 Revenue of $33.0 Million, Aehr Test Systems, published 2026-11-02, https://www.aehr.com/2026/11/aehr-test-systems-reports-record-first-quarter-fiscal-2027-revenue-of-33-0-million-raises-full-year-revenue-outlook-to-150-million-triple-fiscal-2026-revenue/
