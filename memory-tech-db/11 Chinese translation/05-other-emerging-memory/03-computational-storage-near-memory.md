# 计算型存储与近存计算

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../05-other-emerging-memory/03-computational-storage-near-memory.md)

## 核心要点

- **内存移向计算裸片的速度，快于计算移入内存的速度。** d-Matrix、高通和美光都已披露把 DRAM 直接堆叠在逻辑芯片上的方案。高通计划 2027 年上半年送样，美光的目标是 2028 年，因此目前尚无一款批量出货。[^S453][^S454][^S457]
- **以 SRAM 为主的推理芯片已经上市销售。** 英伟达（NVIDIA）源自 Groq 技术的 LPX 机架于 2026 年 8 月全面投产。每个机架有 128 GB SRAM，带宽 40 PB/s，与搭载 HBM 的 Rubin GPU 协同工作，而不是取而代之。[^S449][^S450]
- **大型存储厂商的 DRAM 存内计算（PIM）仍未商业化。** 三星在自研边缘加速器上测得，采用 LPDDR5X-PIM 后词元输出速率为原来的 3.01 倍。首款候选产品是名为 GAIA 的 AI PC 芯片，最早可能于 2027 年投产。[^S451]
- **LPDDR6-PIM 标准比任何单颗芯片都重要。** 据 8 月报道，JEDEC 的首个规范已接近定稿；截至资料截止日，未找到发布公告。SK 海力士路线图把 LPDDR6-PIM 排在 2028 年前后。[^S451][^S036]
- **计算型存储以控制器功能的形式存活下来。** 早期专业厂商 ScaleFlux 如今自称芯片平台供应商，并表示超大规模云厂商直到最近才学会利用其透明压缩功能。[^S455]

计算型存储与近存计算基于同一个经济判断：数据搬运的代价太高，因此部分计算应当向数据靠拢。计算型存储把任务放到 SSD 内部或旁边。近存计算则把任务放到 CXL 设备、DRAM 存储库、HBM 基底裸片，或堆叠在逻辑芯片上的 DRAM。两类概念有所重叠，因为 CXL SSD、CXL 扩展器和堆叠 DRAM 加速器面对的是同一个问题：过滤、压缩、搜索、安全处理或键值缓存（KV cache）选取，应该在哪里执行。

```mermaid
flowchart TB
    App["应用/运行时"] --> Host["主机 CPU / GPU"]
    Host --> NVMe["NVMe SSD 路径"]
    Host --> CXL["CXL 内存路径"]
    Host --> DRAMp["DRAM-PIM 路径"]
    Host --> Stack["逻辑芯片上堆叠内存路径"]
    NVMe --> CSD["压缩、加密、过滤<br/>已出货"]
    CXL --> NDP["在线压缩已发布，2027 年一季度送样<br/>键值缓存选取处于演示阶段"]
    DRAMp --> PIM["LPDDR-PIM、GDDR6-AiM、HBM-PIM<br/>尚未商业化"]
    Stack --> SRAM["SRAM 优先：Groq 3 LPX、Cerebras<br/>已出货"]
    Stack --> D3["堆叠 DRAM：Raptor、HBC、vHBM<br/>2027–2028 年"]
```

## 为何这一思路反复出现

传统服务器的 I/O 栈把存储当作被动的块设备，把内存当作被动的加载/存储介质。如果工作负载让 PB 级数据流经 CPU，经过滤、解压、哈希、扫描或向量搜索后又丢弃其中大部分，这套模型就行不通了。近数据处理的好处并不在于 SSD 控制器比 GPU 更快，而在于数据先由本地引擎缩减，主机不必再为它消耗 PCIe 带宽、DRAM 带宽和 CPU 周期。

大模型推理让这一理由更加充分。逐个生成词元受限于内存带宽，而不是算力，并在多数推理服务负载中占据主要运行时间。[^S453]能耗阶梯说明了发展方向。按 d-Matrix 的数据，片上 SRAM 每位约耗 50 fJ，DRAM 与逻辑芯片之间的垂直连接为 0.3–0.4 pJ，而 2.5D HBM4 系统计入芯片级能耗后为 2.5–5 pJ。[^S453]

困难在于，这些计算单元既要有足够的可编程性才有价值，又要足够简单才能验证，还要发热足够低，才能在内存或存储设备的散热条件下工作。2025 年一篇计算型存储综述提到了三星 SmartSSD 和 ScaleFlux 硬盘等商用设备。[^S127]该领域时起时落，根源正是这一矛盾：架构很有吸引力，可编程性和标准软件却一直滞后。

## 计算型存储：从 SmartSSD 到压缩 SSD

三星与赛灵思（Xilinx）合作开发的 SmartSSD 在 NAND 旁边放置了一颗 FPGA。受 Gen3 接口限制、硬件复杂，加上 AI 支出转向容量和加速器内存，它在第二代之后基本淡出市场。[^S126]客户必须编写并验证计算内核、管理部署，还要放心把应用逻辑交给存储设备。

ScaleFlux 走的是更窄的固定功能压缩路线。其 CSD 5320 是内置压缩功能的 PCIe Gen5 企业级 SSD，物理容量最高 128 TB，有效容量最高 256 TB，实测可压缩数据读取速度超过 14 GB/s。[^S125]收益直接体现在常规存储指标上，主机也不需要定制内核。其价值仍取决于数据的可压缩性：日志、遥测数据和 JSON 受益，已经压缩过的媒体文件则不然。

该公司自身的重新定位最能反映现实。2026 年 10 月，ScaleFlux 表示现在销售的是控制器、固件和参考设计，而不再是硬盘。公司称，透明压缩起初应用有限，连接 NAND 的 CXL 产品仍处于早期试点阶段。其后续产品包括一款 PCIe 6.0 SSD 控制器（目标 2027 年年中供货）和一款 CXL 3.2 内存控制器。[^S455]计算型存储并没有成为买家会点名采购的品类，而是一组嵌入商用和定制控制器的功能。

## SSD 近数据处理研究

近期研究正设法让 SSD 侧计算不那么脆弱。2026 年 1 月的论文 Conduit 指出，SSD 支持存储内处理、在 SSD 自带 DRAM 中处理，以及闪存内处理。其编译器和运行时以指令为粒度在三者之间选择，并宣称速度为此前最佳卸载策略的 1.8 倍，能耗低 46%。[^S128]

WIO 论文在 2026 年 8 月修订时更名为 ReFlux。文章认为，由于设备处理器会因发热而降频，厂商接口又不透明，至今没有一个计算型存储平台得到广泛部署。它提出在 CXL SSD 上使用可迁移的 WebAssembly 存储执行单元（actor），使处理逻辑能随条件变化在主机与设备之间移动。修订版报告，在持续 30 分钟的写入中，其吞吐量是发生热降频硬盘的两倍以上。[^S129]两篇论文都把卸载视为需要成本模型的放置决策，更接近查询规划，而不是 SSD 采购。

## NVMe-oF、智能网卡与安全卸载

当 NVMe 设备位于网络之后，近数据引擎可以放在硬盘、存储服务器或数据处理器（DPU）中。2025 年的 sNVMe-oF 论文提出，利用支持机密计算的智能网卡（SmartNIC）加速器，保障数据的机密性、完整性和新鲜性；在合成访问模式和 AI 训练中，性能下降最低仅 2%。[^S130]

英伟达已把这一思路做成产品层级。其 CMX 平台用 BlueField-4 把 NVMe SSD 作为集群单元（pod）级键值缓存层来管理，并从主机卸载数据完整性和加密处理。[^S452]计算位于 DPU，而不在硬盘内。对买家来说，名称并不重要；对供应商来说，它决定了新增的逻辑门和 SRAM 归 SSD 控制器、DPU 还是 CXL 设备。

## CXL 近存计算

CXL 让主机以加载/存储语义访问设备内存。[^S105]被动式扩展器增加容量；主动式扩展器则可在数据经过链路之前先行压缩、过滤或选取，从而提高有效带宽。

在线压缩是首个进入产品规格的功能。Marvell 第二代 Structera X 提供速率最高 250 GB/s 的 LZ4 压缩，将于 2027 年第一季度送样。[^S434]SK 海力士在 2026 年 10 月的 OCP 峰会上演示了带嵌入式计算能力的 CXL 模组 CMM-Ax，用于长上下文服务，但未公布性能数据。[^S437]

研究论文宣称的收益更大。CXL-NDP 报告吞吐量提高 43%，最大上下文长度增加 87%，键值缓存缩小 46.9%，且没有精度损失。[^S109]2025 年一篇关于 CXL 计算型内存的论文报告，通过改善主机与设备的协同，端到端运行时间最多缩短 50.4%。[^S132]一项面向 100 万词元推理的近存处理设计把词元页选取移入 CXL 设备，宣称吞吐量最高达到 21.9 倍，每词元能耗最多降至 1/60。[^S133]2024 年的一篇论文认为，低开销的内存映射调用方式必不可少，因为缓慢的设备命令只适合粗粒度内核。[^S134]这些都是作者以自选基准做出的评估，并非产品实测。

CXL 混合内存是最接近部署的形态。ITME 在 CXL 接口后面把少量 DRAM 与 SSD 容量搭配使用，提前搬运权重和前缀缓存；评估时使用了 SK 海力士的模组和 Gen5 SSD。[^S246]其中涉及的计算不多，主要是预取和数据搬运，因此比通用内核更容易部署。

## DRAM 中的 PIM：HBM、GDDR 与 LPDDR

PIM 把算术单元放在 DRAM 存储库旁边。三星于 2021 年发布 HBM-PIM，在存储库内部加入针对 DRAM 优化的 AI 引擎。[^S048]五年过去，主要 DRAM 厂商没有一款 PIM 产品实现大批量出货。2026 年一项使用三星 Aquabolt-XL 的研究报告，处理矩阵分块时，单个 HBM 伪通道最高达到 14.9 GFLOP/s。这说明技术可行，也说明存储库级引擎离取代 GPU 还很远。[^S135]

商业化努力已转向 LPDDR，这里功耗最受关注，出货量也大。在 2026 年 8 月的 Hot Chips 上，三星在同一款边缘加速器上比较了 LPDDR5X-PIM 与普通 LPDDR5X：

| 指标 | LPDDR5X | LPDDR5X-PIM | 变化 |
|---|---|---|---|
| 测试负载耗时 | 12.3 s | 5.4 s | 速度为 2.28 倍 |
| 输出速率（词元/秒） | 27.0 | 81.3 | 3.01 倍 |

来源：TrendForce 援引 ZDNet Korea 对三星演讲的报道。[^S451]一种地址对齐模式让该器件可与现有内存控制器配合使用。三星的 GAIA 芯片采用自家 4 nm 工艺，据报道正由联想和惠普验证；如果出货，将是 PIM 的首次商业应用。[^S451]

SK 海力士围绕 GDDR6-AiM 打造的 AiMX 卡，到 2026 年仍被称为原型。[^S451]LPDDR6-PIM 的影响更大，因为有了 JEDEC 标准，客户便可从多家供应商采购支持相同命令的产品。单一供应商接口与不成熟的软件一样，都是推广的障碍。

所有 PIM 的共同制约是可编程性。存储阵列擅长提供带宽和局部并行，但归约、同步和控制流会把工作拉回主机。PIM 适合矩阵向量、逐元素、嵌入和注意力内核，不太适合需要高精度和频繁归约的训练任务。

HBM 基底裸片是一条相关路线。它是位于 DRAM 堆叠下方的逻辑裸片，把任务移到这里不必改动 DRAM。SK 海力士 HBM4E 采用 12 nm 基底裸片；英伟达的 NVHBM 则把自家内存控制器放进基底裸片，并宣称可释放最多 25% 的加速器面积，使 HBM 功耗降低 15%，但未经第三方验证。[^S282][^S298]迄今移过去的是控制功能，不是算术运算。尽管如此，它为日后的计算功能确立了商业模式：客户定义逻辑，存储厂商供应堆叠。

## 以 SRAM 为主的推理芯片

第二条路线是对最热的数据完全不用 DRAM。2025 年 12 月，英伟达以非独占方式获得 Groq 技术授权，并聘用其领导团队，据报道交易价值最高达 200 亿美元。[^S431]由此诞生的 Groq 3 LPX 机架连接 256 颗处理器，每颗带 500 MB SRAM，带宽 150 TB/s。[^S450]按英伟达的设计，Rubin GPU 用 HBM 执行全上下文注意力计算，LPX 则负责每个解码步骤中对延迟敏感的前馈层。[^S450]Nebius 是首家采用的云厂商。[^S449]

Cerebras 在晶圆级尺度上采用同样的原理。该公司 2026 年第三季度核心营收为 2.31 亿美元，增长 70%，剩余履约义务（RPO）为 261 亿美元，2026 年已与 AWS、甲骨文和微软签约。在内存短缺时期，管理层把不使用 HBM 当作供应优势来宣传。[^S456]

容量是其局限。整个 LPX 机架只有 128 GB SRAM，还不及四个 36 GB HBM4 堆叠。[^S450][^S454]SRAM 单元面积约为 DRAM 单元的十倍，容量到 GB 级时漏电功耗可达数十瓦。[^S453]因此，以 SRAM 为主的系统要么把模型分散到许多芯片上，要么只存放模型的一部分。它们改变的是低延迟市场每词元所需的 HBM 数量，并不能免去对大容量 DRAM 层的需求。

## 在逻辑芯片上堆叠 DRAM

垂直堆叠试图兼得 DRAM 的密度与接近 SRAM 的带宽。

| 设计 | 结构 | 宣称的优势 | 状态 |
|---|---|---|---|
| d-Matrix Raptor | 台积电 N4 逻辑芯片置于定制 DRAM 之上，36 µm 面对面键合，每卡 32 GB | 约 100 TB/s；垂直连接 0.37 pJ/bit | 在 Hot Chips 2026 上介绍，未展示运行；会上未给出量产日期[^S453] |
| 高通 HBC | LPDDR 堆叠在计算裸片上 | 每瓦带宽为 HBM4 的 5 倍以上，由高通测得 | 首批芯片已验证；AI250 于 2027 年上半年送样[^S457] |
| 美光 vEIM | 面向边缘设备，LPDDR 堆叠在逻辑芯片上 | 2 TB/s，低于 1 pJ/bit | 目标 2028 年[^S454] |
| 美光 vHBM | DRAM 堆叠置于处理器之上 | 带宽高于 HBM，功耗更低 | 目标 2028 年[^S454][^S271] |

带宽和能效数据均为厂商宣称值，散热则是共同难题。d-Matrix 表示，DRAM 的数据保持时间在 85°C 时为 32 ms，到 105°C 时降至 4 ms，刷新次数因而增至八倍。该公司把堆叠限制为单层 DRAM，功率密度不超过 0.5 W/mm²，以便液冷能把内存温度控制在 100°C 以下。[^S453]出于同样的散热原因，法国巴黎银行分析师预计 vHBM 会与常规 HBM 搭配使用。[^S454]

这些设计从两方面影响存储厂商。其一，价值从标准 HBM 立方体转移到联合设计的产品，客户或代工厂拥有更多逻辑部分。其二，稀缺的 DRAM 种类随之改变。HBC 使用 LPDDR5X 裸片，可能不需要 CoWoS 级封装；美光则预计，vHBM 的每位元晶圆消耗将继续上升，高于它对 HBM5 的预测，即相对标准 DRAM 超过五比一。[^S457][^S271]

## 市场结构

四个层次的风险各不相同。

1. **固定功能卸载**，位于 SSD 控制器、DPU 和 CXL 扩展器中，包括压缩、加密、校验和与纠删码。它已商业化，以容量、耐久性和瓦数衡量。
2. **以 SRAM 为主的加速器。** 已商业化且在增长，但集中于少数供应商和客户。
3. **逻辑芯片上堆叠内存。** 对 DRAM 厂商最具战略意义，但 2027 年之前没有批量验证。
4. **可编程近数据平台与 DRAM PIM。** 它们需要标准、编译器和第二供应来源。

对半导体设备而言，计算型存储不会带来新的晶圆品类，只是增加控制器的逻辑面积、SRAM 和验证工作。逻辑芯片上堆叠内存则会影响设备需求，因为它需要混合键合或细间距键合、硅通孔（TSV）加工，以及传统 HBM 流程之外的已知良品裸片测试。

## 采用障碍

**软件透明性**居首。除非故障语义已成常规，企业不愿把应用逻辑移入存储或内存。因此，可逆卸载和对程序员透明的框架在研究中反复出现。[^S128][^S129]

**散热余量**其次。SSD 在持续写入时已接近功率上限。在 DRAM 中，计算与刷新和数据保持相互争夺余量，Raptor 在 105°C 下的数据就是例证。[^S453]

**标准化**第三。买家要求跨设备可移植、安全隔离和可观测性。NVMe 或 CXL 设备内的压缩符合要求，因为接口仍是标准的。PIM 要等到 LPDDR6-PIM 正式发布并有一家以上供应商支持，才能过这一关。

## 适用的工作负载

最适合的工作负载数据缩减率高、内核可预测、同步需求少。压缩适合，因为每个字节本来就要经过控制器。加密、身份验证和元数据检查适合，因为它们就在 I/O 路径上。谓词简单、数据集庞大时，扫描过滤也适合。

最不适合的工作负载控制流分支多、工作集小，或与主机交互频繁。如果主机必须为每个小对象调用一次内核，命令开销就会占主导。在硬盘内执行完整 SQL 很难，因为查询计划、事务和隔离都是系统层面的问题。

大语言模型（LLM）推理是另一种情形：内核简单，数据量极大。键值缓存管理、词元页选取和低精度权重搬运可能占据长上下文服务的主要开销。[^S109][^S133]衡量价值的指标是有效上下文长度、GPU 空闲时间和每词元能耗，而不是 SSD 的 IOPS。向量搜索也是候选，前提是卸载不降低召回率。

## 买家尽职调查清单

1. 实际运行时间中，有多大比例用于数据搬运而非计算？
2. 其中有多少搬运可以在到达 PCIe、CXL、以太网或 HBM 接口之前消除？
3. 设备返回的结果是否完全一致，还是近似结果？
4. 存储器或存储设备执行代码时出现故障，由谁排查？
5. 设备缺失、降频或升级时，应用是否仍能运行？
6. 对于堆叠 DRAM，在最高结温下，数据保持、刷新和修复的假设是什么？
7. 内存裸片和编程接口是否有第二供应来源？

压缩 SSD 可以干脆地回答这些问题。键值缓存加速器必须在模型服务层作答。可编程平台还要说明内核加载、沙箱隔离、可观测性和机队部署。加速器越通用，运维负担越重。

## 展望

计算型存储不太可能广泛取代普通 NVMe SSD。压缩、完整性校验和安全卸载会成为控制器和 DPU 的普通功能。CXL 近存计算将首先出现在能够掌控软件放置的超大规模云厂商。LPDDR-PIM 将于 2027 年在 AI PC 上迎来首次真正的产品考验。

2026 年年中以来的变化发生在加速器一侧。推理芯片厂商如今把内存放置视为主要设计变量，以 SRAM 为主的芯片已经投产，堆叠 DRAM 排在 2027–2028 年。近数据计算仍是放置决策，而不是一种存储器类型；实际问题是，在哪里执行能以最低成本得到正确结果。堆叠 DRAM 让答案和利润更多地向逻辑裸片的拥有者倾斜。

## 来源

[^S036]: SK hynix reveals DRAM development roadmap through 2031, Tom's Hardware, published 2025-11-01, https://www.tomshardware.com/pc-components/dram/sk-hynix-reveals-dram-development-roadmap-through-2031-ddr6-gddr8-lpddr6-and-3d-dram-incoming
[^S105]: Compute Express Link overview, Wikipedia, Crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/Compute_Express_Link
[^S109]: Amplifying Effective CXL Memory Bandwidth for LLM Inference via Transparent Near-Data Processing, arXiv, published 2025-09-03, https://arxiv.org/abs/2509.03377
[^S125]: ScaleFlux CSD 5320 compression SSD review summary, TechRadar, published 2025-09-21, https://www.techradar.com/pro/like-nothing-else-out-there-scaleflux-extraordinary-ssd-compresses-datasets-on-the-fly-and-delivers-equally-extraordinary-performance-says-review
[^S126]: Samsung and AMD SmartSSD computational storage retrospective, TechRadar, published 2025-09-16, https://www.techradar.com/pro/samsung-and-amd-made-a-revolutionary-ssd-together-then-it-was-left-to-wither-in-the-shadows-and-nobody-knows-exactly-why
[^S127]: Revisiting Computational Storage for Data Integrity and Security, arXiv, published 2025-04-12, https://arxiv.org/abs/2504.15293
[^S128]: Conduit: Programmer-Transparent Near-Data Processing Using Multiple Compute-Capable Resources in Solid State Drives, arXiv, published 2026-01-24, https://arxiv.org/abs/2601.17633
[^S129]: WIO: Upload-Enabled Computational Storage on CXL SSDs, arXiv, published 2026-04-02, https://arxiv.org/abs/2604.02442
[^S130]: sNVMe-oF: Secure and Efficient Disaggregated Storage, arXiv, published 2025-10-21, https://arxiv.org/abs/2510.18756
[^S048]: High Bandwidth Memory overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/High_Bandwidth_Memory
[^S132]: Offloading to CXL-based Computational Memory, arXiv, published 2025-12-04, https://arxiv.org/abs/2512.04449
[^S133]: Scalable Processing-Near-Memory for 1M-Token LLM Inference, arXiv, published 2025-10-31, https://arxiv.org/abs/2511.00321
[^S134]: Low-overhead General-purpose Near-Data Processing in CXL Memory Expanders, arXiv, published 2024-04-30, https://arxiv.org/abs/2404.19381
[^S135]: AME-PIM: Can Memory be Your Next Tensor Accelerator?, arXiv, published 2026-04-30, https://arxiv.org/abs/2604.27808
[^S246]: ITME: Inference Tiered Memory Expansion with Disaggregated CXL-Hybrid Memories, arXiv, published 2026-06-10, https://arxiv.org/abs/2606.12556
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S431]: Nvidia licenses Groq's inferencing chip tech and hires its leaders, Network World, published 2025-12-30, https://www.networkworld.com/article/4112131/nvidia-licenses-groqs-inferencing-chip-tech-and-hires-its-leaders.html
[^S434]: Marvell Unveils Second-generation Structera X CXL 3.2 Memory Expanders, Marvell Technology, published 2026-10-12, https://www.marvell.com/company/newsroom/marvell-structera-x-cxl-3-2-memory-expanders-ai-inference.html
[^S437]: SK hynix Presents Its Next-Generation AI Infrastructure Vision at OCP Global Summit 2026, SK hynix Newsroom, published 2026-10-16, https://news.skhynix.com/en/ocp-global-summit-2026/
[^S449]: NVIDIA Advances Vera Rubin Inference With New LPX and CPX Platforms, NVIDIA Blog, published 2026-08-24, https://blogs.nvidia.com/blog/vera-rubin-lpx-spectrum-x-nvlink-fusion/
[^S450]: Inside NVIDIA Groq 3 LPX: The Low-Latency Inference Accelerator for the NVIDIA Vera Rubin Platform, NVIDIA Technical Blog, published 2026-03-16, https://developer.nvidia.com/blog/inside-nvidia-groq-3-lpx-the-low-latency-inference-accelerator-for-the-nvidia-vera-rubin-platform/
[^S451]: Samsung's 4nm GAIA Could Mark First PIM Commercialization in AI PCs, TrendForce, published 2026-08-26, https://www.trendforce.com/news/2026/08/26/news-samsungs-4nm-gaia-could-mark-first-pim-commercialization-in-ai-pcs-mass-production-as-early-as-2027/
[^S452]: NVIDIA CMX Context Memory Storage Platform product page, NVIDIA, accessed 2026-12-29, no stable page publish date listed, https://www.nvidia.com/en-us/data-center/ai-storage/cmx/
[^S453]: d-Matrix Raptor 3D-DRAM Accelerator for Generative Inference at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/d-matrix-raptor-3d-dram-accelerator-for-generative-inference-at-hot-chips-2026/
[^S454]: Micron skipping planned NAND generation (covers the October 2026 vHBM and vEIM roadmap), Blocks and Files, published 2026-10-22, https://www.blocksandfiles.com/flash/2026/10/22/micron-skipping-planned-nand-generation/5304729
[^S455]: ScaleFlux Moves from Computational Storage to a Silicon Platform for the AI Data Pipeline, Security Storage und Channel Germany, published 2026-10-14, https://security-storage-und-channel-germany.de/language/en/scaleflux-moves-from-computational-storage-to-a-silicon-platform-for-the-ai-data-pipeline/
[^S456]: Cerebras (CBRS) Q3 2026 Earnings Call Transcript, The Motley Fool via Yahoo Finance, published 2026-11-13, https://finance.yahoo.com/markets/stocks/articles/cerebras-cbrs-q3-2026-earnings-150350547.html
[^S457]: Qualcomm Completes HBC Validation, Claims 5x+ HBM4 Bandwidth Efficiency; AI250 Sampling in 1H27, TrendForce, published 2026-11-04, https://www.trendforce.com/news/2026/11/04/news-qualcomm-completes-hbc-validation-claims-5x-hbm4-bandwidth-efficiency-ai250-sampling-in-1h27
