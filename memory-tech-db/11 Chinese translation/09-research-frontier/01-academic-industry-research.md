# 学术界与产业界研究前沿

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../09-research-frontier/01-academic-industry-research.md)

## 核心要点

- DRAM 架构之争已公开摆上各大主流会议。三星在 VLSI 2026 上展示了 16 层垂直堆叠 DRAM，随后在 IEDM 2026 上给出设计准则；SK 海力士则展示了无电容 4F² 单元，在 85 °C 下数据保持时间为 170 秒。[^S442][^S562]
- ISSCC 2027（2 月 14 日至 18 日）将把中韩两国的存储器论文排在一起。三星的 17 Gb/s HBM4E 之后是华为的定制 HBM，长鑫存储（CXMT）的垂直栅 DDR5 之后是 SK 海力士的同类产品。[^S561][^S564]
- 晶圆键合是贯穿各项研究的共同主线。在 2026 年和 2027 年的会议日程中，三星、SK 海力士、长鑫存储、华为、imec 等机构关于 DRAM、NAND、高带宽内存（HBM）以及逻辑芯片上堆叠内存的论文都采用了这项技术。[^S442][^S561][^S562]
- NAND 研究的重点已从层数转向沟道电流、数据保持和能耗。结晶化沟道、钼栅、五层单元（PLC）和铁电 NAND 是 IEDM 2026 的主要议题。[^S442]
- ISSCC 2027 录用的 28 篇存储器论文中，中国占 8 篇；在全部录用论文中，中国占 45.3%。韩国以 12 篇居存储器类别首位。[^S564]
- 会议成果目前仍只是未来产品的候选方案。3D DRAM、无电容 DRAM 和铁电 NAND 的各项研究都没有公布量产日期。

当前最值得关注的存储器研究横跨器件、电路、封装和系统：3D DRAM 集成、HBM 散热、CXL 内存分层、NAND 存内处理、新兴存储器、芯粒封装的 EDA 工具，以及面向非均匀内存的软件运行时。本章说明早期信号出现在哪里，以及应如何解读。

```mermaid
flowchart TB
    Device["器件/工艺研究<br/>IEDM、IMW、imec、KAIST"] --> Circuit["电路与宏单元研究<br/>ISSCC、VLSI、厂商论文"]
    Circuit --> Package["3D/封装研究<br/>混合键合、HBM、CoWoS"]
    Package --> System["系统/软件研究<br/>CXL、PIM、推理、数据库"]
    System --> Product["厂商路线图<br/>HBM、3D NAND、CXL、AI SSD"]
    Product --> Device
```

研究成果应看作一个逐级筛选的漏斗。器件论文证明某种机理成立；电路论文在硅片上验证阵列、宏单元或接口；封装论文证明组装或散热可行；系统论文证明对实际负载有价值；厂商路线图表明意向；客户认证才说明商业上真正成立。存储市场常常对第一阶段反应过度，又低估后面的认证周期。

## 会议概览

各主要会议的侧重不同。IEDM 覆盖器件与工艺集成。[^S240]ISSCC 只接收有硅片实测数据的设计，因此其中的企业论文所描述的技术，往往距产品只有几年。[^S564]VLSI 研讨会兼顾两者。IEEE 国际存储器研讨会（IMW）专注于存储器件与可靠性。Hot Chips 展示已经出货或即将出货的架构。

```mermaid
flowchart LR
    IEDM["IEDM<br/>器件、工艺、可靠性"] --> Memory["存储器路线图信号"]
    ISSCC["ISSCC<br/>电路、宏单元、接口"] --> Memory
    IMW["IMW<br/>存储器专业论坛"] --> Memory
    VLSI["VLSI / Hot Chips<br/>架构与集成"] --> Memory
    Vendor["三星/SK 海力士/美光/铠侠/imec 论坛"] --> Memory
```

### IEDM 2026（12 月 12 日至 16 日，旧金山）

下表各条均出自会议官方技术日程。[^S442]

| 论文 | 机构 | 结果 | 解读 |
|---|---|---|---|
| 11-1 | SK 海力士 | 无电容 4F² 垂直栅浮体单元；85 °C 下保持 170 秒，25 °C 下保持 8,000 秒；流程与其 1T1C 垂直栅工艺兼容 | 仍处器件阶段。摘要未给出阵列规模、读出裕量或耐久性。 |
| 11-2 | 三星 | 垂直堆叠 DRAM 的设计策略，并有制成的 16 层器件佐证；涉及位线屏蔽、四种保持模式、外围电路键合在单元之上 | 迄今对 3D DRAM 集成难题最完整的公开阐述。 |
| 11-3 | imec | 用仅含阵列的裸片加一颗 CMOS 裸片构成 HBM，采用间距小于 2 µm 的混合键合；仿真的 20 层堆叠位密度为 1.42 倍，能效为 3.66 倍 | 测试样件加仿真。指向晶圆键合 DRAM 的最终形态。 |
| 11-4 | 东京大学 | 48 颗裸片的正交堆叠，不用硅通孔（TSV）；84 GB，3.1 TB/s，1.10 pJ/b | 组装概念，凸块间距 130 µm。 |
| 11-6 | SK 海力士 | 176 层 NAND 采用结晶化沟道；单元电流为 3 倍，可扩展到 500 层字线以上 | 可能用于 375 层之后的节点。 |
| 11-7 | 三星 | 第九代 2Tb QLC，耐久性和数据保持接近 TLC，采用钼栅 | 接近产品。 |
| 11-8 | Solidigm | 浮栅 PLC 从 192 层扩展到 240 层，30.9 Gb/mm² | 与 ISSCC 2027 的一篇芯片论文相呼应。 |
| 2-1 | SK 海力士 | 芯片级 176 层铁电 NAND；预计单位位元能耗降低 32% | 研究阶段。 |
| 14-1 | SK 海力士、佐治亚理工学院、加州大学圣迭戈分校 | 在 16 层 HBM 中采用 3D DRAM 的系统研究 | 厂商正在评估把氧化物沟道和铁电方案用于堆叠内存。 |
| 14-4 | 北京大学 | 仿真显示，热协同设计可把允许的 HBM 容量从 121 GB 提高到 818 GB | 仅为仿真。 |
| 35-1 | 佐治亚理工学院 | 预测 3D DRAM 的行锤击（RowHammer）阈值约为 57,000 次，列干扰阈值约为 120,000 次 | 堆叠单元的可靠性预警。 |
| 39-5 | SK 海力士 | 12 层 HBM4 封装，以及一种集成冷却元件，仿真中结温降低 20–30% | 把 iHBM 概念与封装实测工作联系起来。 |

### VLSI 2026（6 月 14 日至 18 日，檀香山）

会议技术日程列出了三星首个实验性 16 层堆叠 DRAM，采用环绕栅极晶体管、水平电容和键合的外围电路晶圆。[^S562]SK 海力士报告了其 4F² 垂直栅 DRAM 的数据保持与读出数据，该设计采用位线屏蔽和共享背栅。三星还介绍了用于其 HBM4 裸片的 11 nm 级单元晶体管，以及键合两片单元晶圆制成的 900 层级 NAND。闪迪讨论了 1,000 层以上 NAND 的子块操作。SAIMEMORY、英特尔、力积电和爱普科技（AP Memory）展示了九层熔融键合 DRAM 堆叠，每层硅厚约 3 µm，传输能耗低于 0.7 pJ/bit。[^S562]最后这篇论文，正是三大供应商之外构建 HBM 替代方案的技术基础。

### ISSCC 2026 与 ISSCC 2027

| 主题 | ISSCC 2026（2 月） | ISSCC 2027（2 月 14 日至 18 日） |
|---|---|---|
| HBM | 三星 36GB HBM4，3.3 TB/s（15.6） | 三星 48GB HBM4E，单引脚 17 Gb/s（22.5）；华为 64 通道、4,096 DQ 定制 HBM，控制器置于堆叠内，五层晶圆键合（22.6）；三星用于定制 HBM 的 4 nm PHY（22.7） |
| 垂直单元 DRAM | 三星 4F²，单元置于外围电路之上，铜混合键合（15.10） | 长鑫存储 32Gb DDR5，9.2 Gb/s，环绕栅单元，铜混合键合（22.8）；SK 海力士 16Gb DDR5，垂直栅，熔融键合，深硅通孔（22.9） |
| LPDDR 与 GDDR | SK 海力士 1c 制程 14.4 Gb/s LPDDR6（15.7）；三星 12.8 Gb/s LPDDR6，带逐行激活计数（15.8）；SK 海力士 48 Gb/s GDDR7（15.9） | 三星 16GB LPDDR5X 存内计算（PIM）器件，614 GB/s（15.2）；长鑫存储 17.6 Gb/s LPDDR6 接口（39.1） |
| NAND | 闪迪与铠侠 2Tb QLC，37.6 Gb/mm²（15.1） | SK 海力士 375 层 1Tb TLC（30.1）；铠侠 128Gb SLC，440 万 IOPS/W（30.2）；三星 5XX 层 1.5Tb TLC，42 Gb/mm²（30.3）；Solidigm 240 层 2.5Tb PLC（30.4） |

论文题目和数据均来自会议官方日程。[^S561][^S563]17 Gb/s 和 9.2 Gb/s 属于会议成果，不应理解为产品额定值。华为的论文没有披露容量、单引脚速率和 DRAM 晶圆来源。ISSCC 2027 共收到 1,029 篇投稿，录用 274 篇。[^S564]

### Hot Chips 2026（8 月）

美光、三星和 SK 海力士都在 Hot Chips 上发表了 HBM 或内存演讲。SK 海力士阐述了封装极限，并把混合键合的采用时间定在 HBM5 或更晚。[^S336][^S572]三星提出三阶段路径：首先在先进逻辑制程的基底裸片上缩小裸片间接口；其次在基底裸片中加入处理单元；最后是直接堆叠在处理器上的 zHBM。[^S573]此外，imec 在 5 月报告了一种采用氧化物半导体沟道的 3D 电荷耦合器件（CCD）存储器，定位为 DRAM 与 NAND 之间的缓冲层。[^S247]

## 3D DRAM 与垂直电容替代方案

平面微缩受制于电容面积、漏电、读出裕量和成本，因此 3D DRAM 是 DRAM 最重要的远期方向。SK 海力士 2025 年的路线图把它放在 2030 年前后。[^S036]美光列出了两代 3D DRAM，但没有给出日期；The Elec 报道称，三星计划在三代 4F² 之后转向 3D DRAM。[^S566][^S569]路线图详见 [DRAM 微缩：4F² 与 3D DRAM](04-dram-scaling-4f2-3d-dram.md)。

证据已从材料推进到器件。2025 年，imec 与根特大学在 300 mm 晶圆上生长出 120 层硅/硅锗叠层，这是制作堆叠单元的前提。[^S241]2026 年，三星报告了 16 层结构的实验结果，并开始公开由此带来的问题：相对位线之间的耦合、浮体漏电，以及单元晶圆与外围电路晶圆之间的套刻。[^S442][^S562]

```mermaid
flowchart TB
    Cap["平面 1T1C 的微缩压力"] --> Vert["垂直 DRAM 概念"]
    Vert --> Epi["外延多层膜<br/>Si/SiGe、应力控制"]
    Vert --> Mono["单片 3D DRAM<br/>垂直器件集成"]
    Vert --> CCD["类 3D CCD 缓冲存储器<br/>块访问、CXL 设想"]
    Epi --> Gate["可制造性关口"]
    Mono --> Gate
    CCD --> Gate
```

系统领域的文献已经在探讨：如果堆叠 DRAM 不再固定、可以自行设计，会带来什么变化。2025 年 12 月的建模论文 DreamRAM 开发了一款面向定制 3D 裸片堆叠 DRAM 的可配置工具，在约束条件相同的情况下，找到了比基准带宽高 66%、容量高 100% 或单位位元功耗/能耗低 45% 的设计。[^S242]2025 年 10 月的系统与硬件协同设计论文 Stratum 提出用单片 3D 堆叠 DRAM 支撑混合专家模型（MoE）推理服务，论文评测称，与 GPU 基准相比，解码吞吐量最高提升至 8.29 倍，能效提升至 7.66 倍。[^S243]这些都是建模结果，但说明堆叠 DRAM 改变的不只是单元密度，还有内存架构。

## HBM、散热与封装协同设计

HBM 研究的重点已从峰值带宽转向散热、功耗和封装限制下的可用带宽。三星的 HBM5 模型样件和 SK 海力士的 iHBM 概念都把导热设计纳入产品定义。[^S061][^S062]imec 在 2025 年 12 月研究了把 HBM 直接堆叠在 GPU 上的方案，仿真中 GPU 峰值温度从 141.7 °C 降到 70.8 °C，但前提是采用双面冷却、合并堆叠，并把 GPU 频率减半。[^S595]三星在 IEDM 2026 上发表的可靠性论文，把单个晶体管的老化与 12 层 HBM 的频率下降联系起来，对实测寿命试验的复现准确度约为 95%。[^S442]

关于 TSV、版图规划和检测的研究也指向同一结论。2025 年的一篇论文发现，TSV 的布置会影响热特性。[^S052]一种面向 2.5D 封装的结构与热协同布局方法称，其应力和线长均低于只优化温度的方案。[^S056]2026 年一项针对 CoWoS 的研究把 X 射线检测视为设计约束。[^S206]如今，HBM 的良率和性能同时取决于 EDA、检测、热建模和封装版图。

## NAND、PIM 与以内存为中心的推理

AI 推理对 3D NAND 研究的牵引越来越强。2026 年 4 月的论文 NVLLM 提出一种以 3D NAND 为中心的架构，用于在边缘设备上本地运行大语言模型（LLM）推理。它通过晶圆对晶圆堆叠，把多平面 3D NAND 与计算流水线、纠错（ECC）单元和缓冲器集成在一起。论文评测称，其速度是基于 A800 的核外（out-of-core）推理的 16.7 至 37.9 倍，最高为类 SSD 设计的 4.7 倍。[^S101]2026 年 5 月的论文 MCFlash 利用动态读出和多级编码，在商用 3D NAND 芯片内实现了批量按位运算。论文称，在全新存储块上完成超过 10 亿次运算无错误，经过 10,000 次编程/擦除（P/E）循环后误码率仍然很低。[^S011]

```mermaid
flowchart LR
    NAND["3D NAND 密度"] --> PIM["闪存 PIM / 近闪存计算"]
    PIM --> Edge["边缘推理<br/>模型权重存于 NAND"]
    PIM --> Server["服务器推理<br/>温数据层"]
    PIM --> HBF["HBF / 靠近内存的闪存"]
    Edge --> SW["编译器/运行时难题"]
    Server --> SW
    HBF --> SW
```

厂商也已参与进来。三星的 LPDDR5X 存内计算器件将亮相 ISSCC 2027；在同一日程中，IBM 与美光合著了一篇论文，介绍基于混合键合 3D NAND 的计算宏单元。[^S561]制约因素是可编程性：映射、ECC、磨损、散热限制、读干扰和软件集成都必须解决。2026 年 8 月发布的首个高带宽闪存（HBF）规范，为这类研究提供了一种可能的产品接口。[^S284]

## CXL、分层内存与软件现实

计算快速链接（CXL）的研究表明，延迟和带宽是整个系统的属性。2025 年 3 月一篇关于 CXL 分层内存的论文发现，现有处理器设计针对较为均匀的内存延迟做了优化，而性能异构会削弱其效果；在重负载下，各内存层并行度的差异最多可使 DDR 带宽下降 81%。论文提出的 MIKU 策略动态限制 CXL 请求速率，以保住 DDR 吞吐量。[^S245]2026 年 6 月的 ITME 论文提出用解耦式 CXL 混合内存扩展推理内存层，利用负载的可预测性管理数据在内存层与存储层之间的移动，称吞吐量最高提升 35.7%。[^S246]

IEDM 2026 上一篇关于数据中心内存分层的论文称，由硬件管理的平坦内存模式可维持原生 DDR5 性能的 97.3%，而相同容量的内存成本低 24–39%。[^S442]CXL 可以扩展容量，但不会把远端内存变成本地 DDR 或 HBM。键值缓存（KV cache）、模型权重、向量库和检索索引的访问局部性各不相同，因此产品优劣将取决于有效吞吐量、尾延迟、软件透明度和机群利用率。

## 从研究到产品的评分卡

一套实用的评分模型包含五道关口。第一是物理证据，依次为仿真、单个器件单元、小型阵列、宏单元、完整芯片、封装和系统。第二是工艺兼容性，即能否适应 300 mm 制造、热限制和现有材料。第三是负载适用范围。第四是客户集成，涉及处理器、固件、编译器和操作系统。第五是与现有 DRAM、NAND 和 HBM 厂商供应链的契合度。

```mermaid
flowchart LR
    Paper["研究论文"] --> Evidence["证据等级<br/>从仿真到系统原型"]
    Evidence --> Process["工艺兼容性<br/>300 mm、BEOL、封装、材料"]
    Process --> Workload["负载适用范围<br/>内核、应用、机群"]
    Workload --> Integration["软件/客户集成"]
    Integration --> Supply["供应链契合度"]
    Supply --> Product["成为产品的概率"]
```

| 主题 | 截至 2026 年 12 月的证据 | 下一道关口 |
|---|---|---|
| 4F² 垂直晶体管 DRAM | 三家厂商已做出 16Gb 和 32Gb 芯片[^S561][^S563] | 与 6F² 相比的良率和成本；首款通过认证的模组 |
| 堆叠式 3D DRAM | 16 层集成结构[^S562] | 32 层或以上、带外围电路的完整阵列 |
| 无电容 DRAM | 单个单元的保持数据[^S442] | 阵列读出裕量、耐久性、干扰 |
| 混合键合 HBM | 已验证的 12 层堆叠和客户样品[^S577] | 整堆良率超过 90%，并有明确的产品 |
| 1,000 层以上 3D NAND | 900 层级的单元对单元键合[^S562] | 与单晶圆多次堆叠（multi-deck）方案相比的单位位元成本 |
| 铁电 NAND | 176 层芯片级工作[^S442] | 耐久性与 TLC 级存储窗口 |
| 逻辑芯片上堆叠内存（vHBM、zHBM） | 厂商概念与仿真[^S569][^S573][^S595] | 用真实加速器完成散热验证 |

这张评分卡可以避免把不同性质的成果等量齐观。DreamRAM 和 Stratum 揭示了堆叠 DRAM 的架构取舍，但并不等于厂商已在认证某种晶圆工艺。[^S242][^S243]NVLLM 把推理映射到 NAND 旁的计算单元上，但仍需通过软件、耐久性和控制器几道关口。[^S101]这类研究大多是在创造新的层级、缓冲器或加速器，并不直接取代 DRAM、NAND 或 HBM，因此市场规模和落地时间也不同。

## 厂商与实验室跟踪

厂商署名是最有力的信号之一：有三星、SK 海力士、美光、铠侠或长鑫存储参与的论文，意味着作者能拿到真实的晶圆。2026 年的会议日程又带来三点观察。第一，SK 海力士和三星过去发表的是单元，如今发表的是集成结构。第二，长鑫存储已从器件论文走到 32Gb 的产品级芯片，并与北京超弦存储器研究院合著了一篇关于堆叠氧化物半导体晶体管的 IEDM 2026 论文。[^S442][^S561]第三，美光更多通过投资者和技术网络研讨会介绍路线图，较少发表 DRAM 器件论文。[^S299]

```mermaid
flowchart TB
    Univ["大学实验室<br/>KAIST、斯坦福、CMU 等"] --> Proto["原型 / 论文"]
    Imec["imec / 联盟实验室"] --> Proto
    Vendor["存储厂商<br/>三星、SK 海力士、美光、铠侠"] --> Proto
    Tool["设备/材料厂商<br/>应用材料、泛林、东京电子、科磊、Entegris"] --> Proto
    Proto --> Vehicle["300 mm 测试样件 / 封装测试样件"]
    Vehicle --> Customer["客户负载与认证"]
```

imec 尤其值得跟踪，因为它往往处在纯学术研究与商业制造之间。它的 120 层 Si/SiGe 叠层、3D CCD 存储器和仅含阵列的 HBM 裸片，都使用 300 mm 晶圆和量产型工艺模块。[^S241][^S247][^S442]韩国科学技术院（KAIST）在内存封装散热和 HBM 路线图方面值得关注，特别是其 HBM5 热预测已经影响到三星和 SK 海力士的公开表述。[^S062]佐治亚理工学院与 SK 海力士或三星合著了多篇 IEDM 2026 论文，涉及堆叠内存和氧化物晶体管。[^S442]

设备厂商同样重要。应用材料的 EPIC 中心于 2026 年 10 月启用，美光是创始合作伙伴；该中心让工艺开发与 SK 海力士、美光、台积电、爱德万测试、亚利桑那州立大学、伦斯勒理工学院（RPI）和斯坦福大学紧密衔接。[^S198][^S299]Besi 将在那里为一家美国客户开展混合键合和热压键合项目。[^S575]美光在奥尔巴尼纳米技术中心（Albany NanoTech）开展用于 DRAM 的高数值孔径 EUV 研究，三星则在 9 月扩大了与阿斯麦（ASML）的高数值孔径 EUV 合作。[^S569][^S588]

反面证据同样有用。如果一种器件概念连续几年出现，却始终没有从单元发展到阵列，或者一项存内计算方案从不讨论软件，这本身就说明了它的成功概率。

## 研究关注清单

- **ISSCC 2027，2 月 14 日至 18 日：** 长鑫存储和 SK 海力士垂直栅论文中的功耗实测值与良率表述，以及华为 HBM 所用 DRAM 的来源。
- **3D DRAM：** 16 层以上的阵列实测、键合外围电路后的数据保持，以及美光或三星给出的任何量产时间窗口。
- **HBM 散热：** 结合加速器功耗分布图、采用封装实测数据的论文。
- **NAND：** 单元对单元键合的成本数据，以及首款通过认证的 PLC 产品。
- **CXL：** 除平均加速比之外，还要看尾延迟和对本地 DDR 的干扰。
- **署名情况：** 器件单元论文之后，是否出现阵列、宏单元和客户可见的原型。

## 来源

[^S011]: MCFlash: Bulk Bitwise Processing in 3D NAND with Dynamic Sensing and Multi-level Encoding, arXiv, published 2026-05-06, https://arxiv.org/abs/2605.05119
[^S036]: SK hynix reveals DRAM development roadmap through 2031, Tom's Hardware, published 2025-11-01, https://www.tomshardware.com/pc-components/dram/sk-hynix-reveals-dram-development-roadmap-through-2031-ddr6-gddr8-lpddr6-and-3d-dram-incoming
[^S052]: Through Silicon Via Aware Design Planning for Thermally Efficient 3-D Integrated Circuits, arXiv, published 2025-07-19, https://arxiv.org/abs/2508.13160
[^S061]: SK hynix unveils iHBM thermal architecture for future HBM5 accelerators, Tom's Hardware, published 2026-05-26, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-unveils-ihbm-thermal-architecture-that-cools-ai-memory-at-the-source-integrated-cooling-elements-inside-hbm-interface-cut-thermal-resistance-by-30-percent-target-next-gen-hbm5-accelerators-and-dense-ai-data-centers
[^S062]: Samsung shows first HBM5 mockup with Heat Path Block cooling, Tom's Hardware, published 2026-06-03, https://www.tomshardware.com/tech-industry/semiconductors/samsung-shows-first-hbm5-mockup-at-computex-with-heat-path-block-cooling
[^S198]: Applied Materials Announces Second Quarter 2026 Results, Applied Materials, published 2026-05-14, https://ir.appliedmaterials.com/news-releases/news-release-details/applied-materials-announces-second-quarter-2026-results
[^S206]: Design Guidelines for In-line X-ray Inspection in Advanced Packaging Technology: A CoWoS Case Study, arXiv, published 2026-06-24, https://arxiv.org/abs/2606.26430
[^S056]: STAMP-2.5D: Structural and Thermal Aware Methodology for Placement in 2.5D Integration, arXiv, published 2025-04-29, https://arxiv.org/abs/2504.21140
[^S240]: International Electron Devices Meeting overview, Wikipedia, crawled 2026-04, no stable page publish date listed, https://en.wikipedia.org/wiki/International_Electron_Devices_Meeting
[^S241]: Next-generation 3D DRAM approaches reality as scientists achieve 120-layer stack using advanced deposition techniques, Tom's Hardware, published 2025-09, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/next-generation-3d-dram-approaches-reality-as-scientists-achieve-120-layer-stack-using-advanced-deposition-techniques
[^S242]: DreamRAM: A Fine-Grained Configurable Design Space Modeling Tool for Custom 3D Die-Stacked DRAM, arXiv, published 2025-12-13, https://arxiv.org/abs/2512.12106
[^S243]: Stratum: System-Hardware Co-Design with Tiered Monolithic 3D-Stackable DRAM for Efficient MoE Serving, arXiv, published 2025-10-06, https://arxiv.org/abs/2510.05245
[^S101]: NVLLM: A 3D NAND-Centric Architecture Enabling Edge on-Device LLM Inference, arXiv, published 2026-04-28, https://arxiv.org/abs/2604.25699
[^S245]: Architectural and System Implications of CXL-enabled Tiered Memory, arXiv, published 2025-03-22, https://arxiv.org/abs/2503.17864
[^S246]: ITME: Inference Tiered Memory Expansion with Disaggregated CXL-Hybrid Memories, arXiv, published 2026-06-10, https://arxiv.org/abs/2606.12556
[^S247]: New 3D memory architecture revives old camera technology to smash through AI memory wall, TechRadar, published 2026-05-14, https://www.techradar.com/pro/new-3d-memory-architecture-revives-old-camera-technology-to-smash-through-ai-memory-wall-nand-dram-hybrid-promises-to-make-memory-cheaper-faster-and-with-unlimited-endurance
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
[^S299]: Micron's Technology Webinar Routes DRAM Scaling to 3D, Futurum Group, published 2026-10-26, https://futurumgroup.com/insights/micron-accelerates-3d-dram-from-a-fifth-consecutive-node-of-process-leadership/
[^S442]: 2026 IEDM Technical Program (version 3, abstracts for the 12-16 December 2026 conference), IEEE IEDM, published 2026-11, exact day not listed, https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf
[^S561]: ISSCC 2027 Advance Program, IEEE Solid-State Circuits Society, published 2026-12-21, https://submissions.mirasmart.com/ISSCC2027/PDF/ISSCC2027AdvanceProgram.pdf
[^S562]: 2026 IEEE/JSAP Symposium on VLSI Technology and Circuits Technical Program, VLSI Symposium, published 2026-05, exact day not listed, https://archive.vlsisymposium.org/26web/wp-content/uploads/2026/05/VLSI26_Program_Finalv2.pdf
[^S563]: ISSCC 2026 Advance Program, IEEE Solid-State Circuits Society, published 2026-02-12, https://submissions.mirasmart.com/ISSCC2026/PDF/ISSCC2026AdvanceProgram.pdf
[^S564]: Huawei, CXMT Challenge Samsung and SK hynix at ISSCC, The Elec, published 2026-11-25, https://www.thelec.net/news/articleView.html?idxno=15909
[^S566]: Samsung Reportedly Produces Sub-10nm 10a DRAM Working Die Using 4F Square, VCT, Targets 2028 Production, TrendForce News, published 2026-04-24, https://www.trendforce.com/news/2026/04/24/news-samsung-reportedly-produces-sub-10nm-10a-dram-working-die-using-4f-square-and-vct-targets-2028-production/
[^S569]: Micron plans to use wafer bonding and High-NA EUV for next-gen DRAM, Tom's Hardware, published 2026-10-26, https://www.tomshardware.com/pc-components/dram/micron-plans-to-use-wafer-bonding-and-high-na-euv-for-next-gen-dram-company-also-developing-vertical-high-bandwidth-memory-and-vertical-edge-inference-memory-integrated-directly-on-top-of-processors
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
[^S572]: SK hynix HBM Packaging at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/sk-hynix-hbm-packaging-at-hot-chips-2026/
[^S573]: Samsung Evolving HBM Base Die at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/samsung-evolving-hbm-base-die-at-hot-chips-2026/
[^S575]: BE Semiconductor Industries Q3 2026 Earnings Call Transcript, StockAnalysis, published 2026-10-22, https://stockanalysis.com/quote/ams/BESI/transcripts/655426-q3-2026/
[^S577]: SK hynix Reportedly Completes 12-High Hybrid Bonding HBM Validation, Raises Yields for Mass Production, TrendForce News, published 2026-04-29, https://www.trendforce.com/news/2026/04/29/news-sk-hynix-reportedly-completes-12-high-hybrid-bonding-hbm-validation-works-to-raise-yields-for-mass-production/
[^S588]: Samsung Electronics and ASML Expand Strategic Collaboration for Next-Generation Semiconductor Manufacturing, Samsung Global Newsroom, published 2026-09-08, https://news.samsung.com/global/samsung-electronics-and-asml-expand-strategic-collaboration-for-next-generation-semiconductor-manufacturing
[^S595]: Imec mitigates thermal bottleneck in 3D HBM-on-GPU architectures using a system-technology co-optimization approach, imec, published 2025-12-08, https://www.imec-int.com/en/press/imec-mitigates-thermal-bottleneck-3d-hbm-gpu-architectures-using-system-technology-co
