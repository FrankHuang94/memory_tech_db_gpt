# 内存与存储基础

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../01-overview/01-memory-storage-fundamentals.md)

## 核心要点

- 各类存储器在面积、速度和持久性之间的取舍不同，因此位元不能互换。按 JEDEC 标准，HBM4 每个堆叠带宽为 2 TB/s；首个高带宽闪存（HBF）规范每个堆叠容量最高 512GB，带宽约 0.4–3.0 TB/s；企业级 PCIe 6.0 SSD 的读取速度为 28 GB/s。[^S002][^S284][^S004]
- 存储层级增加了新的层次。采用 SOCAMM2 模组的 LPDDR5X 已用于 AI 主控 CPU；纯 SRAM 推理处理器的带宽高于 HBM；高带宽闪存已有公开规范，但尚无确认量产的产品。[^S323][^S339][^S284]
- 晶圆消耗是 HBM 与其他 DRAM 的分水岭。美光给出的晶圆消耗比（trade ratio）为：HBM3E 约 3:1，HBM4E 接近 4:1，HBM5 超过 5:1。[^S271]
- DRAM 厂商对下一代单元的看法不一。美光否定了 4F² 布局，把 6F² 继续向晶圆键合和 3D DRAM 延伸；三星、SK 海力士和长鑫存储（CXMT）则在开发 4F² 垂直晶体管单元。[^S331][^S337]
- NAND 微缩如今依靠两片晶圆的键合。铠侠、长江存储（YMTC）和三星分别制造存储阵列与 CMOS 逻辑，美光计划在下一节点采用晶圆对晶圆键合。[^S333][^S332][^S271]
- 每位元成本随周期波动。按一家厂商的指数，2026 年 8 月 30TB TLC 企业级 SSD 的价格是 30TB 机械硬盘的 18.6 倍，一年前为 7.0 倍。[^S315]

本章界定本数据库其余章节使用的物理与架构术语，重点说明每种存储机制的商业影响：裸片面积、刷新负担、耐久性、带宽密度、封装用量，以及某项技术能否缓解系统瓶颈。

## 总览图

现代半导体存储器是一个分层体系，越往下越便宜、越慢、越持久。最上层的 SRAM 由交叉耦合反相器构成，访问时间占优，单元面积处于劣势。通用 DRAM 把电荷存放在电容中，在可按字节寻址的易失性存储器中密度占优，但要付出刷新和读出感测的代价。NAND 闪存在串联晶体管中存储电荷或阈值状态的偏移，每位元成本占优，但存在按块擦除、耐久性有限以及延迟受控制器管理等问题。NOR 闪存保留随机读取特性，用于代码存储；MRAM、ReRAM、PCM 和各类铁电存储器等新兴存储器，则试图在不承担 NAND 块管理负担的前提下实现非易失性。2024 年以来，AI 服务器同时要求 HBM 级带宽、DDR 级容量和 SSD 级存储，供应商因此必须决定把稀缺的晶圆和封装产能分配给哪些产品。[^S002][^S003][^S004][^S009]

```mermaid
flowchart TB
    R["寄存器<br/>亚纳秒，容量极小"] --> L1["SRAM L1/L2/L3 缓存<br/>约 1-20 ns 级"]
    L1 --> HBM["封装内 HBM<br/>每堆叠 2 TB/s 及以上"]
    HBM --> DDR["DDR5、SOCAMM2 LPDDR5X、CXL DRAM<br/>数十至一两百 ns"]
    DDR --> HBF["高带宽闪存<br/>2026 年发布规范，尚未量产"]
    HBF --> SSD["NAND SSD<br/>微秒至毫秒级尾延迟"]
    SSD --> HDD["近线机械硬盘/冷对象存储<br/>毫秒至秒级"]
```

## 单元层面的分类

### SRAM

静态随机存取存储器（SRAM）以锁存器的稳定状态保存一个位元，在主流 CMOS 缓存阵列中通常表现为六晶体管单元。其经济性的关键在于：只要供电，数据就能保持，无需刷新；但六器件单元占用的硅面积远大于单晶体管 DRAM 单元。因此，SRAM 用于 CPU 寄存器堆、L1/L2/L3 缓存、标签阵列、FIFO 和嵌入式缓冲器，而不会用作 TB 级服务器内存。“静态”不等于持久：SRAM 是易失性存储器，电源轨掉电后通常会丢失状态。[^S017]

SRAM 是整个层级的延迟基准。一旦工作负载在 SRAM 中未命中，转而访问 DRAM、CXL 内存或 NAND，吞吐量就由数据搬运决定，不再取决于算术运算。因此，AI 加速器厂商一方面用大量裸片面积制作 SRAM 暂存器，另一方面仍要采购 HBM 堆叠。最极端的例子是英伟达（NVIDIA）的 Groq 3 LPU，每颗裸片带有 512MB SRAM，带宽 150 TB/s。其 256 处理器机架的带宽达到 40 PB/s，但总容量只有 128GB，不到一颗 Rubin GPU 所配 288GB HBM4 的一半。[^S339]这一对比清楚地说明了其中的取舍：SRAM 以容量换带宽，只有部分推理阶段能够接受这一代价。

```mermaid
flowchart LR
    BL["位线"] --- Q["交叉耦合反相器节点 Q"]
    Q <--> QB["交叉耦合反相器节点 Qbar"]
    QB --- BLB["反相位线"]
    WL["字线"] --> AX1["访问晶体管"]
    WL --> AX2["访问晶体管"]
    AX1 --- Q
    AX2 --- QB
    VDD["VDD"] --> Q
    VSS["地"] --> QB
```

### DRAM

动态随机存取存储器（DRAM）把位元以电荷形式存放在由访问晶体管控制的电容中，即经典的 1T1C 单元。从实际电路角度看，读取是破坏性的：存储节点与位线共享电荷会扰动单元，灵敏放大器判别出状态后再将其恢复。因此，DRAM 的密度与模拟电路的严格控制紧密相连，电容值、漏电、感测裕量、刷新调度、行激活限制和干扰抑制都构成产品价值的一部分。[^S016]

```mermaid
flowchart LR
    WL["字线"] --> T["访问晶体管"]
    BL["位线"] --- T
    T --> C["存储电容"]
    C --> GND["极板/参考电位"]
    SA["灵敏放大器"] --- BL
```

DDR 和 LPDDR 系列在这种单元阵列外配上越来越宽、带电源管理、划分为多个存储库（bank）的接口。DDR5 由 JEDEC 于 2020 年 7 月发布，每个 DIMM 引入两个子通道，并把电源管理放到模组上；其数据速率从 4.0 GT/s 起步，JEDEC 目前给出的上限为 9.2 GT/s。[^S016][^S316]LPDDR6 于 2025 年 7 月以 JESD209-6 发布，速率覆盖 10,667 至 14,400 MT/s，每颗裸片有两个各含 12 条数据线的子通道，即以 24 位接口取代 LPDDR5X 的 16 位接口。[^S001][^S317]DDR6 于 2026 年 11 月公布预览，起步速率 12.8 GT/s，总线宽度 96 位，未给出发布日期。[^S316][模组系列章节](../05-other-emerging-memory/05-lpddr-gddr-ddr-module-families.md)对这些产品作了详细比较。

因此，DRAM 实际上是共用一种单元的多个市场。HBM 卖的是单位封装和单位功耗的带宽，DDR 通过 DIMM 卖容量，LPDDR 卖低功耗和紧凑外形，CXL 模组卖池化容量。把一片晶圆从 DDR 转产 HBM 还会减少位元产出，因为 HBM 裸片更大、带有硅通孔（TSV），并且要经过堆叠和更长的认证。美光预计，晶圆消耗比将从 HBM3E 的约 3:1 扩大到 HBM4E 的接近 4:1，HBM5 将超过 5:1。[^S271]转产收紧了通用 DRAM 供应，并推动部分零售价和现货价在 2025 年底的一个月内翻倍。[^S009]这种影响也有限度：到 2026 年 12 月下旬，随着买家退场观望，DDR5 16Gb 现货价三周内下跌 16%。[^S292]

单元本身也接近一次结构性变革。目前的 6F² 布局受电容间距、晶体管漏电和布线电阻制约。三星已展示结合 4F² 单元与晶圆对晶圆键合的 16Gb 原型，SK 海力士正在开发垂直栅（VG）版本，长鑫存储在 2026 年 10 月表示计划于年底前推出 4F² 服务器模组。[^S337]美光评估 4F² 超过 20 年，最终没有将其列入路线图，理由是无论下方采用哪种晶体管，决定密度的都是电容间距。美光计划在 1ε 节点采用晶圆键合，之后再转向 3D DRAM。[^S331]

### NAND 闪存

NAND 闪存通过改变浮栅或电荷陷阱单元的阈值电压来存储数据，并把单元排列成串联单元串。串联结构使单元面积最小、密度最高，但也使原始介质成为需要管理的存储基底，而不是可按字节寻址的内存。读取以页为单位，写入以页编程，擦除以块为单位。所有正规产品都依赖 SSD 控制器或嵌入式闪存转换层来完成磨损均衡、坏块管理、垃圾回收、读重试处理和纠错。

```mermaid
flowchart TB
    CG["控制栅"] --> OX1["阻挡氧化层"]
    OX1 --> FG["浮栅或电荷陷阱层"]
    FG --> OX2["隧穿氧化层"]
    OX2 --> CH["硅沟道"]
    CH --> SRC["源极"]
    CH --> DRN["漏极"]
```

从平面到 3D 的转型，把微缩方向从光刻缩小转为垂直层数增加和单元串工程。铠侠 2026 年公开报道的产品规划体现了这一历史转折：铠侠通知客户，传统 2D NAND 和早期 BiCS3 产品将停产，最后采购订单截止日为 2026 年 9 月 30 日，最后出货定于 2028 年 12 月 31 日。[^S006]当前 3D NAND 的竞争体现在层数、键合架构、裸片密度、接口速率和企业级 SSD 认证上。铠侠于 2026 年 7 月开始对 332 层第十代器件送样，位元密度提升 59%，接口速率 4.8 Gb/s，其 CMOS 电路在单独的晶圆上制造，再与存储阵列键合。[^S333]SK 海力士已展示 375 层产品，美光则规划 400 层以上的产品。[^S284][^S271]在终端产品方面，美光 2025 年 7 月发布的 9650 SSD 把 G9 276 层 3D TLC NAND 与 PCIe 6.0 x4 主机接口结合，标称顺序读取最高 28,000 MB/s，随机读取 550 万 IOPS。[^S004]

NAND 提供了整个层级的容量，但价格一直不稳定。VDURA 是一家闪存与硬盘混合系统厂商，其指数显示，2026 年 8 月 30TB TLC 企业级 SSD 价格为 22,600 美元，2025 年第三季度为 3,460 美元。它与 30TB 机械硬盘的价格倍数已从 2026 年第一季度 23.2 倍的峰值回落至 18.6 倍，主要原因是机械硬盘也在涨价。[^S315]该指数年内曾大幅修订：2026 年 1 月的报告给出 16.4 倍，4 月的更新把第一季度价格上调到约 17,500 美元。[^S007][^S008]到 12 月，低端市场已经转向，512Gb TLC 晶圆现货价从约 22 美元跌至 9.24 美元。[^S292]

### NOR 闪存

NOR 闪存同样以晶体管阈值状态存储电荷，但其阵列拓扑支持快速随机读取和片内执行（XIP）。因此，尽管在密度和每位元成本上不敌 NAND，NOR 在启动 ROM、固件存储、汽车代码、工业控制器和嵌入式微控制器中仍具有结构性价值。它应归入嵌入式、汽车和工业需求模型，而不是数据中心容量模型。[^S018]

### 新兴非易失性存储器

新兴存储器可以理解为一系列尝试，目标是填补 DRAM 的字节寻址能力与 NAND 的持久化经济性之间的空白。磁阻存储器（MRAM）把信息存储在磁隧道结中；阻变存储器（ReRAM）利用电阻变化，通常依靠导电细丝的形成或断裂；相变存储器（PCM）改变硫系材料的相态；铁电存储器利用可翻转的极化；FRAM 类产品则在类电容结构中利用铁电极化。其技术前景是持久、低延迟、耐久性优于 NAND、系统语义比块存储更简单的存储器。商业上的难题在于，每种技术都必须同时在多个维度上胜过现有产品，包括单元尺寸、耐久性、数据保持、写入能耗、选择器集成、CMOS 兼容性、测试成本和生态支持。

近期研究既显示了方向，也说明距离大规模替代还有差距。2024 年 7 月一篇关于基于 STT-RAM 的分层存内计算的 arXiv 论文，研究了 STT-RAM 在内存内处理和缓存内处理两种角色中的应用，并明确讨论了非易失性、降低漏电、密度、写入延迟和能耗开销之间的取舍。[^S014]2025 年 12 月一篇铁电 NAND 展望文章认为，电荷陷阱型 3D NAND 面临可靠性、功耗和垂直微缩极限，并提出铁电与电荷陷阱混合架构，作为实现低电压工作和 1,000 层以上层数扩展的路径。[^S013]2025 年一篇关于键值存储使用微秒级延迟内存的论文，从软件角度描述了同一商业缺口：只有当应用和存储引擎能够消化增加的延迟而不严重损害吞吐量时，微秒级延迟介质才能卸载原本驻留在 DRAM 中的索引和缓存。[^S015]

## 存储层级与实用数量级指标

下表给出供架构和投资分析使用的数量级。实际带宽、延迟和成本取决于工作负载、通道数、控制器、封装、采购日期和合同。其中成本方向反映 2026 年底的情况，会随周期变化。

| 层级 | 主要技术 | 典型架构角色 | 延迟量级 | 带宽量级 | 每 GB 成本方向 |
|---|---|---|---:|---:|---|
| 寄存器 | 触发器/类 SRAM 电路 | 当前指令操作数 | 亚纳秒 | 核心本地 | 实际上最高 |
| L1–L3 缓存 | SRAM | 热数据复用缓冲 | 约 1–20 ns 级 | 单核至共享缓存规模 | 很高 |
| 封装内 HBM | 带 TSV 和基底裸片的堆叠 DRAM | 加速器带宽池 | 系统可见延迟数十至一两百 ns | HBM4 标准为每堆叠 2 TB/s；产品高于 2.8 TB/s[^S002] | 高，2027 年合约重新定价上调[^S297] |
| SOCAMM2 LPDDR5X | 可拆卸模组上的 LPDDR | AI 主控 CPU 内存 | 数十至一两百 ns | 每颗 Vera CPU 0.9–1.2 TB/s[^S323] | 中等，供应受限 |
| DDR5 RDIMM / MRDIMM | 1T1C DRAM 阵列 | 服务器主存 | 数十至一两百 ns | 每个 16 通道插槽最高 1.0 / 1.6 TB/s[^S319] | 中等；合约价涨幅放缓[^S274] |
| CXL / 池化内存 | 一致性互连后端的 DRAM | 可扩展或池化的内存层 | 高于本地 DDR | 受互连和模组限制 | 中等至高 |
| 高带宽闪存 | 采用宽接口的堆叠 NAND | 以读取为主的模型与上下文数据 | 微秒级 | 规范为每堆叠约 0.4–3.0 TB/s[^S284] | 尚无市场价格 |
| 嵌入式与新兴 NVM | MRAM/ReRAM/PCM/铁电 | 嵌入式持久存储、研究阶段层级 | 纳秒至微秒 | 因产品而异 | 不确定 |
| NAND SSD | 3D NAND 加控制器 | 块存储、键值缓存溢出、检查点 | 微秒至毫秒级尾延迟 | 每盘数 GB/s 至数十 GB/s | 低于 DRAM；2027 年合约价转跌[^S293] |
| 机械硬盘/冷存储层 | 磁记录 | 大容量与冷存储 | 毫秒至秒级 | 每盘数百 MB/s | 最低 |

公开报道的实例可为上述数量级提供参照。一份存储层级参考资料以 2020 年代的系统为例，列出 L1 数据缓存延迟约 1 ns，L2 约 3.5 ns，L3 约 11.75 ns，DDR5 主存约 82.5 ns，一款 NVMe SSD 约 0.2 ms，一款企业级机械硬盘约 4.16 ms。[^S017]在当前 SSD 产品的高端，美光 2025 年 7 月发布的 9650 是 PCIe 6.0 x4 SSD，顺序读取为 28 GB/s；慧荣科技（Silicon Motion）2026 年 5 月发布的 SM2524XT 控制器则显示，主流控制器采用四通道、PCIe 5.0 x4 无 DRAM 设计，读取速度已瞄准最高 14 GB/s。[^S004][^S010]HBM4 处于另一端：2,048 位接口按 JEDEC 单引脚 8 Gb/s 的速率计算，每个堆叠带宽为 2 TB/s，而 SK 海力士首款 HBM4 运行在 10 GT/s。[^S002][^S003]下一代产品已经投产。SK 海力士于 2026 年 12 月开始量产 8 层堆叠、32GB 的 HBM4E，单引脚速率超过 16 Gb/s；如果接口宽度不变，意味着带宽超过 4 TB/s。[^S282]

## 浮栅与电荷陷阱

就后续工艺章节而言，NAND 器件最重要的区别不是 SLC 与 TLC 之分，而是电荷存放在哪里。浮栅单元把电子存放在由介质隔离的导电多晶硅岛上。电荷陷阱单元把电荷存放在局域陷阱中，3D NAND 的公开资料通常将其与氮化硅层联系在一起。浮栅提供了经过历史验证的器件模型；电荷陷阱之所以对垂直 NAND 有吸引力，是因为在很高的 3D 单元串中，它避开了完全隔离的导电浮栅所面临的部分微缩难题。[^S018]浮栅并未消失：SK 海力士从英特尔收购的大连晶圆厂仍在生产 192 层浮栅 NAND，并正在转向 240 层。[^S287]

```mermaid
flowchart LR
    subgraph FG["浮栅单元"]
        FG1["控制栅"] --> FG2["阻挡氧化层"]
        FG2 --> FG3["导电浮栅"]
        FG3 --> FG4["隧穿氧化层"]
        FG4 --> FG5["沟道"]
    end
    subgraph CT["电荷陷阱单元"]
        CT1["控制栅"] --> CT2["阻挡氧化层"]
        CT2 --> CT3["陷阱层"]
        CT3 --> CT4["隧穿氧化层"]
        CT4 --> CT5["垂直沟道"]
    end
```

这一区别会影响设备需求。高层数 3D NAND 需要穿透交替叠层薄膜的极深、高深宽比刻蚀，以及高质量沉积、沟道形成、阶梯接触、串选择结构，并越来越多地用到晶圆键合或阵列下 CMOS、直接键合等工艺模块。随着每单元存储的位元增加，控制器也更加复杂。2024 年一篇关于自适应擦除操作的 arXiv 论文指出，NAND 擦除操作施加高电压的时间较长，足以影响耐久性和尾延迟，并提出根据观测到的失效位数动态调整擦除时间；其评估使用 160 颗真实 3D NAND 闪存芯片，报告称 SSD 寿命较传统擦除方案提高 43%。[^S012]2026 年一篇关于 MCFlash 的 arXiv 论文考察了浮栅型和电荷陷阱型商用 3D NAND 芯片，报告称在所测试的方法下，新块上的批量按位运算无错误，经过 10,000 次编程/擦除循环后误码率低于 0.015%。[^S011]

## 易失性、耐久性与控制器负担

SRAM 和 DRAM 都是易失性存储器，但 SRAM 没有刷新循环，DRAM 有。NAND、NOR、MRAM、ReRAM、PCM 和 FRAM 按通常的产品分类属于非易失性，但数据保持时间、耐久性上限和写入干扰机制差别很大。NAND 按块操作的特性要求控制器屏蔽介质的复杂性。DRAM 需要刷新，内存控制器和 DRAM 裸片必须管理数据保持、行激活和干扰。SRAM 的面积成本迫使架构师决定哪些数据值得放在最快的本地复用位置。HBM 的封装成本迫使加速器厂商决定，为多少带宽投入封装基板和供货协议才划算。

耐久性数据必须附带测试条件才能比较。SLC NAND、企业级 TLC、消费级 QLC、嵌入式 NOR、STT-MRAM 和 ReRAM，如果不注明制程节点、纠错目标、温度、数据保持要求、工作负载写放大和控制器策略，就无法用单一耐久性数字排名。因此，本数据库只在来源给出条件时引用耐久性数据，来源互相矛盾时以区间形式保留。

## 基础知识对半导体设备分析的意义

每类存储器对应不同的设备与材料组合。DRAM 微缩推动电容成形、高介电材料、EUV/DUV 图形化选择、位线与接触电阻以及阵列外围电路微缩。随着层数上升，NAND 微缩提高沉积和刻蚀强度。HBM 新增 TSV 成形、晶圆减薄、配合模制底部填充或非导电膜的微凸块贴装、临时键合、检测和已知良品裸片测试；混合键合预计最早用于 HBM4E 的最高层数堆叠或 HBM5。[^S336][^S335]NOR 和嵌入式 NVM 与成熟制程产能、车规认证和特色嵌入式工艺相关。新兴存储器则为沉积靶材、磁性材料、选择器、硫系材料、铁电材料和后道集成带来潜在机会。

了解存储层级，还能避免一种常见的建模错误，即把所有位元视为可以互换。1TB 的 NAND 无法缓解 HBM 短缺，因为 NAND 位元要经过控制器、ECC 流水线和主机协议，延迟在微秒到毫秒级，而 HBM 位元通过加速器封装上的宽 DRAM 接口送达。DDR5 DIMM 可以增加容量，但无法达到 HBM4 每堆叠 2 TB/s 的带宽。[^S002]因此，供应商资本开支既要按投片量建模，也要按产品路径建模：NAND 晶圆厂有助于 SSD 供应，HBM 封装线有助于加速器配套，DDR 节点迁移有助于提高服务器 DIMM 密度。

价格也体现出同样的分化。2026 年 12 月，服务器 DRAM 合约价仍在上涨，NAND 合约价预测已转为下跌，两者的现货价则都在回落。[^S274][^S293][^S292]有三个量需要分别跟踪：晶圆产能、先进封装产能，以及通过客户认证的产出。最后一项往往最紧张，因为加速器客户需要经过验证的堆叠、可行的散热设计、经过测试的接口，以及与其发布窗口匹配的供货承诺。例如，美光 2027 年的 HBM 在年初之前就已售罄，价格和数量均已锁定。[^S271]

2016 年至 2020 年间，投资者的讨论大多可以归结为由智能手机和服务器驱动的一个 DRAM 周期和一个 NAND 周期。到 2026 年，HBM、服务器 DRAM、客户端 DRAM、企业级 SSD 和消费级 NAND 的变化速度各不相同，有时方向也不一致，本数据库的其余部分正是围绕这些分化来组织的。

## 来源

[^S001]: JEDEC publishes first LPDDR6 standard, Tom's Hardware, published 2025-07-10, https://www.tomshardware.com/pc-components/dram/jedec-publishes-first-lpddr6-standard-new-interface-promises-double-the-effective-bandwidth-of-current-gen
[^S002]: Micron takes the HBM lead with fastest ever HBM4 memory with a 2.8TB/s bandwidth, TechRadar, published 2025-10-02, https://www.techradar.com/pro/micron-takes-the-hbm-lead-with-fastest-ever-hbm4-memory-with-a-2-8tb-s-bandwidth-putting-it-ahead-of-samsung-and-sk-hynix
[^S003]: SK hynix completes development of next-gen HBM4, Tom's Hardware, published 2025-09-12, https://www.tomshardware.com/pc-components/dram/sk-hynix-completes-development-of-hbm4-2-048-bit-interface-and-10-gt-s-speeds-promised
[^S004]: Micron's industry-first PCIe 6.0 SSD promises sequential reads up to 28,000 MB/s, Tom's Hardware, published 2025-07-30, https://www.tomshardware.com/pc-components/ssds/microns-industry-first-pci-6-0-ssd-promises-sequential-reads-up-to-28-000-mb-s-245-tb-ssd-also-coming-for-those-who-need-capacity-more-than-cutting-edge-speed
[^S006]: Kioxia discontinues 2D NAND products, Tom's Hardware, published 2026-03-31, https://www.tomshardware.com/pc-components/ssds/kioxia-discontinues-2d-nand-products-last-shipments-to-be-made-in-2028-1980s-planar-nand-memory-reaches-end-of-life
[^S007]: SSDs now cost 16x more than HDDs due to AI supply chain crisis, Tom's Hardware, published 2026-01-22, https://www.tomshardware.com/pc-components/storage/ssds-now-cost-16x-more-than-hdds-due-to-ai-supply-chain-crisis
[^S008]: Vdura hikes its enterprise SSD pricing, Tom's Hardware, published 2026-04-10, https://www.tomshardware.com/pc-components/ssds/vdura-sharply-revises-its-enterprise-ssd-pricing-figures
[^S009]: The RAM pricing crisis has only just started, Tom's Hardware, published 2025-12-01, https://www.tomshardware.com/pc-components/dram/the-ram-pricing-crisis-has-only-just-started-team-group-gm-warns-says-problem-will-get-worse-in-2026-as-dram-and-nand-prices-double-in-one-month
[^S010]: New Silicon Motion SM2524XT chip brings 14 GB/s to mainstream SSDs, Tom's Hardware, published 2026-05-29, https://www.tomshardware.com/pc-components/ssds/new-silicon-motion-sm2524xt-chip-brings-14-gb-s-to-mainstream-ssds-6nm-dramless-controller-boasts-heavy-ai-pc-optimization-and-slashes-kv-cache-latency
[^S011]: MCFlash: Bulk Bitwise Processing in 3D NAND with Dynamic Sensing and Multi-level Encoding, arXiv, published 2026-05-06, https://arxiv.org/abs/2605.05119
[^S012]: AERO: Adaptive Erase Operation for Improving Lifetime and Performance of Modern NAND Flash-Based SSDs, arXiv, published 2024-04-16, https://arxiv.org/abs/2404.10355
[^S013]: Vertical NAND in a Ferroelectric-driven Paradigm Shift, arXiv, published 2025-12-17, https://arxiv.org/abs/2512.15988
[^S014]: STT-RAM-based Hierarchical In-Memory Computing, arXiv, published 2024-07-29, https://arxiv.org/abs/2407.19637
[^S015]: Analysis and Evaluation of Using Microsecond-Latency Memory for In-Memory Indices and Caches in SSD-Based Key-Value Stores, arXiv, published 2025-10-14, https://arxiv.org/abs/2510.12280
[^S016]: DDR5 SDRAM overview, Wikipedia, crawled 2026-06, no stable page publish date listed, https://en.wikipedia.org/wiki/DDR5_SDRAM
[^S017]: Memory hierarchy overview, Wikipedia, crawled 2026-04, no stable page publish date listed, https://en.wikipedia.org/wiki/Memory_hierarchy
[^S018]: Flash memory overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/Flash_memory
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S315]: Enterprise SSD Prices Run at 6.5x Last Year: VDURA Pegs a 30TB TLC Drive at $22,600, StorageReview, published 2026-08-18, https://www.storagereview.com/news/enterprise-ssd-prices-run-at-6-5x-last-year-vdura-pegs-a-30tb-tlc-drive-at-22600
[^S316]: JEDEC Previews Next-Generation DDR6 DRAM, JEDEC, published 2026-11-18, https://www.jedec.org/news/pressreleases/jedec%C2%AE-previews-next-generation-ddr6-dram-higher-performance-greater-capacity
[^S317]: JEDEC Releases New LPDDR6 Standard to Enhance Mobile and AI Memory Performance, JEDEC, published 2025-07-09, https://www.jedec.org/news/pressreleases/jedec%C2%AE-releases-new-lpddr6-standard-enhance-mobile-and-ai-memory-performance
[^S319]: Scaling Memory Bandwidth on AMD EPYC 9006 Server CPUs (white paper), AMD, dated 2026-11-09 (PDF creation date), https://www.amd.com/content/dam/amd/en/documents/epyc-technical-docs/white-papers/scaling-memory-bandwidth-on-amd-epyc-9006-server-cpus.pdf
[^S323]: The NVIDIA Vera CPU and NVIDIA Vera Rubin (Vera Performance Tuning Guide), NVIDIA, last updated 2026-11-13, https://docs.nvidia.com/dccpu/vera-perf-tuning-guide/vera-cpu-and-superchip.html
[^S331]: Micron Reportedly Rules Out 4F² DRAM Scaling, Backs 6F² and 3D DRAM in Next-Gen Memory Roadmap, TrendForce News, published 2026-10-22, https://www.trendforce.com/news/2026/10/22/news-micron-reportedly-rules-out-4f%C2%B2-dram-scaling-backs-6f%C2%B2-and-3d-dram-in-next-gen-memory-roadmap/
[^S332]: SK hynix Reportedly Joins Samsung in Licensing YMTC's Xtacking Technology as NAND Race Heats Up, TrendForce News, published 2026-11-25, https://www.trendforce.com/news/2026/11/25/news-sk-hynix-reportedly-joins-samsung-in-licensing-ymtcs-xtacking-technology-as-nand-race-heats-up
[^S333]: Kioxia Commences Sample Shipments of 10th-Generation BiCS FLASH Devices, Kioxia, published 2026-07-03, https://www.kioxia.com/en-jp/about/news/2026/20260703-1.html
[^S335]: The current state of Hybrid Bonding in 2026, Tom's Hardware, published 2026-09-02, https://www.tomshardware.com/tech-industry/semiconductors/hybrid-bonding-roadmap-examined
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
[^S337]: CXMT Accelerates 4F² DRAM Push, Eyes Year-End Server DDR5 RDIMM Launch, TrendForce News, published 2026-10-12, https://www.trendforce.com/news/2026/10/12/news-cxmt-accelerates-4f%C2%B2-dram-push-eyes-year-end-server-ddr5-rdimm-launch/
[^S339]: How Nvidia's $20 billion Groq 3 LPU deal reshapes the Nvidia Vera Rubin Platform, Tom's Hardware, published 2026-03-19, https://www.tomshardware.com/tech-industry/semiconductors/nvidias-20-billion-groq-deal-produces-its-first-chip
