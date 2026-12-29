# 面向存储器、HBM、芯粒与先进封装的 EDA 与设计工具

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../07-semicap-ecosystem/05-eda-design-tools.md)

## 核心要点

- HBM 基底裸片已成为先进制程的逻辑设计。英伟达（NVIDIA）的 NVHBM 把自家内存控制器放进基底裸片，据报道英伟达已要求三家存储厂商全部采用台积电 3 nm 工艺制造。[^S298][^S697]
- HBM4E 接口 IP 的就绪早于产品放量。创意电子（GUC）已在台积电 N2P 工艺上流片 16 Gb/s 的 HBM4E 物理层（PHY），并采用 CoWoS-L；Rambus 从 2026 年 3 月起授权 16 Gb/s 控制器。[^S689][^S690]
- UCIe 4.0 新增 UCIe.mem，即计算芯粒与内存逻辑裸片之间的标准链路，封装内内存从此不必依赖专有接口。[^S607]
- 电子设计自动化（EDA）厂商正受益于存储行业的支出热潮。新思科技 2026 财年末在手订单约 140 亿美元，最后一个季度设计 IP 收入增长 29%；楷登电子（Cadence）在手订单为 82 亿美元，指引增长 21%。[^S685][^S686]
- 2025 年美国对华销售 EDA 的许可证要求，从 5 月下旬持续到 7 月初。此后中国仍在继续开发自有工具：华为与行芯科技（Phlexing）称，一套国产签核流程已支持芯片流片。[^S693][^S694]

EDA 把存储器硬件构想变成可以制造的产品。它对 DRAM 外围电路、灵敏放大器、修复、NAND 控制器和模组验证一向重要。在 AI 内存系统中，封装布图规划、HBM 接口、中介层或硅桥布线、热模型、电源完整性、裸片间链路、基底裸片逻辑和固件，都必须在芯片制造之前协同设计。新思科技、Cadence 和西门子 EDA 主导商用工具，IP 供应商、ASIC 设计服务公司、开源工具，以及超大规模云厂商和代工厂的内部流程，则承担各类专门任务。[^S224][^S225][^S226]

```mermaid
flowchart TB
    Workload["AI 工作负载与带宽目标"] --> Arch["架构探索"]
    Arch --> HBM["HBM 堆叠数量、高度、速率"]
    Arch --> Base["基底裸片：标准、定制或 NVHBM"]
    Arch --> Chiplets["逻辑芯粒与 UCIe 链路"]
    Base --> IP["HBM4E PHY、控制器、裸片间 IP"]
    IP --> Floorplan["2.5D 与 3D 布图规划"]
    HBM --> Floorplan
    Chiplets --> Floorplan
    Floorplan --> SI["信号与电源完整性"]
    Floorplan --> Thermal["热、机械、翘曲"]
    SI --> Signoff["时序、EMIR、DRC、LVS、封装签核"]
    Thermal --> Signoff
    Signoff --> Tapeout["基底裸片、计算裸片、中介层流片"]
    Tapeout --> Test["自动测试设备、封装与系统验证"]
```

## 厂商业绩与地位

新思科技 2026 财年第四季度收入为 26.12 亿美元，增长约 16%；全年收入 97.74 亿美元，其中约 30 亿美元来自已收购的 Ansys。[^S685]在手订单达到约 140 亿美元，一个季度增加 31 亿美元，主要由面向应用优化的 IP 交易和 EDA 需求带动。设计 IP 收入增长约 29%，内存接口和裸片间链路表现强劲。[^S685]管理层称，其 2027 财年指引对出口规则的影响采取务实判断，中国客户的行为没有变化。[^S685]

Cadence 第三季度收入为 16.33 亿美元，增长 22%，在手订单达到创纪录的 82 亿美元，并把 2026 年收入展望上调至 63.87 亿至 64.17 亿美元。[^S686]其首席执行官表示，与一两年前相比，存储公司的业务已大幅改善；主要超大规模云厂商和存储客户对验证软件的使用也在增加。[^S687]西门子公布，2026 财年数字化工业集团的软件收入按可比口径增长 13%，达到 72 亿欧元，EDA 是最后一个季度的主要贡献来源之一；公司不单独披露 EDA 收入。[^S688]

| EDA 或 IP 参与者 | 核心角色 | 与存储器和封装的关系 |
|---|---|---|
| 新思科技（含 Ansys） | 设计实现、验证、签核、IP、多物理场 | HBM、DDR 与 LPDDR 的 PHY 和控制器；裸片间 IP；热、功耗与机械分析 |
| Cadence | 定制与数字 IC、验证、硬件仿真、封装与系统分析、IP | 封装协同设计，LPDDR6 与 HBM IP，面向内存密集型系统的硬件仿真 |
| 西门子 EDA | Calibre、Tessent、Questa、Veloce、HyperLynx、Xpedition、Solido | 物理验证、测试与良率、封装与 PCB 分析 |
| Rambus | 内存控制器 IP | HBM4E 控制器，单引脚最高 16 Gb/s |
| 创意电子及其他 ASIC 设计服务公司 | PHY、控制器、一站式定制芯片 | 基于 N2P 的 HBM4E PHY；基底裸片与 3D 堆叠版本 |
| Arteris 及其他 IP 供应商 | 片上网络、系统 IP | 芯粒之间的数据传输 |
| 华大九天、行芯科技 | 中国国产工具 | 3D 物理验证、寄生参数提取与签核 |
| 开源与学术 EDA | 架构探索、布图规划、热分析、自动化 | 早期阶段的 2.5D 与 3D 研究 |

公开资料显示，截至 2024 年，三家龙头约占全球 EDA 市场的 75%。[^S224]

## 定制 HBM 基底裸片

2026 年年中以来，最大的变化是由谁来设计基底裸片。HBM3E 及以前，基底裸片是存储厂商的产品，逻辑功能有限。SK 海力士和三星在 HBM4 改用代工厂逻辑工艺，美光将在 HBM4E 跟进，HBM4E 还允许加入客户功能。[^S353][^S573]规格与商业条款见 [HBM4E、定制 HBM 与基底裸片](../03-hbm-deep-dive/06-hbm4e-custom-hbm-base-die.md)，本节讨论其对设计工具的影响。

| 项目 | 基底裸片设计与工艺 | 状态 |
|---|---|---|
| SK 海力士 HBM4 与 HBM4E | 台积电 12 nm 基底裸片 | 8 层 HBM4E 自 2026 年 12 月起量产 |
| 三星 HBM4 与 HBM4E | 三星 4 nm | HBM4 已出货；HBM4E 已送样，2027 年放量 |
| 美光 HBM4E | 外部代工厂逻辑工艺基底裸片 | 送样中 |
| 英伟达 NVHBM | 英伟达控制器与定制 PHY；据报道采用台积电 3 nm | 2026 年 8 月公布；Annapurna Labs 为首个合作伙伴 |
| 三星为 Meta 定制的 HBM4E | 据报道采用三星 2 nm | 开发中，未经证实 |

资料来源：公司声明与韩国媒体报道。[^S282][^S347][^S271][^S298][^S697][^S353][^S696]

NVHBM 是最激进的例子。英伟达提供控制器，并通过 NVLink Fusion 对外提供。公司宣称，与 HBM4E 相比，带宽最多提高 30%，HBM 功耗降低 15%，加速器面积最多可释放 25%。[^S298]这些数据是厂商宣称，未经独立验证。《首尔经济日报》报道，英伟达要求三星、SK 海力士和美光采用台积电 3 nm 工艺，使三家供应商的产品表现一致，减少验证工作；三星则在认证自家的 2 nm 工艺作为备选。[^S697]

这对 EDA 有四方面影响：

1. **每一代 HBM 带来更多先进制程设计项目。** 过去一款 HBM 只需要一款存储厂商的基底裸片。HBM4E 可能需要一款标准裸片加多个客户版本，每个版本都要单独签核、制作掩模和验证。
2. **验证责任分散。** 控制器所有者、代工厂和存储厂商各自掌握模型的一部分，必须有人对跨硅通孔（TSV）接口的时序、功耗和修复做签核。
3. **可移植 IP 更加重要。** 能同时用于台积电和三星工艺的控制器，可以让客户自由选择供应商。基底裸片的晶圆供应本身也偏紧：据报道，三星 2027 年的内部需求将翻倍至每月 3 万片。[^S365]
4. **存储厂商成为 3 nm 和 2 nm 的 EDA 客户。** 这些公司的工具预算原本围绕 DRAM 设计制定，如今带来了新增支出。

## HBM 接口 IP 与验证

一个 HBM 堆叠可以提供每秒数 TB 的带宽，但加速器必须布置控制器，仲裁通道，均衡流量，并处理刷新、修复、纠错码（ECC）、遥测和降频。封装能达到可用带宽，还是只停留在规格书数值，取决于 PHY 和控制器的质量。

第三方 HBM4E IP 的速率如今已与已公布的 DRAM 速率相当。创意电子 2026 年 9 月 22 日表示，其 HBM4E PHY 和控制器已可用于设计，被客户的 AI ASIC 采用，并在台积电 N2P 工艺上配合 CoWoS-L 流片，速率最高 16 Gb/s。另有一个正面朝上的版本，用于 SoIC-X 堆叠中计算裸片的下方。创意电子称，其基于 N3P 的 HBM4 IP 已在 12 Gb/s 下通过硅验证。[^S689]Rambus 3 月推出 HBM4E 控制器，支持单引脚 16 Gb/s、每个器件 4.1 TB/s，可与第三方 PHY 搭配使用。[^S690]SK 海力士量产的 HBM4E 超过 16 Gb/s。[^S282]流片还不等于硅片实测结果，因此，信号跨中介层以 16 Gb/s 传输时，时序模型与实测能否吻合，仍是悬而未决的技术问题。

定制化程度越高，验证工作量越大。除正常读写外，团队还必须覆盖链路训练、低功耗状态、修复、温度偏移、错误注入、复位、遥测和极端流量场景。这与测试直接相关：如果设计提供可观测性、修复数据和故障隔离能力，测试向量就更容易编写。为此，创意电子在其 PHY 中嵌入了 proteanTecs 的互连健康监测功能。[^S689]对测试机的影响见[测试设备](03-testing-equipment.md)。

## LPDDR6 与 SPHBM4 IP

加速器和服务器 CPU 正增加 LPDDR 作为容量层，因此 LPDDR6 IP 也属于同一套设计体系。JEDEC 于 2025 年 7 月发布 LPDDR6 标准，编号 JESD209-6。[^S317]Cadence 在同一周宣布，14.4 Gb/s 的 LPDDR6/5X 内存 IP 系统完成流片。[^S692]新思科技 2026 年 1 月报告，其 LPDDR6 PHY 在台积电 N2P 上完成点亮，读写眼图在 10.67 Gb/s 下清晰张开，而这一速率正是首批 LPDDR6 样品的上限。[^S691]硅片实测的 10.67 Gb/s 与规格的 14.4 Gb/s 之间存在差距，原因既有 PHY 设计，也有 DRAM 样品的供应情况。

SPHBM4 又打开了一个 IP 市场。2026 年 7 月发布的这项标准保留 HBM4 的 DRAM 裸片，把基底裸片改为 512 个串行化数据信号，用于有机基板。[^S283]主机端需要与 HBM4 不同的 PHY，单引脚速率更高，传输距离更长，还需要有机布线的封装模型。控制器逻辑则大部分可以沿用。

## UCIe 4.0 与封装内内存

2026 年 11 月 12 日发布的 UCIe 4.0 新增了标准内存链路。它的前一版本是 2025 年 8 月的 3.0 版，后者把数据速率提高到 64 GT/s。[^S612]UCIe.mem 在现有 UCIe 物理层和适配层之上，把计算芯粒连接到内存逻辑裸片。联盟称，其数据效率最高达 93.75%，每毫米裸片边缘带宽约 2.5 TB/s，能效最多提升 80%，且 4.0 版向后兼容。[^S607]新版本还增加了链路健康监测，以及针对芯粒状态的安全功能。[^S607]

这把文献中已有的设想变成了正式标准。2025 年一篇论文提出用 UCIe 实现封装内内存，做法是把 LPDDR6 或 HBM 放在逻辑裸片之后，或让 DRAM 裸片直接具备原生 UCIe 接口。论文宣称，与 HBM4 和 LPDDR 的封装内方案相比，带宽密度最高可达 10 倍，延迟和功耗最多可降至三分之一。[^S230]这些都是建模结果。

UCIe.mem 与 NVHBM 的竞争在于路线原则。两者都把控制器或内存逻辑移出计算裸片，但 NVHBM 在单一厂商的生态内实现，UCIe.mem 则通过开放标准实现。自研 ASIC 的超大规模云厂商因此多了一条不依赖英伟达的路线，前提是有存储厂商出货支持该标准的逻辑裸片。在本章查阅的资料中，尚无此类产品公布。

```mermaid
flowchart LR
    A["中介层上的标准 HBM4E"] --> Compare["PPA、散热、成本与供应比较"]
    B["NVHBM 或定制基底裸片"] --> Compare
    C["UCIe.mem 内存逻辑裸片"] --> Compare
    D["有机基板上的 SPHBM4"] --> Compare
    E["LPDDR6 容量层"] --> Compare
    Compare --> Select["架构选定"]
    Select --> Collateral["RTL、Liberty、LEF、封装约束"]
    Collateral --> Signoff["EDA 签核与验证"]
```

## 存储器编译器、PHY 与 IP 交付文件

在备受关注的 HBM 之外，存储器设计工具还有更基础的一层。逻辑设计者需要 SRAM 编译器、寄存器堆、一次性可编程宏单元、嵌入式非易失性存储器选项、控制器与 PHY IP、校准固件、时序库、信号完整性模型和验证 IP。宏单元只有附带时序、功耗、工艺偏差、可测性设计（DFT）、修复和可靠性文件，并能被流程的其他环节采用，才真正有用。

编译器也是提高良率的工具。如果冗余、修复、ECC、内建自测试和电压工艺角都正确开放，团队就能以面积换取良率和功耗。如果这些信息被隐藏，时序或良率问题就会到后期才暴露；在 AI 封装中，一处修复策略错误可能从裸片良率一路影响到堆叠、封装和现场可靠性。IP 供应商的商业价值，在于让客户确信模型与硅片结果一致。

## AI 辅助 EDA

AI 辅助功能已从优化工具发展到智能体。新思科技称，其智能体工具有 100 多个客户合作项目，采用智能体流程的客户在第四季度续约时增购了许可。[^S685]Cadence 推出了一系列领域专用模型和智能体产品，并举例称，瑞萨电子的部分任务生产率提升 34 倍，三星代工业务的功耗、性能与面积（PPA）探索也有所加快。[^S686][^S687]这些都是厂商自行公布的案例。

在存储器和封装领域，实用的应用方向包括：在热约束下搜索布图规划和堆叠摆放方案，对设计规则检查（DRC）、版图与原理图一致性检查（LVS）和时序违例做分类排查，以及为基底裸片的各个版本生成验证测试。风险在于过度信任。看似合规的脚本或布图可能通过中间检查，却在签核比对时失败，因此代工厂认证的物理签核仍是最后关口。

```mermaid
flowchart LR
    Logs["EDA 日志、PDK 说明、封装约束"] --> Agent["AI 辅助 EDA 智能体"]
    Agent --> Scripts["脚本与流程调优"]
    Agent --> Plan["布图与封装方案探索"]
    Agent --> Debug["违例分类与测试生成"]
    Scripts --> Human["专家审查"]
    Plan --> Human
    Debug --> Human
    Human --> Signoff["代工厂与封装签核"]
```

## 架构探索、热分析与签核

用于 2.5D 系统早期阶段的工具仍不成熟。2026 年 5 月的 CLIPGen 论文认为，架构师面对的工具存在断层：详细模型不够灵活，抽象模型又过于粗略。CLIPGen 可针对不同封装方案的 UCIe 接口生成链路模型，并附带 Verilog、Liberty、LEF 和规格书。[^S227]这种需求很实际：在 HBM、LPDDR、UCIe 内存、EMIB、CoWoS 或有机基板路线之间的选择，不能等到物理设计阶段再做，因为它决定了带宽、延迟、功耗、成本、散热和供应风险。2026 年，供应风险也成为考虑因素。绑定 EMIB-T 或 CoWoS-L 的设计，也要承受该技术的基板良率和产能配额限制。

热建模必须足够早，才能影响布图规划。3D-ICE 4.0 论文称，其速度是现有工具的 3.61–6.46 倍，网格复杂度降低 23.3%，且精度没有损失。[^S228]2026 年 6 月一篇关于 3.5D 封装的论文，以固件在环方式对 Foveros Direct、EMIB-T、UCIe 和 HBM5 建模，预计可释放 20–30% 的算力，设计裕量（guardband）缩小 65–68%，同时指出硅片验证尚未完成。[^S229]新思科技与 Ansys 的合并，正是对电、热、机械分析融合的商业押注。

HBM 的约束使这种需求更加迫切。SK 海力士称，最近几代 HBM 的热负担增至 2.2 倍，而堆叠高度上限仍为 775 µm。[^S336]签核规则过松，芯片会失效；规则过于保守，又会浪费用稀缺 DRAM 晶圆换来的带宽。

## 中国与 EDA 出口管制

迄今为止，美国对 EDA 的管制持续时间都很短。2025 年 5 月下旬，美国商务部通知新思科技、Cadence 和西门子，对华销售需要许可证。随着双边贸易紧张缓和，商务部于 2025 年 7 月初撤销通知，三家厂商恢复销售。[^S693]国会 2026 年 12 月通过的《出口管制现代化法案》（Export Controls Modernization Act）以 AI 芯片和制造设备为重点，截至 12 月 28 日尚未确认成为法律。[^S289][^S290]这一事件让中国客户看到，使用权限可能在几天内被收回。

国产工具正在华为最需要的领域取得进展，即 3D 堆叠。北京大学为华为的 LogicFolding 架构开发了一套原型设计流程，据称内部互连线长减少 30%。[^S231]2026 年 11 月，华为与总部位于杭州的行芯科技称，双方联合开发的寄生参数提取与签核工具链已与其他国产软件集成，支持了大批华为芯片流片。[^S694]华大九天 6 月推出 3D 物理验证平台，并称 AI 智能体把一项版图任务从四周缩短到一周。[^S694][^S695]这些都是公司说法，行业媒体仍认为布局布线和签核由新思科技与 Cadence 主导。[^S694]

对长鑫存储（CXMT）和长江存储（YMTC）而言，影响是间接的，但在加大。国产 HBM 需要逻辑基底裸片、PHY 和封装签核，长江存储在键合阵列 NAND 上的经验，也为 3D 设计流程提供了现成基础。商用级 EDA 仍需要多年的代工厂数据积累和客户实测校准。开源工具降低了进入门槛：2024 年的 IICPilot 框架使用语言模型智能体，在 OpenROAD 和 iEDA 上自动完成后端任务。[^S232]

## KPI 观察清单

- 16 Gb/s HBM4E PHY 的首批硅片实测结果，以及新思科技或 Cadence 的 HBM4E 流片公告。
- NVHBM 基底裸片是由台积电独家供应，还是三星的 2 nm 版本也能通过认证。
- 每家存储厂商的定制基底裸片项目数量，首先关注英伟达、AMD、Meta 和 Annapurna Labs。
- 首款支持 UCIe.mem 的内存逻辑裸片。
- 新思科技在手订单大增之后的设计 IP 增速，以及 Cadence 2027 年的 IP 增速。
- 与 DRAM 配合实测、速率高于 10.67 Gb/s 的 LPDDR6 速度等级。
- 美国是否对 EDA 提出新的许可证要求，以及中国存储厂商采用国产 3D 签核工具的情况。

核心风险仍是模型与实测的偏差。热模型、参数提取或时序方法如果偏离封装的实际情况，就会造成重新流片、良率损失或过大的设计裕量。核心机会在于，如今每一代 HBM 都要投入先进制程的逻辑设计工作；在 HBM4 之前，这个市场对 EDA 和 IP 供应商几乎不存在。

## 相关章节

本章相关内容包括 [HBM 客户生态](../03-hbm-deep-dive/05-hbm-customer-ecosystem.md)、[基板、中介层与封测代工](02-substrate-interposer-osat.md)、[测试设备](03-testing-equipment.md)、[HBM 封装工艺流程](../08-manufacturing-process/03-hbm-packaging-process-flow.md)和[混合键合与先进封装](../09-research-frontier/02-hybrid-bonding-advanced-packaging.md)。

## 来源

[^S224]: Synopsys overview, Wikipedia, Crawled 2026-06, no stable page publish date listed, https://en.wikipedia.org/wiki/Synopsys
[^S225]: Cadence Design Systems overview, Wikipedia, Crawled 2026-06, no stable page publish date listed, https://en.wikipedia.org/wiki/Cadence_Design_Systems
[^S226]: Siemens Digital Industries Software overview, Wikipedia, Crawled 2026-06, no stable page publish date listed, https://en.wikipedia.org/wiki/Siemens_Digital_Industries_Software
[^S227]: CLIPGen: A Chiplet Link IP Modeling and Generation Framework for 2.5D Architecture Exploration, arXiv, published 2026-05-26, https://arxiv.org/abs/2605.27757
[^S228]: 3D-ICE 4.0: Accurate and efficient thermal modeling for 2.5D/3D heterogeneous chiplet systems, arXiv, published 2025-12-05, https://arxiv.org/abs/2512.05823
[^S229]: Toward Mitigating Process-Induced Performance Degradation in 3.5D Heterogeneous Packages via Pre-Silicon Firmware Co-Optimization, arXiv, published 2026-06-24, https://arxiv.org/abs/2606.26176
[^S230]: On-Package Memory with Universal Chiplet Interconnect Express, arXiv, published 2025-10-07, https://arxiv.org/abs/2510.06513
[^S231]: Chinese university builds 3D chip design tool tailored to Huawei's LogicFolding architecture, Tom's Hardware, published 2026-05-28, https://www.tomshardware.com/tech-industry/semiconductors/peking-university-builds-3d-chip-design-tool-tailored-to-huaweis-logicfolding-architecture
[^S232]: IICPilot: An Intelligent Integrated Circuit Backend Design Framework Using Open EDA, arXiv, published 2024-07-17, https://arxiv.org/abs/2407.12576
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S283]: New JEDEC SPHBM4 Standard Enables HBM4-Class Bandwidth on Organic Substrates, JEDEC via Business Wire/Yahoo Finance, published 2026-07-13, https://finance.yahoo.com/technology/ai/articles/jedec-sphbm4-standard-enables-hbm4-150000348.html
[^S289]: The Export Controls Modernization Act Passes Congress, Baker McKenzie, published 2026-12-24, https://sanctionsnews.bakermckenzie.com/the-export-controls-modernization-act-passes-congress-tighter-ai-chip-controls-chip-security-requirements-and-more/
[^S290]: Trump says he won't sign chip export control bill but will let it become law, ABC News, published 2026-12-28, https://abcnews.com/Politics/trump-sign-chip-export-control-bill-become-law/story?id=139199507
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S317]: JEDEC Releases New LPDDR6 Standard to Enhance Mobile and AI Memory Performance, JEDEC, published 2025-07-09, https://www.jedec.org/news/pressreleases/jedec%C2%AE-releases-new-lpddr6-standard-enhance-mobile-and-ai-memory-performance
[^S347]: SK hynix Hits HBM4E Mass Production Milestone, Betting on 8-High over 12-High as NVIDIA Demand Reportedly Shifts, TrendForce News, published 2026-12-28, https://www.trendforce.com/news/2026/12/28/news-sk-hynix-hits-hbm4e-mass-production-milestone-betting-on-8-high-over-12-high-as-nvidia-demand-reportedly-shifts/
[^S353]: NVIDIA's NVHBM Reshapes Base Die Strategies: How Micron, Samsung Are Bringing TSMC Into the Fold, TrendForce News, published 2026-10-09, https://www.trendforce.com/news/2026/10/09/news-nvidias-nvhbm-reshapes-memory-makers-base-die-strategies-as-micron-samsung-turn-to-external-foundries/
[^S365]: Samsung Grapples with HBM Base Die Crunch as Internal Demand Seen Doubling to 30K per Month in 2027, TrendForce News, published 2026-11-25, https://www.trendforce.com/news/2026/11/25/breaking-samsung-grapples-with-hbm-base-die-crunch-as-internal-wafer-demand-seen-doubling-to-30k-per-month-in-2027/
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
[^S573]: Samsung Evolving HBM Base Die at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/samsung-evolving-hbm-base-die-at-hot-chips-2026/
[^S607]: UCIe 4.0 intros means to boost chiplet memory bandwidth and power efficiency, SDxCentral, published 2026-12-01, https://www.sdxcentral.com/news/ucie-40-intros-means-to-boost-chiplet-memory-bandwidth-and-power-efficiency/
[^S612]: UCIe Consortium press releases, UCIe Consortium, accessed 2026-12-29, https://www.uciexpress.org/press-releases
[^S685]: Synopsys Q4 2026 Earnings Call Transcript, The Motley Fool via Yahoo Finance, published 2026-12-09, https://finance.yahoo.com/markets/stocks/articles/synopsys-snps-q4-2026-earnings-150125403.html
[^S686]: Cadence Reports Third Quarter 2026 Financial Results, Cadence via Business Wire/AOL, published 2026-10-26, https://www.aol.com/articles/cadence-reports-third-quarter-2026-200200000.html
[^S687]: Cadence Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-26, https://www.fool.com/earnings/call-transcripts/2026/10/26/cadence-cdns-q3-2026-earnings-call-transcript/
[^S688]: Q4 2026: Automation Boosts Siemens' Earnings, Computer&Automation, published 2026-11, exact day not listed on page, https://www.computer-automation.de/industrial-software/q4-2026--automation-boosts-siemens--earnings.htm?thema=plc-830294
[^S689]: GUC Announces 2nm 16 Gbps HBM4E IP, Global Unichip Corp., published 2026-09-22, https://www.guc-asic.com/en/news/PressReleases/PR_20260922
[^S690]: Rambus targets AI memory bottlenecks with new HBM4E controller IP, SiliconANGLE, published 2026-03-04, https://siliconangle.com/2026/03/04/rambus-targets-ai-memory-bottlenecks-new-hbm4e-controller-ip-1/
[^S691]: Delivering LPDDR6 Read/Write Eyes at 10.67 Gb/s, Synopsys, published 2026-01-20, https://www.synopsys.com/blogs/chip-design/delivering-lpddr6-read-write-eyes-10-6-gbps.html
[^S692]: Cadence IP for LPDDR6 Launched, ServeTheHome, published 2025-07-12, https://www.servethehome.com/cadence-ip-for-lpddr6-launched/
[^S693]: US lifts export control of chip design software to China, South China Morning Post, published 2025-07-03, https://www.scmp.com/tech/policy/article/3316742/tech-war-us-lifts-export-control-chip-design-software-china
[^S694]: Huawei Claims Domestic EDA Breakthrough for Tau Scaling Law, Backed by Successful Chip Tape-Outs, TrendForce News, published 2026-11-30, https://www.trendforce.com/news/2026/11/30/news-huawei-claims-domestic-eda-breakthrough-for-tau-scaling-law-backed-by-successful-chip-tape-outs/
[^S695]: China's Empyrean Reportedly Cuts Chip Design Task from 4 Weeks to One with AI, TrendForce News, published 2026-09-15, https://www.trendforce.com/news/2026/09/15/news-chinas-empyrean-reportedly-cuts-chip-design-task-from-4-weeks-to-one-with-ai-eyes-new-eda-opening-with-tau-law/
[^S696]: Samsung Reportedly Developing Custom HBM4E for Meta, Plans 2nm Base Die Production, TrendForce News, published 2026-11-17, https://www.trendforce.com/news/2026/11/17/news-samsung-reportedly-developing-custom-hbm4e-for-meta-plans-2nm-base-die-production/
[^S697]: NVIDIA Reportedly Pushes TSMC 3nm NVHBM Base Dies for Samsung, SK hynix, Micron, TrendForce News, published 2026-10-19, https://www.trendforce.com/news/2026/10/19/news-nvidia-reportedly-pushes-tsmc-3nm-nvhbm-base-dies-for-samsung-sk-hynix-micron-in-unlikely-foundry-tie-up/
