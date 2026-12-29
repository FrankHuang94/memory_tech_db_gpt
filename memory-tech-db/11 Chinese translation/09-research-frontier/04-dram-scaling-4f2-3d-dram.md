# 1c 之后的 DRAM 微缩：4F²、晶圆键合与 3D DRAM

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../09-research-frontier/04-dram-scaling-4f2-3d-dram.md)

## 核心要点

- 业界路线已经分化。三星、SK 海力士和长鑫存储（CXMT）正在开发采用垂直晶体管的 4F² 单元；美光则在 2026 年 10 月表示，将延续 6F²，在 1ε 节点引入晶圆键合，然后直接转向 3D DRAM。[^S299][^S569]
- 晶圆键合很可能先于 4F² 投入量产。The Elec 报道，三星将在现有 6F² 布局上把 D1b 单元与 D1d 外围电路键合，用于 HBM5，目标是 2027 年下半年转入量产线；其 4F² 产品的目标仍是 2028 年。[^S565]
- 长鑫存储公开的时间表最激进：2026 年底前推出 4F² 服务器 DDR5 模组。[^S568]截至 12 月 28 日，未发现独立来源证实其出货。该公司的技术证据是一款 32Gb、9.2 Gb/s 芯片，定于 2027 年 2 月在 ISSCC 发表。[^S561]
- 3D DRAM 已从材料叠层进展到器件阶段。三星在 2026 年 6 月报告了 16 层结构，但没有厂商给出量产日期，SK 海力士的路线图则指向 2030 年前后。[^S036][^S562]
- 三星计划在 2028 年前把高数值孔径极紫外光刻（High-NA EUV）用于 DRAM 量产。[^S588]美光把它安排在 1ε 之后的首个 10 nm 以下级节点，未给出日期。[^S569]
- 无论走哪条路线，设备投入强度都会上升。键合机、外延、原子层沉积（ALD）和刻蚀最先受益；光刻受益多少，取决于哪种单元胜出。

## 6F² 为何接近极限

一个 DRAM 单元需要一个访问晶体管和一个电容。主流的 6F² 布局把每个单元放在 2F × 3F 的矩形内，F 为最小特征尺寸。过去十年的大部分时间里，厂商每一代把 F 缩小一到两纳米，而每次的收益越来越小。如今四项限制同时出现。

**电容。** 位线上的信号取决于单元电容。占地缩小，电容就必须做得更高更细，刻蚀更难，更容易弯曲，留给介质的空间也更少。三星称，其 11 nm 级节点的单元电容已大幅下降。[^S562]

**感测裕量。** 位线电容的下降速度不及单元电容，因此灵敏放大器需要检测的电压越来越小，而器件失配却在增大。

**访问晶体管。** 晶体管必须把电荷保持几十毫秒，同时还要快速开关。沟道越短，漏电越大；温度高于 85 °C 时，刷新间隔减半。[^S596]三星在 1c 节点采用厚度低于 45 Å 的栅氧和具有两种功函数的栅极来控制漏电。[^S562]

**外围电路。** 外围晶体管在电容之前制作，必须承受 550–600 °C、长达数小时的热处理，因此无法采用最好的逻辑工艺。[^S586]外围电路还占用了本可放置单元的裸片面积。

美光预计下一节点 1δ 的密度提升在 25% 左右，并称 DRAM“正在接近原子极限”，不过仍可再做几代平面节点。[^S299][^S569]

```mermaid
flowchart TB
    Now["6F² 平面单元<br/>1c、1γ，随后 1d、1δ"] --> Q{"什么限制了密度？"}
    Q --> Per["外围面积与热预算"]
    Q --> Tr["晶体管占地与光刻节距"]
    Q --> Cp["电容节距"]
    Per --> WB["晶圆键合<br/>6F² 单元，独立 CMOS 晶圆"]
    Tr --> VC["4F² 垂直晶体管<br/>通常配合晶圆键合"]
    Cp --> TD["3D DRAM<br/>水平单元分层堆叠"]
    Cp --> CL["无电容单元<br/>浮体、氧化物 2T0C"]
    WB --> TD
    VC --> TD
```

## 4F² 与垂直晶体管

4F² 单元的尺寸为 2F × 2F。特征尺寸相同时，它比 6F² 单元小三分之一，理论上同样面积可多容纳 50% 的单元。The Elec 给出的数字是，裸片面积相同时提升约 30–50%。[^S566]为了把晶体管放进 2F × 2F 的占地，沟道要竖起来，位线从下方经过，电容放在上方。三星称之为垂直沟道晶体管（VCT），SK 海力士称之为垂直栅（VG），长鑫存储称之为垂直环绕栅（VSG）。[^S564][^S568]

这一布局还可以从另一个角度理解。单元面积相同时，4F² 的特征尺寸可以比 6F² 大约 22%。按此计算，以 12 nm 绘制的 4F² 单元，面积与以 9.8 nm 绘制的 6F² 单元相同。这对没有 EUV 的供应商最有意义，而长鑫存储正是如此。[^S287]

垂直单元也带来自身的问题。沟道体与衬底隔离，电荷可能积累并扰动阈值电压；相邻的埋入式位线耦合很强；接触必须从两面制作，通常需要减薄和键合。SK 海力士的 VLSI 2026 论文加入位线屏蔽、共用背栅和裸片减薄来应对这些效应。[^S562]据报道，三星为降低漏电，已把沟道从硅改为铟镓锌氧化物（IGZO），字线金属则仍未确定。[^S566]

### 各厂商立场

| 厂商 | 架构 | 最有力的公开证据 | 日期与来源性质 |
|---|---|---|---|
| 三星 | VCT 4F²，单元在外围之上，铜混合键合 | ISSCC 2026 发表 16Gb 芯片；2026 年 3 月有报道称 10a 工艺已做出可工作的裸片。[^S563][^S566][^S568] | D0AV 目标为 2028 年（媒体报道，11 月）；10 月的报道曾称没有确定时间表。[^S565][^S568] |
| SK 海力士 | VG 4F²，外围在单元之上，熔融键合加深硅通孔 | VLSI 2026 发表电性数据；ISSCC 2027 将发表 16Gb DDR5。[^S561][^S562] | 据报道用于 10b 节点，比三星的 10a 晚一代（媒体报道）。[^S566][^S568]公司未给出日期。 |
| 长鑫存储 | VSG，铜混合键合 | ISSCC 2027 将发表 32Gb、9.2 Gb/s 的 DDR5；此前在 IEDM 2023 发表 8Gb 阵列。[^S561][^S568] | 2026 年底前推出服务器 RDIMM（公司总裁所述，第一财经报道）。韩国媒体预计初期只会部分采用 4F²。[^S568] |
| 长江存储（YMTC） | VCT 4F² LPDDR5，9,600 MT/s | 开发项目；未发现会议发表的芯片 | 只有通过认证才在 Fab 3 量产（招股书内容，Counterpoint 转述）。[^S288] |
| 美光 | 无 | 据报道研究二十年后停止。[^S569] | 不在路线图上（公司声明）。[^S299] |

## 美光决定跳过 4F²

美光总裁兼首席技术与产品官 Scott DeBoer 称，4F² 的密度优势“多少有点像神话”。他的理由是，DRAM 密度由电容节距决定，如果电容不能排得更密，把下面的晶体管做小并无帮助。[^S299]每个单元都需要一个电容。电容阵列一旦达到最小节距，面积相同的 4F² 与 6F² 单元存储的位元数就相同。

反方的理由有三点。第一，F 较大的方形网格放宽了图形化要求，即使密度相同也有利于成本。第二，垂直晶体管腾出了衬底，与独立外围晶圆天然契合。第三，垂直器件和键合方面的经验可以沿用到 3D DRAM。SK 海力士 2025 年就把 4F² 垂直栅和 3D DRAM 列为同一条 10 nm 以下路线图的组成部分。[^S568]

两种观点可能分别适合不同的公司。美光在当前 6F² 节点上领先，可以把资本集中到一次架构变革上。长鑫存储没有 EUV，节距放宽对它的好处更大。三星则把键合与 4F² 分开推进，为自己留了余地。Futurum 的分析支持美光的逻辑，但也直言风险：如果 4F² 能以经济的成本实现良率，美光就等于放弃了一代密度。[^S299]

## 晶圆键合与独立外围

键合把两套原本不得不共用一个热预算的工艺分开。单元晶圆可以采用所需的高温步骤，CMOS 晶圆可以采用逻辑级的栅极、结和外延。译码器和灵敏放大器移出后，单元晶圆也腾出了面积。

三星的 D0A 是最具体的例子。单元采用成熟的 D1b 工艺，核心和外围电路采用 D1d。目标产品是 HBM5，LPDDR 则保留常规的单晶圆 D1d。[^S565]这样安排，是把额外成本放在单位位元价格最高的产品上。三星尚未正式确认这一计划。美光只表示 1ε 将采用晶圆键合，没有披露键合哪些结构。[^S569]

SK 海力士面临外围晶圆从何而来的问题，因为它没有自己的 300 mm 逻辑产线。4 月有报道称，公司正在权衡自行投资还是外包。[^S566]在 IEDM 2026 上，公司呼吁为外围电路开发存储器专用的高 k、替换栅和 FinFET 工艺。[^S442]如果外围电路转向代工厂，DRAM 的一部分价值也会随之转移。

imec 展示了这一方向可能的终点。其方案通过 2 µm 以下的混合键合，把多颗只含阵列的裸片堆叠在一颗 CMOS 裸片上；对 20 层堆叠的模拟显示，位元密度是常规下一代 HBM 的 1.42 倍，能效是 3.66 倍。[^S442]

## 3D DRAM

3D DRAM 让单元横放并分层堆叠，与 NAND 十年前的做法相同。晶体管和电容都沿水平方向布置，因此密度随层数增加，电容长度也不必再受不断缩小的占地限制。

三星的 VLSI 2026 论文报告了首个 16 层结构，采用全环绕栅晶体管和水平电容，外围晶圆键合在单元晶圆背面。[^S562]其 IEDM 论文列出了尚待解决的问题：相对位线之间的噪声，阈值电压偏低造成的数据保持损失，栅致漏电与浮体效应，键合时的套刻，以及通孔对晶体管漏电的影响。[^S442]

层数之所以重要，是因为水平单元占地很长。用假设尺寸举例：长 500 nm、宽 40 nm 的单元占 20,000 nm²，约为 1,000 nm² 平面单元的 20 倍。在不计阶梯焊垫和隔离的情况下，也需要约 20 层才能追平平面密度。因此，16 层演示器件证明了工艺整合可行，尚未证明密度优势。

材料要求同样苛刻。主流做法是用外延交替生长硅层和硅锗层，之后再去除硅锗。imec 与根特大学 2025 年在 300 mm 晶圆上生长了 120 层。[^S241]可靠性是另一项顾虑。佐治亚理工学院的模型预测，堆叠单元将在约 57,000 次和 120,000 次激活时分别通不过行锤击（RowHammer）和列扰动测试，两者都落在正常刷新窗口之内。[^S442]

美光在其第一个与第二个 10 nm 以下节点之间列出 3D1 和 3D2 两代产品，称之为没有日期的并行路线。[^S569]The Elec 报道，三星将在三代 4F² 之后转向 3D DRAM。[^S566]

## 无电容与氧化物沟道方案

去掉电容，也就去掉了最难的模块。2026 年有三种方案出现新证据。

- **浮体单元。** SK 海力士把电荷存储在 4F² 垂直栅晶体管的体区，在 85 °C 下测得 170 秒的数据保持时间。其流程与该公司 1T1C 垂直栅工艺相同，只是省去电容步骤，因此日后可以在同一条产线上作为备选方案。[^S442]会议议程摘要没有给出阵列规模、读取裕量或耐久度。
- **类 NAND 的 3D 单元。** NEO Semiconductor 于 4 月公布 3D X-DRAM 概念验证结果：延迟低于 10 ns，85 °C 下数据保持超过一秒，耐久度超过 10¹⁴ 次循环，在台湾一家研究机构的晶圆厂以 3D NAND 类工艺制作。[^S590]新闻稿没有说明层数、单元类型或良率。下一阶段是实现阵列，商业模式为技术授权。
- **氧化物半导体 2T0C。** imec 的双晶体管单元采用漏电极低的 IGZO 沟道。数据保持时间已从 2020 年的 400 多秒提高到 4.5 小时以上，而且这种材料可以在低温下沉积到逻辑电路上方。[^S591]VLSI 2026 的一篇论文展示了四层堆叠、每单元三个位元的结果。[^S562]

氧化物沟道也用于 1T1C 单元。铠侠在 IEDM 2026 上讲授了氧化物沟道 DRAM 技术（OCTRAM），认为它既可通向 4F²，也可通向 3D DRAM；长鑫存储参与合著了一篇五层氧化物晶体管论文，偏压应力寿命达到十年。[^S442]这种材料的弱点是在偏压下以及接触氢时会发生漂移，因此可靠性是相关文献的主要议题。

这些单元的读取电流较低，工艺也不够成熟，更可能先作为嵌入式存储或缓冲存储出现，而不是取代通用 DRAM。

## 高数值孔径 EUV

高数值孔径 EUV 把数值孔径从 0.33 提高到 0.55，现在需要多次曝光的图形可以一次完成。三星预计它能简化 DRAM 工艺，并称自己将率先在 2028 年前将其用于 DRAM 量产。[^S588]ASML 管理层在 10 月表示，台积电计划 2030 年将其用于量产，可见存储器厂商属于较早的采用者。[^S574]美光把高数值孔径 EUV 安排在 zeta 节点，把新材料安排在其后的 eta 节点。[^S569]

它与单元架构之间的关系常被忽视。横向节距持续缩小时，高数值孔径 EUV 的作用最大，这有利于延续 6F²。4F² 单元可以在一两代内放宽节距，3D DRAM 则放得更宽。因此，在垂直架构上取得成功的厂商，使用的高数值孔径 EUV 层数可能少于按平面路线图推算的数量。美光已向 ASML 锁定本十年末之前的 DUV 和 EUV 供应，并计划在 1δ 增加 EUV 用量，这与其平面路线一致。[^S271]

## 对设备的影响

| 模块 | 键合 6F² | 4F² 垂直晶体管 | 3D DRAM |
|---|---|---|---|
| 光刻 | 单元部分不变 | 节距放宽，对套刻敏感的步骤增多 | 每位元所需关键层减少 |
| 刻蚀 | 增加通孔和减薄步骤 | 高深宽比柱体刻蚀 | 深沟槽和选择性横向凹陷刻蚀 |
| ALD 与原子层刻蚀 | 相近 | 环绕柱体的共形栅极叠层 | 用量最高，用于狭长水平空腔内部 |
| 外延 | 外围源漏。[^S589] | 相同，另有沟道方案 | 厚多层叠层，是新增的大用量步骤 |
| 键合与化学机械抛光（CMP） | 每片器件晶圆键合一次 | 通常一次，另加减薄 | 键合一次，对套刻要求高 |
| 量测 | 键合空洞与套刻 | 埋入式位线与柱体形貌 | 逐层分布、光学手段看不到的缺陷 |

设备厂商已开始为此布局。应用材料 2026 年 6 月推出 DRAM 外延系统。[^S589]ASML 在第三季度出货了规格对应 1d 节点的套刻量测系统。[^S574]SEMI 预计 DRAM 设备支出将从 2026 年的 461 亿美元增至 2028 年的 788 亿美元，但其中大部分用于 1c、1γ 和 1d 级晶圆的产能。[^S280][^S281]出口规定也可能左右竞争格局：美国国会 12 月通过的法案，涵盖对华出口的混合键合机和浸没式 DUV 设备，而长鑫存储与长江存储的 4F² 计划正依赖这两类设备。[^S289]

## 各厂商时间表

```mermaid
timeline
    title DRAM 架构里程碑与目标
    2026 年 : 三星发表 4F² 16Gb 论文与 16 层 3D DRAM 器件
         : 美光放弃 4F²
         : 长鑫存储 4F² 模组目标，未证实
    2027 年 : 长鑫存储与 SK 海力士在 ISSCC 发表芯片
         : 美光 1δ 下半年爬坡
         : 三星 D1d 与键合式 D0A 转入量产线（据报道）
    2028 年 : 三星 4F² 目标（据报道）
         : 三星 DRAM 导入高数值孔径 EUV
    2029-2030 年 : HBM5 放量窗口（分析师）
              : SK 海力士 3D DRAM 路线图窗口
    未定日期 : 美光 1ε 键合、高数值孔径节点、3D1 与 3D2
```

| 时间窗口 | 厂商 | 里程碑 | 来源性质 |
|---|---|---|---|
| 2026 年底 | 长鑫存储 | 首款 4F² 服务器 DDR5 RDIMM | 公司声明；交付未经核实。[^S568] |
| 2027 年 2 月 | 长鑫存储、SK 海力士 | 在 ISSCC 发表垂直栅 DDR5 芯片 | 会议议程。[^S561] |
| 2027 年下半年 | 美光 | 1δ 爬坡，6F²，增加 EUV | 公司指引。[^S271][^S299] |
| 2027 年下半年 | 三星 | D1d（LPDDR）与 D0A（HBM5）转入量产线 | 媒体报道，未经证实。[^S565] |
| 2026 年底或 2027 年起 | 长江存储 | 若通过认证，在 Fab 3 生产 4F² LPDDR5 | 招股书内容，由分析机构和媒体转述。[^S287][^S288] |
| 2028 年 | 三星 | 4F² 的 D0AV；高数值孔径 EUV 用于 DRAM 量产 | 前者为媒体报道，后者为公司声明。[^S565][^S588] |
| 三星首个 4F² 节点之后 | SK 海力士 | 10b 节点的 4F² VG | 媒体报道。[^S566] |
| 2029–2030 年 | 全行业 | 混合键合随 HBM5 全面采用 | Counterpoint 预测。[^S336] |
| 2030 年前后 | SK 海力士 | 3D DRAM | 公司路线图，2025 年。[^S036] |
| 未定日期 | 美光 | 1ε 晶圆键合、zeta 节点高数值孔径 EUV、3D1 与 3D2 | 公司路线图。[^S569] |

## 综合判断

以下是依据上述证据作出的判断，并非厂商预测。

- **最可能的路径。** 到 2029 年，大部分 DRAM 位元仍来自延续的 6F²。外围键合式 DRAM 将通过 HBM5 导入，因为 HBM5 的价格足以支撑第二片晶圆。
- **2028 年前，4F² 在中国以外量产的可能性不大。** 已发表的芯片展示了功能和速度，但都没有报告良率。长鑫存储无法使用 EUV，因此最有动力在良率较低时就提早出货。
- **3D DRAM 在 2030 年前量产的可能性不大。** 从 16 层到真正具备密度优势的产品仍有差距，加上多层外延的成本，意味着还需要数年时间。
- **对供应的影响。** 每条路线在第一代都会增加单位位元所需的晶圆、步骤，或两者都增加。密度提升不应直接换算为位元供应增长，尤其是在 HBM 占用晶圆比例不断上升的情况下。[^S271][^S297]

## 风险

- **键合良率。** 两片晶圆的损失与键合损失会相乘。若综合良率下降约 17%，每片晶圆裸片数增加 20% 的好处就会全部抵消。
- **成本与时机。** 在 TrendForce 的基准情景中，常规 DRAM 合约价从 2028 年第一季度开始下跌，而几种新架构恰好在那时推出。[^S294]市场转弱时，成本最低的合格节点更占优势。
- **可靠性。** 浮体效应、氧化物沟道漂移和新的扰动模式，都需要与实际使用寿命相当的长期数据。
- **名称混乱。** D0A、10a、1ε 等标签在厂商之间无法直接比较；媒体还把只有一层单元的外围键合式 DRAM 称为“3D DRAM”。
- **政策。** 对键合机、浸没式设备或维护服务的限制，可能拖延长鑫存储和长江存储的进度。专利可能影响所有键合式设计。

## 观察清单

- 对长鑫存储 4F² 模组的独立拆解，包括整个阵列是否都采用垂直单元。
- 2027 年 2 月 ISSCC 论文中的良率或数据保持统计。
- 三星是否确认 HBM5 样品采用 D0A。
- 美光 G11 NAND 在 2027 年下半年的键合良率，可作为 1ε 的先行指标。[^S299]
- 层数达到 32 层或以上、外围电路可正常工作的 3D DRAM 阵列。
- 高数值孔径 EUV 首次用于 DRAM 量产流程的时间，以及用在哪一层。
- 客户明确用于 DRAM 的外延、混合键合机和原子层刻蚀设备订单。

相关章节：当前工艺顺序见 [DRAM 工艺流程](../08-manufacturing-process/01-dram-process-flow.md)，键合见[混合键合与先进封装](02-hybrid-bonding-advanced-packaging.md)，会议论文见[学术与产业研究前沿](01-academic-industry-research.md)。

## 来源

[^S036]: SK hynix reveals DRAM development roadmap through 2031, Tom's Hardware, published 2025-11-01, https://www.tomshardware.com/pc-components/dram/sk-hynix-reveals-dram-development-roadmap-through-2031-ddr6-gddr8-lpddr6-and-3d-dram-incoming
[^S241]: Next-generation 3D DRAM approaches reality as scientists achieve 120-layer stack using advanced deposition techniques, Tom's Hardware, published 2025-09, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/next-generation-3d-dram-approaches-reality-as-scientists-achieve-120-layer-stack-using-advanced-deposition-techniques
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S280]: SEMI Forecasts 35.1% Growth in Global Chip Equipment Market This Year, DRAM Tools Up 65%, The Elec, published 2026-12-16, https://www.thelec.net/news/articleView.html?idxno=16486
[^S281]: SEMI raises semiconductor equipment forecast to $279bn, IN Electronics & Design, published 2026-12-10, https://www.inelectronics.co.uk/semi-raises-semiconductor-equipment-forecast-to-279bn/
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S288]: YMTC Files for Landmark IPO After Climbing to No. 3 in Global NAND Race, With DRAM Next, Counterpoint Research, published 2026-10-13, https://counterpointresearch.com/en/insights/ymtc-files-for-landmark-ipo-after-climbing-to-no-3-in-global-nand-race-with-dram-next
[^S289]: The Export Controls Modernization Act Passes Congress, Baker McKenzie, published 2026-12-24, https://sanctionsnews.bakermckenzie.com/the-export-controls-modernization-act-passes-congress-tighter-ai-chip-controls-chip-security-requirements-and-more/
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S299]: Micron's Technology Webinar Routes DRAM Scaling to 3D, Futurum Group, published 2026-10-26, https://futurumgroup.com/insights/micron-accelerates-3d-dram-from-a-fifth-consecutive-node-of-process-leadership/
[^S442]: 2026 IEDM Technical Program (version 3, abstracts for the 12-16 December 2026 conference), IEEE IEDM, published 2026-11, exact day not listed, https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf
[^S561]: ISSCC 2027 Advance Program, IEEE Solid-State Circuits Society, published 2026-12-21, https://submissions.mirasmart.com/ISSCC2027/PDF/ISSCC2027AdvanceProgram.pdf
[^S562]: 2026 IEEE/JSAP Symposium on VLSI Technology and Circuits Technical Program, VLSI Symposium, published 2026-05, exact day not listed, https://archive.vlsisymposium.org/26web/wp-content/uploads/2026/05/VLSI26_Program_Finalv2.pdf
[^S563]: ISSCC 2026 Advance Program, IEEE Solid-State Circuits Society, published 2026-02-12, https://submissions.mirasmart.com/ISSCC2026/PDF/ISSCC2026AdvanceProgram.pdf
[^S564]: Huawei, CXMT Challenge Samsung and SK hynix at ISSCC, The Elec, published 2026-11-25, https://www.thelec.net/news/articleView.html?idxno=15909
[^S565]: Samsung Electronics Finalizes Three-Track Development Strategy for Next-Generation DRAM, The Elec, published 2026-11-17, https://www.thelec.net/news/articleView.html?idxno=15696
[^S566]: Samsung Reportedly Produces Sub-10nm 10a DRAM Working Die Using 4F Square, VCT, Targets 2028 Production, TrendForce News, published 2026-04-24, https://www.trendforce.com/news/2026/04/24/news-samsung-reportedly-produces-sub-10nm-10a-dram-working-die-using-4f-square-and-vct-targets-2028-production/
[^S568]: CXMT president says company's first 4F² DRAM will be a server DDR5 RDIMM due by year-end, Tom's Hardware, published 2026-10-13, https://www.tomshardware.com/pc-components/dram/cxmt-president-says-companys-first-4f2-dram-will-be-a-server-ddr5-rdimm-due-by-year-end-vertical-transistors-cut-each-memory-cells-footprint-by-a-third-on-paper-but-no-speeds-or-capacities-yet
[^S569]: Micron plans to use wafer bonding and High-NA EUV for next-gen DRAM, Tom's Hardware, published 2026-10-26, https://www.tomshardware.com/pc-components/dram/micron-plans-to-use-wafer-bonding-and-high-na-euv-for-next-gen-dram-company-also-developing-vertical-high-bandwidth-memory-and-vertical-edge-inference-memory-integrated-directly-on-top-of-processors
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
[^S574]: ASML Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-14, https://www.fool.com/earnings/call-transcripts/2026/10/14/asml-asml-q3-2026-earnings-call-transcript/
[^S586]: A technology platform for thermally stable DRAM peripheral transistors, imec, accessed 2026-12-29, no stable page publish date listed, https://www.imec-int.com/en/articles/technology-platform-thermally-stable-dram-peripheral-transistors
[^S588]: Samsung Electronics and ASML Expand Strategic Collaboration for Next-Generation Semiconductor Manufacturing, Samsung Global Newsroom, published 2026-09-08, https://news.samsung.com/global/samsung-electronics-and-asml-expand-strategic-collaboration-for-next-generation-semiconductor-manufacturing
[^S589]: Applied Materials Introduces New Systems to Accelerate DRAM and Advanced Packaging for AI Chips, Applied Materials via Yahoo Finance, published 2026-06-25, https://finance.yahoo.com/technology/ai/articles/applied-materials-introduces-systems-accelerate-130000832.html
[^S590]: NEO Semiconductor Demonstrates 3D X-DRAM Proof-of-Concept, Secures Strategic Investment to Advance AI Memory, NEO Semiconductor via PR Newswire, published 2026-04-23, https://www.prnewswire.com/il/news-releases/neo-semiconductor-demonstrates-3d-x-dram-proof-of-concept-secures-strategic-investment-to-advance-ai-memory-302751895.html
[^S591]: Disrupting the DRAM roadmap with capacitor-less IGZO-DRAM technology, imec, accessed 2026-12-29, no stable page publish date listed, https://www.imec-int.com/en/articles/disrupting-dram-roadmap-capacitor-less-igzo-dram-technology
[^S596]: 16Gb DDR5 SDRAM Die Revision D data sheet addendum, Micron Technology (hosted by DigiKey), accessed 2026-12-29, no stable page publish date listed, https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7969/16gb-ddr5-sdram-dierevd.pdf
