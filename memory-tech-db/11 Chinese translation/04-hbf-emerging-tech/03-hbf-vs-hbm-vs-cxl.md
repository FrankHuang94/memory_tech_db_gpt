# HBF、HBM 与 CXL 对比：带宽、容量、成本、延迟与负载匹配

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../04-hbf-emerging-tech/03-hbf-vs-hbm-vs-cxl.md)

## 核心要点

- 三种技术处于不同阶段。HBM4E 于 2026 年 12 月进入量产；CXL 扩展已投产，池化仅有一家公开点名的服务商有限推出；高带宽闪存（HBF）已有 v0.7 规范并完成首次流片，但还没有样品。[^S282][^S412][^S401][^S402]
- HBF 的最高等级（3.0 TB/s）超过 JEDEC HBM4 的 2 TB/s，最低等级（0.4 TB/s）却只有 HBM4E 的约十分之一。引用“HBF 带宽”而不注明等级，会产生误导。[^S284][^S048][^S282]
- CXL 是 CPU 侧的工具。Meta 实测其生产环境中的 CXL 内存，带宽约为本地 DDR5 的十分之一，延迟高出约 60%；GPU 服务器中的 PCIe 交换机还常常使插槽无法使用 CXL。[^S412]
- 按 TrendForce 的数据，高带宽内存（HBM）2026 年每 GB 16 美元，2027 年为 24 至 44 美元；而按 12 月现货价计算，TLC 闪存原始容量每 GB 约 0.14 美元。HBM 以下的各个层级，都靠这一差距获得经济上的依据。[^S297][^S292]
- 在键值缓存（KV cache）方面，如今还有第四个选项与 HBF 和 CXL 竞争：pod 级闪存，例如英伟达（NVIDIA）的 CMX。它使用标准 SSD，不需要新封装。[^S413]

HBF、HBM 和 CXL 常被归为一类，因为三者都针对 AI 的内存墙，但它们解决的问题不同。HBM 是封装内 DRAM，存放加速器处理每个词元（token）都要访问的数据。HBF 是堆叠式 NAND，存放加速器附近以读为主的大块数据。CXL 是一种互连，使处理器能够在 DIMM 插槽之外连接和共享内存。真正有用的问题是：哪类数据应放在哪一层。

```mermaid
flowchart TB
    App["AI / 数据库 / HPC 数据"] --> HotQ{"每个词元都要<br/>写入或读取？"}
    HotQ -- "是" --> HBM["HBM<br/>封装内 DRAM"]
    HotQ -- "否" --> SizeQ{"以读为主，且需要<br/>紧邻加速器？"}
    SizeQ -- "是，权重或索引" --> HBF["HBF<br/>堆叠式 NAND<br/>2027 日历年送样"]
    SizeQ -- "否" --> KvQ{"换出的 KV cache<br/>需要跨节点共享？"}
    KvQ -- "是" --> CMX["Pod 级闪存<br/>经以太网访问的 TLC SSD"]
    KvQ -- "否" --> CpuQ{"需要 CPU 可见容量<br/>或一致性池化？"}
    CpuQ -- "是" --> CXL["CXL 内存<br/>DDR4 / DDR5 扩展"]
    CpuQ -- "否" --> SSD["QLC SSD / HDD<br/>冷数据与检查点"]
```

## 总表

| 属性 | HBM | HBF | CXL 内存 / 池化 |
|---|---|---|---|
| 介质 | 以硅通孔（TSV）堆叠在基底裸片上的 DRAM | 以 TSV 堆叠在基底裸片上的 3D NAND | 通常为 DRAM；铠侠正在评估采用低延迟 XL-FLASH 的 CXL 模组[^S412] |
| 物理位置 | 中介层上，紧邻处理器 | 规范为封装内；链路连接和板卡版本研究中[^S405] | 与 CPU 相连的插槽、扩展卡或外置机箱 |
| 带宽 | 每堆叠约 2 TB/s（JEDEC HBM4）；HBM4E 超过 4 TB/s[^S048][^S282] | 按等级，每堆叠 0.384 / 1.536 / 3.072 TB/s[^S406] | 每设备数十 GB/s；Meta 实测约为本地 DDR5 的十分之一[^S412] |
| 延迟 | 纳秒级；三者中最低 | 微秒级；规范未说明感测时间[^S406] | 在 Meta 机队中比本地 DDR5 高约 60%[^S412] |
| 容量 | 每个 HBM4E 堆叠 32 至 48GB；HBM4 标准最高 64GB[^S282][^S048] | 每堆叠最高 512GB[^S284] | Meta 每台服务器 256GB；厂商宣称内存池约 100TB[^S412] |
| 写入 | 实际使用中可视为无限制 | 4 KiB，块内顺序写入；寿命有限[^S406] | 与 DRAM 相同 |
| 2026 年 12 月状态 | HBM4 已放量；SK 海力士 HBM4E 已量产[^S282] | v0.7 规范；首款裸片制造中[^S401][^S402] | CXL 2.0 扩展产品已出货；截至 12 月 12 日无通过认证的 CXL 3.x 产品[^S412] |
| 最适合 | 活跃权重、实时 KV cache、激活值、训练 | 模型权重、MoE 专家、向量索引、共享前缀 | CPU 内存扩展、数据库、页面分层、DDR4 再利用 |
| 主要瓶颈 | 晶圆、堆叠良率、封装、散热 | 芯片、软件放置、寿命、客户承诺 | 交换机供应、插槽兼容性、共享软件 |

## HBM：热数据层

HBM 离加速器最近，单位封装面积提供的带宽也最高。JEDEC HBM4 标准规定 2,048 位接口、每堆叠约 2 TB/s，供应商公布的产品则从 2.8 TB/s 以上到最高 3.3 TB/s。[^S048][^S059][^S038]SK 海力士的 HBM4E 自 2026 年 12 月起量产，单引脚速率超过 16 Gbps，在相同接口宽度下约为 4.1 TB/s。[^S282]

2026 年有两项进展削弱了替代方案的理由。JEDEC 在 7 月发布 SPHBM4，它保留 HBM4 的 DRAM 裸片，但只用 512 个数据信号，使堆叠可以安装在有机基板上，并离处理器更远。[^S283]这缓解了 HBM 最严重的限制之一，即中介层面积。英伟达在 8 月公布的 NVHBM 把内存控制器移入 HBM 基底裸片，宣称最多可释放 25% 的处理器面积。[^S298]两者都提高了单个封装可容纳的 HBM 数量。

HBM 的弱点是容量成本。TrendForce 预测 HBM4 在 2027 年每 Gb 为 3.00 至 5.50 美元，高于 2026 年的 2.05 美元。[^S297]一个万亿参数模型若每个参数占一个字节，约需 1TB，按上述区间计算，仅 HBM 就要花费 24,000 至 44,000 美元，还不包括任何 KV cache。权重放在 HBM 中，每秒却只读取几次，这种用法代价很高。

## HBF：紧邻加速器的 NAND 温数据层

HBF 现在有了具体数字。首个规范允许每堆叠最高 512GB，有 8 层和 16 层两种形式、三个速率等级，并通过不绑定单一处理器厂商的 UCIe 链路连接。[^S284]其接口是没有闪存转换层的非一致性内存协议，因此数据放置和写入约束由主机软件负责。[^S406]

其优势是封装级的容量。四个等级 3 的堆叠可容纳 2TB，读取速率为 12 TB/s。其弱点在于一切涉及写入的操作。一套基于规范构建的模拟器发现，写入占流量 0.3% 时，p99 读取延迟升至 15 倍。[^S406]另一项研究用 HBF 取代 KV cache 池中的 SSD 层，发现端到端延迟升至 2 至 5.5 倍，原因有二：换出的 KV cache 写入频繁，而且 HBF 挤占了封装内的近端内存。[^S407]

有利的证据来自另一类设计：保留完整的 HBM 配置，再增加 HBF 来存放以读为主的数据。SK 海力士的 H3 仿真显示，八个 HBF 堆叠与八个 HBM3E 堆叠并置时，每瓦性能最高达 2.69 倍。[^S411]HAVEN 在向量重排序上也报告了大幅提升。[^S100]目前没有实测芯片可以给出定论。闪迪计划在 2027 年提供产品样品。[^S402]

## CXL：一致性容量与池化层

CXL 是一种互连标准，不是存储介质。它运行在 PCIe 之上，增加了 CXL.io、CXL.cache 和 CXL.mem 协议，使处理器可以把外接内存当作自己的内存使用。[^S105]它有三种用途，按难度递增依次为扩展、池化和共享。

**扩展已投入生产。** Meta 的 Vistara 扩展器把从退役服务器回收的 256GB DDR4 接到配有 768GB DDR5 的机器上，使每台服务器达到 1TB，软件再把较少使用的数据移到较慢的层级。[^S104]Meta 报告称，在分离式推理中服务器数量最多减少 25%。[^S412]美满电子（Marvell）的 Structera X 扩展器和美光的 CZ120 模组正在出货，微软采用 CXL 的 Azure Mv4 实例自 2026 年 11 月起处于非公开预览阶段。[^S412]推动因素是 DRAM 价格高企，因为再利用 DDR4 可以避免采购新 DRAM。

**池化仍很稀少。** 阿里云的 PolarDB 是唯一公开点名的池化服务，基于 CXL 2.0 交换机，仅有限推出。联盟的测试产品名单中，没有任何 CXL 版本的交换机。[^S412]

**共享仍属试验。** 目前，服务器之间的一致性由软件处理。能够降低这一成本的硬件功能要随 CXL 3.x 设备而来，而截至 2026 年 12 月 12 日，没有任何一款通过认证。[^S412]AMD 的 EPYC 9006 处理器自 11 月起供货，支持 CXL 3.1，因此主机端如今领先于设备端。2025 年底发布的 CXL 4.0 在规范层面把速率翻倍至 128 GT/s。[^S412]

研究成果显示了更长远的吸引力。Octopus 连接的主机数量是早期池化布局的三倍，每台主机成本低 17%；2026 年一项关于 GPU 集合通信的研究报告，通过 CXL 内存池运行的速度是 200 Gbps InfiniBand 的 1.34 至 1.94 倍。[^S107][^S108]SK 海力士和美光都宣称，把 KV cache 放在共享 CXL 内存中有收益，但两项结果都基于厂商自己的配置和基线。[^S412]

对 AI 而言，CXL 的局限在于位置。CXL 内存连接的是 CPU，需要数据的却是 GPU。CXL 联盟市场工作组主席在 2026 年 11 月称 CXL“仍以 CPU 为中心”。[^S412]关于把 CXL 用于语言模型的研究，同样把带宽视为瓶颈，并提出用近存处理来弥补。[^S109]

## 带宽与延迟层级

峰值带宽把封装内的内存与 PCIe 上的一切设备区分开来。下图采用规范和厂商给出的单设备数据。[^S282][^S406][^S416]

```mermaid
xychart-beta
    title "单设备峰值读取带宽（GB/s）"
    x-axis ["HBM4E 堆叠", "HBF 等级 3", "HBF 等级 2", "HBF 等级 1", "PCIe 6.0 SSD"]
    y-axis "GB/s" 0 --> 4500
    bar [4096, 3072, 1536, 384, 28]
```

带宽与容量的比值更能说明用途。下表用设备容量除以峰值读取速率，得出完整读取一遍所需的时间。结果由引用数据推算，并假定每个等级都采用最大堆叠。

| 设备 | 容量 | 峰值读取 | 完整读取一遍的时间 |
|---|---:|---:|---:|
| HBM4E，12 层[^S282] | 48GB | 4.1 TB/s | 0.012 秒 |
| HBF 等级 3，16 层[^S406] | 512GB | 3.07 TB/s | 0.17 秒 |
| HBF 等级 1，16 层[^S406] | 512GB | 0.38 TB/s | 1.3 秒 |
| 美光 6600 ION QLC SSD[^S418] | 245.76TB | 13.7 GB/s | 约 5 小时 |

HBM 每秒可以完整读取数十遍，这正是词元生成对活跃权重的要求。等级 3 的 HBF 每秒可完整读取约六遍，适合稀疏模型，即处理任一词元时只有一小部分专家处于活跃状态。等级 1 适合用作暂存，即在使用前先把模型或专家加载到 HBM。大容量 SSD 是存储，不是工作内存。

延迟的排序则不同。HBM 中的 DRAM 和 CXL 上的 DRAM 都以纳秒级响应。无论接口多宽，NAND 的响应都是微秒级。因此，CXL 内存的延迟低于 HBF，带宽则远低于 HBF。指针追踪型负载更适合 CXL，流式读取型负载更适合 HBF。

## 容量与成本逻辑

HBM 每 GB 成本最高，但保障加速器利用率的能力也最强。当内存直接为昂贵的算力供数时，使用 HBM 是合理的。按 2026 年价格，HBM4 每 GB 约 16 美元。[^S297]

HBF 的成本尚不清楚。发起方在 2025 年宣称，它能以相近成本提供 HBM 8 至 16 倍的容量。[^S099]按字面理解，以 2026 年 HBM 价格计算，相当于每 GB 约 1 至 2 美元。这大约是 TLC 裸片原始容量 12 月现货价的十倍，为专用裸片、基底裸片、堆叠损失和利润留出了空间。[^S292]这一数字是根据目标推算得出，并非报价。

CXL 的成本取决于所接的内存。扩展器后面若接全新 DDR5，成本高于直接使用 DIMM。再利用 DDR4 的成本主要是扩展器和人工，因此模组厂商和服务器厂商如今都在销售可插入客户旧 DIMM 的板卡。[^S412]

相对价格正在变化。TrendForce 预计 NAND 合约价从 2027 年第一季度起下跌，而传统 DRAM 会继续上涨，只是涨速放缓，直到 2027 年下半年前后。[^S419][^S294]只要这种分化持续，基于闪存的层级就会相对基于 DRAM 的层级占优。如果 2028 年 DRAM 市场供过于求，CXL 再利用和 HBF 的理由都会减弱。

## 负载匹配

**训练与稠密推理**适合 HBM。数据是热的，访问持续不断，每一步都要写入梯度。

**混合专家（MoE）模型推理服务**是 HBF 早期最合适的用例。对任一词元而言，大多数专家都处于闲置状态，其权重在推理过程中从不写入，路由又能稍微提前告知接下来需要哪个专家。风险在于放置。一套基于规范构建的模拟器发现，把每个专家限制在各自的通道内，带宽只有 0.92 TB/s；把专家条带化分布到所有通道，则可达到 2.95 TB/s。[^S406]

**检索与向量搜索**在索引很大、重排序占主导时适合 HBF。[^S100]如果延迟目标较宽松，它们也可以在 SSD 和 CXL 内存上以更低成本运行。

**长上下文与智能体推理**会产生大量 KV cache。如果模型每个词元的 KV 状态为 69 KiB，100 万词元的上下文约需 71GB；如果为 128 KiB，则约需 131GB。[^S406]仅一个会话就超过一个 HBM4E 堆叠的容量。实时部分必须留在 HBM 中。换出的部分只写入一次，之后可能会读回。目前实际可用的存放位置是 pod 级闪存、本地 SSD 和 CXL DRAM；除非由软件筛选写入内容，否则 HBF 并不合适。[^S413][^S407]

**以 CPU 为中心的负载**，如数据库、缓存和虚拟机，适合 CXL。微软和英特尔报告称，把 SQL Server 系统中一半的 DRAM 换成 CXL 内存后，性能与全 DRAM 系统的差距约在 4% 以内。[^S412]

## 延迟隐藏与软件控制

每个层级隐藏延迟的位置不同，这决定了谁必须修改软件。

HBM 用硬件隐藏延迟，手段包括大量通道和存储库、GPU 调度以及缓存。开发者会优化数据布局和分块，但不会把 HBM 当作独立设备。

CXL 在操作系统中隐藏延迟。页面根据使用频率在 DDR5 与 CXL 内存之间迁移，应用无须修改即可运行。Meta 的部署就采用这种方式。[^S104]代价是粒度较粗：对加速器热路径来说，页面迁移的反应太慢。

HBF 把延迟暴露给运行时。主机看到的是线性地址空间，由它选择在哪些通道间条带化，提前发出读取请求，并限制写入。[^S406]在框架加入支持之前，现有应用得不到任何好处。

Pod 级闪存介于两者之间。软件由英伟达提供：其 Dynamo 框架和 NIXL 库在解码需要之前，就把 KV 块从 CMX 层移到主机内存或 GPU 内存。[^S413]这套现成的软件栈是相对 HBF 的实际优势，后者尚无同等的生产级运行时发布。

## 部署原型

1. **仅配 HBM 的加速器。** 当今用于训练和低延迟推理的高端设计。它成本高、供应受限，但仍将是参照基准。[^S058][^S095]
2. **HBM 加 pod 级闪存。** 首个大规模分层设计。英伟达的参考 pod 支持每颗 GPU 最高 16TB 的上下文存储。[^S415]它需要网络、SSD 和软件，不需要改动 GPU。
3. **HBM 加 HBF。** 从 2028 年起，对围绕超大模型或稀疏模型打造的推理芯片而言具有可行性。自研芯片更可能成为起点。
4. **CPU 内存加 CXL 扩展。** 已投入生产。它降低服务器 DRAM 成本，与 HBM 不构成竞争。
5. **面向 AI 集群的 CXL 池化内存。** 处于早期。它依赖预计在 2027 年送样或放量的 CXL 3.x 交换机和控制器。[^S412]

## 决策矩阵

| 负载 / 数据类别 | 首选层级 | 原因 |
|---|---|---|
| 活跃层权重、激活值、梯度 | HBM | 持续访问；训练中写入频繁 |
| 解码用的实时 KV cache | HBM | 每个词元都要读取和追加 |
| 可跨会话复用的换出 KV cache | Pod 级闪存或本地 TLC SSD | 写入一次，偶尔读取，节点间共享 |
| 共享系统提示词与固定前缀 | HBF（上市后）；目前用 CXL 或 SSD | 供多个会话读取，很少改写 |
| 稀疏模型中的闲置专家权重 | HBF（上市后）；目前用主机 DRAM | 体量大、只读，可预测性足以预取 |
| 十亿级向量重排序 | HBF（上市后）；目前用高 IOPS SSD | 大块、结构化读取 |
| 数据库、缓存、虚拟机 | CXL 扩展 | 软件无须修改；可容忍延迟 |
| 检查点、数据集、日志 | QLC SSD 或 HDD | 容量优先 |

## 相互促进而非替代

各层级之间相互供给。HBF 或 pod 级闪存可以把权重和冷上下文移出 HBM，买家再用腾出的 HBM 运行更大的批次或更长的上下文。这提高了每个 HBM 堆叠的回报，因此迄今为止，HBM 之下更便宜的层级对 HBM 需求起到了支撑作用。如果某种设计减少了单位推理产出所需采购的 HBM，HBM 供应商就会面临风险，而闪迪以四颗 GPU 替代八颗的仿真正隐含这一点。[^S403]

CXL 与 HBF 很少出现在同一项采购决策中。CXL 计入服务器的 CPU 内存预算。HBF 计入加速器的物料清单。Pod 级闪存计入存储预算。买家在三者之间比较，实际是在选择由组织中的哪个部门来解决 KV cache 问题。

## 对厂商与半导体设备的影响

**DRAM 供应商**从 HBM 获益最多，而 CXL 对旧 DDR4 的再利用会带来轻微不利影响。**NAND 供应商**目前可从 pod 级闪存获得出货量，日后可能从 HBF 获得高端产品。SK 海力士和三星同时销售 HBM、DRAM 和 SSD，因此层级之间的转移对它们有一部分会相互抵消。闪迪和铠侠没有 DRAM 业务，基于闪存的层级对它们完全是增量。美光拥有 HBM、DRAM 和 SSD，没有公开的 HBF 承诺。[^S410]

**控制器与连接芯片厂商**受益于 CXL 扩展器和交换机，参与竞争的有美满电子、Astera Labs、澜起科技和 Panmnesia。[^S412]面向 HBF 的 UCIe 接口和基底裸片逻辑会再增加一个市场。

**半导体设备**的敞口因层级而异。HBM 拉动先进 DRAM 设备、TSV 刻蚀与填充、减薄、键合和测试。HBF 会把 TSV、键合和堆叠裸片测试带入 NAND。Pod 级闪存和 QLC SSD 拉动 3D NAND 刻蚀、沉积和晶圆键合。CXL 对晶圆工艺几乎没有直接影响。

## 实用采购问题

1. 数据是否每个词元都要写入？如果是，应放在 HBM 中。
2. 是否以读为主，且大到 HBM 放不下？从 2028 年起可规划使用 HBF，在此之前使用主机 DRAM 或 SSD。
3. 是否属于值得保留的换出上下文？比较重新计算所需的能耗和 GPU 时间，与用闪存和网络保存的成本。
4. 服务器的 GPU 插槽路径是否支持 CXL？许多插槽位于 PCIe 交换机之后，无法使用 CXL。[^S412]
5. 供应商报的是哪个 HBF 等级、多少层堆叠、多大的持续写入预算？仅凭容量数字无法比较。
6. 放置软件由谁负责？没有放置软件的层级，会变成闲置容量。

## 总体判断

HBM 仍是热数据层，速度越来越快，价格也越来越高。CXL 找到了第一个真正的用途，即扩充服务器 DRAM。HBF 有了规范和首款裸片，其天然角色是从 2028 年前后起，在处理器旁存放以读为主的数据。率先填补 HBM 与存储之间空档的，是以 pod 级上下文内存形式组织起来的普通 SSD，详见 [04-ai-storage-kv-cache-essd.md](04-ai-storage-kv-cache-essd.md)。HBF 的背景见 [01-hbf-overview.md](01-hbf-overview.md) 和 [02-hbf-standardization.md](02-hbf-standardization.md)。

## 来源

[^S038]: Samsung says it took the leap with HBM4, TechRadar, published 2026-02-13, https://www.techradar.com/pro/samsung-says-it-took-the-leap-with-hbm4-as-it-starts-shipping-faster-ai-memory-built-on-advanced-process-nodes
[^S048]: High Bandwidth Memory overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/High_Bandwidth_Memory
[^S058]: NVIDIA Blackwell Platform Arrives to Power a New Era of Computing, NVIDIA Newsroom, published 2024-03-18, https://nvidianews.nvidia.com/news/nvidia-blackwell-platform-arrives-to-power-a-new-era-of-computing
[^S059]: Micron enters high-volume production of HBM4 for Nvidia Vera Rubin, Tom's Hardware, published 2026-03-16, https://www.tomshardware.com/pc-components/dram/micron-enters-high-volume-production-of-hbm4-for-nvidia-vera-rubin
[^S095]: Google deploys Axion CPUs and seventh-gen Ironwood TPU, Tom's Hardware, published 2025-11-06, https://www.tomshardware.com/tech-industry/artificial-intelligence/google-deploys-new-axion-cpus-and-seventh-gen-ironwood-tpu-training-and-inferencing-pods-beat-nvidia-gb300-and-shape-ai-hypercomputer-model
[^S099]: SanDisk and SK hynix to standardize High Bandwidth Flash memory, Tom's Hardware, published 2025-08-07, https://www.tomshardware.com/tech-industry/sandisk-and-sk-hynix-join-forces-to-standardize-high-bandwidth-flash-memory-a-nand-based-alternative-to-hbm-for-ai-gpus-move-could-enable-8-16x-higher-capacity-compared-to-dram
[^S100]: HAVEN: High-Bandwidth Flash Augmented Vector Engine for Large-Scale Approximate Nearest-Neighbor Search Acceleration, arXiv, published 2026-03-01, https://arxiv.org/abs/2603.01175
[^S104]: Meta reuses old DDR4 server memory in new DDR5 servers using Vistara CXL 2.0 ASIC, Tom's Hardware, published 2026-06-30, exact day inferred from relative publication age, https://www.tomshardware.com/pc-components/dram/meta-fights-soaring-hardware-costs-by-reusing-old-ddr4-server-memory-in-new-ddr5-only-servers-custom-cxl-2-0-chip-marries-legacy-ddr4-2400-with-cutting-edge-ddr5-6400
[^S105]: Compute Express Link overview, Wikipedia, Crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/Compute_Express_Link
[^S107]: Octopus: Scalable Low-Cost CXL Memory Pooling, arXiv, published 2025-01-15, https://arxiv.org/abs/2501.09020
[^S108]: CCCL: Node-Spanning GPU Collectives with CXL Memory Pooling, arXiv, published 2026-02-25, https://arxiv.org/abs/2602.22457
[^S109]: Amplifying Effective CXL Memory Bandwidth for LLM Inference via Transparent Near-Data Processing, arXiv, published 2025-09-03, https://arxiv.org/abs/2509.03377
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S283]: New JEDEC SPHBM4 Standard Enables HBM4-Class Bandwidth on Organic Substrates, JEDEC via Business Wire/Yahoo Finance, published 2026-07-13, https://finance.yahoo.com/technology/ai/articles/jedec-sphbm4-standard-enables-hbm4-150000348.html
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S401]: High Bandwidth Flash workstream page, Open Compute Project, published 2026-08-31, https://www.opencompute.org/projects/semi-private-workstreams/high-bandwidth-flash/
[^S402]: SanDisk (SNDK) Q1 2027 Earnings Call Transcript, The Motley Fool, published 2026-10-30, https://www.fool.com/earnings/call-transcripts/2026/10/30/sandisk-sndk-q1-2027-earnings-call-transcript/
[^S403]: Sandisk Reportedly Tapes Out First HBF Product, Targets 2027 Samples and 2028 Production, TrendForce News, published 2026-08-14, https://www.trendforce.com/news/2026/08/14/news-sandisk-reportedly-tapes-out-first-hbf-product-targets-2027-samples-and-2028-production/
[^S405]: SK hynix to publish new HBF specification in January and expand cooperation with Google (in Korean), iNews24, published 2026-12-02, https://www.inews24.com/view/2033187
[^S406]: A Discrete-Event Simulation Framework for High-Bandwidth Flash, arXiv, published 2026-12-03, https://arxiv.org/abs/2612.04793
[^S407]: HBF Sucks? A Full-Stack Characterization of High-Bandwidth Flash for KV-Centric LLM Serving, arXiv, published 2026-08-12 (v5 2026-12-06), https://arxiv.org/abs/2608.11668
[^S410]: New HBF spec outlines tech that can give GPUs terabytes of extra memory, Tom's Hardware, published 2026-08-04, https://www.tomshardware.com/pc-components/ssds/sandisk-and-sk-hynix-unveil-hbf-spec-up-to-16-hi-nand-stacks-3-tb-s-bandwidth-ucie
[^S411]: SK hynix Unveils AI Chip Architecture with HBF, Reportedly Boosts Performance per Watt by Up to 2.69x, TrendForce News, published 2026-02-12, https://www.trendforce.com/news/2026/02/12/news-sk-hynix-unveils-ai-chip-architecture-with-hbf-reportedly-boosts-performance-per-watt-by-up-to-2-69x/
[^S412]: The CXL state of play in 2026, Tom's Hardware, published 2026-12-15, https://www.tomshardware.com/pc-components/dram/the-cxl-state-of-play-in-2026-ddr4-returns-to-servers-no-certified-switches-yet-and-memory-pooling-limited-to-one-confirmed-deployment
[^S413]: Introducing NVIDIA BlueField-4-Powered CMX Context Memory Storage Platform for the Next Frontier of AI, NVIDIA Technical Blog, published 2026-03-16, https://developer.nvidia.com/blog/introducing-nvidia-bluefield-4-powered-inference-context-memory-storage-platform-for-the-next-frontier-of-ai/
[^S415]: Nvidia's basic context memory extension infrastructure, Blocks & Files, published 2026-01-12, https://www.blocksandfiles.com/2026/01/12/nvidias-basic-context-memory-extension-infrastructure/4090541
[^S416]: Enterprise SSD roadmaps examined: 245TB drives shipping now, 512TB dated for 2027, and the race to 100 million IOPS rests on PCIe 7.0, Tom's Hardware, published 2026-12-04, https://www.tomshardware.com/pc-components/ssds/enterprise-ssd-roadmaps-examined-245tb-drives-shipping-now-512tb-dated-for-2027-and-the-race-to-100-million-iops-rests-on-pcie-7-0
[^S418]: Micron 6600 ION 245TB SSD Review: A Quarter Petabyte Per Drive Bay, StorageReview, published 2026-06-02, https://www.storagereview.com/review/micron-6600-ion-245tb-ssd-review-a-quarter-petabyte-per-drive-bay
[^S419]: NAND Flash Prices Set to Decline in 2027 as Chinese CSP Order Cuts Outweigh North American Demand Growth, TrendForce, published 2026-11-19, https://www.trendforce.com/presscenter/news/20261119-13314.html
