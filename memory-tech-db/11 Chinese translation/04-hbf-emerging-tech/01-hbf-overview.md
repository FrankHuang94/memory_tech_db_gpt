# 高带宽闪存概览：介于 HBM 与 SSD 之间的 NAND

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../04-hbf-emerging-tech/01-hbf-overview.md)

## 核心要点

- 高带宽闪存（HBF）已有公开发布的开放规范。闪迪与 SK 海力士于 2026 年 8 月 3 日至 4 日发布开放计算项目（OCP）v0.7：每个堆叠最高 512GB，8 层或 16 层 NAND 堆叠，三个带宽等级约为 0.4 至 3.0 TB/s，并以 UCIe 连接处理器。[^S284][^S400][^S401]
- 目前没有任何 HBF 产品出货。闪迪在 10 月表示，首款 HBF 存储裸片已流片并进入制造，产品样品预计在 2027 日历年推出。该公司 2025 年 8 月设定的目标是 2026 年下半年送样。[^S402][^S099]
- 闪迪没有把 HBF 计入 2028 至 2030 财年财务模型，因此这一时期的任何 HBF 收入都属于管理层未作承诺的上行空间。[^S402]
- 键值缓存（KV cache）方面的证据存在分歧。SK 海力士的仿真显示，HBF 与高带宽内存（HBM）并置时，每瓦性能最高提升至 2.69 倍；而一项基于实际负载轨迹的独立研究发现，用 HBF 替换 SSD 式 KV cache 池，会使推理服务耗时增至 2 至 5.5 倍，闪存磨损也更快。[^S411][^S407]
- 以读为主的模型权重是更稳妥的首个用途。在一套依据该规范构建的模拟器中，仅占流量 0.3% 的写入流就使第 99 百分位读取延迟升至 15 倍。[^S406]
- 英伟达（NVIDIA）不在公开的参与者名单中。SK 海力士称，客户不愿为 HBF 重新设计 GPU，该公司正在研究独立高速链路和加速卡这两种替代方案。[^S403][^S405]

HBF 把 NAND 裸片堆叠在逻辑基底裸片上，再通过芯粒链路连接处理器，使闪存不再像一块固态硬盘，而更像紧邻 HBM、容量大但速度较慢的存储层。它不是 HBM：NAND 的感测需要微秒级时间，DRAM 则为纳秒级。它也不是 SSD：首个规范去掉了 SSD 赖以成立的 NVMe、PCIe 和闪存转换层。[^S406]其商业设想是建立一个新层级，每个堆叠容量达数百 GB，每位元成本远低于 HBM，用来存放频繁读取、很少改写的数据。

```mermaid
flowchart TB
    HBM["HBM4 / HBM4E<br/>每堆叠通常 32-48GB<br/>2-4 TB/s，纳秒级访问"] --> Hot["热数据，频繁改写<br/>活跃 KV cache、激活值"]
    HBF["HBF（OCP v0.7）<br/>每堆叠最高 512GB<br/>0.4-3.0 TB/s，微秒级访问"] --> Warm["温数据，以读为主<br/>模型权重、MoE 专家<br/>向量、共享前缀"]
    CMX["Pod 级闪存（英伟达 CMX）<br/>PCIe TLC SSD，经以太网访问"] --> Ctx["可复用的上下文<br/>被换出的 KV cache"]
    SSD["QLC SSD / HDD<br/>每盘 122-245TB"] --> Cold["冷数据<br/>数据集、检查点、对象"]
    Hot --> Acc["GPU / TPU / ASIC"]
    Warm --> Acc
    Ctx --> Hot
    Cold --> Ctx
```

## 定义与动因

HBF 之所以出现，是因为 AI 推理面临内存容量问题，而单靠 HBM 无法经济地解决。HBM 价格高、供应受限、功率密度大，还受封装面积限制。SSD 便宜且密度高，但数据要经过 PCIe、NVMe 和主机内存，对加速器处理每个词元（token）都要用到的数据来说，这条路径可能太慢。HBF 瞄准的正是这一空档。

容量差距很容易说明。SK 海力士最新的 HBM4E 产品，8 层堆叠容量为 32GB，12 层堆叠为 48GB。[^S282]因此，一个 512GB 的 HBF 堆叠约为 12 层 HBM4E 堆叠的 11 倍。这处于闪迪与 SK 海力士 2025 年 8 月宣传的区间之内，即成本相近而容量达到 8 至 16 倍。[^S099]

价格差距解释了市场的兴趣。TrendForce 给出的 HBM4 价格为 2026 年每 Gb 2.05 美元，2027 年每 Gb 3.00 至 5.50 美元，折合每 GB 16 美元和 24 至 44 美元。[^S297]2026 年 12 月 21 日，512Gb TLC 晶圆现货价为 9.236 美元，折合裸片原始容量约每 GB 0.14 美元。[^S292]HBF 不会照搬这一原始价格。其裸片是带高速接口的专用器件，不是标准 3D NAND；每个堆叠还要增加硅通孔（TSV）、基底裸片、堆叠良率损失和测试成本。[^S410]不过，介质成本相差百倍，足以容纳较高的封装溢价。

HBM 供应紧缺是第二个动因。TrendForce 预计，2027 年 HBM 将占 DRAM 晶圆投片量的约 30%，高于 2026 年的 23%。[^S297]如果 HBF 能够承载不必放在 DRAM 中的数据，它动用的就是另一套晶圆产能。

## 架构概念

一个 HBF 堆叠由三部分组成：作为容量介质的 NAND 核心裸片、在堆叠中纵向传输数据的 TSV，以及承载主机接口、纠错和调度的基底裸片。带宽来自并行度。单个 NAND 平面速度很慢，但一个堆叠可以让数千个平面同时感测。一项已发表的设计需要 4,916 个平面、每个平面感测时间 4 微秒，才能达到 4.8 TB/s。[^S406]

控制器放在哪里是最核心的架构选择。以下三类产品应当区分开来：

- **封装内 HBF。** OCP 规范描述的是位于处理器旁、与 HBM 共存于同一系统的裸片堆叠。[^S400]这种方式的数据局部性最好，但加速器厂商必须为闪存付出封装面积、功耗和散热。
- **近封装或板卡级 HBF。** SK 海力士正在考虑独立高速链路和 AI 加速卡，这样可以避免重新设计 GPU，代价是距离有所增加。[^S405]
- **高速闪存模组与 SSD。** 铠侠 2025 年 8 月的原型是一款 5TB 模组，通过 PCIe 6.0 提供 64 GB/s，功耗低于 40W。它常被称为 HBF，但实际是 PCIe 连接的设备，并未采用 OCP 的裸片堆叠架构。[^S047]高 IOPS SSD 也属于这一类，见 [04-ai-storage-kv-cache-essd.md](04-ai-storage-kv-cache-essd.md)。

学术研究更早提出了封装内方案。2026 年 3 月的 HAVEN 论文把 HBF 建模为 HBM 的封装内补充，使全精度向量数据库可以留在设备上，重排序时不必经过 PCIe 和 DDR 路径。[^S100]

### 规范已经确定的内容

该规范固定了接口，闪存部分则留给厂商自行决定。2026 年 12 月，一篇直接基于 v0.7.0 构建模拟器的论文作了如下归纳。[^S406]

| 要素 | OCP HBF v0.7.0 | 影响 |
|---|---|---|
| 主机链路 | 以 UCIe 承载 AXI 协议；非一致性；最多 16 个通道，每个通道为一个 64 线模块 | 任何带 UCIe 的处理器都可连接，但一致性须由软件管理 |
| 带宽等级 | 每通道 48 / 96 / 192 GB/s；每堆叠 0.384 至 3.072 TB/s | 最高等级约为入门等级的八倍，仅凭“HBF”一词无法判断速度 |
| 读取单位 | 64 字节至 4 KiB，每通道 16 个存储库 | 允许细粒度读取，但 NAND 仍须感测整页 |
| 写入单位 | 4 KiB，块内顺序写入，编程完成后才确认 | 不支持随机小更新 |
| 地址转换 | 无闪存转换层；主机按通道访问线性空间 | 数据放置和磨损管理由主机软件负责 |
| 未规定 | NAND 感测时间、编程时间、每存储库平面数、ECC | 两款合规产品的延迟和持续带宽可能相差很大 |

HBF 最高等级的带宽超过 JEDEC HBM4 标准的 2 TB/s，但不及 HBM4E。SK 海力士 HBM4E 的单引脚速率超过 16 Gbps，按 HBM4 的 2,048 位接口计算约为 4.1 TB/s。[^S282][^S048]把一个 512GB 的 HBF 堆叠完整读取一遍，最高等级约需 0.17 秒，入门等级约需 1.3 秒。这一计算说明，对大模型推理服务而言，等级比容量数字更重要。

## HBF 在层级中的位置

HBF 位于 HBM 与 SSD 之间。HBM 存放活跃的 KV cache、激活值以及每个词元都要写入的数据。HBF 适合存放模型权重、混合专家（MoE）模型中的稀疏专家权重、向量索引、共享提示词前缀等以读为主的数据。SSD 和机械硬盘存放更冷的数据，以及必须在机架故障后仍能保留的数据。

HBF 不会加速所有 AI 工作负载。如果稠密计算核所需的权重本就在 HBM 中，HBF 不会带来任何好处。如果模型权重放不进 HBM，或者检索流程需要在 SSD、主机内存与 HBM 之间反复搬运向量，收益则可能很大。训练的写入过于频繁，天然不适合 HBF。

2026 年年中以来，HBF 之下的层级也逐渐填满。英伟达的 CMX 平台在 pod 级别设置共享闪存层，由 BlueField-4 处理器后端的普通 NVMe SSD 构成，专门用于 KV cache。[^S413]这一层不需要重新设计 GPU，可以直接向存储厂商采购。它拿走了 HBF 原本要争取的部分负载，也成为 HBF 必须超越的参照。

```mermaid
flowchart LR
    Request["用户查询 / 批次"] --> Route["路由与前缀查找"]
    Route --> Weights["HBF<br/>权重、专家、向量索引"]
    Weights -- "4 KiB 对齐的批量读取" --> HBM["HBM<br/>活跃层与实时 KV cache"]
    HBM --> Decode["词元解码"]
    Decode -- "被换出的 KV cache" --> Pool["Pod 闪存层（CMX）<br/>或本地 SSD"]
    Pool -. "解码前预先就位" .-> HBM
    Object["对象存储 / HDD"] -. "模型加载、冷数据回填" .-> Weights
```

## 推理场景的 TCO 逻辑

第一个杠杆是 GPU 数量。大模型常常只是为了凑足内存而切分到多个加速器上。高盛和韩国媒体转述的闪迪投资者日仿真显示，在大模型上，四颗配备 HBF 的 GPU 的词元产出，与八颗仅配 HBM 的 GPU 相当。[^S403]SK 海力士的 H3 研究把八个 HBF 堆叠与八个 HBM3E 堆叠及一颗 B200 GPU 放在一起，报告在 1,000 万词元的 KV cache 下，每瓦性能最高达 2.69 倍，批次规模最高达 18.8 倍。[^S411]两者都是供应商的仿真结果，并非硬件实测。

第二个杠杆是利用率。推理基础设施靠产出词元赚钱，GPU 因等待数据搬运而停顿时则没有收入。HAVEN 的建模结果显示，在十亿级向量数据集上，与 GPU 加 DRAM 及 GPU 加 SSD 的系统相比，重排序吞吐量最高提升至 20 倍，延迟最多降至四十分之一。[^S100]

第三个杠杆是供应。HBM 使用先进 DRAM 晶圆和先进封装。NAND 不占用这些前道产线。TrendForce 预计 NAND 将在 2027 年转为供过于求，而 DRAM 的紧张会持续更久。[^S419][^S294]这种相对价格变化有利于任何以闪存替代 DRAM 的架构，无论是通过 HBF 还是通过 SSD 层。

不过也有相应的代价。中介层上每放一个 HBF 堆叠，就要挤掉一个 HBM 堆叠，或者扩大封装。一项对这种取舍作了量化的负载轨迹研究发现，近端层容量和带宽的损失超过了更快闪存带来的收益。[^S407]能否节省成本，取决于 HBF 是增加内存位置，还是取代已有位置。

## 现有证据

已发表的研究在机理上一致，结论却不同，原因是它们测试的数据不同。

| 研究 | 设置 | 结果 | 含义 |
|---|---|---|---|
| SK 海力士 H3（2026 年 2 月） | B200 旁配 8 个 HBM3E 与 8 个 HBF 堆叠，仿真 | 每瓦性能最高 2.69 倍；批次规模最高 18.8 倍 | 在 HBM 配置完整的前提下，用 HBF 增加容量，效果显著[^S411] |
| HAVEN（2026 年 3 月） | 封装内 HBF 用于向量重排序，建模 | 吞吐量最高 20 倍，延迟最多降至四十分之一 | 大规模、结构化、读多写少的数据适合 HBF[^S100] |
| 北京大学等（2026 年 8 月，12 月修订） | 以 HBF 取代 KV cache 池中的 SSD 层；四组生产负载轨迹，H100 与 B200 配置 | 端到端延迟升至 2 至 5.5 倍；有效吞吐（goodput）降至 1/2.7 至 1/1.1 | 短暂存在的 KV cache 写入频繁，若无新的放置策略则不适合 HBF[^S407] |
| 基于规范的模拟器（2026 年 12 月） | OCP v0.7.0 器件模型；17 个语言模型 | 与规范峰值带宽的误差在 0.32% 以内；写入占流量 0.3% 时，p99 读取延迟升至 15 倍 | 峰值数字可以达到，但混合流量会使其失效[^S406] |

从实践角度看，HBF 应当先用来存放权重。权重对所有请求都相同，只在重新部署模型时才改变，并以大块顺序方式读取。KV cache 则按会话产生，随每个词元增长，并不断被换出。SK 海力士自己在 H3 研究中也指出，KV cache 用途对写入性能有要求，需要更好的基底裸片控制器。[^S411]

## 软件要求

HBF 不是即插即用的产品。由于规范只提供没有转换层的线性地址空间，运行时必须决定哪些数据放在 HBF 中，将其交织分布到各通道，发出对齐的读取请求，并控制写入量。[^S406]SK 海力士的 Lee Seung-pil 在 2026 年 12 月的一场研讨会上表示，构建软件生态是最重要的任务，优先于器件本身。[^S405]

有四项功能最为关键。放置功能决定哪些专家、层或索引值得放入 HBF。预取功能在计算核需要数据之前就发出请求，以掩盖微秒级延迟。写入控制功能对小更新加以合并或拒绝，因为 NAND 会磨损，写入也会阻塞读取。磨损上报功能则形成闭环：规范把平均编程/擦除次数开放给主机，软件可据此轮换数据。[^S407]

适合哪些负载，也由这些限制决定。权重流式读取和向量搜索的可预测性足够高，可以预取。HAVEN 的重排序，以及把前馈计算卸载到 3D NAND 中以支持边缘推理的 NVLLM，都依赖结构化、按页对齐的访问。[^S100][^S101]解码过程中细小、随机、同步的读取仍然不适合 HBF。

基准测试也应同样贴近实际。仅凭顺序带宽无法验证 HBF。有用的验收测试应包括：按模型真实层大小进行的权重流式读取、向量重排序、带后台写入负载的混合读取粒度、多租户并发、封装温度下的持续运行，以及裸片或通道失效后的恢复。否则，供应商可以只报某个等级的峰值数字，却达不到证明新层级价值所需的条件。

安全与多租户问题也随之更靠近加速器。与 DRAM 不同，HBF 断电后仍保留内容，因此运营商需要对客户的权重和嵌入向量实施加密、安全擦除和隔离。OCP 工作组的范围包括管理、遥测和可靠性功能。[^S401]

## 厂商与生态立场

**闪迪**是主要发起方。该公司在截至 2026 年 10 月 2 日的财季完成首款存储裸片流片，称与客户的洽谈“强劲”，但未点名任何客户。[^S402]券商在其 8 月投资者日后发布的报告认为，量产时间在 2028 年。[^S403]

**SK 海力士**共同撰写了该规范，并把 HBF 与 HBM、DRAM、SSD 一起纳入分层存储产品组合。[^S284]其公开目标是容量超过 HBM 的十倍，带宽超过 SSD 的一百倍；它还展示了一个目标配置：一台配备两个 HBF 堆叠、640GB 内存、带宽 3.2 TB/s 的 AI 工作站。[^S405]在 8 月的公告中，该公司未给出 HBF 的量产日期，却给出了下一代企业级 SSD 的时间。[^S284]

**Google 与 Tenstorrent** 加入了联盟，并协助验证规范。[^S400]券商报告还列出了 Meta；SK 海力士则称 Meta 是约 25 家提供意见的公司之一，参与程度较低。[^S403][^S405]

**三星**有自己的方案 zNAND-O，采用 TSV 和 UCIe 接口。三星瞄准端侧 AI，规划 4 层和 8 层版本，2028 年推出，并称其用途与 HBF 不同。[^S408]

**铠侠**在 2026 年 3 月表示，HBF“正在研究中”，互连方面的讨论由英伟达主导，并指出成本和生产效率令人担忧。[^S409]在 2026 年 6 月的投资者日上，铠侠把 AI 投资押在 PCIe SSD 上，没有展示 HBF 产品。[^S422]

**英伟达、AMD、博通、英特尔、美满电子（Marvell）、美光和高通**在规范发布时均未表示有意加入联盟。[^S410]TrendForce 在十天后指出，英伟达尚未公布采用 HBF 的计划。[^S403]本章所用资料中，没有任何一份提到已承诺预留 HBF 位置的加速器。

## 采用路线图

第一阶段是规范与芯片，目前正在进行。增加功能的后续规范预计在 2027 年 1 月发布。[^S405]闪迪的首批裸片已在晶圆厂生产。[^S402]

第二阶段是 2027 年的送样与概念验证。值得关注的信号包括：实测每瓦带宽、持续而非峰值吞吐量、混合流量下的读取延迟，以及紧邻高温处理器时的数据保持能力。

第三阶段是平台导入设计。加速器封装在数年前就已确定，因此计划在 2028 年或 2029 年出货的芯片，必须在样品到位后不久就决定是否预留 HBF 位置。云厂商的自研芯片更可能率先采用，因为芯片、封装和软件都由同一家公司掌控。板卡级或链路连接的 HBF 可能推进得更快。

第四阶段是放量。闪迪与 SK 海力士自己在 2026 年 2 月把需求起量的时间放在 2030 年前后。[^S098]这仍是最适合用于规划的时间点。

## 风险与未决问题

**延迟与粒度。** NAND 不可能像 DRAM 那样工作。规范没有公布感测时间，模拟器只能假设为 2 微秒。[^S406]实际产品可能更慢。

**寿命与发热。** 写入会耗尽 NAND 单元寿命，高温则同时加速磨损和数据丢失。KV cache 研究预计，HBF 在达到峰值带宽之前就会因过热降频，寿命也短于它所取代的 SSD 池。[^S407]

**负载匹配。** 注意力机制的变体、KV 压缩以及更好的 SSD 层，都可能缩小 HBF 所要解决的问题。如果模型权重的增长持续快于单封装 HBM 容量的增长，HBF 的理由最为充分。

**竞争层级。** CMX 类闪存、高 IOPS SSD、CXL 内存和更大的 HBM 堆叠，都能缓解同一瓶颈的一部分，所需的重新设计也更少。对比见 [03-hbf-vs-hbm-vs-cxl.md](03-hbf-vs-hbm-vs-cxl.md)。

**可维护性。** SSD 出现故障，几分钟即可更换。中介层上的 HBF 堆叠一旦失效，整个加速器也随之报废。运营商需要备用通道、故障预测数据，以及在闪存性能退化时继续运行封装的明确策略。

**供应商集中。** 规范由两家厂商撰写，其中只有一家披露了流片。坚持要求第二供应来源的买家，会等待 SK 海力士的芯片，或等待三星、铠侠加入。

**时间表。** 首批送样时间已从 2026 年下半年推迟到 2027 日历年，原定 2027 年初推出的首批推理硬件也将随之推迟。[^S099][^S402]

## 总体判断

2026 年，HBF 从概念走到规范，再走到首次流片，但还没有可工作的样品、公开点名的客户或实测性能。投资者应把它视为 2028 至 2030 年的一项期权，目前供应商指引中没有任何贡献。工程师应先按权重和索引用途来规划，并把 KV cache 视为尚未验证的用途。

下一章 [02-hbf-standardization.md](02-hbf-standardization.md) 将详细介绍规范、治理与时间表。

## 来源

[^S047]: Kioxia's new 5TB, 64 GB/s flash module puts NAND toward the memory bus for AI GPUs, Tom's Hardware, published 2025-08-23, https://www.tomshardware.com/pc-components/gpus/kioxias-new-5tb-64-gb-s-flash-module-puts-nand-toward-the-memory-bus-for-ai-gpus-hbf-prototype-adopts-familiar-ssd-form-factor
[^S048]: High Bandwidth Memory overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/High_Bandwidth_Memory
[^S098]: SK hynix and SanDisk announce High Bandwidth Flash standard for inference AI servers, Tom's Hardware, published 2026-02, exact day not captured in accessed search result, https://www.tomshardware.com/pc-components/ssds/sk-hynix-and-sandisk-announce-new-high-bandwidth-flash-speedy-hbf-standard-is-targeted-at-inference-ai-servers
[^S099]: SanDisk and SK hynix to standardize High Bandwidth Flash memory, Tom's Hardware, published 2025-08-07, https://www.tomshardware.com/tech-industry/sandisk-and-sk-hynix-join-forces-to-standardize-high-bandwidth-flash-memory-a-nand-based-alternative-to-hbm-for-ai-gpus-move-could-enable-8-16x-higher-capacity-compared-to-dram
[^S100]: HAVEN: High-Bandwidth Flash Augmented Vector Engine for Large-Scale Approximate Nearest-Neighbor Search Acceleration, arXiv, published 2026-03-01, https://arxiv.org/abs/2603.01175
[^S101]: NVLLM: A 3D NAND-Centric Architecture Enabling Edge on-Device LLM Inference, arXiv, published 2026-04-28, https://arxiv.org/abs/2604.25699
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S400]: Sandisk and SK hynix Advance Global Standardization of High Bandwidth Flash with Release of First OCP Technical Specification, Sandisk, published 2026-08-03, https://www.sandisk.com/company/newsroom/press-releases/2026/2026-08-03-Sandisk-and-sk-hynix-advance-global-standardization-of-hbf
[^S401]: High Bandwidth Flash workstream page, Open Compute Project, published 2026-08-31, https://www.opencompute.org/projects/semi-private-workstreams/high-bandwidth-flash/
[^S402]: SanDisk (SNDK) Q1 2027 Earnings Call Transcript, The Motley Fool, published 2026-10-30, https://www.fool.com/earnings/call-transcripts/2026/10/30/sandisk-sndk-q1-2027-earnings-call-transcript/
[^S403]: Sandisk Reportedly Tapes Out First HBF Product, Targets 2027 Samples and 2028 Production, TrendForce News, published 2026-08-14, https://www.trendforce.com/news/2026/08/14/news-sandisk-reportedly-tapes-out-first-hbf-product-targets-2027-samples-and-2028-production/
[^S405]: SK hynix to publish new HBF specification in January and expand cooperation with Google (in Korean), iNews24, published 2026-12-02, https://www.inews24.com/view/2033187
[^S406]: A Discrete-Event Simulation Framework for High-Bandwidth Flash, arXiv, published 2026-12-03, https://arxiv.org/abs/2612.04793
[^S407]: HBF Sucks? A Full-Stack Characterization of High-Bandwidth Flash for KV-Centric LLM Serving, arXiv, published 2026-08-12 (v5 2026-12-06), https://arxiv.org/abs/2608.11668
[^S408]: Samsung Debuts New 3D HBM, Flash Memory Technologies, Mark LaPedus, published 2026-08-04, https://marklapedus.substack.com/p/samsung-debuts-new-3d-hbm-flash-memory
[^S409]: Kioxia eyes GPU memory stack with high-bandwidth flash push, Blocks & Files, published 2026-03-20, https://www.blocksandfiles.com/flash/2026/03/20/kioxia-eyes-gpu-memory-stack-with-high-bandwidth-flash-push/5210520
[^S410]: New HBF spec outlines tech that can give GPUs terabytes of extra memory, Tom's Hardware, published 2026-08-04, https://www.tomshardware.com/pc-components/ssds/sandisk-and-sk-hynix-unveil-hbf-spec-up-to-16-hi-nand-stacks-3-tb-s-bandwidth-ucie
[^S411]: SK hynix Unveils AI Chip Architecture with HBF, Reportedly Boosts Performance per Watt by Up to 2.69x, TrendForce News, published 2026-02-12, https://www.trendforce.com/news/2026/02/12/news-sk-hynix-unveils-ai-chip-architecture-with-hbf-reportedly-boosts-performance-per-watt-by-up-to-2-69x/
[^S413]: Introducing NVIDIA BlueField-4-Powered CMX Context Memory Storage Platform for the Next Frontier of AI, NVIDIA Technical Blog, published 2026-03-16, https://developer.nvidia.com/blog/introducing-nvidia-bluefield-4-powered-inference-context-memory-storage-platform-for-the-next-frontier-of-ai/
[^S419]: NAND Flash Prices Set to Decline in 2027 as Chinese CSP Order Cuts Outweigh North American Demand Growth, TrendForce, published 2026-11-19, https://www.trendforce.com/presscenter/news/20261119-13314.html
[^S422]: Kioxia Investor Day 2026 presentation with script, Kioxia Holdings, published 2026-06-02, https://www.kioxia-holdings.com/content/dam/kioxia-hd/en-jp/ir/library/event/asset/Kioxia_Investor_Day_2026_en_script.pdf
