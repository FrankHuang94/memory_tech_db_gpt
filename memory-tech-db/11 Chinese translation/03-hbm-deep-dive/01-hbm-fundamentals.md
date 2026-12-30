# HBM 基础：基底裸片、DRAM 堆叠、硅通孔与每瓦带宽

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../03-hbm-deep-dive/01-hbm-fundamentals.md)

## 核心要点

- 高带宽内存（HBM）的带宽来自位宽和近距离连接。HBM4 已发布的基线是 2,048 个数据信号，每个最高 8 Gb/s，即每个堆叠 2 TB/s；厂商的 HBM4E 产品位宽相同，速率为 14–16 Gb/s。[^S340][^S344][^S282]
- 堆叠高度决定容量，不影响带宽。因此，供应不足的客户在 2026 年底转向 8 层堆叠 HBM4E：同样数量的 DRAM 裸片可以多做 50% 的堆叠，而每个堆叠都有完整带宽。[^S345]
- 基底裸片已经成为逻辑产品。HBM4E 的基底裸片，三星采用 4nm 制程，SK 海力士采用 12nm 制程；英伟达（NVIDIA）的 NVHBM 则把内存控制器移入其中。[^S344][^S282][^S352]
- HBM 消耗的晶圆很多。美光估计，同样位元数下，HBM3E 所需晶圆约为标准 DRAM 的 3 倍，HBM4E 接近 4 倍，HBM5 超过 5 倍。[^S271]
- 平台规格低于厂商的标称速率。英伟达把 Rubin 的带宽下调为 19.2 TB/s，由八个 HBM4 堆叠提供，折合单引脚约 9.4 Gb/s，而供应商宣传的是 11 Gb/s 或更高。[^S351]

HBM 是一种由封装定义的 DRAM 架构。它与通用 DIMM 内存共用单元技术，但制造和连接方式几乎没有相同之处。DDR5 或 LPDDR 器件围绕三个要素优化：板级通道、主控 SoC 上的内存控制器，以及位宽较窄的高速电气链路。HBM 则把 DRAM 裸片垂直堆叠，用硅通孔（TSV）连接，将堆叠安装在基底裸片上，再通过中介层或先进封装放在加速器旁边。由此形成的接口位宽极大、距离较短、信号摆幅低，以更高的封装复杂度换取巨大的总带宽和更低的单位位元传输能耗。[^S048][^S049][^S050]

从 HBM1 到 HBM4E，这一架构前提始终未变。内存堆叠在计算裸片附近提供大量并行连线，加速器则把带宽用于张量运算、图遍历、稀疏专家路由、向量数据库，以及其他一旦内存供数不足、运算单元就会停顿的负载。英伟达 2024 年 3 月 18 日发布 Blackwell 时，把该平台定位于万亿参数级 AI 和机架级系统；对 GB200 NVL72 的介绍明确列出 72 颗 Blackwell GPU、36 颗 Grace CPU、液冷、NVLink 和 30 TB 高速内存。[^S058]正是这样的系统背景，使 HBM 的定价、分配和设计更像平台赋能部件，而不是通用 DRAM 型号。

```mermaid
flowchart TB
    subgraph Stack["HBM 堆叠"]
        D7["顶层 DRAM 裸片"]
        D6["DRAM 裸片"]
        D5["DRAM 裸片"]
        D4["DRAM 裸片"]
        D3["DRAM 裸片"]
        D2["DRAM 裸片"]
        D1["底层 DRAM 裸片"]
        TSV["硅通孔列与微凸块"]
        Base["基底裸片：命令、修复、PHY、供电布线<br/>定制 HBM4E 增加内存控制器"]
        D7 --> TSV
        D6 --> TSV
        D5 --> TSV
        D4 --> TSV
        D3 --> TSV
        D2 --> TSV
        D1 --> TSV
        TSV --> Base
    end
    Base --> Interposer["硅中介层 / 硅桥布线"]
    Interposer --> Logic["GPU、TPU、ASIC 或定制加速器"]
    Logic --> Package["有机基板与系统主板"]
```

## 堆叠结构

HBM 封装由多颗 DRAM 核心裸片、一颗基底裸片、数千条垂直连接，以及从堆叠引出到加速器的封装接口组成。DRAM 裸片包含存储阵列和本地外围电路。基底裸片负责命令与地址分发、修复处理、物理接口（PHY）、供电布线，以及热与机械接口。在 HBM4 时代的器件中，它还是存储供应商与加速器客户之间的定制分界。美光的做法体现了这一变化：其 HBM4 由 1β 核心裸片搭配自研基底裸片，HBM4E 则采用 1γ 核心裸片，基底裸片来自外部逻辑代工厂。[^S158][^S353][^S271]

堆叠内部通过 TSV 连接，即穿过减薄硅片刻蚀形成的垂直导体。TSV 使 HBM 具备很短的垂直路径和很高的 I/O 密度，但也带来裸片上的禁布区、应力问题、通孔填充良率风险和散热设计约束。[^S049][^S052]这些代价之所以可以接受，只是因为接口位宽远大于常规图形内存。HBM1 至 HBM3E 采用 1,024 位堆叠接口。[^S048][^S341]HBM4 将其翻倍至 2,048 位，JEDEC 2025 年 4 月的标准支持单引脚最高 8 Gb/s、每个堆叠 2 TB/s。[^S340]

裸片数量通常用层数表示，如 8 层、12 层或 16 层堆叠。12 层堆叠并不只是比 8 层多放四颗裸片。它同时收紧了翘曲、模塑料流动、微凸块共面性、晶圆减薄、热阻和已知良品裸片（KGD）经济性的工艺窗口。整个堆叠还必须满足高度限制；HBM4 的上限从 720 µm 提高到 775 µm，与旁边逻辑晶圆的厚度一致。SK 海力士的 16 层 HBM4 把核心裸片减薄至 50 µm 以下，裸片间隙比 12 层产品缩小一半。[^S336]

堆叠高度既是机械问题，也是商业选择。美光为英伟达 Vera Rubin 出货 36 GB 的 12 层 HBM4，并已对 48 GB 的 16 层产品送样。[^S159]SK 海力士首款量产的 HBM4E 是 32 GB 的 8 层堆叠，因为客户希望在供应受限的情况下拿到更多堆叠。[^S282]下表用 JEDEC 的裸片密度说明这一取舍。

| 堆叠 | 裸片密度 | 容量 | 每 GB 所需裸片数（以 24 Gb 为基准） | 给定引脚速率下的带宽 |
|---|---:|---:|---:|---|
| 8 层 HBM4 | 24 Gb | 24 GB | 1.00 | 由 2,048 位接口决定 |
| 12 层 HBM4 | 24 Gb | 36 GB | 1.00 | 相同 |
| 8 层 HBM4E | 32 Gb | 32 GB | 0.75 | 相同 |
| 12 层 HBM4E | 32 Gb | 48 GB | 0.75 | 相同 |
| 16 层 HBM4E | 32 Gb | 64 GB | 0.75 | 相同 |

## 为什么“宽而慢”胜过“窄而快”

HBM 的核心功耗优势，在于用大量短连线传输位元，而不是用少量长距离的高速板级走线。常规 GDDR 以很高的单引脚速率穿过封装和电路板通道。HBM 则加宽总线、缩短距离，让内存紧邻计算裸片，从而减少长互连充放电的能耗。这种设计未必更便宜或更容易，只是更适合带宽和每位元能耗主导系统成本的负载。

可以把它想象成一条紧邻目的地、车道很多的收费公路。通用内存提速的办法，是让每条车道跑得更快，并在电路板或模组层面增加通道。HBM 则在封装内部增加车道数量。因此，HBM 的引脚速率与 GDDR 的宣传数字相比可能并不突出，却能让每个堆叠提供 TB/s 级带宽。这种接口占用面积大，且受封装限制，加速器的版图必须为连接内存预留大量裸片边缘长度、布线资源、供电能力和散热余量。

这也解释了为什么 HBM 的采用并不均衡。需要大容量和低成本的 CPU 仍偏好 DDR/CXL 内存池。消费级 GPU 往往选择 GDDR，因为封装成本和基板良率比最高每瓦带宽更重要。AI 加速器、HPC GPU、高端网络 ASIC 和部分定制推理芯片选择 HBM，是因为经济瓶颈不只在存储芯片本身，更在于让昂贵的矩阵引擎保持忙碌所带来的价值。如果昂贵的加速器因内存带宽不足而利用率下降，支付封装溢价就可能是合理的。

| 属性 | DDR5 RDIMM / CXL 内存 | GDDR 类图形内存 | HBM 类堆叠 |
|---|---|---|---|
| 物理位置 | 电路板/模组层面 | 电路板上，或 GPU 封装周边 | 封装内，紧邻逻辑芯片 |
| 主要优化目标 | 容量、可维护性、每 GB 成本 | 以较低封装成本获得图形带宽 | 带宽密度与每位元能耗 |
| 接口策略 | 多通道，DIMM/CXL 拓扑 | 较窄链路，单引脚速率高 | 极宽的堆叠接口，走线短 |
| 典型瓶颈 | 延迟、NUMA、CXL 开销、通道数量 | 板级布线、功耗、信号完整性 | 中介层/封装产能、堆叠良率 |
| 最适合的负载 | CPU 内存扩展、数据库、虚拟化 | 游戏图形、工作站图形 | AI 训练/推理、HPC、网络 ASIC |

## 通道、存储库与调度

HBM 的物理位宽并不意味着每种负载都能自动达到峰值带宽。堆叠内部划分为通道和存储库，这些资源与通用 DRAM 一样受时序限制。HBM3 把 1,024 位堆叠划分为 16 个通道，每个通道含两个伪通道，通道数是 HBM2 的两倍；HBM4 再次翻倍至 32 个通道。[^S341][^S340]通道化的好处是，加速器可以把相互独立的内存请求分散到许多内部资源上，但这也带来软件和硬件两方面的调度问题。如果某个计算核函数局部性差、存储库冲突多，或对各堆叠的访问不均衡，即使堆叠的标称规格看起来充裕，也可能有带宽闲置。

AI 负载在不同阶段受到的影响不同。稠密矩阵乘法通常以流式方式读取大张量，如果分块、预取和数据布局调优得当，利用率可以接近上限。注意力计算、混合专家路由、嵌入查找、图运算和检索增强推理的访问模式则可能更不规则。此时 HBM 系统的表现取决于加速器的内存控制器、封装内布线、缓存层级、编译器分块和集合通信策略。因此，加速器厂商讨论 HBM 时，总是与张量核心、NVLink、缓存和机架级拓扑放在一起，而不把它当作孤立的内存部件。[^S058]

刷新与数据保持仍是 DRAM 的现实约束。HBM 仍把电荷存放在 DRAM 单元中，各行必须刷新和修复，并防范数据保持失效。随着堆叠变高、散热更难，数据保持能力的分布会与堆叠内的温度梯度相互影响。上层裸片温度偏高、负载进入激烈阶段或液冷出现瞬态变化，都可能改变可用的设计裕量。厂商通过工艺控制、冗余、错误管理、温度监测、分档筛选和针对客户的认证来应对。公开的产品发布通常强调带宽和容量，但买家关心的是数据保持的长尾分布、可靠性、可用性与可维护性（RAS）以及现场可靠性，因为 AI 集群长时间运行的都是昂贵任务。

各堆叠之间的负载均衡也是封装设计问题。配备六个或八个 HBM 堆叠的加速器，必须在逻辑裸片四周布置控制器和 PHY，再通过中介层把每个接口连到对应的堆叠。如果模型分片、张量并行分区或推理批次在各堆叠上分布不均，有效带宽就由负载最重的堆叠决定，而非平均值。因此，HBM 的容量、带宽、堆叠数量、缓存大小和软件分区构成同一个设计空间。如果平台受限于 GPU 间通信、主机内存中转、集合通信同步或不均衡的专家路由，即使新一代堆叠把带宽提高 20–40%，词元生成时间也未必改善。投资者应关注平台层面可持续的有效带宽，它可能与单堆叠标称值相差很大。

## 每瓦带宽的演进

从公开资料看，HBM 的历代演进可以理解为每瓦带宽持续累积提升的过程。HBM1 确立了堆叠概念。HBM2 提高了速率、容量和通道化程度。HBM2E 推动了成熟的 2.5D GPU 和加速器。HBM3 和 HBM3E 使 HBM 成为 AI 加速器的默认内存层级。随后 HBM4 加宽堆叠接口，并把基底裸片转到逻辑制程；HBM4E 则在相同位宽上提高引脚速率。[^S048][^S340][^S344]

数字可以说明提升幅度。HBM1 单引脚速率为 1 GT/s，每个堆叠约 128 GB/s。[^S048]HBM2 在 2016 年达到 256 GB/s，HBM3 在 2022 年达到 819 GB/s，HBM3E 产品超过 1.2 TB/s。[^S343][^S341][^S161]HBM4 标准从 2 TB/s 起步，出货产品的规格更高：美光超过 2.8 TB/s，三星最高 3.3 TB/s。[^S340][^S159][^S152]三星把 HBM4E 标定为最高 3.6 TB/s；按 SK 海力士的 16 Gb/s 和 2,048 位接口计算，约为 4.1 TB/s。[^S344][^S282]

```mermaid
xychart-beta
    title "HBM 单堆叠带宽演进"
    x-axis ["HBM1", "HBM2", "HBM3", "HBM3E", "HBM4 JEDEC", "HBM4 厂商", "HBM4E 三星"]
    y-axis "每个堆叠 GB/s" 0 --> 4000
    bar [128, 256, 819, 1200, 2000, 3300, 3600]
```

功耗更难从公开披露中统一口径，因为各厂商比较时采用的堆叠高度、制程节点、电压、接口速率和系统配置各不相同。不过方向是清楚的。三星宣称，得益于低电压 TSV 信号传输和供电改进，HBM4 的能效比 HBM3E 提高 40%，HBM4E 又提高 16%。[^S152][^S344]美光宣称，在同为 36 GB 12 层堆叠的配置下，其 HBM4 能效比自家 HBM3E 提高 20% 以上。[^S159]SK 海力士宣称 HBM4E 比 HBM4 提高 20% 以上。[^S282]这些都是厂商基于不同基准的说法，不能互相排名。

能效提升并未降低总功耗。三星表示，由于带宽增速快于每位元能耗的下降速度，HBM 功耗持续上升，这也是它把基底裸片转到先进逻辑制程的原因。[^S358]因此，平台方会同时看到两种现象：每位元皮焦耳数下降，而内存在封装功耗预算中的占比上升。

## 基底裸片成为战略分界

围绕 HBM 子系统控制权的争夺，如今集中在基底裸片上。早期几代产品用 DRAM 制程制造基底裸片，把它作为标准化堆叠下方的接口与布线层。到了 HBM4，接口翻倍，PHY 难度上升，三星和 SK 海力士转向逻辑制程。[^S358][^S353]采用逻辑制程的基底裸片可以容纳定制内容，而 DRAM 核心裸片在各客户之间保持通用。

最清楚的例子是内存控制器。它传统上占用加速器的硅面积。英伟达 2026 年 8 月公布的 NVHBM，把自家控制器放入 HBM 基底裸片，并宣称与标准 HBM4E 相比，带宽最多提高 30%，HBM 功耗降低 15%，加速器计算面积最多增加 25%。[^S352]三星估计，控制器占加速器面积的 5–10%。[^S358]2026 年 11 月发布的 UCIe 4.0 把计算裸片与内存逻辑裸片之间的开放封装内链路 UCIe.mem 标准化。[^S363]

这一分界有三层含义。第一，代工关系变得重要。基底裸片可以采用逻辑制程，其经济性、设计规则和 IP 模块都与上方的 DRAM 裸片不同。第二，联合设计的粘性更强。如果加速器公司为布线、功耗、延迟、RAS 或测试接口定制基底裸片，HBM 采购就会比通用产品采购更依赖特定平台。第三，谁控制基底裸片架构，谁的利润率就可能提高。美光预计定制 HBM 的利润率更高。[^S271]如果由平台方定义设计、多家存储厂商制造，其中一部分价值就会转移给平台方。

基底裸片也使引入第二供应商更复杂。JEDEC 标准划定了互操作边界，但客户定制的 HBM4E 基底裸片，可能把内存堆叠与特定加速器的版图、封装基板、散热条件、固件模型和认证流程绑得更紧。标准 HBM 与半定制 HBM 正是在 HBM4E 这一代分开的。代工选择、定制项目和定价见 [HBM4E、定制 HBM 与基底裸片](06-hbm4e-custom-hbm-base-die.md)，客户平台见 [HBM 客户生态](05-hbm-customer-ecosystem.md)。

## TSV、微凸块与堆叠良率的经济性

HBM 制造叠加了晶圆制造和组装两方面的良率风险。每颗 DRAM 裸片都要满足阵列、速率、漏电、修复和热性能标准。每个堆叠都增加许多裸片间连接。每片 TSV 区域都要保持导通和绝缘。每层微凸块都要对准并连接，不能短路或开路。每个成品堆叠都要通过速率、数据保持、热性能和封装级测试。即使由许多合格裸片组成，只要有一层互连、一处通孔阵列、一个模塑界面或一条散热路径处于临界状态，整个堆叠仍可能失效。

因此，KGD 管理是核心环节。存储供应商不可能随意堆叠裸片，再指望成品通过测试，那样在经济上行不通。裸片在堆叠前要分档、修复并记录追踪；组装流程要按保持良率的要求调校；最终封装测试则筛除潜在失效。整个过程的学习曲线很陡。新的 DRAM 节点、新的堆叠高度、新的基底裸片，或新的底部填充/模塑流程，都可能扰动良率。所以 HBM 供应的增长速度，低于单看晶圆投片量所得出的判断。

这一成本体现为晶圆消耗比（trade ratio），即生产同样位元数时，HBM 所需晶圆与标准 DRAM 的比值。美光给出的数字是：HBM3E 约 3:1，HBM4E 接近 4:1，HBM5 超过 5:1，因为每一代的裸片更大，前道和封装流程更长。[^S271]TrendForce 估计，2027 年 HBM 将占用约 30% 的 DRAM 晶圆投片，而位元占比约为 13%。[^S297]AI 加速器需求正是通过这一物理关系，影响普通服务器、PC 和手机内存的价格。

键合方式属于同一个良率问题。SK 海力士的 Advanced MR-MUF（批量回流模制底部填充）先放置全部裸片，再用一次回流完成连接，并以模塑底部填充料填满间隙。[^S003][^S336]三星采用热压键合配合非导电膜。[^S347]取消凸块的混合键合仍被视为 20 层堆叠的预期路线，但 SK 海力士在 2026 年 8 月表示，该技术赶不上 HBM4E。[^S336]这些工艺配方属于专有技术，厂商之间比拼热与机械工艺诀窍的程度，不亚于比拼 DRAM 阵列微缩。

散热不是次要问题。HBM 紧邻高功耗逻辑芯片，所在封装可能采用系统级液冷。堆叠上层裸片的散热条件可能较差，TSV 和微凸块区域也会改变热流。2025 年一篇考虑 TSV 影响的研究论文认为，密集的 TSV 阵列虽能沿轴向垂直导热，却可能阻碍横向散热，加剧减薄硅片中的热点。[^S052]对 HBM 而言，这意味着电气带宽、堆叠高度和冷却设计必须协同优化。两家韩国供应商现在都把裸片间 PHY 视为热点：三星通过 Heat Path Block 把热量导出，SK 海力士的 iHBM 则在 PHY 处布置冷却元件。[^S062][^S061]

## HBM 与中介层瓶颈

HBM 无法独立工作。堆叠需要高密度布线接入加速器。多数领先的 AI 封装采用硅中介层、先进晶圆级封装或类似硅桥的技术，使加速器与多个 HBM 堆叠之间达到足够的布线密度。[^S050][^S057]由于存在中介层和封装问题，HBM 短缺并不只是存储晶圆短缺。厂商即使有 DRAM 晶圆，仍可能受限于 TSV 堆叠、先进封装、基板、测试产能或客户认证排期。

每颗加速器配备的堆叠数量会影响系统的其他部分。中端加速器或网络 ASIC 用四个堆叠可能就够了。高端 AI GPU 和定制加速器通常配备六个或八个。堆叠越多，封装面积、中介层光罩尺寸压力、供电复杂度、热负荷、基板扇出布线和组装周期都会增加。单堆叠带宽提高有时可以减少堆叠数量，但模型容量和批次大小的要求往往把方向推向另一边：客户既要更高带宽，也要更大容量。

因此，HBM4 的 2,048 位接口有利也有弊。它提高了单堆叠带宽，也占用更多逻辑裸片边缘和封装布线资源。JEDEC 于 2026 年 7 月 13 日以 JESD330-4 编号发布的 SPHBM4 标准，针对的正是这一压力。它保留 HBM4 的 DRAM 层，采用 512 个数据信号和 4:1 串行化，允许安装在有机基板上，并支持更长的处理器通道。[^S283]它并非 GDDR 的低成本替代品，因为 TSV 堆叠依然存在。如果设计者能接受串行化，它可以绕开硅中介层的供应限制。

## 可靠性与认证

HBM 认证就是平台认证。内存堆叠必须满足 JEDEC 级别的功能要求，但最终客户还关心封装翘曲、热循环、液冷兼容性、RAS 表现、加速器热瞬态下的数据保持、现场修复策略、固件可见性和供应连续性。超大规模云厂商采购 AI 系统时，要面对 GPU 芯片步进版本、HBM 厂商、中介层技术、基板供应商、封装测试代工厂（OSAT）流程、机架冷却和集群软件之间的相互作用。这比为标准化服务器平台采购 DDR DIMM 的耦合程度高得多。

客户认证周期解释了为什么 HBM 市场份额的变化可能慢于简单规格对比所暗示的速度。厂商可以公布更高的堆叠带宽，但加速器客户仍需要验证板、信号完整性特性数据、热与机械数据、固件接口、错误行为信息，以及对量产爬坡的信心。SK 海力士的 HBM4 就是一例：2025 年 9 月完成开发，2026 年第二季度开始向主要客户商业出货，第三季度才进入全面放量。[^S347][^S269]HBM 面向指名平台销售，因为认证成本由这些平台承担。平台要求也会变动：英伟达在 2026 年 9 月把 Rubin 公布的单 GPU HBM4 带宽从 22 TB/s 下调到 19.2 TB/s，能够达标的产品因此增多。[^S351]

一旦多家供应商通过认证，份额变化可以很快。2025 年第三季度，三星的 HBM3E 仍难以通过英伟达认证，SK 海力士占 HBM 营收的 56%；一年后三家都在出货 HBM4，SK 海力士占 44%，三星占 35%，美光占 21%。[^S277]

可靠性要求也在提高，因为 AI 集群把 HBM 用于长期运行的训练和推理基础设施。英伟达的 Blackwell 新闻稿强调了 GPU 层面的 RAS 引擎。[^S058]HBM 厂商面临类似压力：内存错误、热退化或封装失效都可能造成集群停机。大模型训练不能容忍静默数据损坏；推理服务的失效率则影响整个设备群的经济性。因此，能够提供可信工艺控制、现场数据和针对性客户支持的存储厂商更占优势。

## 竞争含义

HBM 把内存从通用的容量投入变成稀缺的加速器子系统。供应商出售的除了 GB 容量，还有带宽密度、经过验证的堆叠高度、散热性能、基底裸片能力、封装良率、客户联合设计和交付保障。

稀缺价值与盈利能力是两个问题。2026 年常规 DRAM 价格大幅上涨，HBM 反而成为较小的利润来源：一家券商估计，HBM 占 SK 海力士 2026 年营业利润的 8.4%，2025 年为 37.3%。[^S360]这一年 HBM 的重要性在于占用晶圆，使其他产品供应趋紧，并锁定长期合同。TrendForce 预测，2027 年 HBM4 价格为每 Gb 3.00–5.50 美元，高于此前的 2.05 美元，这将恢复部分直接利润率。[^S297]

就半导体设备分析而言，HBM 需求拉动的是一条特定的工具链：先进 DRAM 光刻与刻蚀、TSV 刻蚀/填充、晶圆减薄、临时键合/解键合、微凸块或混合键合设备、模塑与底部填充材料、高密度检测、热量测、封装基板、探针卡和高速测试。瓶颈可能逐年转移：某一时期是 DRAM 晶圆分配，另一时期是类似 CoWoS 的中介层产能，再到另一时期则是高端测试机或 KGD 筛选。正确的分析模型是一条环环相扣的供应链，其中存在多个串联约束。

HBM 深入分析的其余各节都建立在这一架构之上。[HBM 代际](02-hbm-generations.md)把带宽和容量的历史整理成逐代对照表。[HBM 厂商路线图](03-hbm-vendor-roadmaps.md)梳理 SK 海力士、三星和美光如何增加晶圆厂、TSV/封装产线以及 HBM4/HBM4E 产能。[HBM 关键技术、专利与 IP](04-hbm-key-tech-patents-ip.md)追踪围绕 TSV、基底裸片、散热和键合结构的知识产权。[HBM 客户生态](05-hbm-customer-ecosystem.md)介绍英伟达、AMD、Google 和其他平台。[HBM4E、定制 HBM 与基底裸片](06-hbm4e-custom-hbm-base-die.md)介绍 HBM4E、定制 HBM 和基底裸片控制权。HBM 是把 DRAM 工艺技术、先进封装、逻辑代工和客户平台设计汇集在同一份物料清单中的存储产品。

## 来源

[^S003]: SK hynix completes development of next-gen HBM4, Tom's Hardware, published 2025-09-12, https://www.tomshardware.com/pc-components/dram/sk-hynix-completes-development-of-hbm4-2-048-bit-interface-and-10-gt-s-speeds-promised
[^S048]: High Bandwidth Memory overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/High_Bandwidth_Memory
[^S049]: Through-silicon via overview, Wikipedia, crawled 2025-05, no stable page publish date listed, https://en.wikipedia.org/wiki/Through-silicon_via
[^S050]: 2.5D integrated circuit overview, Wikipedia, crawled 2026-03, no stable page publish date listed, https://en.wikipedia.org/wiki/2.5D_integrated_circuit
[^S052]: Through Silicon Via Aware Design Planning for Thermally Efficient 3-D Integrated Circuits, arXiv, published 2025-07-19, https://arxiv.org/abs/2508.13160
[^S057]: TSMC says panel packaging won't replace CoWoS anytime soon for the largest future AI processors, Tom's Hardware, published 2026-06-16, https://www.tomshardware.com/tech-industry/semiconductors/tsmc-says-panel-packaging-wont-replace-cowos-anytime-soon-for-the-largest-future-ai-processors-wafer-level-tech-can-scale-to-58-massive-dies-in-one-package
[^S058]: NVIDIA Blackwell Platform Arrives to Power a New Era of Computing, NVIDIA Newsroom, published 2024-03-18, https://nvidianews.nvidia.com/news/nvidia-blackwell-platform-arrives-to-power-a-new-era-of-computing
[^S061]: SK hynix unveils iHBM thermal architecture for future HBM5 accelerators, Tom's Hardware, published 2026-05-26, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-unveils-ihbm-thermal-architecture-that-cools-ai-memory-at-the-source-integrated-cooling-elements-inside-hbm-interface-cut-thermal-resistance-by-30-percent-target-next-gen-hbm5-accelerators-and-dense-ai-data-centers
[^S062]: Samsung shows first HBM5 mockup with Heat Path Block cooling, Tom's Hardware, published 2026-06-03, https://www.tomshardware.com/tech-industry/semiconductors/samsung-shows-first-hbm5-mockup-at-computex-with-heat-path-block-cooling
[^S152]: Samsung Electronics begins mass production and shipment of HBM4, Samsung Newsroom Korea, published 2026-02-12, https://news.samsung.com/kr/%EC%82%BC%EC%84%B1%EC%A0%84%EC%9E%90-%EC%84%B8%EA%B3%84-%EC%B5%9C%EC%B4%88-%EC%97%85%EA%B3%84-%EC%B5%9C%EA%B3%A0-%EC%84%B1%EB%8A%A5%EC%9D%98-hbm4-%EC%96%91%EC%82%B0-%EC%B6%9C%ED%95%98
[^S158]: Micron Technology, Inc. Reports Record Results for the Third Quarter of Fiscal 2026, Micron Investor Relations, published 2026-06-24, https://investors.micron.com/news-releases/news-release-details/micron-technology-inc-reports-record-results-third-quarter
[^S159]: Micron in High-Volume Production of HBM4 Designed for NVIDIA Vera Rubin, PCIe Gen6 SSD and SOCAMM2, Micron Investor Relations, published 2026-03-16, https://investors.micron.com/news-releases/news-release-details/micron-high-volume-production-hbm4-designed-nvidia-vera-rubin
[^S161]: HBM3E product page, Micron Technology, Accessed 2026-07-06, no stable page publish date listed, https://www.micron.com/products/memory/hbm/hbm3e
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S277]: Gap between SK, Samsung in HBM market share narrows to single digits (Counterpoint data), The Korea Times, published 2026-12-13, https://www.koreatimes.co.kr/business/tech-science/20261213/gap-between-sk-samsung-in-hbm-market-share-narrows-to-single-digits
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S283]: New JEDEC SPHBM4 Standard Enables HBM4-Class Bandwidth on Organic Substrates, JEDEC via Business Wire/Yahoo Finance, published 2026-07-13, https://finance.yahoo.com/technology/ai/articles/jedec-sphbm4-standard-enables-hbm4-150000348.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S340]: JEDEC and Industry Leaders Collaborate to Release JESD270-4 HBM4 Standard, JEDEC, published 2025-04-16, https://www.jedec.org/news/pressreleases/jedec%C2%AE-and-industry-leaders-collaborate-release-jesd270-4-hbm4-standard-advancing
[^S341]: JEDEC Publishes HBM3 Update to High Bandwidth Memory (HBM) Standard, JEDEC, published 2022-01-27, https://www.jedec.org/news/pressreleases/jedec-publishes-hbm3-update-high-bandwidth-memory-hbm-standard
[^S343]: JEDEC Updates Groundbreaking High Bandwidth Memory (HBM) Standard (JESD235A), JEDEC, published 2016-01-12, https://www.jedec.org/news/pressreleases/jedec-updates-groundbreaking-high-bandwidth-memory-hbm-standard
[^S344]: Samsung Electronics Begins Shipment of Industry-First HBM4E Samples, Samsung Global Newsroom, published 2026-05-29, https://news.samsung.com/global/samsung-electronics-begins-shipment-of-industry-first-hbm4e-samples
[^S345]: SK hynix Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-28, https://www.fool.com/earnings/call-transcripts/2026/10/28/sk-hynix-skhy-q3-2026-earnings-call-transcript/
[^S347]: SK hynix Hits HBM4E Mass Production Milestone, Betting on 8-High over 12-High as NVIDIA Demand Reportedly Shifts, TrendForce News, published 2026-12-28, https://www.trendforce.com/news/2026/12/28/news-sk-hynix-hits-hbm4e-mass-production-milestone-betting-on-8-high-over-12-high-as-nvidia-demand-reportedly-shifts/
[^S351]: NVIDIA's Memory Shake-Up: Rubin Ultra Rethinks 12-Hi HBM4E for 8-Hi HBM4, Rubin GPU Bandwidth Cut 13%, TrendForce News, published 2026-10-27, https://www.trendforce.com/news/2026/10/27/news-nvidias-memory-shake-up-rubin-ultra-rethinks-12-hi-hbm4e-for-8-hi-hbm4-rubin-gpu-bandwidth-cut-13/
[^S352]: NVIDIA NVLink Fusion Expands With NVHBM Custom High-Bandwidth Memory, NVIDIA Blog, published 2026-08-26, https://blogs.nvidia.com/blog/nvlink-fusion-nvhbm/
[^S353]: NVIDIA's NVHBM Reshapes Base Die Strategies: How Micron, Samsung Are Bringing TSMC Into the Fold, TrendForce News, published 2026-10-09, https://www.trendforce.com/news/2026/10/09/news-nvidias-nvhbm-reshapes-memory-makers-base-die-strategies-as-micron-samsung-turn-to-external-foundries/
[^S358]: Hot Chips 2026: Samsung reveals a three-phase HBM roadmap that puts logic and compute inside memory, Tom's Hardware, published 2026-09-01, https://www.tomshardware.com/tech-industry/semiconductors/hot-chips-2026-samsung-reveals-a-three-phase-hbm-roadmap-that-puts-logic-and-compute-inside-memory-zhbm-ultimately-stacks-dram-directly-on-top-of-the-processor
[^S360]: HBM Profit Share at Samsung, SK hynix Reportedly to Fall Below 10% in 2026: Will 2027 Mark a Turning Point?, TrendForce News, published 2026-12-22, https://www.trendforce.com/news/2026/12/22/news-hbm-profit-share-at-samsung-and-sk-hynix-reportedly-to-fall-below-10-in-2026-will-2027-mark-a-turning-point
[^S363]: UCIe Consortium Advances from Chiplet Connectivity to System-Level Integration with UCIe 4.0 Specification, UCIe Consortium via Business Wire/Yahoo Finance, published 2026-11-12, https://finance.yahoo.com/technology/articles/ucie-consortium-advances-chiplet-connectivity-130000549.html
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
