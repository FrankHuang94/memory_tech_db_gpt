# HBM4E、定制 HBM 与基底裸片的控制权

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../03-hbm-deep-dive/06-hbm4e-custom-hbm-base-die.md)

## 核心要点

- HBM4E 最先投产的是 8 层版本。SK 海力士于 2026 年 12 月 27 日宣布量产 32 GB 堆叠，单引脚速率超过 16 Gb/s；此前 6 月已对 48 GB 的 12 层产品送样。[^S282]
- 转向 8 层是对短缺的回应。同样数量的 DRAM 裸片可以多做 50% 的堆叠；SK 海力士告诉投资者，客户降低堆叠层数，是为了用固定配额制造更多加速器。[^S345]TrendForce 预计，由于一颗基底裸片的成本由较少的 DRAM 裸片分摊，2027 年 8 层产品每 Gb 价格将有 10–20% 的溢价。[^S297]
- 英伟达（NVIDIA）2026 年 8 月 26 日公布的 NVHBM，把内存控制器从加速器移入高带宽内存（HBM）的基底裸片，并将通过 NVLink Fusion 提供，首家合作方是亚马逊旗下的 Annapurna Labs。[^S352]它使基底裸片从存储厂商的部件变成平台方可以定义的一层。
- 基底裸片的采购路线出现分化。SK 海力士的标准 HBM4E 采用成熟的 12nm 制程，三星采用自家 4nm，美光则从 HBM4E 起放弃自研基底裸片，转用外部代工厂。[^S282][^S344][^S353]据报道，英伟达要求三家供应商都用台积电 3nm 制造 NVHBM。[^S365]
- 2026 年常规 DRAM 涨价更快，HBM 对利润的贡献很小。TrendForce 援引的一家券商估计，HBM 占 SK 海力士 2026 年营业利润的 8.4%，低于 2025 年的 37.3%。[^S360]已签约的 2027 年价格将使这一局面部分逆转。[^S345]
- 截至 2026 年 12 月下旬，Rubin Ultra 的内存配置仍未公开确定。[^S349][^S351]

## 从 HBM4 到 HBM4E

HBM4E 是厂商在 HBM4 基础上提高速率和密度的扩展版。它沿用 JESD270-4 定义的 2,048 位接口；该标准的已发布基线为单引脚 8 Gb/s、每个堆叠 2 TB/s，采用 24 Gb 或 32 Gb 裸片。[^S340]变化有三点：DRAM 裸片改用更新节点并提高到 32 Gb，引脚速率升至 14–16 Gb/s，基底裸片承担更多逻辑功能。逐代规格见 [HBM 代际](02-hbm-generations.md)。

| 项目 | SK 海力士 | 三星 | 美光 |
|---|---|---|---|
| HBM4 参照点 | 36 GB 12 层已量产；截至 2026 年 8 月，48 GB 16 层处于客户认证阶段。[^S336] | 11.7 Gb/s，最高 13 Gb/s；最高 3.3 TB/s；1c DRAM。[^S152] | >11 Gb/s，>2.8 TB/s，36 GB 12 层；1β DRAM。[^S159][^S158] |
| HBM4E DRAM | 1c，32 Gb。[^S282] | 1c。[^S344] | 1γ，32 Gb。[^S271] |
| HBM4E 引脚速率（厂商说法） | >16 Gb/s。[^S282] | 稳定运行 14 Gb/s，可扩展至 16 Gb/s；最高 3.6 TB/s。[^S344] | 最高 16 Gb/s。[^S271] |
| HBM4E 配置 | 32 GB 8 层已投产；48 GB 12 层于 2026 年 6 月送样。[^S282] | 48 GB 12 层于 2026 年 5 月送样；规划 32 GB 8 层和 64 GB 16 层。[^S344] | 正向多家客户送样；堆叠高度未披露。[^S271] |
| 标准 HBM4E 基底裸片 | 12nm。[^S282] | 三星代工 4nm。[^S344] | 外部代工厂；预计为台积电。[^S353] |
| 堆叠键合 | Advanced MR-MUF（批量回流模制底部填充）。[^S282] | 热压非导电膜（TC-NCF）。[^S347] | HBM4E 未披露。 |
| 2026 年 12 月下旬状态 | 12 月 27 日宣布量产；The Elec 认为这批产出是批量出货之前的客户样品。[^S282][^S347] | 指引 2027 年上半年量产，下半年放量。[^S346] | 预计 2027 日历年量产。[^S158] |

JEDEC 尚未发布独立的 HBM4E 标准。Tom's Hardware 报道，这一代的 JEDEC 官方速率约为 12 GT/s，这意味着 14–16 Gb/s 是厂商和控制器 IP 的余量，而不是通用的互操作基准。[^S359]

## 客户为什么转向 8 层

SK 海力士在 2026 年 10 月的电话会上解释了原因：HBM 供应受限，客户需要用有限的数量制造更多加速器，而降低堆叠层数可以让同样的产能产出更多堆叠。公司还表示，客户需求量是其供应能力的两倍以上；由于每颗裸片密度更高，从 12 层 HBM4 改为 8 层 HBM4E 可以弥补相当一部分容量损失。[^S345]计算结果支持这一说法。采用 24 Gb 裸片的 12 层 HBM4 堆叠容量为 36 GB，采用 32 Gb 裸片的 8 层 HBM4E 堆叠为 32 GB，只少 11%，裸片用量却少三分之一。

带宽是另一半理由。堆叠带宽由接口决定，与高度无关，因此 8 层 HBM4E 堆叠在 2,048 位、16 Gb/s 下可提供约 4.1 TB/s，与同速率的 12 层堆叠相同。下表以一颗配备八个堆叠的假想加速器说明效果。这些数字是本章根据裸片密度、堆叠高度和引脚速率计算得出，并非英伟达规格。裸片数量只能在同一代内直接比较，因为 32 Gb 裸片占用的晶圆面积比 24 Gb 裸片大。

| 八堆叠配置 | 容量 | 总带宽 | 每颗加速器的 DRAM 裸片数 | 每 960 颗裸片可制造的加速器数 |
|---|---:|---:|---:|---:|
| 12 层 HBM4E（48 GB，14–16 Gb/s） | 384 GB | 28.7–32.8 TB/s | 96 | 10 |
| 8 层 HBM4E（32 GB，14–16 Gb/s） | 256 GB | 28.7–32.8 TB/s | 64 | 15 |
| 12 层 HBM4（36 GB，11–12 Gb/s） | 288 GB | 22.5–24.6 TB/s | 96 | 10 |
| 8 层 HBM4（24 GB，11–12 Gb/s） | 192 GB | 22.5–24.6 TB/s | 64 | 15 |

由此产生两个结果。第一，8 层更适合缺带宽而非缺容量的负载，并把容量需求推向 LPDDR 和闪存上下文层级。第二，瓶颈随之转移。在 DRAM 产出相同的情况下，8 层需要多 50% 的基底裸片、堆叠次数和封装位。SK 海力士表示，已把这部分额外的基底裸片和后道负荷纳入供应计划。[^S345]较矮的堆叠减轻了 DRAM 晶圆的压力，却增加了逻辑晶圆、键合机、测试机和中介层面积的负荷。

这一趋势可能继续。《韩国经济新闻》（Hankyung）援引业内人士称，英伟达已要求提供 4 层产品，大型云公司也在为自研芯片研究 8 层或更低的堆叠。[^S347]这一消息未经证实；不过 TrendForce 确实预计，2027 年 8 层产品将成为许多 GPU 和 ASIC 厂商的优先评估项目。[^S351]

## 供应商现状

**SK 海力士**凭借 8 层产品率先宣布量产。需要注意的是“量产”的含义。TrendForce 援引 The Elec 的解读，认为这一里程碑表示从工程样品转为批量生产客户样品；HBM4 也走过同样的路径，2025 年 9 月完成开发，2026 年第二季度开始向主要客户商业出货。[^S347]公司自己表示，提前生产使其能够提供量产级产品用于认证。[^S282]公司确认正与主要客户开发定制 HBM，但未透露名称。[^S345]英伟达与 SK 集团 2026 年 7 月签署的意向书，包含一份多年供应与联合开发协议；意向书 5,000 亿美元以上的总额还涵盖 AI 数据中心，并非有约束力的 HBM 订单。[^S366]

**三星**于 2026 年 5 月率先对 12 层 HBM4E 送样。[^S344]《韩国经济新闻》10 月报道，该产品已于 9 月底通过英伟达认证；三星拒绝证实。[^S348]官方指引是 2027 年上半年量产，下半年放量。[^S346]《首尔经济日报》12 月报道，合作伙伴已被告知预计时间为 2027 年 3 月。[^S348]三星还表示，其 2027 年 HBM 产量已售罄。[^S346]

**美光**在 2026 年 12 月发布财报时，已开始向多家客户送样 HBM4E。公司称，2027 年 HBM 已售罄，价格和数量均已锁定；计划 2028 年推出的加速器，每个封装将采用更多 HBM4E；与英伟达共同开发的 NVHBM 是业内首款定制 HBM4E。[^S271]公司 9 月表示，NVHBM 将用于英伟达下一代 GPU 以及 NVLink Fusion 平台。[^S368]公司还宣布了首个定制 HBM5 项目，客户是一家未具名的大客户。[^S271]

## Rubin Ultra：内存规格仍未确定

Rubin Ultra 定于 2027 年推出，其配置是影响 HBM4E 出货量的最大变量。[^S348]2026 年，公开信息变动了四次：

1. 3 月，英伟达展示了一款 Rubin Ultra 托盘，配备 16 个堆叠、共 1 TB 的 HBM4E。[^S348]
2. 6 月，SemiAnalysis 报道四裸片设计已被放弃，改为配备八个 HBM4E 堆叠的双裸片版本。该报道并非官方信息。[^S089]
3. 8 月，TrendForce 称，由于 2027 年 DRAM 供应紧张，且 HBM4E 的验证和良率存在不确定性，英伟达在原定的 12 层 HBM4E 之外，还在评估 8 层 HBM4E、12 层 HBM4 和 8 层 HBM4。TrendForce 认为，决策的关键在于引脚速率是用 HBM4E 达到 14–16 Gb/s，还是用优化后的 HBM4 只达到 11–12 Gb/s。[^S349]
4. 10 月，ZDNet Korea 报道，三星和 SK 海力士正在准备 2027 年第二季度为 Rubin Ultra 出货 8 层 HBM4，8 层 HBM4 与 8 层 HBM4E 可能用于不同的机架配置。8 层产品需要单独认证。[^S351]

英伟达还下调了出货版 Rubin 的规格。单 GPU 的 HBM4 带宽从 22 TB/s 降至 19.2 TB/s，折合单引脚约 9.4 Gb/s，远低于三家厂商宣传的 11 Gb/s 或更高。[^S351]门槛降低后，能够通过认证的产品增多；这也表明，决定市场的是平台要求，而非厂商的最高速率档位。建模时不应把任何一种 Rubin Ultra 最终配置当作事实输入。

## 基底裸片成为控制权所在

在常规 HBM 中，存储厂商拥有堆叠和基底裸片，加速器设计者拥有控制器和物理接口（PHY），JEDEC 则把两者的分界标准化。定制 HBM 移动了这条分界。一旦基底裸片采用先进逻辑制程，原来占用加速器面积的功能就可以放到 DRAM 下方。

三星在 Hot Chips 2026 上的披露给出了最清楚的面积数据。内存控制器约占加速器面积的 5–10%，把这部分空间改为计算单元，性能可提高 10–20%。在 11 × 12.8 mm 的 HBM4 基底裸片上，常规 PHY 占用超过 8 × 4 mm，而裸片间链路约为 8.5 × 1.5 mm。[^S358]这些都是三星的推算。它们解释了加速器设计者为什么希望改变：可以把先进制程的硅面积和裸片边缘还给计算。

```mermaid
flowchart LR
    DRAM["DRAM 核心裸片<br/>各客户通用"] --> Base["HBM 基底裸片"]
    subgraph Std["标准 HBM4 / HBM4E"]
        S1["JEDEC 2,048 位 PHY、测试、修复"]
        S2["控制器仍在加速器上"]
    end
    subgraph Cust["定制 HBM"]
        C1["内存控制器在基底裸片内"]
        C2["较窄的裸片间链路"]
        C3["客户 IP：修复、遥测、计算"]
    end
    Base --> Std
    Base --> Cust
    Cust --> N["NVHBM<br/>英伟达定义，存储厂商制造"]
    Cust --> H["直接定制项目<br/>云厂商、AMD、美满电子类方案"]
    Cust --> U["开放路线<br/>UCIe.mem 连接内存逻辑裸片"]
    Std --> G["任何符合 JEDEC 的加速器"]
```

### NVHBM

英伟达宣称，与标准 HBM4E 相比，NVHBM 带宽最多提高 30%，HBM 功耗降低 15%，加速器裸片上最多释放 25% 的计算面积。英伟达将定义一种统一实现，由多家存储供应商验证并供应，所用技术也计划用于其未来的 GPU。[^S352]英伟达未披露第三方验证结果。[^S298]Counterpoint 指出，对比基准没有公开，能够根据引脚数核对的只有 PHY 面积减少 67% 这一项。[^S354]

其战略意义在于由谁定义接口。NVHBM 用专有的裸片间链路取代 JEDEC 总线，由英伟达设计这一层，存储厂商按单制造。发布五天后，联发科采用 NVLink Fusion，并将向自己的定制芯片客户提供这一方案，使 NVHBM 在 Annapurna 之外又多了一条销售渠道。[^S354]采用它的超大规模云厂商，可以获得经过预先验证、可多家供货的内存子系统，同时接受英伟达对这一层的控制。对存储厂商来说，通用设计可以保障出货量，但会削弱各自原本可能形成的客户锁定。

### 其他定制项目

| 项目 | 公开信息 | 可信度 |
|---|---|---|
| 美满电子（Marvell）定制 HBM | 2024 年 12 月与美光、三星和 SK 海力士共同公布：串行化 I/O，面积最多节省 25%，堆叠数增加 33%，接口功耗降低 70%。[^S356] | 公司公布的架构；未披露具名客户。 |
| 亚马逊 / Annapurna | 首家与英伟达合作开发 NVHBM；从 Trainium4 开始支持 NVLink Fusion。[^S352] | 公司公布；未说明首款搭载 NVHBM 的芯片。 |
| Meta | 据报道，三星正在开发在 2nm 基底裸片中加入 Meta 功能的定制 HBM4E。[^S365] | 媒体报道，未经证实。 |
| AMD | 预计由三星泰勒第二座晶圆厂供应 HBM 基底裸片，暂定用于 HBM5。[^S365] | 媒体报道，未经证实。 |
| Google | 据报道，正考虑由联发科为其第十代 TPU 设计定制 HBM5 的基底裸片。[^S357]据报道，SK 海力士已提议共同开发定制 HBM。[^S355] | 媒体报道，未经证实。 |
| 博通 | 据 Counterpoint，尚未公布应对 NVHBM 的定制基底裸片方案。[^S354] | 分析师观点。 |
| 美光 HBM5 客户 | 首个定制 HBM5 项目，客户未具名。[^S271] | 公司公布。 |

### 开放路线：UCIe.mem

2026 年 11 月 12 日发布的 UCIe 4.0 规范新增 UCIe.mem，即计算裸片与内存逻辑芯粒之间的标准化封装内链路。联盟给出的数据是：数据效率最高 93.75%，裸片边缘带宽密度约为 2.5 TB/s/mm。[^S363]它通过开放接口实现与 NVHBM 相同的架构转移。目前它只是规范，尚无已公布的 HBM 产品支持；NVHBM 则已有具名客户，并有存储合作伙伴正在开发。

## 基底裸片的代工选择

| 供应商 | HBM4 | 标准 HBM4E | 定制 HBM 与 NVHBM | HBM5 方向 |
|---|---|---|---|---|
| SK 海力士 | 台积电 12nm。[^S353] | 台积电 12nm，选择依据是性能、质量和供应稳定性。[^S282][^S347] | 据报道优先采用台积电 3nm。[^S353] | 未披露。 |
| 三星 | 三星 4nm。[^S152] | 三星 4nm。[^S344] | 据报道采取双轨：视客户选择三星代工或台积电；自家 2nm 正在验证，作为 NVHBM 备选。[^S353][^S365] | 三星 2nm。[^S062] |
| 美光 | 自研。[^S353] | 外部代工厂；预计为台积电。[^S353] | NVHBM 基底裸片同样来自外部代工厂。[^S353] | 已公布定制项目；节点未披露。[^S271] |

SK 海力士 12 月的公告纠正了一个常见假设。直到 2026 年 10 月，媒体报道仍称其 HBM4E 基底裸片将采用台积电 3nm。[^S353]实际投产的产品采用 12nm。[^S282]在成熟节点上做到 16 Gb/s 以上，说明标准 HBM4E 并不需要最先进的逻辑制程；采用 3nm，是把控制器和客户 IP 放入基底裸片所付出的代价。

代工产能如今已成为 HBM 的约束。TrendForce 援引业内人士称，三星存储部门 2027 年每月预计需要约 3 万片 4nm 等效基底裸片晶圆，是 2026 年的两倍；他们形容短缺严重，三星正通过器兴（Giheung）、平泽 P5 和泰勒来解决。[^S365]如果 3nm 的要求最终落实，每个 NVHBM 堆叠都会增加台积电的价值量。三星代工第三季度的营收增长，已有一部分来自 4nm HBM 基底裸片。[^S346]

## 晶圆经济性与定价

美光把晶圆消耗比（trade ratio）定义为：在位元产出相同时，HBM 所需晶圆与标准 DRAM 的比值；其给出的数值为 HBM3E 约 3:1，HBM4E 接近 4:1，HBM5 超过 5:1。[^S271]由此可以得出简单的盈亏平衡条件：只有当 HBM 的每 Gb 价格高于常规 DRAM 价格与该比值的乘积时，其单片晶圆营收才能赶上常规 DRAM。

| 产品 | TrendForce 价格观点 | 折算每个堆叠价格 | 盈亏平衡的常规 DRAM 价格 |
|---|---|---:|---|
| HBM4，2026 年 | 2.05 美元/Gb。[^S297] | 约 590 美元（12 层，288 Gb） | 按 3–4:1 计为 0.51–0.68 美元/Gb |
| HBM4，2027 年 | 3.00–5.50 美元/Gb。[^S297] | 864–1,584 美元（12 层） | 按 3–4:1 计为 0.75–1.83 美元/Gb |
| HBM4E，2027 年 | 高于 5 美元/Gb，预计 2027 年上半年前后敲定条款。[^S297] | 高于 1,280 美元（8 层，256 Gb）；高于 1,920 美元（12 层，384 Gb） | 按 4:1 计高于 1.25 美元/Gb |

堆叠价格和盈亏平衡两栏，由 TrendForce 的每 Gb 价格和美光的比值计算得出，并假设 HBM4 的比值介于 HBM3E 与 HBM4E 之间，未计入封装成本。作为对比，2026 年 12 月 22 日，主流 DDR4 8 Gb 芯片的现货均价为 38.56 美元，即 4.82 美元/Gb。[^S292]现货交易量很小，但如此大的差距说明了 2026 年 HBM 的盈利能力为何落后于常规 DRAM。

已公布的业绩与此一致。HBM 占 DRAM 晶圆投片的比例，2026 年约为 23%，2027 年约为 30%，而 2027 年供应的位元约占 13%。[^S297]美光预计 2027 年 HBM 市场将增至三倍，接近 2,000 亿美元，由此推算 2026 年约为 650 亿美元；相比之下，仅第三季度行业 DRAM 营收就达到 1,926 亿美元。[^S271][^S274]美光 HBM 所在的业务部门最近一个季度的营业利润率为 78%，低于其他数据中心业务部门和移动业务部门。[^S360]

2027 年合约的目的就是缩小这一差距。SK 海力士预计 HBM 与常规 DRAM 的盈利能力差距将明显收窄，美光对毛利率也持同样看法。[^S345][^S368]如果常规 DRAM 合约价像 TrendForce 基准情景假设的那样在 2027 年下半年走平，HBM 的固定价格将稳定供应商的利润率。[^S294]

## 键合与高度限制

SK 海力士和三星延续批量回流和热压键合的时间，超出了设备投资者的预期。2026 年 8 月的 Hot Chips 大会上，一位 SK 海力士封装高管表示，混合键合赶不上 HBM4E，最早要等到 HBM5。JEDEC 已为 HBM4 把封装高度上限从 720 µm 提高到 775 µm，目前讨论的是 20 层堆叠采用 825–900 µm。[^S336]775 µm 与标准逻辑晶圆的厚度一致；如果堆叠更高，在两者一起磨平以贴合冷板时，堆叠就会高出处理器。因此，放宽高度既是内存决策，也是系统散热决策。[^S336]

到 20 层时，采用混合键合的理由重新成立：SK 海力士的演示材料显示，其热阻比 TC-NCF 低约 35%，比 MR-MUF 低约 25%。[^S572]三星正在平泽筹备一条约 50 台裸片对晶圆混合键合机的产线；一份报道称其预计 2030 年前后大规模生产，另一份称为 2029 年。[^S364]转向 8 层再次削弱了近期采用的理由，因为较矮的堆叠厚度余量最大。工艺细节见[混合键合与先进封装](../09-research-frontier/02-hybrid-bonding-advanced-packaging.md)。

## HBM5 与堆叠在处理器上的内存

HBM5 标准尚未发布。三星公布的目标是性能达到 HBM4E 的两倍，每瓦性能提高 20%；4,096 位接口是实现途径之一，但没有任何官方信息予以证实。[^S359]三星计划采用 2nm 基底裸片，两家韩国供应商都预计 2028 年前不会量产。[^S062]美光正在用 1δ DRAM 开发 HBM5。[^S271]

在 HBM5 之后，各供应商的方向都是取消中介层。三星的 zHBM 把处理器放在 DRAM 堆叠下方；三星预计其 I/O 功耗比 HBM5 低约 70%，出于散热考虑只以约四层为目标，且未给出推出日期。[^S358]美光的 vHBM 采用同样的思路。[^S271]据报道，SK 海力士的目标是在 2027 年做出 DRAM 直接堆叠在 AI 处理器上的原型，公司未予证实。[^S367]三种方案都会使内存成为某一客户逻辑裸片中协同设计的一部分。

## 投资含义

- **存储厂商。** 定制 HBM 延长合作周期，提高转换成本；美光预计 NVHBM 的价格和利润率更高。[^S353]英伟达的通用设计则限制了单一供应商能够留住的溢价。三星的自有代工厂，在标准 HBM 和非英伟达定制 HBM 上是优势；如果 NVHBM 继续由台积电代工，这一优势就会减弱。
- **代工。** 基底裸片正在成为批量逻辑产品。台积电已进入 SK 海力士、美光以及据报道的 NVHBM 基底裸片；三星代工则获得内部订单。
- **设备。** 8 层堆叠有利于热压键合机、批量回流键合机、基底裸片测试和堆叠检测，并把混合键合放量推迟到 2030 年前后。
- **定制芯片设计公司。** NVHBM 将争夺美满电子率先开拓的内存子系统价值量。[^S354]
- **常规 DRAM。** 晶圆消耗比上升会抑制位元供应增长。美光称，HBM 将在 2027 年和 2028 年持续制约 DRAM 位元供应。[^S271]

## 风险

- **规格风险。** 如果 Rubin Ultra 决定采用 HBM4，HBM4E 营收将推迟到 2028 年，不过 DRAM 晶圆仍会用掉。[^S349]
- **需求风险。** TrendForce 把 2027 年 AI 服务器出货增长预测下调至 28–29%。[^S296]只有在封装、电力和订单都到位时，降低堆叠高度才能增加加速器数量。
- **价格重置风险。** 2027 年 HBM 合约是在供应最紧张的时期附近敲定的。TrendForce 预测，常规 DRAM 合约价在基准情景下从 2028 年第一季度开始下跌，在悲观情景下从 2027 年第四季度开始下跌，恰逢 2028 年 HBM 条款谈判。[^S294]
- **代工集中风险。** 如果所有 NVHBM 基底裸片都采用台积电 3nm，单一节点就会成为三家存储供应商共同的单点故障。
- **客户集中风险。** Omdia 估计，英伟达占 HBM 需求的比例在 2026 年为 57%，2027 年为 43%；占比下降分散了风险，但也增加了需要认证的定制版本。[^S362]

## 跟踪清单

| 信号 | 意义 | 预计时间 |
|---|---|---|
| Rubin Ultra 内存配置 | 决定 HBM4 / HBM4E 与 8 层 / 12 层的比例。 | 2027 年上半年 |
| 三星 HBM4E 量产 | 检验据报道的 3 月与 2027 年上半年指引哪个更准。 | 2027 年 3–6 月 |
| SK 海力士 HBM4E 商业出货 | 区分样品与营收。 | 2027 年 |
| NVHBM 第二家客户与具名存储合作伙伴 | 显示英伟达的接口是否成为事实标准。 | 2027 年 |
| 采用 UCIe.mem 的基底裸片承诺 | 检验开放替代方案。 | 2027–2028 年 |
| JEDEC 厚度决定与 HBM5 发布 | 重新设定混合键合的时间表。 | 无公开时间表 |
| HBM4E 合约条款 | 检验高于 5 美元/Gb 的观点。 | 2027 年上半年前后 |

## 来源

[^S062]: Samsung shows first HBM5 mockup with Heat Path Block cooling, Tom's Hardware, published 2026-06-03, https://www.tomshardware.com/tech-industry/semiconductors/samsung-shows-first-hbm5-mockup-at-computex-with-heat-path-block-cooling
[^S089]: Nvidia reportedly cancels quad-die Rubin Ultra GPU in favor of dual-GPU design, Tom's Hardware, published 2026-06-30, exact day inferred from relative publication age, https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-reportedly-cancels-quad-die-rubin-ultra-gpu-in-favor-of-dual-gpu-design-report-claims-complex-design-purportedly-scrapped-over-manufacturing-execution-concerns
[^S152]: Samsung Electronics begins mass production and shipment of HBM4, Samsung Newsroom Korea, published 2026-02-12, https://news.samsung.com/kr/%EC%82%BC%EC%84%B1%EC%A0%84%EC%9E%90-%EC%84%B8%EA%B3%84-%EC%B5%9C%EC%B4%88-%EC%97%85%EA%B3%84-%EC%B5%9C%EA%B3%A0-%EC%84%B1%EB%8A%A5%EC%9D%98-hbm4-%EC%96%91%EC%82%B0-%EC%B6%9C%ED%95%98
[^S158]: Micron Technology, Inc. Reports Record Results for the Third Quarter of Fiscal 2026, Micron Investor Relations, published 2026-06-24, https://investors.micron.com/news-releases/news-release-details/micron-technology-inc-reports-record-results-third-quarter
[^S159]: Micron in High-Volume Production of HBM4 Designed for NVIDIA Vera Rubin, PCIe Gen6 SSD and SOCAMM2, Micron Investor Relations, published 2026-03-16, https://investors.micron.com/news-releases/news-release-details/micron-high-volume-production-hbm4-designed-nvidia-vera-rubin
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S296]: 2027 AI Server Shipment Growth Forecast Cut to 28–29%, TrendForce, published 2026-12-23, https://www.trendforce.com/presscenter/news/20261223-13370.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S340]: JEDEC and Industry Leaders Collaborate to Release JESD270-4 HBM4 Standard, JEDEC, published 2025-04-16, https://www.jedec.org/news/pressreleases/jedec%C2%AE-and-industry-leaders-collaborate-release-jesd270-4-hbm4-standard-advancing
[^S344]: Samsung Electronics Begins Shipment of Industry-First HBM4E Samples, Samsung Global Newsroom, published 2026-05-29, https://news.samsung.com/global/samsung-electronics-begins-shipment-of-industry-first-hbm4e-samples
[^S345]: SK hynix Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-28, https://www.fool.com/earnings/call-transcripts/2026/10/28/sk-hynix-skhy-q3-2026-earnings-call-transcript/
[^S346]: Samsung Electronics Q3 2026 Earnings Call Transcript, ROIC AI, published 2026-10-29, https://www.roic.ai/quote/KRX-005930/transcripts/2026-year/3-quarter
[^S347]: SK hynix Hits HBM4E Mass Production Milestone, Betting on 8-High over 12-High as NVIDIA Demand Reportedly Shifts, TrendForce News, published 2026-12-28, https://www.trendforce.com/news/2026/12/28/news-sk-hynix-hits-hbm4e-mass-production-milestone-betting-on-8-high-over-12-high-as-nvidia-demand-reportedly-shifts/
[^S348]: Samsung reportedly fast-tracks 48GB HBM4E to March 2027, Tom's Hardware, published 2026-12-15, https://www.tomshardware.com/pc-components/dram/samsung-reportedly-fast-tracks-48gb-hbm4e-to-march-2027-second-straight-head-start-over-sk-hynix-despite-nvidias-reported-rubin-ultra-cuts
[^S349]: DRAM Supply to Remain Tight in 2027, Prompting NVIDIA to Lower HBM Configurations for Rubin Ultra, TrendForce via DRAMeXchange, published 2026-08-04, https://www.dramexchange.com/WeeklyResearch/Post/2/12789.html
[^S351]: NVIDIA's Memory Shake-Up: Rubin Ultra Rethinks 12-Hi HBM4E for 8-Hi HBM4, Rubin GPU Bandwidth Cut 13%, TrendForce News, published 2026-10-27, https://www.trendforce.com/news/2026/10/27/news-nvidias-memory-shake-up-rubin-ultra-rethinks-12-hi-hbm4e-for-8-hi-hbm4-rubin-gpu-bandwidth-cut-13/
[^S352]: NVIDIA NVLink Fusion Expands With NVHBM Custom High-Bandwidth Memory, NVIDIA Blog, published 2026-08-26, https://blogs.nvidia.com/blog/nvlink-fusion-nvhbm/
[^S353]: NVIDIA's NVHBM Reshapes Base Die Strategies: How Micron, Samsung Are Bringing TSMC Into the Fold, TrendForce News, published 2026-10-09, https://www.trendforce.com/news/2026/10/09/news-nvidias-nvhbm-reshapes-memory-makers-base-die-strategies-as-micron-samsung-turn-to-external-foundries/
[^S354]: The Trillion Bottleneck: Memory Wall - NVIDIA's NVHBM and the Fight for the Base Die, Counterpoint Research, published 2026-08-31, https://counterpointresearch.com/en/insights/the-trillion-dollar-bottleneck-nvidias-nvhbm-fight-for-base-die-blog
[^S355]: SK hynix Reportedly Plans New HBM4 Equipment Orders, with P&T6 in Focus Despite NVIDIA Uncertainty, TrendForce News, published 2026-11-16, https://www.trendforce.com/news/2026/11/16/news-sk-hynix-reportedly-plans-new-hbm4-equipment-orders-with-pt6-in-focus-despite-nvidia-uncertainty/
[^S356]: Marvell Announces Breakthrough Custom HBM Compute Architecture to Optimize Cloud AI Accelerators, Marvell, published 2024-12-10, https://www.marvell.com/company/newsroom/marvell-announces-breakthrough-custom-hbm-compute-architecture.html
[^S357]: Google could tap MediaTek for custom HBM5 design, DIGITIMES, published 2026-11-30, https://www.digitimes.com/news/a20261130VL209/google-design-mediatek-hbm-accelerator.html
[^S358]: Hot Chips 2026: Samsung reveals a three-phase HBM roadmap that puts logic and compute inside memory, Tom's Hardware, published 2026-09-01, https://www.tomshardware.com/tech-industry/semiconductors/hot-chips-2026-samsung-reveals-a-three-phase-hbm-roadmap-that-puts-logic-and-compute-inside-memory-zhbm-ultimately-stacks-dram-directly-on-top-of-the-processor
[^S359]: Samsung teases new HBM5 with twice the performance of HBM4E, Tom's Hardware, published 2026-09-02, https://www.tomshardware.com/pc-components/dram/samsung-teases-new-hbm5-with-twice-the-performance-of-hbm4e-ambitious-data-transfer-rates-could-hint-at-4-096-bit-interface
[^S360]: HBM Profit Share at Samsung, SK hynix Reportedly to Fall Below 10% in 2026: Will 2027 Mark a Turning Point?, TrendForce News, published 2026-12-22, https://www.trendforce.com/news/2026/12/22/news-hbm-profit-share-at-samsung-and-sk-hynix-reportedly-to-fall-below-10-in-2026-will-2027-mark-a-turning-point
[^S362]: Nvidia's Grip on AI Memory Is Set to Slip From 71% to 43% (Omdia data), 24/7 Wall St. via Yahoo Finance, published 2026-12-28, https://finance.yahoo.com/technology/ai/articles/nvidia-grip-ai-memory-set-130304358.html
[^S363]: UCIe Consortium Advances from Chiplet Connectivity to System-Level Integration with UCIe 4.0 Specification, UCIe Consortium via Business Wire/Yahoo Finance, published 2026-11-12, https://finance.yahoo.com/technology/articles/ucie-consortium-advances-chiplet-connectivity-130000549.html
[^S364]: Samsung Reportedly Builds Hybrid Bonding Mass Production Line; Full-Scale Deployment Seen in 2029–2030, TrendForce News, published 2026-07-22, https://www.trendforce.com/news/2026/07/22/news-samsung-reportedly-builds-hybrid-bonding-mass-production-line-full-scale-deployment-seen-in-2029-2030/
[^S365]: Samsung Grapples with HBM Base Die Crunch as Internal Demand Seen Doubling to 30K per Month in 2027, TrendForce News, published 2026-11-25, https://www.trendforce.com/news/2026/11/25/breaking-samsung-grapples-with-hbm-base-die-crunch-as-internal-wafer-demand-seen-doubling-to-30k-per-month-in-2027/
[^S366]: Nvidia and SK Group enter $500 billion AI partnership, Tom's Hardware, published 2026-07-25, https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-and-sk-group-enter-usd500-billion-ai-partnership-plan-to-supercharge-ai-infrastructure-with-next-gen-memory-and-massive-ai-factories
[^S367]: SK Hynix eyes 2027 prototype for DRAM stacked on AI chips, DIGITIMES, published 2026-12-29, https://www.digitimes.com/news/a20261229VL206/sk-hynix-dram-2027-chips-hbm.html
[^S368]: Micron FQ4 2026 Financial Results presentation, Micron Technology, published 2026-09-30, https://s25.q4cdn.com/621799436/files/doc_financials/2026/q4/Q4-26-Earnings-Deck.pdf
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
[^S572]: SK hynix HBM Packaging at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/sk-hynix-hbm-packaging-at-hot-chips-2026/
