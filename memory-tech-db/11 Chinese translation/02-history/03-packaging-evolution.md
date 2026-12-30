# 封装演进：从引线键合到 TSV、混合键合与芯粒

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../02-history/03-packaging-evolution.md)

## 核心要点

- 每次封装换代都缩短了互连并提高了 I/O 密度。互连间距已从传统微凸块的约 40 微米缩小到台积电 SoIC 混合键合的 6 微米，并计划在 2029 年前达到 4.5 微米。[^S335]
- 混合键合已在逻辑芯片和 3D NAND 中量产，但尚未用于量产 HBM。JEDEC 把封装高度从 720 微米放宽到 775 微米，使 HBM4 得以继续使用微凸块；SK 海力士在 2026 年 8 月表示，混合键合赶不上 HBM4E。[^S335][^S336]
- HBM4E 于 2026 年 12 月投产，采用批量回流模制底部填充（MR-MUF）。SK 海力士首款量产产品为 8 层堆叠，原因是客户希望得到数量更多、层数更少的堆叠。[^S282]
- 硅中介层如今有了标准化的替代方案。JEDEC 于 2026 年 7 月发布 SPHBM4，把 HBM4 接口串行化为 512 个数据信号，使堆叠可以安装在有机基板上。[^S283]
- 基底裸片正成为各方争夺的逻辑产品。英伟达（NVIDIA）于 2026 年 8 月发布 NVHBM，把自有内存控制器放入基底裸片；美光则拥有定制 HBM4E 和 HBM5 项目。[^S298][^S271]
- 把存储器堆叠在处理器之上是已公布的下一步。美光的 vHBM 概念采用 3D 集成，其在美国新建的封装基地计划从 2031 年前后开始支持这一技术。[^S271]

半导体封装最初只是起保护作用的后道工序，如今已成为 AI 计算和存储器的主要约束。从引线键合到倒装芯片、硅通孔（TSV）、2.5D 中介层、混合键合和芯粒，每一步都缩短了互连长度，提高了 I/O 密度，改善了每瓦带宽，并把系统瓶颈从晶体管转移到裸片间通信。HBM 是存储器领域最清晰的例子：多颗 DRAM 裸片堆叠起来，由 TSV 和微凸块连接，再通过中介层或硅桥放置在加速器旁边。[^S048][^S049][^S050]

```mermaid
timeline
    title 存储器与 AI 系统的封装演进
    1960 年代 : 引线键合与引线框架封装占主导
          : IBM 推出 C4 倒装芯片
    2000 年代 : TSV 用于图像传感器与早期堆叠存储器
    2011 年 : TSV 堆叠 DDR3 模组问世
    2013 年 : 首颗 HBM 芯片与 JEDEC HBM 标准
    2015 年 : AMD Fiji 在硅中介层上搭载 HBM 出货
    2023 年 : 台积电 SoIC 混合键合达到 9 微米间距
    2025 年 : HBM4 标准发布，高度上限 775 微米
         : 先进封装被公认为 AI 供应瓶颈
    2026 年上半年 : 英特尔在服务器 CPU 中出货 Foveros Direct 混合键合
    2026 年下半年 : SPHBM4 发布，NVHBM 公布，HBM4E 投产
    2029 至 2030 年 : 混合键合 HBM 预计随 HBM5 规模应用
```

## 引线键合：便宜、灵活且经久不衰

引线键合把裸片正面朝上安装，用细金属线把裸片焊盘连接到引线框架、基板或封装体。它成熟、灵活、良率高、成本低，至今仍广泛用于模拟、功率、微控制器、存储卡和通用封装。其局限在于互连长度、线弧高度、寄生参数、布线拥挤和 I/O 密度。与封装内重布线层或微凸块相比，线弧的物理长度较长；当产品需要高带宽、低电感、低功耗或数千个连接时，这一长度就成为明显的短板。

引线键合失去了最高带宽的应用，但在倒装芯片和 TSV 封装不断提升性能的同时，仍是低成本平台。封装换代并不彻底。同一家存储供应商的供应链中，可能同时存在用于成熟 NAND 封装的引线键合、用于控制器的倒装芯片、用于 HBM 堆叠的 TSV，以及用于加速器配套的 2.5D 中介层。

```mermaid
flowchart LR
    Die["正面朝上的裸片"] --> Pad["边缘键合焊盘"]
    Pad --> Wire["金线/铜线线弧"]
    Wire --> Lead["引线框架或基板"]
    Lead --> Board["PCB/系统板"]
    Wire -.约束.-> Limits["互连长、寄生参数大<br/>I/O 密度有限"]
```

成本决定是否采用。只有当带宽、能耗、外形或裸片拆分带来的收益超过新增成本和良率风险时，产品才会转向 TSV 或混合键合，而多数芯片并不满足这一条件。NAND 显示出这条界线正在移动：三星正在为端侧 AI 开发一种存储封装，以 TSV 取代键合引线，堆叠四颗或八颗 V10 裸片。[^S334]

## 倒装芯片：更短互连与面阵列 I/O

倒装芯片把裸片翻转为正面朝下，通过分布在裸片表面的焊料凸块连接。公开概要将倒装芯片（又称 C4）描述为如下方法：在芯片焊盘上沉积焊料凸块，将芯片翻转，与外部电路对准并回流；随后使用底部填充材料，为连接区域提供机械支撑和电气绝缘。[^S051]与引线键合相比，倒装芯片缩短了互连，并可采用面阵列 I/O，而不必只从边缘引出。

```mermaid
flowchart TB
    Wafer["晶圆最终金属层"] --> Bump["晶圆制作凸块"]
    Bump --> Dice["切割分离"]
    Dice --> Flip["裸片翻转朝下"]
    Flip --> Reflow["焊料回流至基板"]
    Reflow --> Underfill["毛细或模制底部填充"]
    Underfill --> Test["封装测试"]
```

倒装芯片是传统封装与先进异构集成之间的桥梁。它不要求堆叠 DRAM 裸片，也不要求使用硅中介层，但把封装从外围引线问题变为基板布线问题。随着 I/O 数量增加，高性能 CPU、GPU、ASIC 和许多内存控制器因此更具可行性。

代价转移到了基板上。倒装芯片要求更细的基板线宽线距、更好的凸块间距控制、底部填充材料、热膨胀系数管理、翘曲控制，以及严格的封装测试。因此，在先进计算周期中，ABF 基板和高密度有机基板成为战略瓶颈。即使裸片已经制成，仍可能要等待基板或组装产能。

## TSV：使垂直存储器成为现实

硅通孔是穿过硅裸片或晶圆的垂直互连。公开的 TSV 概要将其定义为穿过晶圆或裸片的垂直电气连接，在 3D 封装和 3D 集成电路中作为高性能互连，替代引线键合和倒装芯片。[^S049]TSV 可按先通孔（via-first）、中通孔（via-middle）或后通孔（via-last）制造，取决于通孔是在器件图形化之前形成，在器件图形化之后、金属层之前形成，还是在后道工艺期间或之后形成。[^S049]

对存储器而言，TSV 解决了引线键合和简单叠层封装（PoP）无法解决的密度与带宽问题。HBM 历史参考资料记载，HBM 裸片由 TSV 和微凸块垂直互连，SK 海力士于 2013 年制成首个基于 TSV 技术的 HBM 模块。[^S048][^S049]尔必达、SK 海力士和三星的 TSV 堆叠 DDR3 模组早在 2011 年就已出现，但首个把这一技术变成规模业务的产品是 HBM。[^S049]

```mermaid
flowchart TB
    Top["DRAM 裸片 4/8/12/16 层堆叠"] --> TSV1["TSV 阵列"]
    TSV1 --> Die2["DRAM 裸片"]
    Die2 --> TSV2["TSV 阵列"]
    TSV2 --> Base["逻辑基底裸片"]
    Base --> Microbump["微凸块"]
    Microbump --> Interposer["硅中介层/封装布线"]
    Interposer --> GPU["GPU/加速器裸片"]
```

采用 TSV 会带来制造上的代价。晶圆需要减薄，通孔必须刻蚀并绝缘，铜或钨填充必须避免空洞和应力缺陷，禁布区影响电路版图，热特性也会改变。2025 年一篇关于考虑 TSV 的 3D IC 规划的 arXiv 论文认为，密集的 TSV 通孔群会在减薄硅片中形成横向热阻塞，使热点恶化，尽管 TSV 常被视为垂直导热通道。[^S052]这类效应使封装成为协同设计问题。

HBM 进一步加大了 TSV 的难度，因为堆叠高度、裸片减薄、散热材料、微凸块间距和已知良品裸片（KGD）筛选必须相互配合。2025 年关于 SK 海力士 HBM4 的报道提到，该产品采用 2,048 位接口、10 GT/s 速率、12 层堆叠、1b nm DRAM 和先进 MR-MUF 封装。[^S003]16 层、48GB 版本于 2026 年 8 月处于客户认证阶段，其核心裸片减薄至 50 微米以下，裸片间隙比 12 层产品减半；SK 海力士指出，翘曲和间隙填充是主要制造难题。[^S336]

HBM4E 显示行业在堆叠高度上有所后退。SK 海力士 2026 年 12 月投入量产的是 8 层堆叠、32GB 产品，通过使用 32Gb 裸片弥补部分容量。其单引脚速率超过 16 Gbps，采用先进 MR-MUF 组装。[^S282]层数减少意味着堆叠良率更高，同一条产线能产出更多堆叠；当客户受制于能够获得的堆叠数量时，这一点十分重要。

## 2.5D 中介层：HBM 与逻辑芯片并排放置

2.5D 封装在同一封装内把多颗裸片并排放置在中介层上。公开资料把它描述为介于 2D 单片 SoC 与 3D 垂直堆叠之间的架构：芯粒键合到中介层，中介层在芯粒之间传输信号，TSV 再把中介层连接到封装基板。[^S050]硅中介层可提供极细间距布线，是台积电 CoWoS 等技术的基础。[^S050]

在 HBM 系统中，中介层是堆叠内存与加速器逻辑芯片之间的桥梁。GPU 或 AI ASIC 需要成千上万条短距离、低能耗的连接通往 HBM 堆叠，传统 PCB 无法提供这样的密度和信号质量。硅中介层则可以在封装层面为逻辑芯片与 HBM 布置极宽的总线。因此，HBM 的普及使 CoWoS 和其他 2.5D 产能成为 AI 供应的核心变量。

```mermaid
flowchart LR
    HBM1["HBM 堆叠"] --> Interposer["硅中介层<br/>细间距布线"]
    HBM2["HBM 堆叠"] --> Interposer
    GPU["GPU/AI ASIC"] --> Interposer
    Interposer --> Substrate["有机基板"]
    Substrate --> Board["系统板"]
```

封装生态如今已成为产能市场。Tom's Hardware 于 2025 年 10 月报道，安靠已在亚利桑那州皮奥里亚（Peoria）动工建设先进封装与测试园区，洁净室面积最高 75 万平方英尺，首座工厂预计 2027 年年中完工，2028 年初投产；拟议的《芯片法案》资助最高 4 亿美元，首期投资 20 亿美元，园区总投资可能扩大到 70 亿美元，创造最多 3,000 个岗位。[^S053]同一报道称，苹果和英伟达是主要客户，并指出美国官员和美国国家标准与技术研究院（NIST）认定 2.5D 封装是 AI 芯片的主要瓶颈。[^S053]

存储厂商也在建设同样的能力。SK 海力士印第安纳基地的首个洁净室目标为 2028 年下半年，清州 P&T7 封装厂的洁净室目标为 2027 年底。[^S273]2026 年 12 月，美光选定纽约州马西（Marcy）建设投资 250 亿美元的先进封装基地，计划从 2031 年前后开始生产 HBM 和堆叠存储器，并从 2028 年起利用租赁洁净室开展开发工作。[^S271]因此，加速器出货取决于三类独立产能：逻辑裸片、HBM 堆叠，以及最终封装组装与测试。

## EMIB、硅桥与中介层替代方案

全尺寸硅中介层性能强，但价格高、产能受限。英特尔的 EMIB 在有机基板中嵌入硅桥，高密度连接相邻裸片，不必让整个封装的布线都通过大面积硅中介层。Tom's Hardware 于 2026 年 5 月报道，据称 SK 海力士正在研究基于英特尔 EMIB 的 2.5D 封装来集成 HBM，但两家公司均未正式确认合作。[^S054]文章认为，EMIB 可能成为台积电 CoWoS 在成本和散热方面更具优势的替代方案，其中 EMIB-T 版本增加了 TSV，旨在兼容 HBM4 并提高带宽。[^S054]

这一报道仍未获证实，但动机很清楚。CoWoS 产能、中介层尺寸、基板供应、散热设计和客户偏好都可能限制收入，因此供应商希望拥有不止一条连接 HBM 与逻辑芯片的路径。

```mermaid
flowchart TB
    subgraph FullInterposer["全尺寸硅中介层路径"]
        A1["逻辑裸片"] --- A2["大面积硅中介层"] --- A3["HBM 堆叠"]
    end
    subgraph Bridge["嵌入式硅桥路径"]
        B1["逻辑裸片"] --- B2["局部硅桥"] --- B3["HBM 或芯粒"]
    end
    FullInterposer --> Trade["布线密度最高<br/>硅面积更大，产能压力更高"]
    Bridge --> Trade2["局部高密度<br/>可能具有成本与散热优势"]
```

硅桥方案、扇出型重布线层、有机中介层和玻璃中介层都处于同一个设计空间，要回答的问题是：需要多高的布线密度，成本多少，距离多远，散热如何，良率多高。带有许多 HBM 堆叠的高端 AI 加速器值得采用大面积硅中介层；较小的加速器、网络 ASIC 或芯粒化 CPU 则可能更适合硅桥或扇出方案。

2026 年 7 月发布的 SPHBM4（JESD330-4）增加了一个基于标准的选项。它保留 HBM4 的 DRAM 裸片，但更换基底裸片，通过 4:1 串行化把接口减少到 512 个数据信号。较粗的信号间距和更长的通道使其可以在有机基板上组装，无需硅中介层。[^S283]它缓解了中介层约束，却不会增加 HBM 堆叠的供应，因此最先受益的应是没有大量 CoWoS 配额的加速器设计者。在所查阅的来源中，尚未公布量产产品。

## 混合键合：从微凸块到直接键合界面

混合键合以介质对介质、金属对金属的方式直接连接裸片或晶圆，互连间距小于焊料微凸块。它分为两种方法。晶圆对晶圆（W2W）键合把两片完整晶圆结合在一起，间距最小，但会把坏裸片与好裸片一起键合，适合图像传感器和 3D NAND。裸片对晶圆（D2W）键合逐颗放置经过测试的裸片，可以筛选已知良品裸片，但生产效率受限；HBM 和芯粒需要的正是这种方法。[^S335]

量产始于逻辑芯片。台积电 SoIC 的间距从 2023 年的 9 微米缩小到 2025 年的 6 微米；英特尔在 2026 年上半年开始在 Clearwater Forest 服务器 CPU 中出货 9 微米的 Foveros Direct 工艺。[^S335]存储器领域最先采用的是 3D NAND：长江存储和铠侠已量产阵列晶圆与 CMOS 晶圆的键合，三星的 V10 也已加入。[^S332][^S333][^S334]

混合键合把瓶颈从凸块冶金转移到表面处理、洁净度、平整度、对准、铜焊盘露出、晶圆/裸片搬运和键合良率。只有缺陷率和对准误差预算能够支持量产，细间距才有价值。它也改变了设计：更短的垂直互连可以改善带宽和能耗，但堆叠有源裸片会使散热和测试接入更加困难。

HBM 是推迟采用的例子。业界曾普遍预期 16 层 HBM4 会采用混合键合，因为去掉凸块可以在 720 微米的限制内腾出高度。JEDEC 把 HBM4 的高度上限定为 775 微米，消除了这一需要。[^S335][^S336]在 2026 年 8 月的 Hot Chips 会议上，SK 海力士表示该技术赶不上 HBM4E，因此最早要到 HBM5 才会采用；Counterpoint 则预计 HBM 在 2029–2030 年前后全面采用混合键合。[^S336]三星曾在 2025 年公开承诺在 HBM4 中采用混合键合，后来高度限制放宽，这一必要性随之消失。[^S336]技术上的理由依然成立：SK 海力士估计，在 20 层堆叠下，与 MR-MUF 相比，混合键合允许核心裸片最多厚 24%，热阻降低约 25%；与 TC-NCF 相比，热阻降低约 35%。[^S572]而商业上的门槛会随高度限制变化，2026 年业界讨论过把 20 层堆叠的高度放宽到 825–900 微米。[^S336]

就设备预测而言，这把键合机市场分成两部分。NAND 和逻辑芯片的需求已经存在；在基准情景中，HBM 混合键合机要到 2028 年之后才会放量，在此之前 HBM 仍由热压键合和批量回流设备承担。

混合键合普及缓慢，还因为它把许多良率风险集中在一道工序中。表面颗粒、铜凹陷、介质侵蚀、晶圆弓形变形、局部形貌和对准漂移，都可能变成潜在的可靠性问题。引线键合封装通常可以容忍粗糙得多的后道环境，混合键合界面则不能。其洁净度和量测要求开始接近前道晶圆制造，因此领先的封装产线越来越像晶圆厂，而不像传统组装车间。

同样的要求也改变了封装测试代工厂（OSAT）的策略。传统组装能力仍然必要，但要在先进封装中领先，还需要晶圆级工艺控制、临时键合/解键合、减薄、类似 CMP 的表面控制、等离子活化、高分辨率对准和缺陷检测。代工厂与 OSAT 的界限因此变得模糊。台积电、英特尔、三星、安靠、日月光和存储厂商的竞争方式并不相同，但都在加强封装工艺能力，以此获取利润并锁定客户。

## 芯粒：封装成为架构

芯粒把系统拆分为多颗裸片，包括计算芯粒、I/O 裸片、缓存裸片、HBM 堆叠、模拟裸片、光罩尺寸的加速器，以及采用专用制程的部件。其价值在于良率、复用、制程专用化和突破光罩尺寸限制。厂商不必用单一制程制造一颗巨大的单片裸片，而可以在一个封装内组合较小或专用的裸片。

代价是封装复杂度。芯粒需要裸片间协议、物理接口标准、热协同设计、供电、翘曲控制、ESD 与信号完整性规范、已知良品裸片物流、封装级测试和修复策略。2025 年一篇关于微型芯粒的 arXiv 论文认为，先进封装为 2.5D/3D 异构集成提供了充裕的互连资源，但传统 I/O 电路、ESD 防护和信号开销会限制芯粒缩小到 100 mm² 以下。[^S055]如果不进行协同设计，接口开销可能成为主导因素。

2025 年另一篇关于 2.5D 布局的 arXiv 论文认为，芯粒紧密排列会产生热瓶颈和热膨胀系数失配应力，并提出一种兼顾结构与热的布局方法；与只优化温度的方法相比，它在散热性能几乎不变的情况下，把应力降低 11%，总布线长度减少 11%。[^S056]因此，芯粒划分既是经济问题，也是物理设计问题。

已知良品裸片物流决定经济性。在单片裸片中，良率损失局限于一颗裸片。在多裸片封装中，一个有缺陷的 HBM 堆叠、硅桥、逻辑芯粒、中介层或基板，都可能威胁整个组装单元的价值。因此，行业需要在堆叠前、堆叠后、贴装中介层后、贴装基板后和最终系统级验证后设置测试点。如今，封装的物料清单中包含多种稀缺部件，测试覆盖率起到了保护良率的作用。

存储器使这一问题尤为突出。一个 HBM 堆叠包含多颗 DRAM 裸片和一颗基底裸片；一个加速器封装可能包含多个 HBM 堆叠和一颗或多颗非常昂贵的逻辑裸片。封装厂希望每个堆叠在集成前都是已知良品，但有些失效只有在热循环、应力或全速接口运行之后才会出现。因此，HBM 供应少于 DRAM 晶圆产出所显示的水平，因为能够产生收入的单位是合格封装中的合格堆叠。

基底裸片是芯粒领域最新的焦点。HBM4 和 HBM4E 正把基底裸片转向逻辑工艺：三星采用自有 4nm 工艺，SK 海力士在 HBM4E 中采用 12nm 裸片。[^S153][^S282]英伟达的 NVHBM 于 2026 年 8 月公布，并通过 NVLink Fusion 对外提供，它把英伟达的内存控制器放入这颗裸片。英伟达宣称，与 HBM4E 相比，其带宽最多提高 30%，HBM 功耗降低 15%，并最多释放 25% 的加速器面积。这些均为厂商数据，未经独立验证。[^S298]美光称 NVHBM 是首款定制 HBM4E，并表示已从一家未具名客户赢得定制 HBM5 项目。[^S271]控制基底裸片的一方，能够影响哪些 DRAM 供应商的堆叠可以互换，因此其设计控制权既影响性能，也影响定价。

## 晶圆级与面板级扩展

随着 AI 封装尺寸增大，行业正在讨论晶圆级与面板级先进封装的取舍。Tom's Hardware 于 2026 年 6 月报道，台积电表示，对未来最大的 AI 处理器而言，面板级封装短期内不会取代晶圆级 CoWoS，因为晶圆级工艺的互连密度仍然更高，并可把 CoWoS 扩展到集成多达 58 颗光罩尺寸的大裸片。[^S057]同一报道称，台积电描述的 CoWoS 路线图将从目前的大尺寸封装走向 150 mm × 250 mm 基板；CoPoS 等面板级方案可以作为 CoWoS 的补充，但设备还需进一步成熟。[^S057]

这一区别关系到产能经济性。晶圆级先进封装可以沿用最先进的工艺控制生态，包括光刻、刻蚀、沉积、量测和晶圆搬运。面板级工艺有望支持更大的封装尺寸，并可能降低单位面积成本，但面板设备、套刻、翘曲和缺陷控制必须跟上。短期内，最高密度的 AI 封装仍依赖晶圆级封装产能。如果工艺生态成熟，面板级方法日后可在封装尺寸和成本上提供更多选择。[^S057]

## 存储器封装要点

存储器封装沿两条平行主线演进。通用存储器封装优化成本、生命周期和单封装容量；高端存储器封装优化带宽、能耗和与逻辑芯片的距离。NAND 封装仍可采用引线键合或以堆叠提高容量；HBM 需要 TSV 堆叠和高密度逻辑芯片连接；高带宽闪存则把 NAND 裸片堆叠 8 层或 16 层，置于 UCIe 接口之后，把存储裸片与 HBM 式组装结合起来。[^S284]

通用 NAND 封装处于另一端。NAND 供应商可以在一个封装内堆叠许多薄闪存裸片，通常采用引线键合或其他成熟互连方式，因为外部接口由控制器管理，不需要 HBM 那样的裸片到逻辑芯片带宽。其封装目标是容量、成本、高度、可接受的散热和可靠的组装。HBM 的目标则相反：封装必须提供极宽、低能耗的链路，并与逻辑芯片实现紧密的机械和散热集成。两者都叫“存储器封装”，优化目标却截然不同。

生命周期也有差别。平面或成熟 3D NAND 封装可以在嵌入式市场使用多年，HBM 封装则与快速更迭的加速器代际绑定。HBM 封装必须配合客户平台、基板、中介层或硅桥、散热方案和供电设计完成认证。NAND 封装必须满足耐久性和持续供货要求，但通常不需要放在距离光罩尺寸 AI 裸片仅数毫米的位置。因此，厂商分析应在位元产出之外同时跟踪封装结构。

主要换代如下：

| 换代 | 技术变化 | 对存储器的影响 | 产生的瓶颈 |
|---|---|---|---|
| 引线键合到倒装芯片 | 更短互连，面阵列 I/O | 更快的控制器，I/O 更多的封装 | 基板密度、底部填充、翘曲 |
| 倒装芯片到 TSV 堆叠 | 穿过裸片的垂直连接 | HBM 和堆叠 DRAM 得以实现 | 裸片减薄、TSV 良率、散热 |
| TSV 堆叠到 2.5D 中介层 | HBM 与逻辑芯片并排，细间距布线 | 加速器内存带宽大幅提升 | CoWoS、中介层和封装产能 |
| 微凸块到混合键合 | 更细的裸片间距 | 逻辑芯片和 3D NAND 已量产；SK 海力士认为 HBM 最早用于 HBM5 | 表面处理、对准、缺陷率、生产效率 |
| 无源到逻辑基底裸片 | 在 DRAM 下方放置控制器和定制 IP | 定制 HBM4E 和 HBM5，包括 NVHBM | 代工产能、供应商可互换性 |
| 单片裸片到芯粒 | 制程专用化与封装内组合 | HBM、缓存、I/O、逻辑组装成系统 | 测试、散热、接口开销 |
| 并排放置到存储器叠于逻辑之上 | 在处理器上方 3D 集成 DRAM | 美光 vHBM 及类似概念，未给出产品日期 | 穿过堆叠散热、测试接入 |

SK 海力士、三星、美光、台积电、英特尔、安靠、日月光和基板供应商都在同一领域竞争，因为 HBM 时代的存储器以合格封装的形式销售。DRAM 工艺强但封装资源不足的厂商可能丢失份额；即使通用 DRAM 处于周期波动之中，拥有高端封装产能的厂商仍能从稀缺的 HBM 中获利。

因此，竞争地位取决于能否把存储单元转化为通过认证的系统带宽。HBM 需要 TSV 堆叠、基底裸片、封装产能、中介层或硅桥、基板供应、散热设计和客户验证。NAND 需要裸片堆叠、控制器、固件、耐久性管理，以及越来越多的高速 PCIe 或近内存模组。

## 来源

[^S003]: SK hynix completes development of next-gen HBM4, Tom's Hardware, published 2025-09-12, https://www.tomshardware.com/pc-components/dram/sk-hynix-completes-development-of-hbm4-2-048-bit-interface-and-10-gt-s-speeds-promised
[^S048]: High Bandwidth Memory overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/High_Bandwidth_Memory
[^S049]: Through-silicon via overview, Wikipedia, crawled 2025-05, no stable page publish date listed, https://en.wikipedia.org/wiki/Through-silicon_via
[^S050]: 2.5D integrated circuit overview, Wikipedia, crawled 2026-03, no stable page publish date listed, https://en.wikipedia.org/wiki/2.5D_integrated_circuit
[^S051]: Flip chip overview, Wikipedia, crawled 2025-12, no stable page publish date listed, https://en.wikipedia.org/wiki/Flip_chip
[^S052]: Through Silicon Via Aware Design Planning for Thermally Efficient 3-D Integrated Circuits, arXiv, published 2025-07-19, https://arxiv.org/abs/2508.13160
[^S053]: Amkor breaks ground on Arizona advanced packaging campus, Tom's Hardware, published 2025-10-07, https://www.tomshardware.com/tech-industry/semiconductors/amkor-breaks-ground-on-arizona-advanced-packaging-campus
[^S054]: Intel, SK hynix shares surge following reports of chip packaging partnership, Tom's Hardware, published 2026-05-11, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-shares-surge-to-all-time-high-on-reports-of-intel-emib-partnership
[^S055]: Tiny Chiplets Enabled by Packaging Scaling, arXiv, published 2025-11-13, https://arxiv.org/abs/2511.10760
[^S056]: STAMP-2.5D: Structural and Thermal Aware Methodology for Placement in 2.5D Integration, arXiv, published 2025-04-29, https://arxiv.org/abs/2504.21140
[^S057]: TSMC says panel packaging won't replace CoWoS anytime soon for the largest future AI processors, Tom's Hardware, published 2026-06-16, https://www.tomshardware.com/tech-industry/semiconductors/tsmc-says-panel-packaging-wont-replace-cowos-anytime-soon-for-the-largest-future-ai-processors-wafer-level-tech-can-scale-to-58-massive-dies-in-one-package
[^S153]: Samsung HBM4 product page, Samsung Semiconductor Global, Accessed 2026-07-06, no stable page publish date listed, https://semiconductor.samsung.com/dram/hbm/hbm4/
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S273]: SK hynix draft registration statement (Form DRS/A), U.S. SEC, submitted 2026-06-11, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526266801/filename1.htm
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S283]: New JEDEC SPHBM4 Standard Enables HBM4-Class Bandwidth on Organic Substrates, JEDEC via Business Wire/Yahoo Finance, published 2026-07-13, https://finance.yahoo.com/technology/ai/articles/jedec-sphbm4-standard-enables-hbm4-150000348.html
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S332]: SK hynix Reportedly Joins Samsung in Licensing YMTC's Xtacking Technology as NAND Race Heats Up, TrendForce News, published 2026-11-25, https://www.trendforce.com/news/2026/11/25/news-sk-hynix-reportedly-joins-samsung-in-licensing-ymtcs-xtacking-technology-as-nand-race-heats-up
[^S333]: Kioxia Commences Sample Shipments of 10th-Generation BiCS FLASH Devices, Kioxia, published 2026-07-03, https://www.kioxia.com/en-jp/about/news/2026/20260703-1.html
[^S334]: Samsung's 430-Layer NAND Could Reach AI Devices First, TechRepublic, published 2026-12-02, https://www.techrepublic.com/article/news-samsung-v10-nand-on-device-ai-apac-south-korea/
[^S335]: The current state of Hybrid Bonding in 2026, Tom's Hardware, published 2026-09-02, https://www.tomshardware.com/tech-industry/semiconductors/hybrid-bonding-roadmap-examined
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
[^S572]: SK hynix HBM Packaging at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/sk-hynix-hbm-packaging-at-hot-chips-2026/
