# HBF 标准化：OCP、闪迪、SK 海力士、BiCS，以及通往 AI 推理硬件之路

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../04-hbf-emerging-tech/02-hbf-standardization.md)

## 核心要点

- 标准已经存在。开放计算项目（OCP）的高带宽闪存（HBF）架构规范 v0.7 于 2026 年 8 月 3 日至 4 日发布，距工作组启动约六个月。闪迪与 SK 海力士是主要撰写方，Google 与 Tenstorrent 是联盟成员。[^S400][^S401]
- 这是一份 1.0 之前的文件。它固定了 UCIe 主机链路、三个速率等级和访问规则，但 NAND 感测时间、编程时间和 ECC 由厂商自行决定。增加功能的修订版预计在 2027 年 1 月发布。[^S406][^S405]
- 芯片进度落后于规范。闪迪首款 HBF 存储裸片在截至 2026 年 10 月 2 日的季度流片，产品样品预计在 2027 日历年推出。2025 年的计划是 2026 年下半年送样，2027 年初推出首批推理硬件。[^S402][^S099]
- SK 海力士称，选择 OCP 而非 JEDEC 是为了速度。另有约 25 家公司提供意见，Meta 是其中之一。[^S405]
- 最大的缺口在买方。规范发布时，英伟达（NVIDIA）、AMD、博通和英特尔均未表示兴趣，SK 海力士也称客户不愿改动 GPU。[^S410][^S405]
- 三星正在开发自己的变体 zNAND-O，面向 2028 年的端侧 AI，因此市场最终可能出现不止一种闪存堆叠接口规格。[^S408]

标准化使 HBF 从高速 NAND 的概念，变成加速器厂商、超大规模云厂商和存储供应商可以据此开展设计的规范。2026 年 8 月之前，问题在于能否出现一份共同规范。这个问题已有答案。现在的未决问题是：这份文件是否完整到足以造出可互操作的产品，是否有第二家供应商跟随闪迪推出芯片，以及是否有主要加速器为它预留空间。技术本身的介绍见 [01-hbf-overview.md](01-hbf-overview.md)。

```mermaid
timeline
    title HBF 标准化与芯片时间线
    2025-07 : 闪迪成立技术顾问委员会，成员包括 David Patterson 与 Raja Koduri
    2025-08 : 闪迪与 SK 海力士签署 HBF 标准化谅解备忘录 : 目标 2026 年下半年送样
    2026-02 : OCP 工作组与联盟启动
    2026-08 : OCP v0.7 规范发布 : Google 与 Tenstorrent 列为成员 : 闪迪披露首次流片
    2026-10 : 闪迪确认正在制造，2027 日历年送样
    2027-01 : 计划发布后续规范
    2027 : 闪迪产品样品目标时间
    2028 : 券商报告预计量产 : 三星 zNAND-O 目标时间
    2030 : 发起方预计需求起量
```

## 哪些内容必须标准化

HBF 不能照搬 NVMe 或 HBM。NVMe 假定设备是带有队列、命名空间和转换层的硬盘。HBM 假定介质是纳秒级访问的 DRAM，且内存控制器位于加速器内部。HBF 需要一种设备模型，既能提供高读取带宽，又不假装 NAND 具有 DRAM 的延迟。其中有五个层面最为关键。

**物理与电气接口。** v0.7 的答案是 UCIe，即开放的芯粒互连。每个堆叠最多有 16 个独立通道，每个通道是一个 64 线 UCIe 模块。每线速率为 8、16 或 32 GT/s 时，每通道可用带宽分别为 48、96 或 192 GB/s，由此得到每堆叠约 0.4、1.5 和 3.0 TB/s 三个等级。[^S406]上面两个等级对应 16 个通道；按计算，0.4 TB/s 的入门等级对应 8 个通道。

**逻辑访问模型。** v0.7 对此也给出了答案。HBF 是用 AXI 协议寻址的非一致性内存设备，不是块存储设备。读取最小可为 64 字节。写入必须为 4 KiB，在 NAND 块内顺序进行，编程完成后才确认。没有闪存转换层。[^S406]

**可靠性与可维护性。** 规范包含针对裸片堆叠的可靠性与封装指南。[^S400]它把 ECC、坏块处理和命令调度放在基底裸片中，并向主机开放平均磨损数据。[^S407]

**软件约定。** 随规范一同发布的还有读写操作的软件指南。[^S400]它说明如何使用设备，但没有为操作系统和推理框架提供一种通用方法，用来决定哪些数据应当放在其中。

**管理与合规。** 工作组的范围涵盖遥测、固件接口，以及互操作性和合规性测试方法。[^S401]两家公司对 v0.7 的概述并未把这些列入内容。[^S400]而云运营商能否把 HBF 作为机队来运行，正取决于这些内容。

### 一个名称，三个等级

三个等级之间的差异，足以把它们视为不同产品。等级 1 的堆叠约为 0.4 TB/s，大致相当于十四块 PCIe 6.0 SSD 的带宽，每块按 28 GB/s 计。[^S416]等级 3 的堆叠为 3.0 TB/s，超过标准 HBM4 堆叠的 2 TB/s。[^S410]Tom's Hardware 认为，区间如此之宽，表明这是一份跨多代产品的路线图。[^S410]因此，买家应当询问供应商首先送样的是哪个等级。闪迪尚未公开说明其首款裸片瞄准哪个等级。

## 闪迪与 SK 海力士：从谅解备忘录到规范发布

起点是 2025 年 8 月，闪迪与 SK 海力士签署谅解备忘录。当时对 HBF 的描述是：采用类似 HBM 封装的 NAND，成本相近，容量为 HBM 的 8 至 16 倍。闪迪的原型采用 BiCS NAND 与 CMOS 键合阵列（CBA）晶圆键合技术，并在 FMS 2025 上获得“最具创新技术”奖。[^S099]

2026 年 2 月，两家公司成立联盟，并把这项工作放在 OCP 之下。当时没有给出正式发布日期，需求预计在 2030 年前后起量。[^S098]

六个月后，即 2026 年 8 月，首个规范发布。SK 海力士称，规范涵盖 8 层和 16 层堆叠最高 512GB 的容量、三个带宽等级、连接与电气特性、可靠性与封装准则，以及软件输入输出准则。[^S284]闪迪表示，两家公司提前发布，是为了让 HBF 成为 AI 存储领域的事实标准。[^S400]

这一供应商组合有其道理。闪迪提供 NAND、控制器，以及与铠侠共用的 CBA 键合工艺。SK 海力士提供硅通孔（TSV）堆叠、先进封装，以及 HBM 领域最紧密的客户关系。SK 海力士也有理由保持谨慎，因为 HBF 可能替代部分 HBM 容量，而该公司的 HBM 业务规模要大得多。其公开表述是，HBF 在分层产品组合中与 HBM 互补。[^S284]

## 技术顾问委员会

在任何规范出现之前，闪迪的技术顾问委员会就为这项工作提供了架构层面的公信力。2025 年 7 月的报道称，委员会由 David Patterson 牵头，Raja Koduri 带来 GPU 经验。[^S102]另一篇报道提到一种概念：用 TSV 把 NAND 裸片连接到逻辑裸片，使一张 AI 卡的内存达到最高 4TB。[^S103]一张配备八个 512GB 堆叠的卡即可达到这一数字，因此已发布的规范与早期设想相符。但这一说法仍是概念，尚非产品。

## BiCS9、CBA 与 NAND 技术背景

HBF 依赖 NAND 工艺与键合技术。CBA 把逻辑晶圆与存储单元晶圆分别制造，再键合在一起。闪迪在投资者日上介绍了建立在此基础上的“二维微缩策略”：其 BiCS9 QLC 产品把成熟的 BiCS8 阵列与 BiCS10 的 CMOS 晶圆相配。[^S427]专用 HBF 裸片需要的正是这种模块化能力，因为它的价值在于能够并行感测大量阵列的外围电路。

本章所用资料未披露首款 HBF 裸片采用的节点。2025 年，闪迪没有确认原型是否采用与铠侠共同开发的同一代工艺。[^S099]2025 年 7 月的 BiCS9 样品把 112 层结构与 CBA 及 4.8 Gb/s 接口相结合，这显示了平台的方向，但并未说明 HBF 的具体配方。[^S005]

HBF 的制造与 HBM 只有部分重合。TSV 形成、减薄、堆叠和基底裸片逻辑可以沿用。存储裸片本身则不能：它的 TSV 必须穿过数百层 NAND 薄膜，而不是一颗薄 DRAM 裸片。堆叠良率将是核心成本变量，但在本章所用资料中，没有供应商给出量化数据。

## 开放计算项目的作用

OCP 是这项标准的管理机构，这一选择从三个方面影响了标准。

第一是速度。SK 海力士的 Lee Seung-pil 表示，之所以选择 OCP 而非 JEDEC，是因为它推进更快。[^S405]HBM 各代标准都通过 JEDEC 制定，主要 DRAM 厂商全部参与。HBF 规范则由两家供应商撰写，两家用户企业协助验证。

第二是开放性。文件向全行业提供，企业不加入联盟也可以设计基底裸片或加速器接口。[^S284]

第三是范围。工作组与 OCP 的存储、可组合内存、开放芯粒和 AI 系统项目相互协调。[^S401]厂商的 NAND 工艺、裸片设计、定价和路线图不在范围之内。[^S401]因此，合规产品的性能由供应商决定。

代价是分量不足。JEDEC 标准意味着相互竞争的存储厂商都会据此生产。由两家供应商撰写的 OCP 规范，目前还不具备这种意义。三星、铠侠和美光都不在公布的成员名单中。[^S400]

## 标准清单

| 标准层面 | v0.7 的状态 | 仍待解决 |
|---|---|---|
| 堆叠与容量 | 已确定：8 层和 16 层，最高 512GB[^S284] | 哪种容量和层数先送样 |
| 主机接口 | 已确定：以 UCIe 承载 AXI，最多 16 个通道，三个等级[^S406] | 不同 PHY 与基底裸片厂商之间的互操作测试 |
| 访问语义 | 已确定：非一致性，按通道线性寻址，4 KiB 顺序写入[^S406] | 框架和操作系统如何提供访问方式 |
| 介质时序 | 未规定：感测、编程和擦除时间由厂商决定[^S406] | 峰值带宽之外的产品比较方法 |
| 可靠性 | 部分确定：封装与可靠性指南；ECC 位于基底裸片[^S400][^S407] | 加速器温度下的数据保持；失效与备用通道策略 |
| 管理遥测 | 属于工作组范围[^S401] | 强制性健康计数器、固件更新、故障预测数据 |
| 安全 | 本章所用公开概述未提及 | 加密、安全擦除、认证、租户隔离 |
| 基准测试与合规 | 测试方法在范围之内[^S401] | 包含后台写入和散热限制的通用负载套件 |

介质时序的缺口影响最大。2026 年 12 月的一套模拟器复现了规范的峰值带宽，误差在 0.32% 以内，随后显示性能在少量写入下就会崩溃：写入仅占流量的 0.3% 时，p99 读取延迟升至 15 倍。[^S406]两款产品可以标示同一等级，实际使用中的表现却大不相同。

## 相关方图谱

**NAND 供应商。** 从已披露的芯片进度看，闪迪走在最前面。SK 海力士共同主导规范。三星的 zNAND-O 与 HBF 一样采用 TSV 和 UCIe，但三星称其用途是在端侧应用中把大模型放在 NPU 旁边，规划 4 层和 8 层版本，目标时间为 2028 年。[^S408]铠侠欧洲 SSD 业务负责人在 2026 年 3 月表示，HBF 正在研究中，最多可堆叠 32 颗裸片，英伟达正主导与供应商的互连讨论，成本则令人担忧。[^S409]铠侠与闪迪共用晶圆厂和芯片，因此只要铠侠愿意，就可以很快跟进。

**加速器厂商。** 这一群体最具决定性，公开信息却最少。规范发布时，AMD、博通、英特尔、英伟达、美满电子（Marvell）、美光和高通均未表示有意加入联盟。[^S410]Google 之所以重要，是因为它自行设计加速器，并协助验证了规范。Tenstorrent 则为联盟带来了一家商用芯片设计公司。[^S400]

**超大规模云厂商。** 工作负载掌握在它们手中，数据搬运的成本也由它们承担。但它们也有替代方案。英伟达的 CMX 闪存层和 Meta 的 CXL 内存再利用，都不需要新封装即可部署。[^S413][^S412]

**软件与 IP 厂商。** UCIe 控制器、基底裸片逻辑和运行时库，都是不需要 NAND 晶圆厂的商业机会。SK 海力士称，控制器与软件生态是这项工作中最重要的部分。[^S405]

```mermaid
flowchart TB
    OCP["OCP HBF 工作组"] --> Spec["v0.7 规范<br/>后续版本预计 2027 年 1 月"]
    SNDK["闪迪<br/>首款裸片已流片"] --> OCP
    HYNIX["SK 海力士<br/>共同撰写，HBM 封装"] --> OCP
    GOOG["Google、Tenstorrent<br/>成员，参与验证"] --> OCP
    INPUT["约 25 家公司，含 Meta<br/>仅提供意见"] -.-> OCP
    Spec --> PKG["封装内 HBF<br/>需重新设计加速器"]
    Spec --> LINK["链路连接 HBF<br/>独立高速连接"]
    Spec --> CARD["加速卡<br/>HBF 搭配 NPU"]
    SEC["三星 zNAND-O<br/>端侧，目标 2028 年"] -. "类似的 TSV 加 UCIe 方案" .-> PKG
    KIOXIA["铠侠<br/>研究中"] -.-> PKG
```

## 集成形态

规范描述的是堆叠，不是完整系统，因此可以采用多种物理布局。

**封装内形态**把 HBF 放在中介层上、紧邻处理器，可以发挥该等级的全部带宽。它也要求芯片厂商增加 UCIe 端口、预留封装面积，并处理闪存产生的热量。客户不愿为此改动 GPU。[^S405]

**链路连接形态**通过独立的高速网络连接 HBF。SK 海力士正在研究这一形态，因为它可以保留现有系统设计。[^S405]它牺牲了部分数据局部性，而且必须证明自己相对 PCIe SSD 和 pod 级闪存的优势足够大，才值得引入新器件。

**板卡形态**把 HBF 与加速器一起放在扩展卡上，同样处于研究阶段。[^S405]它适合较小的系统。SK 海力士 12 月公布的目标是一台配备两个 HBF 堆叠、640GB 内存、带宽 3.2 TB/s 的工作站；作为对比，英伟达 DGX Spark 为 128GB 和 273 GB/s。[^S405]

铠侠早前的原型是一款 5TB PCIe 6.0 模组，带宽 64 GB/s，属于另一类产品。[^S047]它表明市场需要高速闪存模组，但没有采用 OCP 接口，不应算作 HBF 的实现。

这些形态的商业模式各不相同。封装内 HBF 会像 HBM 一样销售，需要多年的协同设计与认证。板卡和链路连接模组则会像加速器或硬盘一样销售，可以更早到达客户手中。

## 送样与量产时间表

| 里程碑 | 2025 年计划 | 2026 年 12 月 28 日状态 |
|---|---|---|
| 标准 | 闪迪与 SK 海力士共同制定[^S099] | v0.7 于 2026 年 8 月发布；后续版本预计 2027 年 1 月[^S401][^S405] |
| 首批存储样品 | 2026 年下半年[^S099] | 裸片已流片并在制造；产品样品在 2027 日历年[^S402] |
| 首批推理硬件 | 2027 年初[^S099] | 本章所用资料中未见系统发布 |
| 量产 | 未说明 | 瑞穗与高盛报告称 2028 年；闪迪未确认[^S403] |
| 规模需求 | 2030 年前后[^S098] | 没有变化；未计入闪迪 2028 至 2030 财年模型[^S402] |

流片时间需要仔细辨别。闪迪在 2026 年 10 月 29 日的说法是，流片发生在其第一财季，即 7 月初至 10 月 2 日，目前正在制造。[^S402]而在 8 月 13 日的投资者日上，流片就已披露。[^S403]10 月是作出这一表述的月份，并非流片的月份。闪迪还表示，生产一片晶圆约需 120 天，因此首批芯片及其特性测试要延续到 2027 年。[^S402]

“样品”一词同样需要辨别。2025 年 8 月的计划承诺的是 HBF 存储器样品。2026 年 10 月的措辞是“我们首批基于 HBF 的产品的样品”。[^S402]2027 年拿到样品的客户，仍须完成特性测试、改动封装或电路板、对器件进行认证并编写软件。还有四道关口：达到所标等级的可用芯片、配有合规测试的稳定规范、公开点名的导入设计，以及具备遥测功能和第二供应来源的量产。券商预期的 2028 年量产，只有对在样品到位前就启动设计的客户才合理。

SK 海力士尚未公布 HBF 的时间。该公司在 8 月给出了 375 层企业级 SSD 的时间，即 2027 年初，却没有为 HBF 给出相应时间。[^S284]

## 标准化风险

**过度宣传与 HBM 等同。** 最高等级的带宽超过标准 HBM4，容易引发错误比较。两者的延迟相差约两个数量级，HBF 的写入也很慢。[^S407]准确的定位是“HBM 的补充”。

**两家撰写，一家流片。** 只有单一芯片来源的规范，不过是一款文档齐全的产品。对第二供应来源的信心，取决于 SK 海力士的产品，或者第三家 NAND 厂商采用该接口。

**接口分化。** 三星的 zNAND-O 同样采用 TSV 和 UCIe，但用途不同，铠侠则尚未决定。[^S408][^S409]如果各家都采用自己的命令集，基底裸片和软件的复用就会受损。

**首个负载选错。** 一项独立研究得出结论：在键值缓存（KV cache）池中用 HBF 直接替换 SSD，会使延迟升至 2 至 5.5 倍，并缩短闪存寿命。[^S407]如果早期客户以这种方式测试 HBF，这项标准就可能因最不利的用例而遭到否定。

**竞争层级先行成熟。** 英伟达的合作伙伴预计从 2026 年下半年起提供 CMX 类存储，PCIe 6.0 SSD 也已量产。[^S414][^S416]两者都使 HBF 的增量价值更难证明。

**NAND 周期。** TrendForce 预计 NAND 合约价从 2027 年第一季度起下跌。[^S419]价格下跌会降低 HBF 的制造成本，但也会使普通 SSD 容量更便宜，并减少供应商可用于新形态的现金。

## 对存储层级的影响

如果 HBF 成功，高端推理系统的封装内将增加一个容量约为 HBM 十倍的层级。可能的分工是：权重和专家放在 HBF，活跃状态放在 HBM，换出的上下文放在 pod 级闪存池，其余数据放在 SSD 和机械硬盘。届时，NAND 供应商会把一部分产出作为协同设计的内存部件销售，而不再以硬盘形式销售。

如果 HBF 停滞，需求并不会消失，而是转向高 IOPS SSD、上下文内存存储、CXL 扩展和更大的 HBM 堆叠。NAND 供应商的出货量仍会增加，但价值流向硬盘和控制器，封装厂商的收益则较少。因此，AI 存储的投资逻辑不应建立在 HBF 之上。更近期的层级见 [04-ai-storage-kv-cache-essd.md](04-ai-storage-kv-cache-essd.md)。

就半导体设备而言，封装内 HBF 放量会为 NAND 晶圆增加 TSV、减薄、键合和测试需求，而目前 NAND 晶圆很少用到这些步骤。如果最终只以硬盘形式存在，NAND 支出仍将集中在层数微缩和晶圆键合上。

## 关注事项

- **2027 年 1 月的规范。** 关注版本号是否达到 1.0、是否公布介质时序分级、合规测试和新成员。
- **闪迪样品。** 关注等级、堆叠层数、NAND 代际和实测功耗。如果到 2027 年年中仍无消息，则意味着送样会推迟到 2028 年。
- **第二家供应商。** SK 海力士流片，或铠侠、三星采用 OCP 接口。
- **加速器承诺。** Google 最有可能率先公开采用，因为它已是联盟成员。英伟达无论作出何种表态，都会重置市场预期。
- **独立测量。** 封装温度下、带写入负载时的持续带宽和 p99 延迟。
- **业绩指引。** 闪迪把 HBF 计入长期模型将是最明确的商业信号，因为管理层表示，随着采用情况和制造成熟度逐步明朗，会给出更多细节。[^S402]

决定性事件仍然是：一套公开点名、搭载 HBF 的推理系统，以及公开发布的负载测试结果。截至 2026 年 12 月下旬，业界已经有了文件，还在等待产品。

## 来源

[^S005]: Kioxia and SanDisk start shipping BiCS9 3D NAND samples, Tom's Hardware, published 2025-07-27, https://www.tomshardware.com/pc-components/storage/kioxia-and-sandisk-start-shipping-bics9-3d-nand-samples-hybrid-design-combining-112-layer-bics5-with-modern-cba-and-ddr6-0-interface-for-higher-performance-and-cost-efficiency
[^S047]: Kioxia's new 5TB, 64 GB/s flash module puts NAND toward the memory bus for AI GPUs, Tom's Hardware, published 2025-08-23, https://www.tomshardware.com/pc-components/gpus/kioxias-new-5tb-64-gb-s-flash-module-puts-nand-toward-the-memory-bus-for-ai-gpus-hbf-prototype-adopts-familiar-ssd-form-factor
[^S098]: SK hynix and SanDisk announce High Bandwidth Flash standard for inference AI servers, Tom's Hardware, published 2026-02, exact day not captured in accessed search result, https://www.tomshardware.com/pc-components/ssds/sk-hynix-and-sandisk-announce-new-high-bandwidth-flash-speedy-hbf-standard-is-targeted-at-inference-ai-servers
[^S099]: SanDisk and SK hynix to standardize High Bandwidth Flash memory, Tom's Hardware, published 2025-08-07, https://www.tomshardware.com/tech-industry/sandisk-and-sk-hynix-join-forces-to-standardize-high-bandwidth-flash-memory-a-nand-based-alternative-to-hbm-for-ai-gpus-move-could-enable-8-16x-higher-capacity-compared-to-dram
[^S102]: SanDisk adds David Patterson and Raja Koduri to HBF Technical Advisory Board, TechRadar, published 2025-07, exact day not captured in accessed search result, https://www.techradar.com/pro/sandisk-high-bandwidth-flash-gets-serious-as-david-patterson-and-raja-koduri-join-technical-advisory-board
[^S103]: Ex-Intel and AMD chief architect Raja Koduri joins SanDisk to standardize HBF, Tom's Hardware, published 2025-07-25, https://www.tomshardware.com/tech-industry/artificial-intelligence/ex-intel-and-amd-chief-architect-raja-koduri-joins-sandisk-to-standardize-potentially-massive-4tb-of-vram-on-ai-cards
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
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
[^S412]: The CXL state of play in 2026, Tom's Hardware, published 2026-12-15, https://www.tomshardware.com/pc-components/dram/the-cxl-state-of-play-in-2026-ddr4-returns-to-servers-no-certified-switches-yet-and-memory-pooling-limited-to-one-confirmed-deployment
[^S413]: Introducing NVIDIA BlueField-4-Powered CMX Context Memory Storage Platform for the Next Frontier of AI, NVIDIA Technical Blog, published 2026-03-16, https://developer.nvidia.com/blog/introducing-nvidia-bluefield-4-powered-inference-context-memory-storage-platform-for-the-next-frontier-of-ai/
[^S414]: NVIDIA Launches BlueField-4 STX Storage Architecture With Broad Industry Adoption, NVIDIA Newsroom, published 2026-03-16, https://nvidianews.nvidia.com/news/nvidia-launches-bluefield-4-stx-storage-architecture-with-broad-industry-adoption
[^S416]: Enterprise SSD roadmaps examined: 245TB drives shipping now, 512TB dated for 2027, and the race to 100 million IOPS rests on PCIe 7.0, Tom's Hardware, published 2026-12-04, https://www.tomshardware.com/pc-components/ssds/enterprise-ssd-roadmaps-examined-245tb-drives-shipping-now-512tb-dated-for-2027-and-the-race-to-100-million-iops-rests-on-pcie-7-0
[^S419]: NAND Flash Prices Set to Decline in 2027 as Chinese CSP Order Cuts Outweigh North American Demand Growth, TrendForce, published 2026-11-19, https://www.trendforce.com/presscenter/news/20261119-13314.html
[^S427]: Sandisk Details Growth Strategy and Long-Term Financial Model at 2026 Investor Day, Sandisk, published 2026-08-13, https://www.sandisk.com/company/newsroom/press-releases/2026/2026-08-13-sandisk-investor-day-2026
