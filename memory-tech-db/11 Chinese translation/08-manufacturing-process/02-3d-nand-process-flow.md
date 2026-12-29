# 3D NAND 工艺流程

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../08-manufacturing-process/02-3d-nand-process-flow.md)

## 核心要点

- 晶圆键合正成为 NAND 的标准架构。三星 V10（字线超过 400 层）和 SK 海力士 375 层 V10 分别是两家公司的首款键合 NAND；美光将在 2027 年下半年的 G11 采用晶圆对晶圆键合；铠侠、闪迪和长江存储（YMTC）的键合产品已经出货。[^S271][^S581][^S584]
- 仅凭层数已无法给供应商排名。三星将在 ISSCC 2027 发表“5XX 层”、42 Gb/mm² 的 TLC 裸片；Solidigm 每个单元存储五个位元，只用 240 层就达到 31 Gb/mm²。[^S561]
- 钼正在取代字线中的部分钨。三星从 286 层 V9 起已采用钼，SK 海力士则在 375 层产品中导入，使用东京电子的炉管设备。[^S580]
- 要减少堆栈段（deck）的数量，低温刻蚀已不可或缺。东京电子估计，400 层以上的两段式设计，每段孔深至少要达到 8 µm。[^S585]三星 V10 采用三段式。[^S581]
- 量产状态必须与发布公告分开跟踪。SK 海力士的目标是 2026 年底前产出 375 层产品，用于 2027 年上半年的企业级固态硬盘（eSSD）。[^S580][^S584]有媒体报道称，三星 V10 和铠侠 332 层 BiCS10 已经投产，但产量未披露。[^S583]
- 与 2026 年年中相比，投资逻辑不再是一边倒的利好。SEMI 把 2026 年 NAND 设备支出预测上调至 166 亿美元（+56.3%），而 TrendForce 预计 NAND 合约价将从 2027 年第一季度开始下跌。[^S280][^S293]

3D NAND 是存储器行业垂直微缩最直接的例子。平面 NAND 靠横向缩小单元来提高密度，直到干扰、耐久度和光刻成本使这条路不再划算。3D NAND 改为堆叠字线层，刻蚀出贯穿叠层的垂直沟道，在沟道周围制作存储单元，再把单元串接到外围 CMOS 和封装 I/O。[^S018]

```mermaid
flowchart TB
    CMOS["CMOS 晶圆<br/>译码、页缓冲器、电荷泵、I/O"] --> Bond["晶圆对晶圆键合<br/>CBA、Xtacking、BV-NAND、G11"]
    W["阵列晶圆投片"] --> Stack["交替薄膜叠层<br/>氧化物/氮化物层对，2-3 段"]
    Stack --> CH["沟道孔光刻<br/>低温高深宽比刻蚀"]
    CH --> Cell["存储单元成形<br/>阻挡层、电荷陷阱层、<br/>隧穿氧化层、沟道填充"]
    Cell --> WL["字线替换/栅极填充<br/>钨或钼"]
    WL --> Stair["阶梯接触区与接触成形"]
    Stair --> Bond
    Bond --> BEOL["减薄、互连、钝化、晶圆测试"]
    BEOL --> Package["裸片堆叠、封装、SSD 认证"]
```

阅读本章前，建议先看 [NAND 演进](../02-history/02-nand-evolution.md)，其中介绍了从平面到 3D 的转变，以及 SLC/MLC/TLC/QLC 的取舍。所需设备见[晶圆厂设备供应商](../07-semicap-ecosystem/01-wafer-fab-equipment-vendors.md)，气体、化学机械抛光（CMP）、清洗和前驱体见[材料与化学品](../07-semicap-ecosystem/04-materials-chemicals.md)。

## 2026 年底各代产品一览

| 厂商与节点 | 层数 | 阵列与外围的整合方式 | 主要工艺特点 | 截至 2026-12-28 的状态 |
|---|---|---|---|---|
| 三星 V10 BV-NAND | 字线超过 400 层 | 单元晶圆与外围晶圆键合 | 三段堆栈孔合并；位元密度比 V9 提高 58% 以上；I/O 超过 4.8 Gb/s；功耗降低 25% 以上（厂商数据）。[^S581] | 8 月有报道称已投产；产量未披露。[^S583] |
| 三星下一代 | “5XX” | 晶圆键合 | 1.5Tb TLC，42 Gb/mm²，单引脚 6.8 Gb/s，写入 290 MB/s。[^S561] | ISSCC 2027 论文 |
| SK 海力士 V10 | 375 | SK 海力士首款采用晶圆键合的 NAND。[^S584] | 部分字线用钼；因刻蚀和堆叠难度，从原定“400 层级”下调；1Tb TLC，4.8 Gb/s。[^S561][^S580] | 目标 2026 年底转入 M15 量产线。[^S580] |
| SK 海力士 V9 | 321 | 外围位于单元下方 | 2Tb QLC，六个平面（plane）。[^S042] | 计划在 2026 年第四季度占其韩国本土 NAND 产出的一半以上。[^S269] |
| 铠侠/闪迪 BiCS10 | 332 | CMOS 键合阵列（CBA） | 1Tb TLC，4.8 Gb/s，据媒体解读为三段、每段 100 多层。[^S582] | 7 月起送样；8 月有报道称已量产，早于此前预期的 2027 年。[^S582][^S583] |
| 美光 G9 | 276 | 阵列下 CMOS，单晶圆 | 占 NAND 位元的一半以上，占数据中心 NAND 位元的近三分之二。[^S271] | 量产 |
| 美光 G11 | 超过 400 | 晶圆对晶圆键合 | 位元密度约为 G9 的两倍（目标值）。[^S271] | 2027 年下半年爬坡 |
| 长江存储 Xtacking 4.0 | 294 层栅极，其中 267 层为有效字线 | 从最初几代起就采用晶圆键合 | 1Tb TLC 和 2Tb QLC；出货仍以 160 层和 232 层为主。[^S287] | 量产 |
| Solidigm PLC | 240 | 浮栅 | 2.5Tb，每单元五个位元，31 Gb/mm²。[^S561] | ISSCC 2027 论文 |

2026 年年中以前，铠侠的键合路线与 SK 海力士主攻层数的路线还形成对比，如今这一差别已经消失：SK 海力士、三星和美光都在下一节点采用键合，尚待回答的是成本、良率和时间。

## 工艺经济性

3D NAND 的成本曲线由三个相互关联的变量主导：层数、良率和在厂时间。层数越多，每片晶圆的位元越多，但沉积时间、薄膜应力、刻蚀难度、沟道填充复杂度、阶梯接触区负担、检测要求和测试时间也随之增加。SK 海力士把原计划的 400 层级节点降到 375 层，就是这种取舍的公开例证。[^S580]The Elec 的消息来源称，其后续节点为 480 层和 604 层。[^S580]

```mermaid
flowchart LR
    Layers["层数增加"] --> Bits["每片晶圆位元增加"]
    Layers --> Stress["应力、弯曲、<br/>薄膜不均匀性加剧"]
    Layers --> Etch["沟道孔刻蚀更深"]
    Layers --> Stair["阶梯接触区与接触整合变长"]
    Bits --> Cost["理论位元成本下降"]
    Stress --> Yield["良率损失风险"]
    Etch --> Yield
    Stair --> Cycle["生产周期变长"]
    Yield --> Cost
    Cycle --> Cost
```

密度也可以从其他方向获得：缩小横向单元节距、减薄每层厚度、增加每单元位元数，以及把外围电路移出阵列占地。铠侠的 BiCS9 把成熟的 112 层或 218 层级阵列与新的 CMOS 晶圆和接口结合，说明供应商不增加层数也能提升性能。[^S174][^S005][^S582]

TLC 和 QLC 把阈值电压窗口切得更细，从而在一个单元中存储多个位元。因此，工艺波动、数据保持损失、编程与读取干扰以及耐久度，最终都会转化为控制器开销和认证工作量。2018 年一篇表征论文指出了 3D NAND 特有的几类错误来源，包括层间工艺波动、早期保持损失和保持干扰。[^S238]垂直微缩仍会带来沿垂直方向的可靠性梯度。

## 外围 CMOS 与阵列策略

外围电路可以放在阵列旁边，可以在同一片晶圆上放到阵列下方，也可以做在第二片晶圆上再与阵列键合。[^S018]

```mermaid
flowchart TB
    A["架构选择"] --> Side["外围在阵列旁<br/>整合较简单，裸片面积较大"]
    A --> CUA["阵列下 CMOS<br/>外围位于存储堆栈下方"]
    A --> CBA["CMOS 键合阵列<br/>CMOS 与阵列分属两片晶圆"]
    Side --> Trade["面积与工艺简单性的取舍"]
    CUA --> Trade2["热预算与工艺协同优化负担"]
    CBA --> Trade3["键合良率、对准、表面处理"]
```

CMOS 和存储阵列若做在同一片晶圆上，热预算就必须同时满足两者。阵列退火会使下方的逻辑晶体管性能退化，限制接口速度。分成两片晶圆即可解除这一约束。三星表示，键合使外围电路可以采用低温工艺，因而能够微缩外围电路并提高 I/O 速度。[^S581]铠侠对 CBA 的说法与此一致。[^S174][^S005]代价是多用一片晶圆，表面处理要达到键合级质量，要在弯曲的晶圆之间对准，还要增加键合后检测。

键合还带来知识产权上的依赖。三星于 2025 年 2 月取得长江存储 Xtacking（晶栈）专利的许可，据报道三星和 SK 海力士都曾洽谈交叉许可。[^S287][^S584]中国一项出口规定草案要求，采用键合的 3D NAND 设计技术须取得许可才能出口，可能使这些协议更为复杂。[^S584]对半导体设备投资者而言，新增支出将流向键合机、CMP、清洗、键合界面量测和检测。[^S199][^S202][^S203][^S216]

## 叠层沉积

垂直存储堆栈始于反复沉积的多层叠层。在栅极替换类流程中，晶圆厂交替沉积氧化物薄膜和作为牺牲层的氮化物薄膜；沟道形成之后，再去除牺牲层，换成导电的字线材料。具体叠层结构因厂商和代际而异，但生产难题是一样的：要沉积数百层薄膜，并严格控制厚度、应力和缺陷，保证片间重复性。任何一层出错，都可能在巨量位元中造成系统性缺陷。

```mermaid
flowchart TB
    PreClean["叠层前清洗"] --> Dep1["反复沉积介质<br/>氧化物/牺牲层层对"]
    Dep1 --> Stress["应力与弯曲监测"]
    Stress --> Cap["盖层/硬掩模沉积"]
    Cap --> Metrology["膜厚与均匀性量测"]
    Metrology --> Release["放行至沟道孔光刻"]
```

与 DRAM 换代相比，NAND 增加层数对整片薄膜沉积的拉动更大。泛林集团、应用材料和东京电子都提供这类设备，覆盖沉积、刻蚀、清洗、CMP 和与量测相关的模块。[^S201]原子层沉积（ALD）和化学气相沉积（CVD）前驱体、硅烷、特种气体、湿法清洗、过滤和 CMP 耗材，在刻蚀开始之前就决定了缺陷水平。[^S216][^S218][^S222]

良率风险并不限于随机颗粒。薄膜应力会使晶圆弯曲，造成光刻变形。厚度不均会使栅长随垂直位置变化，硬掩模波动则会改变沟道孔尺寸。微小偏差在 300 多层中反复出现，就会成为系统性的电性特征。目前器件的字线垂直节距约为 40 nm；imec 警告，继续缩小会加剧电荷横向迁移和单元间干扰。[^S585]为解决这两个问题，imec 与 Kokusai 在 IEDM 2026 上展示了一种 30 nm 节距的单元，采用按层隔断的电荷陷阱层和气隙。[^S442]

## 堆栈分段与存储串堆叠

全部层数不必做成一整段堆栈。厂商先制作一段存储串，再在上方制作一段或多段堆栈，并把各段存储串连接起来。这样可以降低单次刻蚀的深度，但带来对准和界面问题：各段存储串必须以低电阻连接，段间界面不能留下潜在缺陷。三星称其 V10 为三段堆栈结构；Blocks and Files 判断，BiCS10 和 SK 海力士 321 层产品同样采用三段式设计。[^S581][^S582]

```mermaid
flowchart TB
    Single["单段高堆栈"] --> SinglePros["段间界面较少"]
    Single --> SingleCons["一次性沟道刻蚀与应力控制更难"]
    Multi["多段堆栈/存储串堆叠流程"] --> MultiPros["每段刻蚀深度较小"]
    Multi --> MultiCons["段间对准与界面风险"]
    SingleCons --> Decision["厂商工艺选择<br/>成本、良率、生产周期"]
    MultiCons --> Decision
    SinglePros --> Decision
    MultiPros --> Decision
```

分段策略会改变设备瓶颈所在。每段越高，越依赖刻蚀能力和薄膜应力控制；段数越多，光刻、对准、沉积和清洗步骤就越多。超过约 500 层之后，还可以把多片阵列晶圆相互键合。三星在 VLSI 2026 上展示了 900 层级结构，在解决翘曲和套刻问题后，由两片 450 层单元晶圆键合而成。[^S562]闪迪在同一会议上提出子块方案，用来抑制 1,000 层以上产品的擦除块容量膨胀。[^S562]

段间界面若有薄弱处，可能表现为集中在某些层的位元错误、异常的串电流，或随垂直位置变化的数据保持特性。控制器可以避开部分坏块，但系统性的界面问题会降低有效良率，并拉长验证时间。

## 沟道孔刻蚀与单元成形

沟道孔刻蚀是 3D NAND 最具代表性的工艺模块。晶圆厂必须在叠层中打开又深又窄的孔，并控制弓形变形、扭曲、锥度和底部尺寸。孔太窄，串电流不足；孔若弓形变形或扭曲，会影响相邻单元。孔越深，深宽比效应、掩模完整性和刻蚀滞后就越难控制。[^S236]

```mermaid
flowchart TB
    Litho["沟道孔光刻<br/>硬掩模图形"] --> Etch["低温高深宽比刻蚀<br/>冷却晶圆，HF 基化学"]
    Etch --> Ash["去除硬掩模并清洗"]
    Ash --> Liner["沉积阻挡氧化层、<br/>电荷陷阱层、隧穿氧化层"]
    Liner --> Poly["沟道硅<br/>多晶硅或诱导结晶"]
    Poly --> Plug["源漏与存储串连接准备"]
    Plug --> Monitor["在线电性与形貌监控"]
```

低温刻蚀是应对深度问题的主要手段。冷却晶圆可以抑制不希望出现的侧壁刻蚀，并使离子在孔底仍然有效。泛林集团称，现在已能通过 100 nm 掩模开出最深 10 µm 的孔，形貌偏差低于 0.1%。该公司 2024 年推出第三代低温刻蚀设备，并称用于 3D NAND 的低温刻蚀腔体已安装约 1,000 个。[^S585]东京电子 2023 年推出首款低温刻蚀机，称采用氟化氢化学后，温室气体排放比第一代低温工艺减少 84%。[^S585]Semiconductor Engineering 认为，这两家公司是量产设备的主导供应商。[^S585]

随后的单元薄膜工序把孔变成一条垂直的电荷陷阱单元串，电荷存放在绝缘层中，这一绝缘层可以环绕沟道、贯穿多层字线。[^S239]薄膜必须均匀覆盖深孔，既不能在顶部封口，也不能留下空洞。存储串越长，串电流越小，因此沟道本身也成为改进对象。SK 海力士在 IEDM 2026 报告，在 176 层 NAND 中对沟道做金属诱导结晶，可使单元电流提高到三倍，并可扩展到 500 层字线以上。[^S442]

一处垂直缺陷可能影响存储串中的许多单元。在纠错码（ECC）能力范围内，控制器可以容忍原始位元错误，但相互关联的失效会消耗这部分裕量，缩小耐久度或数据保持的余地。

## 字线替换与转向钼

单元薄膜和沟道就位后，晶圆厂去除作为牺牲层的氮化物，并用金属填充空隙。这一字线模块决定栅极控制能力、阈值电压分布、编程与擦除特性以及干扰特性。

```mermaid
flowchart TB
    Slot["狭缝/通道结构刻蚀"] --> Remove["去除牺牲层<br/>选择性湿法或干法工艺"]
    Remove --> GateDie["栅介质/界面处理"]
    GateDie --> Metal["字线金属填充<br/>带阻挡层的钨，或无阻挡层的钼"]
    Metal --> Iso["隔离与回刻控制"]
    Iso --> Stair["阶梯刻蚀<br/>露出每一层字线"]
    Stair --> Contacts["阶梯接触填充<br/>把各层接到译码器"]
```

字线越薄，钨的电阻越高；钨还需要阻挡衬层，占去每一层的厚度。钼在这种尺寸下电阻更低，而且可以不用衬层直接沉积。[^S580]各厂商的采用情况如下：

| 厂商 | 采用情况 | 设备路线 |
|---|---|---|
| 三星 | 从 V9（286 层，2024 年 4 月）起量产使用；V10 有更多步骤改用钼。[^S580]其 IEDM 2026 的 V9 QLC 论文介绍了无氟钼栅，并重新设计了氧化物-氮化物-氧化物叠层。[^S442] | 泛林集团单片式 ALD。[^S580] |
| SK 海力士 | 首次用于 375 层 V10，取代部分钨。[^S580] | 东京电子炉管，每批约 100 片晶圆。[^S580] |
| 美光 | 在泛林集团设备发布会上，美光一位高管称，截至 2025 年已在其最新一代 NAND 上量产使用。[^S579] | 泛林集团 ALTUS Halo 单片式 ALD。[^S579] |
| 铠侠、长江存储 | 未披露 | — |

难点在于供应。钼前驱体在室温下是固体，必须加热并以稳定速率输送。The Elec 点名液化空气集团（Air Liquide）、Entegris 和默克（Merck）为 SK 海力士的预期供应商。[^S580]

阶梯接触区的成形同样是良率的关键。每一层字线都需要电接触。工艺把叠层边缘做成台阶，使互连接触能够落到各层上。层数增加时，如果厂商不改进版图、刻蚀或分段方式，阶梯接触区就会占用更多面积，工艺也更复杂。接触落点偏移、刻蚀不完全、短路、开路或接触电阻拖尾，都会降低裸片良率。厂商公布的层数还包括虚设栅和选择栅：长江存储的 294 层栅极裸片，有效字线为 267 层。[^S287]

## 键合、后道互连与晶圆测试

在键合流程中，阵列晶圆和 CMOS 晶圆各自加工到规定阶段后再接合。键合要求表面平整、颗粒少、对准精确，并形成可靠的铜接触。

```mermaid
flowchart TB
    CMOSW["CMOS 晶圆<br/>页缓冲器、电荷泵、I/O"] --> Prep1["CMP、清洗、键合准备"]
    ArrayW["阵列晶圆<br/>3D NAND 单元堆栈"] --> Prep2["CMP、清洗、键合准备"]
    Prep1 --> BondW["晶圆键合<br/>控制对准、翘曲与界面"]
    Prep2 --> BondW
    BondW --> Thin["去除阵列衬底、通孔与后道布线"]
    Thin --> SortW["晶圆测试<br/>坏块图、平面、接口速度"]
    SortW --> Pack["裸片封装、堆叠封装、SSD 组装"]
```

NAND 目前是存储器中晶圆对晶圆键合用量最大的领域，也是键合式 DRAM 的主要经验来源。美光将在 2027 年下半年让 G11 爬坡，这会先检验其键合工艺能否大规模量产，之后公司才在 1ε 节点把晶圆键合用于 DRAM。[^S299]

NAND 的晶圆测试与 DRAM 不同，因为产品出货时本来就允许带有坏块，并依靠控制器端的映射、ECC、磨损均衡、重读和固件策略来管理。晶圆级测试的目标，是筛选出好块数量足够、坏块分布可接受、速度与功耗分档合格、接口行为正确的裸片。增加平面数量可以提高并行度，但也要求逐个平面做充分验证，并由控制器做好调度。接口速度已从 SK 海力士 321 层 QLC 的 3,200 MT/s 提升到 375 层裸片的 4.8 Gb/s。[^S042][^S561]

SSD 的终端用途决定了对裸片的要求有多严。客户端 SSD、企业级 SSD、AI 数据湖硬盘和高带宽闪存（HBF）模组，认证标准各不相同。铠侠 LC9 和 CM9 的产品页展示了系统层面的内容：BiCS 代际、接口、容量、随机 I/O、耐久度和固件，共同把原始裸片变成产品。[^S175][^S176]

## QLC、PLC 与控制器的配合

NAND 工艺流程离不开控制器设计。编程/擦除循环、数据保持、读取与编程干扰、温度以及随层变化的差异，都会改变错误分布，而 QLC 和 PLC 可用来吸收这些变化的电压裕量更小。[^S238]

```mermaid
flowchart LR
    Process["工艺分布<br/>层、存储串、块、裸片"] --> Raw["原始位元错误特性"]
    Raw --> ECC["ECC 能力与重读"]
    Raw --> FW["固件数据布局/磨损均衡"]
    ECC --> Product["SSD 容量、耐久度、服务质量"]
    FW --> Product
    Product --> Feedback["认证结果反馈晶圆厂"]
    Feedback --> Process
```

IEDM 2026 的两篇论文说明了如何用工艺改进换回这部分裕量。三星报告了第九代 2Tb QLC 裸片，通过减少浅陷阱、重新设计栅极叠层、按层设定单元节距并优化孔刻蚀，使耐久度和数据保持接近 TLC。[^S442]Solidigm 把浮栅 PLC 从 192 层提高到 240 层，并用带时序控制的编程方案收窄了编程态分布。[^S442]其 ISSCC 2027 论文称，同一平台面向超大规模云厂商的 SSD 部署。[^S561]PLC 尚未在量产产品中得到验证，写入耐久度也使其只适合以读取为主的大容量硬盘。

更远期的一个分支是铁电 NAND，它以极化状态存储数据，可以使用更低的读取导通电压。SK 海力士在 IEDM 2026 展示了 176 层的芯片级版本，预计每位元能耗可降低 32%。[^S442]由此可见，供应商目标相同而策略各异：铠侠和闪迪侧重横向微缩与 CMOS 性能，三星侧重层数与键合，SK 海力士则以 QLC 搭配 Solidigm 的浮栅 PLC。

## KPI 观察清单

- **键合节点爬坡：** 三星 V10 的出货量，SK 海力士 375 层企业级 SSD 在 2027 年上半年的认证，美光 G11 在 2027 年下半年的爬坡，以及铠侠/闪迪 BiCS10 在北上工厂的产出。
- **刻蚀：** 每段孔深、段数，以及泛林集团与东京电子在低温刻蚀上的份额对比。
- **钼：** 改用钼的字线步骤占比、前驱体供应，以及单片式与炉管设备的中标情况。
- **计入良率后的密度：** 每片晶圆实际出货的位元。理论 Gb/mm² 数值没有反映虚设层、坏块和键合损失。
- **资本纪律：** TrendForce 预计 2027 年 NAND 位元供应增长 25–30%，资本开支为 299 亿美元，价格从第二季度起普遍下跌。[^S293]SK 海力士 M15 产线这类改造，无需新建洁净室就能增加位元。美光在新加坡新建的 NAND 晶圆厂要到 2028 年下半年才投产。[^S167][^S271]
- **政策：** 中国 NAND 设计技术出口规定的最终文本，以及美国对三星和 SK 海力士在华晶圆厂的许可。[^S584]

## 来源

[^S018]: Flash memory overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/Flash_memory
[^S042]: SK hynix announces mass production of its 2Tb 3D QLC NAND, Tom's Hardware, published 2025-08-25, https://www.tomshardware.com/pc-components/ssds/sk-hynix-announces-mass-production-of-its-2tb-3d-qlc-nand-cheaper-high-capacity-consumer-drives-and-244tb-enterprise-ssds-incoming
[^S167]: Micron starts building new 3D NAND fab in Singapore, Tom's Hardware, published 2026-01-28, https://www.tomshardware.com/pc-components/ssds/micron-starts-building-new-3d-nand-fab-in-singapore-fab-10b-promises-to-more-than-double-the-companys-local-flash-production-capacity
[^S174]: 3D Flash Memory BiCS FLASH product page, Kioxia, accessed 2026-07-06, no stable page publish date listed, https://www.kioxia.com/en-jp/business/memory/bics.html
[^S175]: LC9 Series enterprise SSD product page, Kioxia, accessed 2026-07-06, no stable page publish date listed, https://www.kioxia.com/en-jp/business/ssd/enterprise-ssd/lc9.html
[^S176]: CM9-V Series enterprise SSD product page, Kioxia, accessed 2026-07-06, no stable page publish date listed, https://www.kioxia.com/en-jp/business/ssd/enterprise-ssd/cm9-v.html
[^S005]: Kioxia and SanDisk start shipping BiCS9 3D NAND samples, Tom's Hardware, published 2025-07-27, https://www.tomshardware.com/pc-components/storage/kioxia-and-sandisk-start-shipping-bics9-3d-nand-samples-hybrid-design-combining-112-layer-bics5-with-modern-cba-and-ddr6-0-interface-for-higher-performance-and-cost-efficiency
[^S199]: Product Library, Applied Materials, accessed 2026-07-06, no stable page publish date listed, https://www.appliedmaterials.com/us/en/product-library.html
[^S201]: Products, Lam Research, accessed 2026-07-06, no stable page publish date listed, https://www.lamresearch.com/products/
[^S202]: Products and Services, Tokyo Electron, accessed 2026-07-06, no stable page publish date listed, https://www.tel.com/product/
[^S203]: Products, KLA, accessed 2026-07-06, no stable page publish date listed, https://www.kla.com/products
[^S216]: Product Catalog, Entegris, accessed 2026-07-06, no stable page publish date listed, https://www.entegris.com/en/home/products.html
[^S218]: Entegris Stock Rises After Chip-Gear Maker's Q4 Beat, Guidance, Investor's Business Daily, published 2026-02-10, https://www.investors.com/news/technology/entegris-stock-entg-q4-2025-earnings/
[^S222]: Air Liquide Invests $233 Million in South Korea to Back SK Hynix's AI Chips Production, Wall Street Journal, published 2026-06, exact day not captured in accessed search result, https://www.wsj.com/tech/air-liquide-invests-233-million-in-south-korea-to-back-sk-hynixs-ai-chips-production-92fde1f1
[^S236]: Deep reactive-ion etching overview, Wikipedia, crawled 2025-10, no stable page publish date listed, https://en.wikipedia.org/wiki/Deep_reactive-ion_etching
[^S238]: Improving 3D NAND Flash Memory Lifetime by Tolerating Early Retention Loss and Process Variation, arXiv, published 2018-07-13, https://arxiv.org/abs/1807.05140
[^S239]: Charge trap flash overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/Charge_trap_flash
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S280]: SEMI Forecasts 35.1% Growth in Global Chip Equipment Market This Year, DRAM Tools Up 65%, The Elec, published 2026-12-16, https://www.thelec.net/news/articleView.html?idxno=16486
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S299]: Micron's Technology Webinar Routes DRAM Scaling to 3D, Futurum Group, published 2026-10-26, https://futurumgroup.com/insights/micron-accelerates-3d-dram-from-a-fifth-consecutive-node-of-process-leadership/
[^S442]: 2026 IEDM Technical Program (version 3, abstracts for the 12-16 December 2026 conference), IEEE IEDM, published 2026-11, exact day not listed, https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf
[^S561]: ISSCC 2027 Advance Program, IEEE Solid-State Circuits Society, published 2026-12-21, https://submissions.mirasmart.com/ISSCC2027/PDF/ISSCC2027AdvanceProgram.pdf
[^S562]: 2026 IEEE/JSAP Symposium on VLSI Technology and Circuits Technical Program, VLSI Symposium, published 2026-05, exact day not listed, https://archive.vlsisymposium.org/26web/wp-content/uploads/2026/05/VLSI26_Program_Finalv2.pdf
[^S579]: Lam Research announces ALTUS Halo molybdenum ALD tool (in Japanese), TECH+ (Mynavi), published 2025-05-15, https://news.mynavi.jp/techplus/article/20250515-3320303/
[^S580]: SK hynix to Mass Produce 375-Layer NAND by Year-End, Introduce Molybdenum, The Elec, published 2026-06-11, https://www.thelec.net/news/articleView.html?idxno=11210
[^S581]: V10 BV-NAND: Pushing the Boundaries of AI Storage Beyond 400 Layers, Samsung Semiconductor Tech Blog, published 2026-08-31, https://semiconductor.samsung.com/news-events/tech-blog/fms-2026-3d-nand-innovation-award-v10-bv-nand-pushing-the-boundaries-of-ai-storage-beyond-400-layers/
[^S582]: Kioxia and Sandisk sample shipping 332-layer 3D NAND, Blocks and Files, published 2026-07-03, https://www.blocksandfiles.com/flash/2026/07/03/kioxia-and-sandisk-sample-shipping-332-layer-3d-nand/5266362
[^S583]: Kioxia Steps Up AI NAND Competition With South Korean Rivals, Eyes PCIe 6.0 and UFS 5.0 Mass Production, TrendForce News, published 2026-08-04, https://www.trendforce.com/news/2026/08/04/news-kioxia-steps-up-ai-nand-competition-with-south-korean-rivals-eyes-pcie-6-0-and-ufs-5-0-mass-production/
[^S584]: China's draft export rule threatens Samsung and SK hynix's reported patent licensing deals with YMTC, Tom's Hardware, published 2026-12-07, https://www.tomshardware.com/tech-industry/semiconductors/chinas-draft-export-rule-threatens-samsung-and-sk-hynixs-reported-patent-licensing-deals-with-countrys-premier-flash-fab-exporting-3d-nand-wafer-bonding-tech-would-need-beijings-approval
[^S585]: Cryogenic Etch: A Key Enabler Of 3D NAND, Semiconductor Engineering, published 2026-01-05, https://semiengineering.com/cryogenic-etch-a-key-enabler-of-3d-nand/
