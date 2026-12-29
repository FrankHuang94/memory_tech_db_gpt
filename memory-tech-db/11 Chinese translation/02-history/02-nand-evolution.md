# NAND 演进：从平面到 3D、从 SLC 到 PLC 与层数扩展

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../02-history/02-nand-evolution.md)

## 核心要点

- NAND 在 2010 年代中期之前依靠光刻微缩，此后依靠增加层数。量产产品已从 2013 年的 24 层发展到 SK 海力士的 321 层；据报道，三星约 430 层的 V10 已于 2026 年下半年开始初步生产。[^S018][^S269][^S334]
- 晶圆键合已成为通用架构。长江存储（YMTC）称其 2019 年开始量产；铠侠和闪迪从 BiCS8 起跟进；三星在 V10 中采用；美光计划在 2027 年下半年的 G11 中采用。[^S332][^S333][^S271]
- 长江存储的先发优势已转化为许可收入。三星以及据《日经》报道的 SK 海力士，均已就其 Xtacking（晶栈）技术的部分内容签署交叉许可。[^S332][^S287]
- 从成本角度看，层数竞赛正在放缓。SK 海力士把“400 层级”产品减至 375 层，三星 V10 的产能估计仅为 5,000–10,000 片/月。[^S332][^S284][^S334]
- 平面 NAND 已进入最后阶段：铠侠的最后采购窗口已于 2026 年 9 月 30 日关闭，最后出货将在 2028 年底前完成。[^S006]
- 闪存正在向存储层级的上方移动。首个高带宽闪存（HBF）规范于 2026 年 8 月发布，定义了容量最高 512GB、带宽约 0.4–3.0 TB/s 的堆叠。[^S284]

DRAM 围绕可按字节寻址的接口演进，NAND 则围绕密度、块管理、控制器和垂直制造演进。1980 年代末的平面浮栅阵列，已发展为垂直堆叠、由控制器管理并带有纠错的存储。2025–2026 年，AI 数据中心通过企业级 SSD、大容量 QLC 硬盘和 PCIe 6.0 产品成为主要增长来源。[^S004][^S005][^S006][^S276]

```mermaid
timeline
    title NAND 演进里程碑
    1987 年 : 东芝在 IEDM 上发表 NAND 闪存
    2007 年 : 东芝公布 3D NAND 概念
    2013 年 : 三星实现 24 层 V-NAND 商用
    2017 年 : 东芝推出 64 层 BiCS3
    2019 年 : 长江存储开始量产晶圆键合的 Xtacking NAND
    2020 年 : 128 层级及以上产品普及
    2023 年 : 长江存储出货 232 层 QLC
    2024 年 : 三星开始生产 286 层 V9
    2025 年 : 美光 276 层 G9 SSD，SK 海力士 321 层 QLC，BiCS9 样品
    2026 年上半年 : 321 层 QLC 客户端 SSD 出货
    2026 年下半年 : BiCS10 332 层送样，三星 V10 初步生产，首个 HBF 规范
    2027 年 : 计划推出 SK 海力士 375 层 SSD 与美光 400 层以上 G11
    2028 年 : 铠侠 2D NAND 最后出货
```

## 平面 NAND 与浮栅时代

平面 NAND 把浮栅单元并排布置在晶圆表面。它依靠光刻、更紧的单元间距、更好的隧穿氧化层、更优的编程/擦除算法以及控制器中日益复杂的 ECC 实现微缩。每位元成本因此大幅下降，但到 1x nm 平面时代，几何尺寸已无腾挪空间：相邻单元干扰加剧，每个状态的电子数减少，耐久性裕量收窄，继续横向缩小的成本已不如增加垂直层数划算。

铠侠 2026 年的停产通知清楚地标示出平面时代的终点。Tom's Hardware 于 2026 年 3 月 31 日报道，铠侠将停产 2D NAND 和第三代 BiCS 3D NAND 产品，包括 2009 年起生产的 32 nm SLC、2010 年起生产的 24 nm MLC、2014 年起生产的 15 nm MLC/TLC，以及 2017 年前后推出的 64 层 BiCS3。[^S006]同一报道称，最后采购订单的受理截止到 2026 年 9 月 30 日，最后出货将持续到 2028 年 12 月 31 日。[^S006]订单窗口现已关闭。最后出货完成后，这条被该报道追溯到 1987 年前后东芝的平面产品线将告终结。[^S006]

平面 NAND 的剩余价值在于长尾客户的认证需求。领先 SSD 厂商转向新产品之后，汽车、工业、嵌入式、可移动存储和旧款消费类设计仍会长期使用老闪存。但当 AI 和企业级 SSD 需求把晶圆和工程资源拉向高层数 3D NAND 时，继续生产在经济上就变得困难。这些市场的客户必须在 2028 年之前认证替代品、买足生命周期库存，或转向规模较小的供应商。[^S006]

## 3D NAND 为何胜出

3D NAND 把微缩方向从横向缩小转为垂直堆叠。公开的闪存资料记载，东芝于 2007 年公布 3D NAND，三星于 2013 年实现 24 层 V-NAND 器件商用。[^S018]垂直 NAND 把存储单元垂直堆叠，通常采用电荷陷阱存储，即把电荷保存在氮化硅陷阱层中，而不是完全隔离的导电浮栅中。[^S018]其主要优势在于，单元密度可以依靠层数提高，不必要求每个横向尺寸都以同样速度缩小。

```mermaid
flowchart TB
    Planar["平面 NAND<br/>横向微缩"] --> Limits["干扰、数据保持、耐久性<br/>与光刻成本极限"]
    Limits --> Vertical["3D NAND<br/>垂直层堆叠"]
    Vertical --> Layers["每颗裸片层数更多"]
    Vertical --> CTF["可选电荷陷阱单元"]
    Vertical --> Bonding["阵列与 CMOS 键合（CBA）"]
    Layers --> Density["每位元成本更低，裸片容量更高"]
    Bonding --> Perf["I/O 更快，能效更好，延迟改善"]
```

制造瓶颈随架构而改变。平面 NAND 高度依赖光刻微缩和单元间隔离。3D NAND 依赖大量交替层的沉积、高深宽比沟道孔刻蚀、阶梯接触、单元串架构、沟道填充、阵列均匀性和量测，有时还要把 CMOS 外围逻辑与存储阵列键合。随着层数竞赛加速，NAND 的设备强度因此转向沉积和刻蚀。

3D 转型也改变了失效分析。在平面 NAND 中，行业主要担心横向相邻单元干扰和浮栅中极少的电荷数量。在垂直 NAND 中，问题包括单元串电流分布、垂直沟道均匀性、陷阱分布、层间差异、字线电阻、阶梯接触良率，以及采用阵列与 CMOS 集成时的键合对准。刻蚀轮廓不佳会同时损坏大量垂直单元；键合或外围 CMOS 出现问题，则会使原本高密度的阵列无法使用。因此，层数既是密度指标，也是工艺控制指标。

3D NAND 还改变了“代”的含义。厂商提高密度或性能的途径包括增加层数、增加每单元位数、增加平面（plane）数和并行度、提高 I/O 接口速率、把阵列与 CMOS 分开制造，以及改进控制器和 ECC。铠侠/闪迪的 BiCS9 就是一例。Tom's Hardware 于 2025 年 7 月 27 日报道，BiCS9 采用 CMOS 直接键合阵列（CBA）技术，可以把 112 层 BiCS5 或 218 层 BiCS8 等成熟单元结构与新型 I/O 接口组合，Toggle DDR 6.0 速率达到 3.6 Gb/s，在受控测试条件下峰值为 4.8 Gb/s。[^S005]同一报道称，与此前的 512Gb TLC 设计相比，其写入性能提高 61%，读取速度提高 12%，写入/读取能效分别改善 36%/27%。[^S005]

## 从 SLC 到 PLC：密度与裕量的取舍

NAND 提高位元密度，既靠增加层数，也靠在每个单元中存储更多位。命名阶梯为 SLC、MLC、TLC、QLC 和 PLC，每单元分别存储一、二、三、四、五位。[^S045]其物理取舍简单而严苛：每增加一位，需要区分的电压状态数就翻倍。SLC 需要 2 个状态，MLC 需要 4 个，TLC 需要 8 个，QLC 需要 16 个，PLC 则需要 32 个。状态越多，电压裕量越窄，编程精度、读重试算法、数据保持管理和 ECC 就越困难。

| 单元类型 | 每单元位数 | 电压状态数 | 典型战略定位 | 核心取舍 |
|---|---:|---:|---|---|
| SLC | 1 | 2 | 低延迟、高耐久性、缓存、特种 SSD | 每位元成本最高 |
| MLC | 2 | 4 | 较早的企业级/客户端 SSD | 密度高于 SLC，裕量低于 SLC |
| TLC | 3 | 8 | 主流客户端与企业级 SSD 的基础 | 密度、耐久性和成本均衡 |
| QLC | 4 | 16 | 大容量 SSD、以读取为主的数据中心存储 | 写入耐久性较低，裕量较窄 |
| PLC | 5 | 32 | 开发阶段的密度路径 | 裕量极窄，控制器负担重 |

这种取舍使高位数单元只适合特定负载。如果控制器有足够的预留空间、磨损均衡、ECC、缓存和热管理，QLC 非常适合以读取为主的大容量存储。SLC 虽然每位元成本高，在低延迟或高耐久性的细分场景中仍有价值。铠侠 2025 年的 AI SSD 工作就指向这一方向：Tom's Hardware 于 2025 年 6 月 7 日报道，铠侠计划推出采用 SLC XL-Flash 的 SSD，目标为 512 字节随机访问超过 1,000 万 IOPS，读取延迟 3–5 微秒，而文中给出的传统 3D NAND SSD 延迟为 40–100 微秒。[^S044]

PLC 尚未量产。2025 年 6 月，铠侠披露了 2Tb、332 层的 BiCS10 裸片和更大容量的 SSD，均不采用 PLC；其双轴策略是同时推进层数扩展和 CBA 带来的性能提升。[^S043]首批 BiCS10 样品于 2026 年 7 月出货，是面向企业级 SSD 的 1Tb TLC 产品，证明层数和键合先于每单元第五位落地。[^S333]

SLC 到 PLC 的阶梯也说明，SSD 的产品标签可能产生误导。“QLC SSD”可以用 SLC 缓存应对突发写入；企业级 TLC SSD 可以预留大量空间；控制器也可以牺牲可用容量来换取耐久性、更低的写放大或更稳定的延迟。同一颗 QLC 裸片，用在以读取为主的超大规模云硬盘中可以接受，用在写入繁重的工作站硬盘中则可能令人失望。单元决定裕量，控制器和工作负载决定裕量是否够用。

## 层数增长与厂商策略

层数便于比较，因此成为最受关注的指标。但供应商在裸片容量、每单元位数、I/O 速率、平面数、键合方式、耐久性目标和控制器架构上也各不相同，层数的计算方法也不一致，因此下表把量产产品与已公布产品分开列出。

| 供应商 | 2026 年底领先量产节点 | 下一节点 | 架构 |
|---|---|---|---|
| 三星 | V9，286 层[^S287] | V10，约 430 层；据报道 2026 年下半年初步生产，估计 5,000–10,000 片/月[^S334] | V10 是三星首个采用晶圆对晶圆混合键合的节点[^S334] |
| SK 海力士 / Solidigm | 321 层，2026 年第四季度占韩国本土 NAND 产能一半以上[^S269] | V10，375 层；企业级 SSD 计划 2027 年初量产[^S284] | 外围电路位于单元下方[^S332] |
| 铠侠 / 闪迪 | BiCS8，218 层[^S005] | BiCS10，332 层；2026 年 7 月起送样[^S333] | 从 BiCS8 起采用 CMOS 键合阵列[^S333] |
| 美光 | G9，276 层，占 NAND 位元一半以上[^S271] | G11，400 层以上，2027 年下半年爬坡[^S271] | 从 G11 起采用晶圆对晶圆键合[^S271] |
| 长江存储 | 以 160 层和 232 层为主[^S287] | Xtacking 4.0，294 层栅极，其中 267 层有效，已用于 1Tb TLC 和 2Tb QLC 出货[^S287] | 2019 年起采用 Xtacking 晶圆键合[^S332] |

美光的 G9 代表层数竞赛中的高性能方向。Tom's Hardware 于 2025 年 7 月 30 日报道，美光 9650 SSD 采用第九代 276 层 3D TLC NAND，NAND 接口 3.6 GT/s，主机接口为 PCIe 6.0 x4，顺序读取最高 28,000 MB/s，顺序写入最高 14,000 MB/s，随机读取最高 550 万 IOPS。[^S004]同一报道称，美光大容量 SSD 6600 ION 采用 276 层 G9 3D QLC NAND，初期容量为 30.72 TB、61.44 TB 和 122.88 TB，245 TB 版本定于 2026 年上半年推出。[^S004]这一代现已成为美光的主流产品：在截至 2026 年 12 月 3 日的季度，它占 NAND 位元出货量一半以上，占数据中心 NAND 位元近三分之二。后继产品 G11 计划超过 400 层，位元密度约为 G9 的两倍。[^S271]

SK 海力士的 321 层 V9Q 代表密度方向。Tom's Hardware 于 2025 年 8 月 25 日报道，SK 海力士已开始量产 321 层、2Tb 3D QLC NAND 器件，I/O 接口为 3,200 MT/s，具有六个平面。[^S042]报道称，与 2023 年的 V7Q 器件相比，其写入性能提高 56%，读取性能提高 18%，写入操作能效改善 23%。[^S042]同一文章称，SK 海力士计划先把该器件用于客户端 SSD；包括一款 244 TB 设计在内的企业级 SSD，则将采用 32DP 封装，即一个封装内含 32 颗 2Tb 器件。[^S042]321 层 QLC 客户端 SSD 已于 2026 年 4 月开始供货。[^S148]SK 海力士预计，2026 年第四季度 321 层产品将占其韩国本土 NAND 产能一半以上。公司在 2026 年 8 月的 FMS 上发布 375 层第十代产品，宣称每瓦性能是上一代的 2.5 倍。[^S269][^S284]

三星在层数和工艺变革上走得更远。V10 分三次堆叠约 430 层，并把单元阵列与单独制造的 CMOS 晶圆键合，因为在已完成的电路上方堆叠 400 层以上会产生破坏性应力。三星宣称其存储密度比 V9 高约 58%。[^S332][^S334]韩国媒体报道称，V10 已于 2026 年下半年初步生产，但良率和成本难度较大，初期可能仅限于高端产品。[^S334]三星尚未公布出货量数据，因此 V10 应按早期爬坡阶段建模。

铠侠和闪迪两条产品线并行。BiCS9 把成熟单元结构与新 CMOS 配对，以较低投资提高性能。[^S005][^S333]BiCS10 把层数提高到 332 层，位元密度比 BiCS8 提高 59%，接口速率 4.8 Gb/s，写入和读取能效分别改善 18% 和 30%。铠侠于 2026 年 7 月 3 日开始送样，产品来自北上工厂 Fab2。[^S333]由于 NAND 合约价预计从 2027 年初开始下跌，BiCS10 的爬坡时点十分重要：如此大的密度提升会降低每位元成本，也会给趋弱的市场增加供应。[^S293]

长江存储已从国产替代者转变为技术输出方。TechInsights 于 2023 年 10 月报告称，尽管获取美国芯片制造设备受限，长江存储已出货 232 层 3D QLC NAND，密度为 19.8 Gbit/mm²。[^S046]其 Xtacking 4.0 裸片有 294 层栅极，其中 267 层为有效字线，不过出货仍以 160 层和 232 层产品为主。[^S287]2026 年第三季度，其 NAND 位元出货量居第三位，同比增长 49.8%。[^S302]三星于 2025 年 2 月取得其键合专利许可；《日经》2026 年 11 月报道，SK 海力士也已达成交叉许可，原因是在键合阵列晶圆与 CMOS 晶圆时，很难绕开长江存储的专利。[^S287][^S332]

下图按层数排列主要代际，并标注 2026 年底的状态。

```mermaid
flowchart LR
    L24["24 层 V-NAND<br/>三星 2013 年"] --> L64["64 层级<br/>2017 年"]
    L64 --> L176["176 层级<br/>约 2020 至 2021 年"]
    L176 --> L232["218 至 238 层级<br/>铠侠、长江存储、SK 海力士"]
    L232 --> L276["276 层美光 G9<br/>286 层三星 V9"]
    L276 --> L321["321 层 SK 海力士 V9<br/>2025 至 2026 年量产"]
    L321 --> L332["332 层铠侠 BiCS10<br/>2026 年 7 月送样"]
    L332 --> L375["375 层 SK 海力士 V10<br/>计划 2027 年初"]
    L375 --> L430["约 430 层三星 V10<br/>2026 年下半年初步产出"]
    L430 --> G11["400 层以上美光 G11<br/>计划 2027 年下半年"]
```

## 控制器、ECC 与 SSD 产品边界

NAND 裸片的演进离不开 SSD 控制器。原始 NAND 是按页编程、按块擦除且容易出错的介质。闪存转换层把逻辑块地址重新映射到物理页，对各块进行磨损均衡，管理垃圾回收，纠正错误，跟踪坏块，并调度读重试操作。基础知识章节已提到，2024 年 arXiv 上的 AERO 论文使用 160 颗真实 3D NAND 芯片，根据观测到的失效位数调整擦除时间，报告称 SSD 寿命提高 43%。[^S012]随着 NAND 微缩，更多负担转移到控制器策略上。

```mermaid
flowchart TB
    Host["主机写入"] --> FTL["闪存转换层"]
    FTL --> Cache["SLC 缓存/写缓冲"]
    Cache --> Program["页编程"]
    Program --> ECC["ECC 与读重试元数据"]
    ECC --> GC["垃圾回收"]
    GC --> Erase["块擦除"]
    Erase --> Wear["磨损均衡与坏块池"]
    Wear --> FTL
```

随着每单元位数和层数增加，产品价值中有更多部分来自裸片之外。美光 9650 把 276 层 TLC 与自研控制器、固件、散热设计和 PCIe 6.0 集成在一起，面向 AI 服务器数据通路。[^S004]大容量 QLC 硬盘要获得溢价，控制器必须把写放大、耐久性和尾延迟控制在客户可接受的范围内。

企业买家付费购买的是经过认证的容量、可预测的延迟、耐久性、功耗、可维护性和固件表现。消费者购买的是容量和跑分性能，直到短缺涨价改变需求弹性。嵌入式买家看重的是生命周期保障。因此，同一代 NAND 在客户端 SSD、企业级 SSD、UFS 封装和特种存储中的回报各不相同。长江存储体现了这种差距：2026 年第三季度其位元排名第三，收入却只排第五，部分原因是控制器技术制约了企业级 SSD 的放量。[^S302]

主机接口不断提速，产品边界也随之移动。PCIe 5.0 SSD 使 14 GB/s 级顺序性能在高端市场普及；美光 2025 年发布的 PCIe 6.0 产品 9650 把企业级读取性能上限推高到 28 GB/s。[^S004]主机带宽提高到这一水平后，控制器必须在众多 NAND 通道和裸片之间实现并行，同时把功耗和发热控制在外形规格允许的范围内。NAND 裸片 I/O 速率、平面数、控制器 ASIC 设计、重定时器、交换芯片和散热，都成为同一产品方案需要权衡的因素。

## 制造强度与半导体设备需求

3D NAND 最能体现存储密度如何转化为设备强度。每一代都要求堆叠更高、保持层间均匀、刻蚀更深的垂直沟道，并在不再是简单二维图形的结构中检测缺陷。仅阶梯接触模块就可能成为良率和工艺控制的重大难题，因为每一层都需要电气连接。键合阵列方案又增加了一层集成难度：阵列晶圆和 CMOS 晶圆可以分别优化，但键合对准和键合后良率变得十分关键。SK 海力士把一度称为“400 层级”的节点定为 375 层，说明工艺难度如今会多快地抵消密度收益。[^S332][^S284]

因此，对半导体设备厂商而言，NAND 路线图带动沉积、刻蚀、清洗、量测、检测、键合、测试和先进封装需求。高深宽比刻蚀尤其具有战略意义，因为一个垂直孔可能要穿过数百对薄膜。层数从 176 层增至 321 层并超过 400 层，刻蚀精度、选择比、轮廓控制和腔体生产率的价值也随之上升。[^S004][^S005][^S042][^S043]因此，NAND 下行会严重冲击设备订单，层数迁移则会使订单恢复。SEMI 预计 2026 年 NAND 设备销售额为 166 亿美元，增长 56.3%，2027 年再增长 20.2%，尽管 TrendForce 预计届时 NAND 合约价将处于下跌之中。[^S280][^S293]

从制造角度还可以看出，铠侠的 BiCS9 过渡策略在经济上是合理的。过渡代际沿用成熟的 112 层或 218 层结构，配以更新的 CBA 和 I/O，可以改善性能和成本，又不必承担立即跳到最高层数的全部良率风险。[^S005]最赚钱的堆叠往往是良率、键合、测试和认证最快达标的产品，不一定是层数最高的产品。

## 从存储到近内存闪存

AI 系统也在通过两条不同路径把闪存拉近计算芯片。第一条路径是扩展 SSD。铠侠 2025 年 8 月的高带宽闪存模组原型据报道容量为 5 TB，通过 PCIe 6.0 提供 64 GB/s 带宽，显示了这一方向：把 NAND 与本地控制器和高速链路封装在一起，可以在更靠近加速器的位置提供流式数据集，尽管延迟仍远高于 HBM 或 DRAM。[^S047]该模组功耗低于 40 W，16 个模组理论上可达 80 TB 容量和超过 1 TB/s 的带宽。[^S047]

第二条路径是像 HBM 一样堆叠 NAND 裸片。SK 海力士和闪迪于 2026 年 8 月 4 日通过开放计算项目（OCP）发布了首个 HBF 规范，涵盖容量最高 512GB 的 8 层和 16 层堆叠，带宽分约 0.4 至 3.0 TB/s 三个等级，采用 UCIe 接口，联盟成员包括 Google 和 Tenstorrent。[^S284]两种方案在媒体报道中名称相同，接口和封装却不同。截至 2026 年 12 月下旬，尚未确认有 HBF 产品量产。

NAND 的读取延迟仍为微秒级，写入和擦除依然缓慢且不对称，因此闪存无法取代 HBM。它适合以读取为主的数据，例如模型权重、检索索引和已存储的键值缓存（KV cache）。这类需求已体现在企业级 SSD 上：键值缓存和向量数据库负载推动了 2026 年第三季度的增长。[^S276]

## 投资要点

NAND 演进有三条相互重叠的主线。第一条是架构：平面浮栅 NAND 让位于垂直 3D NAND，后者如今正让位于阵列与 CMOS 键合的晶圆。[^S006][^S332]第二条是密度：从 SLC、MLC、TLC 到 QLC，以及最终对 PLC 的探索，每单元容量不断提高，电压裕量随之收窄，控制器负担随之加重。[^S045]第三条是系统：产品从原始闪存和简单 SSD，走向 PCIe 6.0 硬盘、245 TB 级 QLC SSD、低延迟 SLC 器件和高带宽闪存。[^S004][^S044][^S284]

在设备方面，DRAM 演进拉动光刻、电容和封装设备，NAND 演进拉动沉积、高深宽比刻蚀、晶圆键合、量测和测试设备。晶圆键合如今是共同的环节：长江存储和铠侠已投入生产，三星处于早期生产阶段，美光已列入计划。对投资者来说，2026 年底的矛盾在于，技术路线图要求大规模投入，价格前景却已转向。TrendForce 预计 2027 年 NAND 位元供应增长 25–30%，合约价则从第二季度起全面下行。[^S293]

## 来源

[^S004]: Micron's industry-first PCIe 6.0 SSD promises sequential reads up to 28,000 MB/s, Tom's Hardware, published 2025-07-30, https://www.tomshardware.com/pc-components/ssds/microns-industry-first-pci-6-0-ssd-promises-sequential-reads-up-to-28-000-mb-s-245-tb-ssd-also-coming-for-those-who-need-capacity-more-than-cutting-edge-speed
[^S005]: Kioxia and SanDisk start shipping BiCS9 3D NAND samples, Tom's Hardware, published 2025-07-27, https://www.tomshardware.com/pc-components/storage/kioxia-and-sandisk-start-shipping-bics9-3d-nand-samples-hybrid-design-combining-112-layer-bics5-with-modern-cba-and-ddr6-0-interface-for-higher-performance-and-cost-efficiency
[^S006]: Kioxia discontinues 2D NAND products, Tom's Hardware, published 2026-03-31, https://www.tomshardware.com/pc-components/ssds/kioxia-discontinues-2d-nand-products-last-shipments-to-be-made-in-2028-1980s-planar-nand-memory-reaches-end-of-life
[^S012]: AERO: Adaptive Erase Operation for Improving Lifetime and Performance of Modern NAND Flash-Based SSDs, arXiv, published 2024-04-16, https://arxiv.org/abs/2404.10355
[^S018]: Flash memory overview, Wikipedia, crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/Flash_memory
[^S042]: SK hynix announces mass production of its 2Tb 3D QLC NAND, Tom's Hardware, published 2025-08-25, https://www.tomshardware.com/pc-components/ssds/sk-hynix-announces-mass-production-of-its-2tb-3d-qlc-nand-cheaper-high-capacity-consumer-drives-and-244tb-enterprise-ssds-incoming
[^S043]: Kioxia confirms its next-gen 332-layer NAND chip is only 2Tb, TechRadar, published 2025-06-14, https://www.techradar.com/pro/kioxia-confirms-its-next-gen-332-layer-nand-chip-is-only-2tb-but-hints-at-more-large-capacity-ssd-without-the-need-for-plc
[^S044]: Kioxia preps XL-Flash SSD that's 3x faster than any SSD available, Tom's Hardware, published 2025-06-07, https://www.tomshardware.com/pc-components/ssds/kioxia-works-with-nvidia-to-prep-xl-flash-ssd-thats-3x-faster-than-any-ssd-available-10-million-iops-drive-has-peer-to-peer-gpu-connectivity-for-ai-servers
[^S045]: Multi-level cell overview, Wikipedia, crawled 2026-04, no stable page publish date listed, https://en.wikipedia.org/wiki/Multi-level_cell
[^S046]: Yangtze Memory Technologies overview, Wikipedia, crawled 2026-03, no stable page publish date listed, https://en.wikipedia.org/wiki/Yangtze_Memory_Technologies
[^S047]: Kioxia's new 5TB, 64 GB/s flash module puts NAND toward the memory bus for AI GPUs, Tom's Hardware, published 2025-08-23, https://www.tomshardware.com/pc-components/gpus/kioxias-new-5tb-64-gb-s-flash-module-puts-nand-toward-the-memory-bus-for-ai-gpus-hbf-prototype-adopts-familiar-ssd-form-factor
[^S148]: SK hynix Begins Supply of 321-layer QLC NAND cSSD, SK hynix Newsroom, published 2026-04-08, https://news.skhynix.com/begin-supply-321-layer-qlc-nand-cssd/
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S276]: Global Top Five NAND Flash Suppliers' Combined Revenue Rose by 25.2% QoQ in 3Q26, TrendForce, published 2026-12-02, https://www.trendforce.com/presscenter/news/20261202-13336.html
[^S280]: SEMI Forecasts 35.1% Growth in Global Chip Equipment Market This Year, DRAM Tools Up 65%, The Elec, published 2026-12-16, https://www.thelec.net/news/articleView.html?idxno=16486
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S302]: World NAND revenue of the top five listed suppliers rose 25.2% q/q (reproduces Counterpoint bit-shipment and LTA data), Custer Contexo Group, published 2026-12-03, https://custerconsulting.com/world-nand-flash-memory-revenue-of-the-top-five-listed-suppliers-rose-25-2-q-q-to-more-than-us-86-25-billion-in-the-third-quarter-of-2026-with-kioxia-up-40/
[^S332]: SK hynix Reportedly Joins Samsung in Licensing YMTC's Xtacking Technology as NAND Race Heats Up, TrendForce News, published 2026-11-25, https://www.trendforce.com/news/2026/11/25/news-sk-hynix-reportedly-joins-samsung-in-licensing-ymtcs-xtacking-technology-as-nand-race-heats-up
[^S333]: Kioxia Commences Sample Shipments of 10th-Generation BiCS FLASH Devices, Kioxia, published 2026-07-03, https://www.kioxia.com/en-jp/about/news/2026/20260703-1.html
[^S334]: Samsung's 430-Layer NAND Could Reach AI Devices First, TechRepublic, published 2026-12-02, https://www.techrepublic.com/article/news-samsung-v10-nand-on-device-ai-apac-south-korea/
