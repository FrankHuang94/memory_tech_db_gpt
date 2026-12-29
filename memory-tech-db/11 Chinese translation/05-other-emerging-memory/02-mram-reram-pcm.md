# MRAM、ReRAM 与 PCM：新兴非易失性存储器现状

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../05-other-emerging-memory/02-mram-reram-pcm.md)

## 核心要点

- **嵌入式应用已形成三大阵营。** 英飞凌为其 28 nm 车规微控制器选择了 RRAM；意法半导体（ST）把相变存储器做到了 18 nm；台积电、三星和格芯（GlobalFoundries）提供嵌入式 MRAM。没有一种候选技术能在成本上威胁独立式 NAND。[^S442][^S446][^S447]
- **MRAM 和 RRAM 均已达到车规认证水平。** 三星报告了 8 nm、Auto Grade 1 等级的 eMRAM，位单元面积 0.017 µm²。英飞凌报告其 RRAM 在 175°C 下数据保持超过 1,000 小时，并可承受 25 万次代码改写。[^S442][^S446]
- **MRAM 正向缓存推进。** 台积电在 IEDM 2026 上披露了位单元面积 0.0187 µm² 的 16 nm 宏单元，以及写入时间低于 10 ns 的 128 Mb 测试芯片，目标是 5 nm 节点的末级缓存。[^S442]
- **Weebit 的 ReRAM 接近首次量产，但尚未实现。** 三家客户已流片，其中两家正在测试可工作的芯片，目标 2027 年量产。被授权方包括德州仪器、安森美（onsemi）、DB HiTek 和 SkyWater。[^S445]
- **Everspin 需求强劲，法律成本沉重。** 2026 年第三季度营收创下 2,060 万美元的纪录，增长 47%，部分原因是 NOR 闪存短缺。1,250 万美元的美国出口管制罚款将计入第四季度。[^S443][^S444]

每当嵌入式闪存、SRAM 漏电、NOR 启动存储密度、模拟计算或恶劣环境下的数据保存成为系统瓶颈，磁阻存储器（MRAM）、阻变存储器（ReRAM）和相变存储器（PCM）这几种非易失性候选技术就会重新受到关注。它们并不是可以互换的“通用存储器”。MRAM 在耐久性和写入速度要求高的场合最强。ReRAM 最适合以简单的后道金属互连（BEOL）单元低成本替代嵌入式闪存。PCM 在一家大型供应商处已有真正的嵌入式业务，另外还在模拟存内计算研究中发挥作用。[^S112][^S116][^S447][^S123]

```mermaid
flowchart LR
    Need["系统需求"] --> Speed["快速持久写入"]
    Need --> Embedded["28 nm 及以下嵌入式 NVM"]
    Need --> Analog["模拟权重存储/存内计算"]
    Speed --> MRAM["MRAM<br/>MTJ 磁化状态"]
    Embedded --> MRAM
    Embedded --> ReRAM["ReRAM<br/>氧化物导电细丝状态"]
    Embedded --> PCM["PCM<br/>非晶态/晶态"]
    Analog --> PCM
    Analog --> ReRAM
    MRAM --> Use1["航天、工业、车规 MCU<br/>末级缓存研究"]
    ReRAM --> Use2["车规 MCU、电源管理<br/>边缘 AI 代码与数据"]
    PCM --> Use3["ST Stellar 与 STM32V8 MCU<br/>模拟计算研究"]
```

## 技术概览

MRAM 用磁隧道结（MTJ）存储一个位元。翻转型（Toggle）MRAM 靠磁场翻转位元；自旋转移矩 MRAM（STT-MRAM）则由自旋极化写入电流把角动量传递给自由磁性层。这种单元具有非易失性，可按字节寻址，耐久性高，速度也足够快，在许多嵌入式系统中可以当作持久化 SRAM 使用。Everspin 的产品目录涵盖这两类，密度从 128 Kb 到 1 Gb，接口包括 SPI、xSPI、DDR3 和 DDR4，异步器件的速度为 35–45 ns。[^S112]

ReRAM 通过改变介质层或氧化物层的电阻来存储位元。按 Weebit 的说明，其结构是两个电极之间夹一层薄氧化物。先经成形（forming）步骤产生导电细丝，再用正电压把单元置为低阻态，用负电压切断细丝。[^S118]因此，ReRAM 的难点更多在于材料和离散性，而非电容微缩。氧化物型的“OxRAM”正在压过金属细丝型的“CBRAM”，因为其材料在 CMOS 晶圆厂中很常见，高温下的数据保持能力也更好。[^S446]

PCM 让硫系化合物在高阻非晶态与低阻晶态之间切换，以此存储数据。其电导可以编程到近似连续的多个级别，所以 PCM 反复出现在存内计算研究中。编程由热驱动，能耗、漂移、耐久性和热约束因而主导了器件路线图。[^S121]2026 年的一篇综述把长期目标定为：通过 10 nm 以下的有效体积，把切换能量降到目前每位数十飞焦的水平以下；文章同时提醒，接触、界面和寄生效应仍是现实限制。[^S121]

铁电存储器是第四种候选技术。商用 FeRAM 采用 PZT 材料，停留在 130 nm 附近。氧化铪锆（HZO）突破了这一限制，CEA-Leti 已用它演示了 22 nm FeRAM。[^S446]

## 代工厂与 IDM 的进展

| 供应商 | 技术与节点 | 2026 年 12 月状态 |
|---|---|---|
| 英飞凌（与台积电合作） | RRAM，28 nm 车规 MCU | 用作车规 MCU 产品的程序与数据存储器[^S442][^S446] |
| 意法半导体 | PCM，18 nm FD-SOI | 用于 Stellar 车规 MCU；配备 4 MB 的 STM32V8 宣布 2026 年第一季度供货[^S447] |
| 三星代工 | eMRAM，8 nm FinFET | 平台通过 Auto Grade 1 认证；第二代在 IEDM 2026 上发表[^S442] |
| 台积电 | 16 nm eMRAM；RRAM | 已报告 Universal MRAM 测试芯片；16 nm 工艺也用于 Everspin 的下一款产品[^S442][^S443] |
| 格芯 | 22FDX 上的 eMRAM（AutoPro150）；RRAM | eMRAM 已量产；eMRAM2.0 在规划中，未公布日期[^S448] |
| 联华电子（UMC） | RRAM 与 MRAM | 两者均提供；RRAM 主推代码存储和电源管理芯片（PMIC）[^S446] |
| SkyWater、DB HiTek | Weebit ReRAM，130 nm | 已通过认证，可作为授权 IP 使用[^S116][^S117] |

驱动力是共同的。嵌入式闪存到 28 nm 左右便不再具备经济上的微缩空间，FinFET 微控制器也没有 NOR 可选。[^S446]英飞凌称选择 RRAM 的理由是工艺复杂度低、成本低、不受磁干扰，且与晶圆厂兼容。[^S442]其技术专家补充说，公司内部正在研究以 MRAM 替代 SRAM。[^S446]Everspin 的 CEO 也看到类似的分工：客户在商用产品上选 RRAM，在性能和可靠性要紧的场合选 MRAM。[^S446]

PCM 的位置更窄。英飞凌 7 月对 Semiconductor Engineering 表示，没有看到把 PCM 引入 FinFET 节点的动作；新思科技（Synopsys）则称客户需求太弱，不足以支撑开发存储器编译器。于是 ST 成为 PCM 在平面和 FD-SOI 工艺上的主要商业推动者。[^S446]ST 宣称，其 PCM 的存储器面积只有 MRAM 或 RRAM 的一半，代码区可写 1 万次，数据区可写 10 万次，数据保持 20 年。[^S447]

## MRAM：商业利基，而非 DRAM 替代品

要观察独立式 MRAM，Everspin 是最清楚的公开样本。2026 年第三季度营收 2,060 万美元，同比增长 47%，其中产品销售 1,690 万美元，毛利率 51.4%。第四季度指引为 2,150–2,250 万美元。[^S443]需求来自工业自动化、RAID 存储、医疗和能源管理。管理层还表示，由于晶圆厂正把 NOR 产能转为 DRAM，分销商在寻求用 MRAM 替代 NOR 闪存。[^S443]DRAM 短缺因此间接为 MRAM 带来了一些出货量。

制约因素也很明显。该季度诉讼费用为 600 万美元，案件定于年底由行政法官审理。[^S443]12 月 15 日，美国商务部工业与安全局（BIS）批准了约 1,250 万美元的和解，涉及 2021 年至 2023 年间经分销商向俄罗斯和两家列入实体清单的中国公司出货的 42 笔交易。Everspin 此前仅计提 270 万美元，9 月底持有现金 4,300 万美元。[^S444]

路线图取决于两个制造项目。Everspin 正在微芯科技（Microchip）位于俄勒冈州格雷沙姆的晶圆厂建立 MRAM 制造能力，首批通过认证的 Toggle 芯片最迟在 2027 年下半年产出，STT 产品最迟在 2028 年上半年推出。与此同时，公司计划在 2027 年上半年推出基于台积电 16 nm FinFET 工艺的 256 Mb xSPI 原型，这是其代码与数据合一的 UNISYST 系列首款产品，后续将推出 1 Gb 至 8 Gb 器件。公司还演示了接在 CXL 控制器后面、用作持久写缓冲的 MRAM，并担任 JEDEC LPDDR 持久内存任务组主席。采用 LPDDR6 接口的 MRAM 预计 2028 年底前送样，2029 年产生早期收入，因此不影响近期业绩。[^S443]

军工与航空航天仍是战略支点。2026 年 4 月，Everspin 宣布与一家美国主承包商签订为期两年半、总额 4,000 万美元的协议，提供 Toggle 工艺能力和工程服务。[^S113]Avalanche Technology 瞄准同样的买家。其 IEDM 2026 论文介绍了一款单片 2 Gb STT-MRAM，可堆叠至 16 Gb，在测试范围内未观察到重离子引起的闩锁、功能中断或位翻转。[^S442]这类产品赢得设计导入，通常是因为可以省去电池、记录每一个事件而不磨损闪存，或在辐射、高温下保持状态。

嵌入式 MRAM 的机会更大。三星 8LPU 平台提供 Auto Grade 1 等级的 eMRAM，密度约 20 Mb/mm²，面向 AI 微控制器和汽车区域控制器。[^S442]格芯为 AutoPro150 给出的指标是：最高 50 万次写入循环，读取时间低于 10 ns，工作温度最高 150°C。[^S448]Meta Reality Labs 在一款用于 AI 可穿戴设备的三层图像传感器中，把 4 MB eMRAM 与 10 MB SRAM 放在一起，说明系统公司已把它当作常规设计选项。[^S442]台积电低于 10 ns 的写入速度瞄准片上末级缓存，SRAM 密度在该领域的提升已跟不上逻辑电路。[^S442][^S446]

技术上限在于写入电流。STT-MRAM 必须提供足够电流才能可靠翻转 MTJ；单元越小，写入电流、数据保持、耐久性与干扰之间的取舍就越苛刻。自旋轨道矩（SOT）MRAM 把读写路径分开，通常要付出面积或集成难度上的代价。中国研究机构在 IEDM 2026 上报告了器件翻转时间为 1 ns 的 16 Kb 无外磁场 SOT 阵列，以及由四颗裸片堆叠而成的 8 Mb SOT 存内计算系统。[^S442]更早的一款 28 nm SOT 宏单元在事件驱动型工作负载上报告了 243.6 TOPS/W。[^S120]电压控制（VCMA）MRAM 是另一条分支。复旦大学与 Inston 的宏单元用作存内注意力引擎，报告翻转时间 0.55 ns、每位写入能耗 30 fJ、耐久性超过 10^12 次。[^S442]这些下一代研究很大一部分来自中国研究机构和初创公司。Everspin 销售负责人 7 月表示没有听说过商用 SOT 产品，Semiconductor Engineering 则认为商用很可能还要数年。[^S446]

对半导体设备投资者而言，MRAM 的核心是 BEOL 模块中的磁性材料控制，包括 MTJ 沉积、隧穿势垒均匀性、退火和缺陷控制。泛林集团指出，磁性叠层的图形化往往需要用离子束刻蚀代替常规等离子体刻蚀，且热预算很紧。[^S446]这种工艺复杂度限制了 MRAM 成为大宗存储技术的速度。

## ReRAM：嵌入式闪存的替代出路

ReRAM 最有说服力的用途，是在嵌入式闪存难以为继的地方充当嵌入式非易失性存储器，而非替代 SSD。规模化的参照是英飞凌：其 28 nm RRAM 读取时间 15.2 ns，工作温度 -40°C 至 160°C，可覆盖其嵌入式闪存的任务剖面。[^S446][^S442]这一证据很有分量，因为汽车代码存储是最难通过的认证目标之一。

Weebit Nano 是专注于这项技术的上市公司，向其他厂商授权。

| Weebit 里程碑 | 状态 |
|---|---|
| SkyWater S130 | 通过 JEDEC 与 AEC-Q100 认证；256 Kb 宏单元，读取低于 20 ns，10 万次循环，125°C 下保持 10 年[^S116] |
| DB HiTek 130 nm BCD | 已通过认证；64 Kb 至 1 Mb，读取低于 25 ns，1 万次循环，可扩展至 10 万次，增加两张掩模[^S117] |
| 安森美 | 已在安森美美国晶圆厂制成功能正常的测试芯片；2026 年第三季度开始认证[^S445] |
| 德州仪器 | 2025 年 12 月获授权，用于先进嵌入式节点；技术转移按计划推进[^S119][^S445] |
| 产品客户 | 三家流片，两家在验证芯片；首次量产目标为 2027 年[^S445] |

2026 财年营收增长 246%，约 1,070 万美元；公司 9 月底持有约 1.155 亿美元。[^S445]收入仍以授权费和工程费为主。管理层希望 2027 年开始收取版税，这才是对该商业模式的检验。首个制成芯片的设计是美国初创公司 Overlord Labs 面向边缘设备的电池智能芯片，由 DB HiTek 制造。[^S445]Weebit 还与两家客户签约，探索 ReRAM 存内计算，并称距离商业产品还需大量研发。[^S445]

电源管理芯片或汽车混合信号控制器不需要 GB 级容量，它们需要的是小型非易失性阵列，既能省去嵌入式闪存（eFlash）衍生工艺，又能承受热应力。ReRAM 位于逻辑器件之上，代工厂无须改动前道晶体管。Weebit 称只需增加两张掩模，而嵌入式闪存约需十张。[^S445]

看空的理由是离散性和认证时间。细丝型存储器必须控制成形电压、置位/复位分布、保持漂移、干扰和阵列良率。写入速度是另一项限制；身为竞争对手的 Everspin CEO 称，RRAM 的写入速度接近闪存，甚至更慢。[^S446]Mb 级宏单元比多 Gb 裸片更容易依靠冗余和校准来弥补。ReRAM 最具投资价值的定位是工艺 IP，而不是在每位成本上挑战 NAND。

研究界正设法抬高这一上限。联华电子与阳明交通大学报告了基于 16 nm FinFET 平台的增益单元 RRAM，在 1 V 下读取时间为 24 ns。清华大学预测 32 层 3D RRAM 可达 828 Mb/mm²，但该数值来自以实际制成器件校准的仿真，而非同等规模的可工作阵列。[^S442]

## PCM：一家商业推动者与研究角色

傲腾（Optane）/3D XPoint 的终结让 PCM 的历史更为复杂，详见 [04-3d-xpoint-optane-postmortem.md](04-3d-xpoint-optane-postmortem.md)。嵌入式 PCM 是另一条线，仍在延续。ST 在 Stellar 车规微控制器中出货 PCM，并通过 18 nm 的 STM32V8 把它带入通用产品。ST 称，SpaceX 为 Starlink 硬件选用该器件，这种存储器是主要原因之一。[^S447]这里说的是几 MB 的代码存储，不是 DIMM。

研究界一再回到 PCM，是因为单元电导可以充当模拟权重。IBM 相关团队的工作是参照基准：一款采用 14 nm CMOS 和后道 PCM 的 64 核混合信号芯片，在 8 位矩阵向量乘法上报告了最高 63.1 TOPS、9.76 TOPS/W 的结果。[^S123]在 IEDM 2026 上，米兰理工大学与 ST 报告了带双极型选择器的 28 nm FD-SOI 阵列。与常规 1T1R 阵列相比，其电导离散性降至 1/3.6，单元面积减半，在 ResNet 和 ALBERT 模型上的精度接近软件水平。[^S442]

其他论文坦承了局限。2025 年 11 月的一项研究认为，PCM 主存仍受写入能耗高和耐久性压力之苦，因此需要通过编码减少位翻转。[^S124]2025 年 9 月的一篇论文研究了低至 5 K 的 PCM，用于存内计算、量子系统配套和深空电子设备，这同样是专门领域。[^S122]

PCM 也与半导体设备相关。硫系化合物沉积、加热器与接触的几何结构、选择器器件、封盖保护和热隔离都很重要。如果漂移破坏了多级状态，或热约束与可靠性相冲突，再好的器件也可能做不成产品。

## 铁电存储器与仅选择器存储器

HZO 的研究已超出嵌入式 FeRAM 的范围。SK 海力士在 IEDM 2026 上展示了 176 层铁电 NAND 的芯片级操作，并预计较低的导通电压可使每位读取能耗降低 32%。[^S442]美光早先的 32 Gb 铁电 NVDRAM 尚未商业化。[^S446]仅选择器存储器是一种把数据存放在选择器本身的交叉点单元，已展示的存储窗口超过 1.4 V，耐久性超过 5 x 10^10 次。[^S442]这些都是研究成果，没有产品日期。

## 对比定位

| 属性 | MRAM | ReRAM | PCM |
|---|---|---|---|
| 存储机制 | 磁隧道结状态 | 氧化物细丝电阻 | 硫系化合物的物相 |
| 商业重心 | 分立器件；代工 eMRAM | 车规 MCU；授权给代工厂的 IP | ST 微控制器 |
| 近期最佳用途 | 恶劣环境数据保存、日志记录、FinFET MCU、缓存研究 | 替代 eFlash、修调参数、启动、混合信号 | 高密度 MCU 代码存储；模拟权重 |
| 主要限制 | 写入电流、磁性叠层成本、抗磁场能力的顾虑 | 离散性、写入慢、认证 | 写入能耗、漂移、无 FinFET 路线图 |
| 半导体设备关联 | MTJ 沉积、离子束刻蚀、量测 | BEOL 氧化物模块，额外掩模少 | 硫系化合物沉积、加热器、选择器 |

这些技术都不会改变 DRAM、NAND 或 HBM 的供需周期。对比规模即可说明：同一时期，Everspin 创纪录的季度营收为 2,060 万美元，而 DRAM 行业营收为 1,926 亿美元。[^S443][^S274]

## 集成经济性与认证

决定能否被采用的，很少是单个单元的基准测试，而是工艺风险、工艺设计套件（PDK）成熟度、测试配套、认证数据，以及客户是否愿意重新设计子系统。Weebit 将其 ReRAM 定位为成本效益高、易于集成到 CMOS 晶圆厂的方案，嵌入式 IP 已可提供，独立式芯片正在开发。[^S115]商业上的关键问题是，代工厂能否把它作为受支持的选项交付，并配齐时序模型、可靠性工艺角、纠错码（ECC）指南和量产测试流程。

MRAM 的测试基础设施正在成熟。2026 年 12 月，西门子为格芯的 eMRAM 增加了经过认证的内建自测试、修调和修复功能，已完成硅验证，并有客户正在部署。[^S448]有没有这类支持，决定了它是工艺库中的标准选项，还是定制模块。

两种技术的卖点恰好相反。MRAM 把特殊磁性材料带进后道，系统必须把耐久性、写入速度或本土制造看得比每位成本更重。ReRAM 则希望成为代工厂的常规工艺，额外掩模少，与模拟工艺流程兼容，因此竞争对象是 eFlash 的工艺复杂度。[^S116][^S117]用作模拟矩阵引擎的 PCM 能够支撑更复杂的器件，因为它替代的不只是存储单元，还有数据搬运和乘法运算的能耗。[^S123]

## 对软件与系统的影响

MRAM 通常可以接在普通的内存映射接口或串行接口后面，只需少量软件改动就能替代电池供电的 SRAM 或 NOR。ReRAM 宏单元可能改变启动 ROM、固件更新和修调流程，但仍在常规 SoC 设计范围内。两者写入前都不需要块擦除，因此可缩短空中升级（OTA）时间。[^S446]用于模拟计算的 PCM 或 ReRAM 影响更大，因为应用必须容忍电导噪声、漂移、有限精度和重新校准。

这一差别解释了为什么产品进展与研究热度并不同步。买家购买的是通过认证的宏单元、持久内存器件，或软件路径可信的计算加速器，而不是某种器件类型。

## 需要跟踪的失效模式

MRAM 的失效模式包括写入裕量、热稳定性、读干扰、介质击穿和工艺波动。如果某条路线图宣称兼具 SRAM 般的速度、闪存般的密度和可忽略的写入能耗，就应披露数据保持、温度、耐久性和干扰方面的假设。台积电的表述值得参考：它分别提供高数据保持的“FLASH-plus”设置和高耐久性的“RAM-like”设置，二者不能同时兼得。[^S442]

ReRAM 的失效模式体现在统计分布上，包括成形电压、电流离散、卡死位、保持漂移和循环间波动。因此，公开的产品页面强调的是 Kb 到 Mb 级宏单元、温度和代工工艺，而不是 Tb 级密度。[^S116][^S117]

PCM 的失效模式与热和模拟特性有关。用于二值存储时，约束来自写入能耗和耐久性；用于模拟计算时，漂移和电导噪声成为模型精度的上限，所以缩小有效体积和加强热约束十分重要。[^S121]

## 2027–2028 年关注点

1. **首笔版税。** 如果 Weebit 的产品客户在 2027 年实现量产，其授权模式便得到验证。
2. **Everspin 的执行力。** 2027 年上半年的 16 nm xSPI 原型、2027 年下半年的格雷沙姆芯片，以及诉讼和出口管制事项的了结。
3. **车用出货量。** 英飞凌 RRAM 以及三星或格芯 eMRAM 装入量产车辆，而不只是平台通过认证。
4. **MRAM 末级缓存。** 如果有具名处理器设计采用台积电或三星 MRAM 作为缓存，将是其首次用于专门领域之外。
5. **NOR 供应。** NOR 产能若继续转向 DRAM，将把更多启动和代码存储需求推向 MRAM 和 ReRAM。

新兴 NVM 的成功，来自消除某项系统成本，例如电池供电的 SRAM、嵌入式闪存的工艺复杂度或片外启动器件。如果没有整个系统层面的理由，却要求买家替换廉价、成熟、大批量的层级，它就会失败。

## 来源

[^S112]: Everspin MRAM products and persistent solutions, published Copyright 2026, no stable page publish date listed, https://www.everspin.com/products
[^S113]: Everspin executes $40M agreement for Mil-Aero MRAM applications, published 2026-04-30, https://www.everspin.com/news/everspin-executes-40m-agreement-mil-aero-mram-applications
[^S115]: Weebit ReRAM technology overview, published Copyright 2026, no stable page publish date listed, https://www.weebit-nano.com/technology/overview/
[^S116]: Weebit ReRAM NVM in SkyWater 130nm CMOS, published Copyright 2026, no stable page publish date listed, https://www.weebit-nano.com/products/embedded-reram-ip/weebit-reram-nvm-in-skywater-130nm-cmos/
[^S117]: Weebit ReRAM NVM in DB HiTek 130nm BCD, published Copyright 2026, no stable page publish date listed, https://www.weebit-nano.com/products/embedded-reram-ip/wbt-dbh-db130lva-reram-rram/
[^S118]: Weebit ReRAM bitcell technology overview, published Copyright 2026, no stable page publish date listed, https://www.weebit-nano.com/technology/reram-bitcell/
[^S119]: Texas Instruments licenses embedded ReRAM from Weebit Nano, TechRadar, published 2026-01-16, https://www.techradar.com/pro/reram-is-the-replacement-for-nand-flash-usd170-billion-us-tech-company-backs-tiny-startup-in-race-to-find-the-holy-grail-of-universal-memory
[^S120]: An Event-Driven Spiking Compute-In-Memory Macro based on SOT-MRAM, arXiv, published 2025-11-05, https://arxiv.org/abs/2511.03203
[^S121]: Energy and Scaling Limits of Phase-Change Memory, arXiv, published 2026-05-27, https://arxiv.org/abs/2605.28336
[^S122]: Cryogenic In-Memory Computing with Phase-Change Memory, arXiv, published 2025-09-26, https://arxiv.org/abs/2509.22511
[^S123]: A 64-core mixed-signal in-memory compute chip based on phase-change memory for deep neural network inference, arXiv, published 2022-12-06, https://arxiv.org/abs/2212.02872
[^S124]: WIRE: Write Energy Reduction via Encoding in Phase Change Main Memories, arXiv, published 2025-11-07, https://arxiv.org/abs/2511.04928
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S442]: 2026 IEDM Technical Program (version 3, abstracts for the 12-16 December 2026 conference), IEEE IEDM, published 2026-11, exact day not listed, https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf
[^S443]: Everspin (MRAM) Q3 2026 Earnings Call Transcript, The Motley Fool via Yahoo Finance, published 2026-10-29, https://finance.yahoo.com/markets/stocks/articles/everspin-mram-q3-2026-earnings-154454269.html
[^S444]: Everspin to pay $12.5 million to settle US export violations over MRAM shipments to Russia and China, MRAM-Info, published 2026-12-19, https://www.mram-info.com/everspin-pay-125-million-settle-us-export-violations-over-mram-shipments-russia-and-china
[^S445]: Weebit Nano reports a strong quarter as two customers test ReRAM silicon ahead of 2027 production, RRAM-Info, published 2026-10-23, https://www.rram-info.com/weebit-nano-reports-strong-quarter-two-customers-test-reram-silicon-ahead-2027-production
[^S446]: New Nonvolatile Memory Winners Emerge, Semiconductor Engineering, published 2026-07-16, https://semiengineering.com/new-nonvolatile-memory-winners-emerge/
[^S447]: STM32V8, the first 18-nm Cortex-M85 with PCM, The ST Blog, STMicroelectronics, published 2025-11-18, https://blog.st.com/stm32v8/
[^S448]: Siemens and GlobalFoundries advance production testing for embedded MRAM, IN Electronics & Design, published 2026-12-21, https://www.inelectronics.co.uk/siemens-and-globalfoundries-advance-production-testing-for-embedded-mram/
