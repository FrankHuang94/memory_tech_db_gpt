# CXL 内存池化：一致性容量、资源解耦与部署经济性

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../05-other-emerging-memory/01-cxl-memory-pooling.md)

## 核心要点

- **内存扩展已投产，池化还没有。** Meta 已在拥有数百万台服务器的基础设施中部署单主机 CXL 2.0 内存扩展；Azure 的 Mv4 CXL 机型于 2026 年 11 月进入私有预览。目前唯一具名的池化服务是阿里云运行在 CXL 2.0 交换机上的 PolarDB，仍处于限量开放阶段。[^S412][^S432]
- **规范比通过认证的硬件领先约两代。** CXL 4.0 速率为 128 GT/s，但在 2026 年 12 月 12 日的 CXL 联盟集成商名单（Integrators List）上，没有任何 CXL 3.x 产品，没有速率超过 32 GT/s 的产品，也没有任何版本的交换机。[^S412]
- **DDR4 再利用是真正划算的用途。** Meta 把回收的 DDR4 接在 CXL 后面，每 GB 成本仅为本地 DRAM 的 0.13 倍。Penguin 和 HPE 已发布同类用途的扩展卡，其中 HPE 的产品自 2027 年 7 月起供货。[^S432][^S412]
- **DRAM 降价已成为主要的经济风险。** 32 GB DDR5 RDIMM 的现货价从秋季近 2,200 美元的高点下跌约 38%，到 12 月 7 日略高于 1,300 美元。TrendForce 的基准情景预计，常规 DRAM 合约价从 2028 年第一季度开始下跌，恰在第二代控制器预定放量之后不久。[^S440][^S294][^S412]
- **供应商正在集中。** 美满电子（Marvell）于 2026 年 2 月 10 日完成对 XConn 的收购，并预计 XConn 在 2028 财年贡献 1 亿美元营收。三星的 CXL 3.x 模组已推迟，三大存储厂商均未给出此类模组的上市日期。[^S433][^S436][^S412]

计算快速链接（CXL）是服务器内存扩展与池化领域领先的开放式一致性互连。它是建立在 PCIe 物理层和电气层之上的协议栈，本身不是存储技术；处理器与设备通过 CXL.io、CXL.cache 和 CXL.mem 以一致性方式访问内存。[^S105]CXL 在延迟和带宽上都比不上本地 DRAM 或 HBM，但它能把闲置或退役的 DRAM 变成可用容量，减少过度配置，并带来控制器和交换机收入，因此值得纳入存储器分析。

```mermaid
flowchart TB
    CPU1["主机 CPU A"] --> CXL["CXL 交换机或多主机控制器<br/>供应稀缺，2026 年多为送样"]
    CPU2["主机 CPU B"] --> CXL
    CPU1 --> Local["直连扩展器<br/>已投产"]
    CXL --> Type3A["Type-3 内存池<br/>DDR4 / DDR5"]
    CXL --> Type3B["Type-3 混合模组<br/>DRAM + SSD 或 XL-FLASH"]
    CXL -.-> Accel["Type-2 加速器<br/>本地 HBM/GDDR + 一致性"]
    OS["操作系统/运行时页面放置"] --> CPU1
    OS --> CPU2
```

## CXL 为何出现

传统服务器的内存架构相当僵化。每个 CPU 插槽都有自己的本地内存通道，容量装在与该服务器绑定的 DIMM 上。工作负载需要更多内存，就只能选更大的配置；需要得少，容量便闲置。CXL 通过扩展设备接入内存，或通过内存池共享内存，让容量可以随需求调配。[^S105][^S106]

Meta 的 Vistara 项目是公开资料最完整的案例。其 ISCA 2026 论文称，Meta 有 43.7% 的服务器最先触及的资源瓶颈是内存容量。内存的寿命比所在服务器更长，退役机器因此留下仍可使用的 DDR4。[^S432]市售扩展器通常把新 DRAM 与控制器捆绑销售，而且往往不支持 DDR4，Meta 于是自行设计了 CXL 2.0 Type-3 ASIC。[^S432]每台生产服务器配置 768 GB 本地 DDR5-6400，另有 256 GB 回收的 DDR4-2400 接在 CXL 后面，合计 1 TB，由软件把较冷的页面迁移到较慢的一层。[^S104][^S432]

CXL 不会让旧 DDR4 变得和本地 DDR5 一样快，但足以让旧容量派上用场，使整个机队少买一部分新 DRAM。这一逻辑并不限于回收内存：凡是存在冷页面、内存占用突发波动，或容量需求超出本地通道的工作负载，都同样适用。

## 协议与设备模型

CXL.io 负责设备发现、配置、中断、DMA 和寄存器读写。CXL.cache 让设备以一致性方式访问并缓存主机内存。CXL.mem 让主机 CPU 以加载/存储语义访问设备侧内存。[^S105]Type-3 设备使用 CXL.io 和 CXL.mem 对外提供内存；Type-2 设备是自带本地内存的加速器，还可使用 CXL.cache；Type-1 设备是没有本地内存的缓存一致性设备。[^S105]

CXL 2.0 增加了交换与池化。CXL 3.0 改用 PCIe 6.0 物理接口，并加入互连网络（fabric）能力、多级交换、点对点 DMA 和内存共享。[^S105][^S106]CXL 4.0 把最高速率从 64 GT/s 翻倍到 128 GT/s，与 PCIe 7.0 对齐。[^S412]硬件则远远落后。美光一位技术总监在 SNIA 2026 年开发者大会上表示，该规范“领先于实际产品的程度，是我前所未见的”。[^S412]

| 层级 | CXL 2.0（PCIe 5.0） | CXL 3.x（PCIe 6.0） |
|---|---|---|
| 服务器 CPU | 英特尔 Xeon 6、AMD EPYC 9005 已上市 | AMD EPYC 9006（CXL 3.1）自 2026 年 11 月起全面上市；英特尔 Xeon 7（CXL 3.0）预计 2027 年推出 |
| 扩展控制器 | Marvell Structera X 2404/2504 已向超大规模云厂商出货 | Marvell X 3406/3506 将于 2027 年第一季度送样；Astera Leo 2 送样中，2027 年年中量产；澜起科技 MXC 试产中 |
| 交换机 | Marvell（原 XConn）Structera S 20256 已量产 | Structera S 30260 原定 2026 年第三季度送样，未获证实；Panmnesia Fusion Switch 处于预发布阶段 |
| 模组 | 美光 CZ120；三星 CMM-D 2.0 | 三星 MD310 与 SK 海力士第二代 CMM-DDR5 已展示，未给出量产日期 |

本表来源：Tom's Hardware 12 月的行业综述、Marvell、澜起科技和 The Elec。[^S412][^S434][^S436][^S438]英伟达（NVIDIA）的 Vera CPU 标明支持 CXL 3.1，但截至 12 月中旬，尚无搭载 CXL 内存的系统得到证实。[^S412]

因此，“支持 CXL”不等于“有可用的池化内存”。真正可用的部署还需要成熟的 BIOS 与固件、操作系统支持、错误处理、拓扑发现、安全策略、页面放置和机队遥测。就连插槽兼容性也不确定：Penguin Solutions 的 CTO 在 SC26 上说，许多服务器插槽“其实并不支持 CXL”，因为处理器与插槽之间隔着 PCIe 交换芯片。[^S412]

标准也没有规定内存池应采用何种架构。Octopus 论文认为，大量依赖交换机或大型多端口设备的设计可能成本高昂，并提出非对称拓扑：各主机分别连接到不同组合的低成本 CXL 设备。论文称，与此前的方案相比，该拓扑可连接的主机数量为 3 倍，每主机成本低 17%。[^S107]

## 扩展与池化的区别

```mermaid
flowchart LR
    E["扩展<br/>单主机，扩展卡或模组"] --> P["池化<br/>多台主机各取一部分"]
    P --> S["共享<br/>多台主机使用同一份数据"]
    E --- E1["已投产<br/>Meta；Azure 私有预览"]
    P --- P1["限量开放<br/>阿里巴巴 PolarDB"]
    S --- S1["实验阶段<br/>等待 CXL 3.x 一致性硬件"]
```

内存扩展是已经落地的路线。Type-3 设备连接到一台主机，表现为额外的一层类 NUMA 内存。Meta 将其呈现为不带 CPU 的 NUMA 节点，由内核把热页面保留在本地 DDR5 中。[^S432]Azure 走的是另一条路：Mv4 CXL 机型运行在英特尔 Xeon 6 上，由后者的 Flat Memory Mode 在硬件层把本地 DRAM 与 CXL 内存合并。该机型自 11 月 16 日起进入私有预览，比使用 Astera Leo 控制器的首次预览晚一年。微软和英特尔称，在双方自行进行的 10 TB 数据仓库测试中，用 CXL 内存替换一半 DRAM 后，SQL Server 的性能与全 DRAM 配置相差约 4% 以内。[^S412]

池化需要交换机或带多个主机端口的控制器，还需要分配内存份额的软件。阿里巴巴在 CXL 2.0 交换机上运行 PolarDB for MySQL，内存池规模为 10 TB，并称这是首个商用 CXL 交换机部署，但该功能尚未全面开放。[^S412]设备厂商 H3 称，一家未具名的亚洲云服务商也在用其产品做池化。[^S412]在所查阅的资料中，没有找到 Google 或 AWS 达到同等证据水平的部署。

共享更难，因为每台服务器使用的都是自己的缓存副本。得州大学阿灵顿分校与英特尔实验室的研究人员测得，四台服务器共用一个内存池时，每次软件加锁耗时 3–5 微秒，比本地自旋锁慢约一个数量级。待硬件支持后，CXL 3.x 的反向失效（Back-Invalidate）功能应能降低这一开销。[^S412]单一写入者、多个读取者的数据（如键值缓存，KV cache）可避开大部分代价，厂商因此首先主推这一用途。

## 延迟与带宽的取舍

Meta 的论文给出了最清楚的生产环境数据。其 CXL 层的带宽约为本地内存的十分之一，延迟高约 60%；这是用其优化后的 ASIC 测得的，并非更早的产品。[^S432]CXL 内存的峰值读带宽为 48 GB/s，本地 DDR5 为 497 GB/s。[^S432]系统之所以可行，是因为软件有意把冷页面留在慢速层，应用很少感受到带宽差距。

CXL 也可以增加带宽。美光与英特尔的测试显示，在 12 通道 Xeon 6 系统上加装八个 CZ122 模组后，只读带宽提高 24%，读写混合带宽最多提高 39%。[^S412]结果取决于交织方式、链路宽度和访问模式。大量从 CXL 流式读取数据的工作负载可能变慢，而冷页面、庞大稀疏的工作集和受容量限制的服务会受益。

## 面向 AI 工作负载的 CXL

HBM 仍是加速器的活跃数据层。CXL 可用于 CPU 侧预处理、大容量主机内存、热度较低的键值缓存、特征存储和嵌入表。[HBF、HBM 与 CXL 对比](../04-hbf-emerging-tech/03-hbf-vs-hbm-vs-cxl.md)一章将 CXL 定位为一致性容量层，而不是热数据层。

键值缓存复用是 2026 年的主要卖点。在 10 月的 OCP 峰会上，SK 海力士展示了 256 GB、带宽 80 GB/s 的 CXL 3.2 模组，与 NAVER Cloud 合作的键值缓存共享概念验证，以及一套把 CXL DRAM 与 CXL 混合内存结合、将全部缓存存放在 SSD 上的机架。[^S437]一篇与 SK 海力士有关联的论文 ITME 评估了同样的混合思路，把它作为 TB 级、可按字节寻址的一层，用于存放模型权重和前缀缓存。[^S246]Marvell 宣称，在上下文长度相同的条件下，第二代 Structera X 可将首词元时间缩短 40–50%；Astera 宣称 Leo X 最多可缩短 62%。两者都是厂商以自选基准测得的数据。[^S434][^S435]

CCCL 论文指出了另一种用途。它利用由 TITAN-II 交换机和六张美光 CZ120 卡组成的 CXL 共享内存池，执行跨节点 GPU 集合通信。与 200 Gbps InfiniBand 上的 RDMA 相比，论文报告的平均加速比为：AllGather 1.34 倍、Broadcast 1.84 倍、Gather 1.94 倍、Scatter 1.04 倍；在一项案例研究中，大语言模型（LLM）训练速度为 1.11 倍，硬件成本降至 1/2.75。[^S108]

CXL 不能取代 GPU 的纵向扩展网络。联盟营销工作组主席在 SC26 上称 CXL“仍以 CPU 为中心”，而真正需要数据的是 GPU。[^S412]厂商的应对办法是把内存直接接到加速器互连网络上。Astera 的 Leo X 系列通过其 Scorpio 交换机把内存连到 GPU，只有另一条产品线 Leo 2 被标为 CXL 3.2。[^S435]Marvell 表示，XConn 的工程师将在其 UALink 纵向扩展路线图中发挥关键作用；英伟达则通过 NVLink Fusion 向合作伙伴提供其 HBM 控制器设计。[^S433][^S298]ESUN 等基于以太网的纵向扩展方案瞄准的也是 GPU 之间的同类流量。对投资者而言，这意味着 PCIe/CXL 交换芯片人才在加速器互连领域有更大的替代市场，池化必须与之争夺工程资源。

## 近数据处理

被动式 CXL 内存可能受限于链路带宽。2025 年的论文 CXL-NDP 把位平面布局、动态量化和无损压缩放进 CXL 设备内部，报告的结果是吞吐量提高 43%，最大上下文长度增加 87%，键值缓存占用减少 46.9%。[^S109]

压缩功能已从论文走进产品规格。Marvell 的 Structera X 3406/3506 内置在线 LZ4 压缩，速率最高 250 GB/s；该公司称，视工作负载不同，有效容量可提高到两至三倍。[^S434]SK 海力士的 CMM-Ax 在内存模组中加入计算能力，处理特定操作。[^S437]具备压缩、过滤或数据转换功能的扩展器需要 ASIC 逻辑、固件、安全和遥测能力，同时仍须与标准 CXL.mem 主机互操作。

## 部署经济性

CXL 的经济性取决于五个因素。

1. **容量再利用。** Meta 给出的 CXL 层归一化每 GB 成本为本地 DRAM 的 0.13 倍，每 GB 功耗为 0.7 倍。[^S432]这一比例取决于退役 DIMM 的供应。Meta 称，匹配再利用模组的供需在运营上相当复杂，需要专门的工具和测试流程。[^S432]
2. **减少过度配置。** 只有各主机的内存峰值互不相关时，池化才能减少 DRAM 装机量。Octopus 的思路是降低拓扑成本。[^S107]
3. **每美元性能。** Meta 称，解耦式机器学习推理最多可减少 25% 的服务器，分布式缓存的平均延迟降低 29%；对无法承受额外延迟的工作负载，则关闭扩展内存。[^S432][^S110]
4. **延长生命周期。** 再利用可推迟采购新 DRAM，并减少浪费。再利用的 DIMM 必须经过筛选、追踪和监控。[^S104][^S110]
5. **简化 SKU。** 本地内存采用统一配置，长尾需求交给扩展器满足，可以简化采购，前提是工作负载的放置可以预测。

第一个因素的价值随 DRAM 价格变动。在秋季现货高点，32 GB DDR5 RDIMM 约为 2,200 美元，每台服务器少买 256 GB 约可节省 17,600 美元；12 月初价格略高于 1,300 美元时，约可节省 10,400 美元。[^S440]以上是按现货价估算的示例。大型买家支付的是合约价，合约价一直居高不下，而且近一半采购量受长期价格上限约束。[^S440][^S274]

更难的是时间窗口。Marvell 的第二代扩展器于 2027 年第一季度送样，Astera 的 Leo 2 在 2027 年年中放量，HPE 的 DDR4 卡在 2027 年 7 月供货。[^S412]TrendForce 的基准情景预计，DRAM 合约价在 2027 年下半年持平，从 2028 年第一季度起全品类下跌。[^S294]果真如此，硬件到位之时，最强的价格诱因却会减弱。美光的看法相反，认为 2027–2028 年 DRAM 会比 2026 年更紧张。[^S271]

## 工作负载分类

适合 CXL 的工作负载占用内存大、能容忍一定延迟、冷热分布不均，例如分布式缓存、特征存储、图分析、含冷页面的内存数据库、虚拟化和主机侧 AI 预处理。Meta 的生产用途包括缓存、数据仓库、机器学习参数服务器和构建系统。[^S432]

不适合的工作负载包括密集的指针追踪循环、带宽需求高的任务和对延迟敏感的热路径。某一阶段的冷页面到下一阶段可能变热，因此静态放置往往不够。

AI 工作负载的情况不一。GPU 张量运算应放在 HBM 中。分词、特征查找、数据暂存或优先级较低的键值缓存或许可以接受 CXL；如果长上下文服务的替代选择是逐出缓存，近数据处理也能带来好处。[^S109]以 NAND 为介质的 CXL 是更下一层：铠侠的 XL1 是基于 XL-FLASH 的 512 GB CXL 2.0 设备，9 月的展示中带宽略低于 1 GB/s，延迟为 755 ns，目前正由超大规模云厂商评估。[^S441][^S412]

## 运维与机队管理

评判 CXL，运维表现与基准测试同样重要。运营方需要掌握 DIMM 健康状况、控制器固件状态、错误计数、链路重训练事件、温度告警和各工作负载的计数器。Meta 的扩展器可纠正两个符号错误，并可容忍一颗 x4 DRAM 芯片失效，这对二手模组很重要。[^S432]内存池还要解决租户隔离和故障影响范围控制。一个提高了利用率却带来关联故障的内存池，通不过超大规模云厂商的审查。

安全同样重要，因为 CXL 内存中可能存放应用数据、模型状态或客户记录。CXL 2.0 包含设备完整性和数据加密功能，但部署时仍需平台策略和密钥管理。[^S105]随着时间推移，CXL 内存可能像 GPU 或 SSD 容量一样成为可调度资源。这种粒度的分配依赖动态容量和访问控制功能，而 CXL 3.x 设备尚未在硬件上实现这些功能。[^S412]

## 风险与制约

- **延迟超出预期。** CXL 内存是一个独立层级，需要 NUMA 感知、页面放置、性能剖析和保护机制。[^S104][^S110]
- **带宽集中。** 多台主机共用一台交换机或一个扩展器时，后者会成为瓶颈。Octopus 把拓扑和主机/设备连接方式视为首要设计变量。[^S107]
- **故障域扩大。** 设备、固件、交换机或隔离机制出现故障，可能波及多台服务器。
- **软件不成熟。** 透明放置在 Meta 的机队中行之有效，池化软件则仍是各厂商自有方案。[^S412]
- **进度风险。** The Elec 在 7 月报道，由于兼容 CPU 延迟，三星推迟了 CXL 3.1 模组；英特尔的 Diamond Rapids 已延后到 2027 年年中。[^S436]
- **价格风险。** DRAM 降价会削弱所有以少买 DRAM 为依据的商业论证。

## 对半导体设备与供应商的影响

CXL 拉动的资本开支链条与 HBM 不同。它不需要硅通孔（TSV）堆叠的 DRAM，也不需要中介层，带动的是控制器、重定时器、交换机、验证工具、SerDes IP、安全引擎和模组需求。目前收入规模还小。Marvell 预计 XConn 在其第四财季达到 5,000 万美元的年化营收，2028 财年达到 1 亿美元。[^S433]Astera 第三季度营收达到创纪录的 5.849 亿美元，主要由 Scorpio 互连交换机带动，而不是 Leo 内存控制器。[^S435]相比之下，仅 2026 年第三季度，DRAM 行业营收就达 1,926 亿美元。[^S274]

| 供应商 | 2026 年 12 月的位置 | 关注点 |
|---|---|---|
| Marvell | 扩展器已量产，另有原 XConn 的交换机 | X 3406/3506 于 2027 年第一季度送样；S 30260 交换机的进展 |
| Astera Labs | Leo 用于 Azure 首次 CXL 预览；Leo 2 自 9 月起送样 | Leo 2 于 2027 年年中放量 |
| 澜起科技 | CXL 3.2 控制器试产中，用于三星和 SK 海力士模组 | 量产日期 |
| Panmnesia | CXL 3.2 交换机处于预发布芯片阶段；正与 AMD 基于 EPYC 探索多机架池化 | 首个具名客户 |
| 三星、SK 海力士、美光 | CXL 2.0 模组已量产或送样；CXL 3.x 未定日期 | HBM 与服务器 DRAM 的利润率是否给 CXL 模组留出空间 |

来源：公司公告与行业媒体报道。[^S412][^S434][^S435][^S438][^S439]

存储厂商的利益并不一致。CXL 带来模组产品，但利用率提高和 DDR4 再利用会挤掉一部分新 DIMM 采购。在 DRAM 供应紧张的市场中，商业拉动力来自超大规模云厂商和控制器供应商。CPU 厂商把 CXL 视为平台竞争力，AMD 的 EPYC 9006 目前在 CXL 3.x 上领先英特尔数个季度。[^S412][^S436]

## 2027 年关注点

1. 有具名客户以全面商用形式运行池化。
2. 首款 CXL 3.x 设备，或任意一款交换机进入集成商名单。
3. Azure Mv4 CXL 机型全面上市，包括相对全 DRAM 实例的定价。
4. DDR5 RDIMM 合约价，它决定每 GB 再利用内存的价值。
5. 键值缓存层最终以 CXL、以太网连接的闪存还是加速器互连内存为标准。

## 小结

CXL 是一项提高内存容量与利用率的基础设施技术。截至 2026 年底，内存扩展已在一家超大规模云厂商得到验证，在另一家处于预览阶段，其中 DDR4 再利用的回报最为清晰。池化与共享仍依赖交换机、多主机控制器和一致性功能，而这些要么还在送样，要么没有时间表。CXL 不能在加速器热数据上取代 HBM，也帮不了无法承受更高延迟的工作负载。它的下一个考验是，第二代硬件能否赶在 DRAM 降价削弱购买理由之前到位。

## 来源

[^S104]: Meta reuses old DDR4 server memory in new DDR5 servers using Vistara CXL 2.0 ASIC, Tom's Hardware, published 2026-06-30, exact day inferred from relative publication age, https://www.tomshardware.com/pc-components/dram/meta-fights-soaring-hardware-costs-by-reusing-old-ddr4-server-memory-in-new-ddr5-only-servers-custom-cxl-2-0-chip-marries-legacy-ddr4-2400-with-cutting-edge-ddr5-6400
[^S105]: Compute Express Link overview, Wikipedia, Crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/Compute_Express_Link
[^S106]: Memory Sharing with CXL: Hardware and Software Design Approaches, arXiv, published 2024-04-04, https://arxiv.org/abs/2404.03245
[^S107]: Octopus: Scalable Low-Cost CXL Memory Pooling, arXiv, published 2025-01-15, https://arxiv.org/abs/2501.09020
[^S108]: CCCL: Node-Spanning GPU Collectives with CXL Memory Pooling, arXiv, published 2026-02-25, https://arxiv.org/abs/2602.22457
[^S109]: Amplifying Effective CXL Memory Bandwidth for LLM Inference via Transparent Near-Data Processing, arXiv, published 2025-09-03, https://arxiv.org/abs/2509.03377
[^S110]: Meta will reuse DDR4 memory using CXL and avoid the RAM tax, TechRadar, published 2026-06-29, https://www.techradar.com/pro/near-zero-cost-memory-expansion-through-recycling-meta-will-reuse-terabytes-worth-of-ddr4-memory-using-cxl-tech-and-avoid-paying-the-ram-tax
[^S246]: ITME: Inference Tiered Memory Expansion with Disaggregated CXL-Hybrid Memories, arXiv, published 2026-06-10, https://arxiv.org/abs/2606.12556
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S412]: The CXL state of play in 2026, Tom's Hardware, published 2026-12-15, https://www.tomshardware.com/pc-components/dram/the-cxl-state-of-play-in-2026-ddr4-returns-to-servers-no-certified-switches-yet-and-memory-pooling-limited-to-one-confirmed-deployment
[^S432]: Vistara: Making CXL Real - Full Path from ASIC Design and OS Support to Hyperscale Deployment, Meta, ISCA 2026 industry session, published 2026-06-29, https://aisystemcodesign.github.io/papers/isca26/vistara_camera_ready.pdf
[^S433]: Marvell Completes Acquisition of XConn Technologies, Marvell Technology, published 2026-02-10, https://investor.marvell.com/news-events/press-releases/detail/1007/marvell-completes-acquisition-of-xconn-technologies
[^S434]: Marvell Unveils Second-generation Structera X CXL 3.2 Memory Expanders, Marvell Technology, published 2026-10-12, https://www.marvell.com/company/newsroom/marvell-structera-x-cxl-3-2-memory-expanders-ai-inference.html
[^S435]: Astera Labs Reports Third Quarter 2026 Financial Results, Astera Labs via GlobeNewswire/Yahoo Finance, published 2026-11-03, https://finance.yahoo.com/technology/articles/astera-labs-reports-third-quarter-210500020.html
[^S436]: Samsung Electronics Delays Mass Production of CXL 3.1 Memory Modules, The Elec, published 2026-07-07, https://www.thelec.net/news/articleView.html?idxno=11999
[^S437]: SK hynix Presents Its Next-Generation AI Infrastructure Vision at OCP Global Summit 2026, SK hynix Newsroom, published 2026-10-16, https://news.skhynix.com/en/ocp-global-summit-2026/
[^S438]: Montage Technology Announces Industry-First Trial Production of CXL 3.2 MXC Chip, Montage Technology via PR Newswire, published 2026-07-31, https://www.prnewswire.com/apac/news-releases/montage-technology-announces-industry-first-trial-production-of-cxl-3-2-mxc-chip-302838982.html
[^S439]: Panmnesia, AMD Explore CXL Memory Expansion, The Elec, published 2026-12-24, https://www.thelec.net/news/articleView.html?idxno=16729
[^S440]: Finished 32GB DDR5 RDIMM spot prices fall roughly 38%, Tom's Hardware, published 2026-12-17, https://www.tomshardware.com/pc-components/ddr5/finished-32gb-ddr5-rdimm-spot-prices-fall-roughly-38-percent-signaling-possible-downstream-relief-while-contract-pricing-remains-stubbornly-high
[^S441]: Kioxia XL1 CXL XL-FLASH NAND Device Shown, ServeTheHome, published 2026-09-19, https://www.servethehome.com/kioxia-xl1-cxl-xl-flash-nand-device-shown/
