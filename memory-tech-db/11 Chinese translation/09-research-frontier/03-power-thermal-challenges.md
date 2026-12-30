# 功耗与散热挑战

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../09-research-frontier/03-power-thermal-challenges.md)

## 核心要点

- 单位位元能耗在下降，但每个堆叠的功耗仍在上升。韩国科学技术院（KAIST）的一份路线图显示，高带宽内存 HBM4 每个堆叠为 75–80 W，HBM5 约为 100 W。[^S594][^S062]厂商不公布堆叠功耗，因此这些仍是研究机构的估算。
- 与速度增幅相比，HBM4E 宣称的能效改善并不大。SK 海力士称，在单引脚速率超过 16 Gb/s 时，其能效比 HBM4 高 20% 以上；而该公司列出的 HBM4 速率为 8 Gb/s，仅为前者的一半。[^S282][^S336]
- 最热的区域是基底裸片上的裸片间接口。三星的数据显示，从 HBM4E 设计到 HBM5 设计，该处功率密度从 0.5 W/mm² 升至 2.0 W/mm² 以上；两家韩国厂商都为 HBM5 规划了散热结构。[^S336][^S573]
- Vera Rubin NVL72 机柜在最高性能模式下额定功率为 227 kW，在能效模式下为 187 kW，约 96% 的热量由液冷带走。[^S592]据报道，下一代机柜 Kyber 已推迟到 2028 年。[^S593]
- 温度直接决定刷新开销。DDR5 在 85 °C 以上时，刷新频率必须加倍；对未来 3D DRAM 的建模则预测会出现新的干扰极限。[^S442][^S596]
- 在处理器上堆叠内存是目前最大的未解散热难题。imec 必须同时采用多项措施，包括把 GPU 频率减半，才能在仿真中把 HBM 叠放在 GPU 上时的温度从 141.7 °C 降到 70.8 °C。[^S595]

功耗和散热如今已是决定存储器路线图的首要约束。在 AI 系统中，存储器既是热源的一部分，也牵涉供电、封装版图和数据中心冷却回路。HBM 堆叠紧邻千瓦级加速器；CXL 设备通过耗电的链路增加容量；SSD 正进入液冷托盘；先进封装则让温度梯度转化为可靠性和良率风险。[^S061][^S062][^S228]

```mermaid
flowchart TB
    Workload["AI 负载<br/>训练、推理、向量检索"] --> Traffic["内存流量"]
    Traffic --> HBM["HBM 堆叠功耗与 D2D PHY 发热"]
    Traffic --> DDR["DDR/CXL 容量层功耗"]
    Traffic --> SSD["SSD/NAND 功耗与冷却"]
    HBM --> Package["封装温度梯度"]
    DDR --> Rack["机柜功耗与风冷/液冷"]
    SSD --> Rack
    Package --> Throttle["降频、可靠性、设计裕量"]
    Rack --> Throttle
```

功耗和散热改变了“容量”的含义。1 TB 内存如果无法在目标带宽下得到冷却，就无法以该带宽使用；一个堆叠即使标称速率很高，只要会降频，也无法转化为平台吞吐量。

## HBM：热量集中在接口

HBM 的散热问题高度集中。DRAM 裸片和硅通孔（TSV）使整个堆叠发热，但最难处理的热点是 HBM 基底裸片与处理器之间的裸片间（D2D）物理层接口（PHY）。

```mermaid
flowchart LR
    DRAM["DRAM 核心裸片<br/>裸片更薄、氧化物更多"] --> StackHeat["堆叠热量"]
    Base["基底裸片 / PHY"] --> D2D["裸片间 PHY 热点"]
    Logic["GPU / ASIC 逻辑裸片"] --> D2D
    D2D --> Spread["iHBM 导热块 / Heat Path Block / 均热片"]
    StackHeat --> Spread
    Spread --> Cool["冷板、液冷回路"]
```

### 各代功耗

| 代际 | 每个堆叠带宽 | 厂商宣称的能效 | 堆叠功耗估算 |
|---|---|---|---|
| HBM4 | 基础速率下 2 TB/s；2.8 TB/s（美光）至 3.3 TB/s（三星） | 美光：比其 HBM3E 高 20% 以上。三星：高约 40%。SK 海力士：提升 40% 以上[^S038][^S059][^S572] | 75–80 W（KAIST 路线图）[^S594] |
| HBM4E | 16 Gb/s 下最高 4 TB/s（推算） | SK 海力士：比 HBM4 高 20% 以上[^S282] | 未公布 |
| HBM5 | KAIST 路线图约 4 TB/s；三星图表中超过 6 TB/s[^S062][^S573] | 未公布 | 约 100 W（KAIST 路线图）[^S062] |

这些数字背后的算法很简单。带宽为 2 TB/s 时，一个堆叠每秒传输 16 万亿位，因此每 1 pJ/bit 对应 16 W。据此，KAIST 估算的 75 W 约合 4.7 pJ/bit，而 4 TB/s 下的 100 W 约合 3.1 pJ/bit。如果 4 TB/s 的 HBM4E 堆叠维持 HBM4 的隐含单位位元能耗，功耗将约为 150 W；单位位元能耗降低 20% 后，约为 120 W。这些都是粗略估算，但足以说明，单位位元能耗的下降速度必须比以往更快。

美光首款垂直边缘内存的目标是在 2 TB/s 下低于 1 pJ/bit，即数据传输功耗低于 16 W，原因是它与处理器之间的连接很短。[^S569]英伟达（NVIDIA）称，其 NVHBM 基底裸片集成了自有控制器，与标准 HBM4E 相比可使 HBM 功耗降低 15%。[^S298]这一数字尚未得到独立验证。

### 面向 HBM5 的散热结构

SK 海力士的 iHBM 在 PHY 区域嵌入导热而绝缘的散热块，宣称可使热阻降低 30% 以上。[^S061][^S336]其 IEDM 2026 论文给出了相关结果：在 DRAM 裸片旁设置集成冷却元件，仿真中结温降低 20–30%。[^S442]三星的 Heat Path Block 则用独立的导热柱把热量传到均热片。三星称，当它覆盖一半以上的 PHY 时，峰值温度可降低 35% 以上，并已在 HBM4E 上完成验证。[^S062][^S573]两家公司衡量的物理量不同，因此这些百分比不能直接比较。

两种设计预计都不会在 2028 年之前量产。SK 海力士表示，iHBM 需要与客户的处理器协同设计，因此无法加装到已在设计中的产品上。[^S336]混合键合是第二种手段：SK 海力士的数据显示，在 20 层堆叠下，热阻比热压非导电膜（TC-NCF）低约 35%，比批量回流模制底部填充（MR-MUF）低约 25%；三星则称比热压键合低 20% 以上。[^S572][^S335]堆叠越高，问题越严重，因为裸片越薄，散热路径中氧化物所占比例越大。据 SK 海力士估算，在其比较的各代 HBM 之间，热负担增至 2.2 倍。[^S336]

DRAM 本身性能良好但封装散热薄弱的供应商，可能无法通过客户认证；标称速率较低但持续性能更好的供应商反而可能胜出。市场转向 8 层 HBM4E 也有散热上的好处，因为堆叠越矮，散热路径越短。

## 在处理器上堆叠内存

三星的 zHBM 和美光的 vHBM 将取消中介层，把 DRAM 直接放在加速器上。在三星的示例中，四个 zHBM 堆叠搭配一颗 1,200 W 的 GPU，可节省约 100 W 的接口功耗。[^S573]代价是处理器的热量必须穿过内存，或者内存的热量必须穿过处理器。

imec 仿真了在 GPU 上放置四个 12 层堆叠的情形：不采取缓解措施时温度达到 141.7 °C，而同一系统采用 2.5D 形式时为 69.1 °C。合并堆叠、增加导热硅、双面冷却并把 GPU 频率减半后，温度降至 70.8 °C。降频使训练步骤变慢 28%，不过吞吐量密度仍高于 2.5D 基准。[^S595]IEDM 2026 上的高校仿真显示，只有使用金刚石基材料或双面液冷才能取得类似改善。[^S442]美光表示，vHBM 将作为传统 HBM 的补充，并正在为其开发散热结构。[^S569]

## 封装与 EDA 的设计裕量

热量会经过逻辑裸片、HBM 堆叠、中介层、基板、底部填充料、热界面材料、均热片和冷板。3D-ICE 4.0 论文认为，2.5D 和 3D 系统已超出传统紧凑热模型的处理能力，并称其仿真速度更快且精度没有损失。[^S228]2026 年一篇固件协同优化论文基于 90,000 步的推理数据集，对 Foveros Direct、PowerVia、EMIB-T、UCIe 和 HBM5 建模，预测设计裕量可以缩小，但尚待硅片验证。[^S229]

```mermaid
flowchart TB
    Floorplan["芯粒/HBM 版图规划"] --> ThermalModel["热模型"]
    WorkloadTrace["负载轨迹"] --> ThermalModel
    ThermalModel --> Guardband["电压/频率/温度裕量"]
    Guardband --> Perf["释放算力或降频"]
    Guardband --> Reliability["电迁移、数据保持、封装应力"]
    Reliability --> Feedback["设计与固件反馈"]
    Feedback --> Floorplan
```

EDA 和固件如今已直接影响内存性能。模型过于悲观，客户就会过度冷却或降低频率；模型过于乐观，则会导致降频和现场失效。三星的 IEDM 2026 研究说明了更好模型的价值：传统外推法高估了 12 层 HBM 产品分布尾部的老化程度，预测了实际并未发生的失效。[^S442]三星还计划在定制 HBM 的基底裸片中加入温度、电压、工艺和老化传感器。[^S573]

## 机柜功耗与液冷

HBM 功耗在机柜功耗中占有明显份额。Vera Rubin NVL72 每个计算托盘最多搭载 1.15 TB 的 HBM4，相当于每颗 GPU 288 GB，即八个 36 GB 堆叠。[^S592]按 KAIST 估算的每个堆叠 75 W 计算，576 个堆叠约消耗 43 kW，占机柜 227 kW 额定功率的 19%。这是推算值，实际功耗取决于利用率。

| 系统 | 机柜功耗 | 冷却 | 状态 |
|---|---|---|---|
| Vera Rubin NVL72 | 187 kW（MaxQ）至 227 kW（MaxP）[^S592] | 约 96% 液冷，4% 风冷；四个 110 kW 电源架[^S592] | 英伟达首个 HBM4 平台 |
| Kyber NVL144（Rubin Ultra） | 本章未引用现行官方数据 | 默认液冷；每个机柜 144 个封装[^S593] | SemiAnalysis 报道称，因中板制造问题推迟超过 12 个月，至 2028 年[^S593] |

关于 Kyber 的报道对存储器的时间表有影响。同一批 7 月的报道称，英伟达已把 Rubin Ultra 每个封装的计算裸片从四颗改为两颗。[^S593][^S089]TrendForce 预计 2027 年 AI 服务器出货量增长 28–29%，低于此前预测的 36%。[^S296]Rubin Ultra 的最终内存配置尚未公开。

液冷既是机房基础设施的选择，也是提升性能的手段。2025 年一项针对 H100 系统的研究测得，负载下液冷温度为 41–50 °C，风冷为 54–72 °C，液冷性能高出 17%。[^S257]2026 年一篇关于 GB200 冷板的设计论文称，其最高温度比平行流道基准设计低 35 °C 以上。[^S258]冷却结构正与封装热分布图协同设计，而 HBM 的温度上限低于处理器，因此需要单独预留裕量。

```mermaid
flowchart TB
    Grid["市电 / 数据中心供电"] --> PSU["机柜电源架<br/>NVL72 为 4 x 110 kW"]
    PSU --> Board["母排、板级稳压器"]
    Board --> Package["封装基板 / 中介层供电网络"]
    Package --> Logic["GPU / ASIC"]
    Package --> HBM["HBM 堆叠"]
    HBM --> Sensor["遥测：温度、电流、错误"]
    Sensor --> Scheduler["固件/运行时调度器"]
    Scheduler --> HBM
```

电力还必须送达封装。如果供电轨电压跌落迫使频率降低，供电问题就会变成内存带宽问题。三星在 IEDM 2026 上展示了用 DRAM 单元结构制作的片上电容，电容量是传统 MOS 电容的 200 倍以上，用于稳定 3D 堆叠 AI 芯片和 HBM 的供电。[^S442]其 ISSCC 2027 的 HBM4E 则为晶圆级测试增加了电压跌落检测。[^S561]

基础设施可能成为进度最慢的一环。有关美光新加坡扩产的报道称，该厂区可能需要 400 至 500 台电力变压器，远多于普通晶圆厂，而 AI 数据中心也在争夺同类设备。[^S078]

## DRAM 刷新、干扰与温度

DRAM 功耗包括激活、刷新、漏电、终端匹配和接口活动，而温度把这些因素联系在一起。温度升高会使漏电增加，单元保持电荷的时间缩短，需要更频繁地刷新，这又会增加功耗和热量。美光 16Gb DDR5 数据手册规定，在 85 °C 及以下，32 ms 内须执行 8,192 条刷新命令；在 85 °C 至 95 °C 之间，则须在 16 ms 内完成。[^S596]每次刷新都会占住一个存储库，因此温度更高的器件还会损失带宽。

```mermaid
flowchart LR
    Temp["温度升高"] --> Leak["漏电增加 / 数据保持裕量变小"]
    Leak --> Refresh["刷新更频繁或裕量收紧"]
    Refresh --> Power["内存功耗上升"]
    Power --> Temp
    Temp --> Error["干扰与错误风险上升"]
    Error --> RAS["ECC、修复、降频、页面停用"]
```

HBM 使这一循环更加明显，因为堆叠紧邻高温的加速器。三星公布了采用 1c 单元的 12 层 HBM 在 120 °C 下的刷新实测结果，并把这一结果归因于访问晶体管漏电降低。[^S562]SK 海力士的无电容单元则说明温度影响有多大：数据保持时间从 25 °C 下的 8,000 秒降到 85 °C 下的 170 秒。[^S442]

读干扰是第二个问题。2025 年的一项研究发现，三家制造商的 DDR4 和 HBM2 芯片都存在基于列的干扰，并且随制程微缩而加重。[^S237]DRAM 厂商正把防护机制做进器件：三星在 ISSCC 2026 上的 LPDDR6 论文就包含逐行激活计数。[^S563]这类计数器和预防性刷新会占用面积、带宽和功耗，因此干扰也是能耗问题。对于 3D DRAM，佐治亚理工学院的模型预测阈值约为 57,000 次行激活和 120,000 次列激活，并提出一种性能代价低于 1% 的跟踪方案。[^S442]

## CXL 与容量层功耗

计算快速链接（CXL）扩展了内存容量，但也把功耗和延迟转移到链路、交换机、重定时器和控制器上。在 CXL 重负载下，异构内存层会降低本地 DDR 带宽，有一种方案通过限制请求速率来保住 DDR 带宽。[^S245]ITME 论文称，利用负载的可预测性管理跨层数据移动，可以提高吞吐量。[^S246]

```mermaid
flowchart LR
    GPU["GPU / CPU 请求"] --> Local["本地 HBM 或 DDR"]
    GPU --> CXL["CXL 连接的内存"]
    CXL --> LinkPower["链路 + 控制器功耗"]
    CXL --> Tail["更高延迟 / 尾延迟风险"]
    Local --> Contention["带宽争用"]
    LinkPower --> TCO["功耗与 TCO"]
    Tail --> SLO["SLO 达标情况"]
    Contention --> SLO
```

如果数据放置可以预测，键值缓存（KV cache）、嵌入表和不常访问的模型权重或许能够容忍较慢的层级，频繁访问的激活数据则未必。一个模组即使节省了 HBM 容量，如果推高机柜功耗、降低 DDR 带宽或造成尾延迟，仍可能得不偿失。

## NAND、SSD 与存储冷却

AI 存储已使 SSD 进入紧邻 GPU 的高密度机柜。美光的 Vera Rubin 公告包含读取速率为 28 GB/s、面向液冷环境的 PCIe 6.0 SSD。[^S059]如果液冷机柜中的存储仍用风扇散热，运营方就要同时承担两套冷却系统的成本。[^S256]

```mermaid
flowchart TB
    AI["AI 节点"] --> GPUHeat["GPU/HBM 发热"]
    AI --> SSDHeat["SSD/NAND 控制器发热"]
    GPUHeat --> Liquid["液冷回路"]
    SSDHeat --> Air["传统风扇冷却"]
    Air --> Mixed["混合冷却效率低"]
    Liquid --> Unified["统一液冷机柜"]
    Mixed --> TCO["功耗、可靠性、维护负担"]
    Unified --> TCO
```

控制器功耗、DRAM 缓存、PCIe 接口和硬盘密度都有影响。NAND 换代可以在器件层面带来改善：三星称 V10 功耗比 V9 低 25% 以上，铠侠的 BiCS10 则把写入和读取能效分别提高 18% 和 30%。[^S581][^S582]SK 海力士预计，铁电 NAND 可使单位位元能耗再降低 32%，但目前仍属研究阶段。[^S442]

## PIM 与单位词元能耗

存内计算（PIM）既能减少传输每位数据的能耗，也能降低带宽需求。2026 年的 TokenStack 论文研究用于大语言模型（LLM）推理的 HBM-PIM 架构与运行时，认为如果对所有 HBM 层一视同仁，键值缓存服务就会浪费资源。论文提出把高密度容量层与具备 PIM 功能的计算层结合，并以 HBM4 的逻辑裸片作为堆叠内部的控制点。论文称，与 AttAcc 基准相比，词元吞吐量的几何平均值提升至 1.62 倍，满足服务等级目标（SLO）的服务能力提升至 1.70 倍，单位词元能耗降低 30–47%。[^S259]

```mermaid
flowchart LR
    KV["键值缓存流量"] --> Move["把数据搬到 GPU"]
    KV --> PIM["在内存附近处理热数据块"]
    Move --> Energy["数据搬运能耗高"]
    PIM --> LessMove["搬运减少，单位词元能耗降低"]
    LessMove --> Serve["服务能力提高"]
```

PIM 并非没有代价。内存内部或附近的逻辑电路会占用面积、消耗功率，还可能使散热更复杂。三星在 Hot Chips 上的路线图谈到在 HBM 基底裸片中加入处理单元时也指出同样的问题，认为主要挑战是硅面积有限和热密度。[^S573]其 ISSCC 2027 的 LPDDR5X-PIM 器件则采用功耗更低的路线。[^S561]

## 可靠性与机群运营

散热表现也是机群管理问题。同一个 HBM 堆叠在训练、批量推理或多租户混用的场景下，会经历不同的温度变化。运营方需要足够细致的温度、电流、降频、已纠正错误和冷却回路数据，才能区分负载影响与硬件漂移。

```mermaid
flowchart LR
    Telemetry["温度 / 功耗 / 错误遥测"] --> Detect["热点与漂移检测"]
    Detect --> Policy["放置、降频、迁移策略"]
    Policy --> Workload["训练 / 推理负载"]
    Workload --> Telemetry
    Detect --> RMA["失效分析与退货（RMA）反馈"]
```

掌握更好现场数据的厂商，可以更快调整数据保持分档、刷新策略和热模型。运营方希望避免断崖式失效：小幅温度波动应当触发迁移或降频，而不是造成数据损坏或机柜级故障。

## 关键指标关注清单

- **堆叠功耗：** 任何厂商对 HBM4E 和 HBM5 每个堆叠功耗（W）或 pJ/bit 的披露。
- **接口散热：** iHBM 和 Heat Path Block 从模型样件走向明确客户平台的进展，以及用于比较两者的统一指标。
- **堆叠组合：** 8 层产品在 HBM4E 中的占比；它降低了每个堆叠的热阻，但增加了每个封装的 PHY 数量。
- **机柜进度：** Kyber 的官方时间表和机柜功耗，以及 Rubin Ultra 的内存配置。
- **刷新与干扰：** 逐行激活计数在 DDR5、LPDDR6 和 HBM 中的采用情况，以及实测开销。
- **3D 堆叠：** 逻辑芯片上堆叠内存的原型在搭配真实加速器时的实测温度。
- **容量层：** CXL 尾延迟与链路功耗，以及高密度 GPU 机柜中采用液冷的 SSD 占比。

内存效率是一个与整个系统相互耦合的变量。真正受益的供应商，将是那些能在封装温度、机柜功耗和机房条件的限制内，把带宽转化为持续吞吐量的公司。

## 来源

[^S038]: Samsung says it took the leap with HBM4, TechRadar, published 2026-02-13, https://www.techradar.com/pro/samsung-says-it-took-the-leap-with-hbm4-as-it-starts-shipping-faster-ai-memory-built-on-advanced-process-nodes
[^S059]: Micron enters high-volume production of HBM4 for Nvidia Vera Rubin, Tom's Hardware, published 2026-03-16, https://www.tomshardware.com/pc-components/dram/micron-enters-high-volume-production-of-hbm4-for-nvidia-vera-rubin
[^S061]: SK hynix unveils iHBM thermal architecture for future HBM5 accelerators, Tom's Hardware, published 2026-05-26, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-unveils-ihbm-thermal-architecture-that-cools-ai-memory-at-the-source-integrated-cooling-elements-inside-hbm-interface-cut-thermal-resistance-by-30-percent-target-next-gen-hbm5-accelerators-and-dense-ai-data-centers
[^S062]: Samsung shows first HBM5 mockup with Heat Path Block cooling, Tom's Hardware, published 2026-06-03, https://www.tomshardware.com/tech-industry/semiconductors/samsung-shows-first-hbm5-mockup-at-computex-with-heat-path-block-cooling
[^S078]: Micron's $24 billion Singapore fab could need 500 transformers, Tom's Hardware, published 2026-03-25, https://www.tomshardware.com/pc-components/dram/microns-24-billion-singapore-fab-could-need-500-transformers
[^S089]: Nvidia reportedly cancels quad-die Rubin Ultra GPU in favor of dual-GPU design, Tom's Hardware, published 2026-06-30, exact day inferred from relative publication age, https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-reportedly-cancels-quad-die-rubin-ultra-gpu-in-favor-of-dual-gpu-design-report-claims-complex-design-purportedly-scrapped-over-manufacturing-execution-concerns
[^S228]: 3D-ICE 4.0: Accurate and efficient thermal modeling for 2.5D/3D heterogeneous chiplet systems, arXiv, published 2025-12-05, https://arxiv.org/abs/2512.05823
[^S229]: Toward Mitigating Process-Induced Performance Degradation in 3.5D Heterogeneous Packages via Pre-Silicon Firmware Co-Optimization, arXiv, published 2026-06-24, https://arxiv.org/abs/2606.26176
[^S237]: ColumnDisturb: Understanding Column-based Read Disturbance in Real DRAM Chips and Implications for Future Systems, arXiv, published 2025-10-16, https://arxiv.org/abs/2510.14750
[^S245]: Architectural and System Implications of CXL-enabled Tiered Memory, arXiv, published 2025-03-22, https://arxiv.org/abs/2503.17864
[^S246]: ITME: Inference Tiered Memory Expansion with Disaggregated CXL-Hybrid Memories, arXiv, published 2026-06-10, https://arxiv.org/abs/2606.12556
[^S256]: Why liquid-cooled storage is the secret to scalable AI performance, Business Insider, published 2026-05, exact day not captured in accessed search result, https://www.businessinsider.com/sc/why-liquid-cooled-storage-is-secret-to-scalable-ai-performance
[^S257]: Cooling Matters: Benchmarking Large Language Models and Vision-Language Models on Liquid-Cooled Versus Air-Cooled H100 GPU Systems, arXiv, published 2025-07-22, https://arxiv.org/abs/2507.16781
[^S258]: Generative Design for Direct-to-Chip Liquid Cooling for Data Centers, arXiv, published 2026-04-13, https://arxiv.org/abs/2604.10941
[^S259]: TokenStack: A Heterogeneous HBM-PIM Architecture and Runtime for Efficient LLM Inference, arXiv, published 2026-05-07, https://arxiv.org/abs/2605.05639
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S296]: 2027 AI Server Shipment Growth Forecast Cut to 28–29%, TrendForce, published 2026-12-23, https://www.trendforce.com/presscenter/news/20261223-13370.html
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S442]: 2026 IEDM Technical Program (version 3, abstracts for the 12-16 December 2026 conference), IEEE IEDM, published 2026-11, exact day not listed, https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf
[^S561]: ISSCC 2027 Advance Program, IEEE Solid-State Circuits Society, published 2026-12-21, https://submissions.mirasmart.com/ISSCC2027/PDF/ISSCC2027AdvanceProgram.pdf
[^S562]: 2026 IEEE/JSAP Symposium on VLSI Technology and Circuits Technical Program, VLSI Symposium, published 2026-05, exact day not listed, https://archive.vlsisymposium.org/26web/wp-content/uploads/2026/05/VLSI26_Program_Finalv2.pdf
[^S563]: ISSCC 2026 Advance Program, IEEE Solid-State Circuits Society, published 2026-02-12, https://submissions.mirasmart.com/ISSCC2026/PDF/ISSCC2026AdvanceProgram.pdf
[^S569]: Micron plans to use wafer bonding and High-NA EUV for next-gen DRAM, Tom's Hardware, published 2026-10-26, https://www.tomshardware.com/pc-components/dram/micron-plans-to-use-wafer-bonding-and-high-na-euv-for-next-gen-dram-company-also-developing-vertical-high-bandwidth-memory-and-vertical-edge-inference-memory-integrated-directly-on-top-of-processors
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
[^S572]: SK hynix HBM Packaging at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/sk-hynix-hbm-packaging-at-hot-chips-2026/
[^S573]: Samsung Evolving HBM Base Die at Hot Chips 2026, ServeTheHome, published 2026-08-23, https://www.servethehome.com/samsung-evolving-hbm-base-die-at-hot-chips-2026/
[^S581]: V10 BV-NAND: Pushing the Boundaries of AI Storage Beyond 400 Layers, Samsung Semiconductor Tech Blog, published 2026-08-31, https://semiconductor.samsung.com/news-events/tech-blog/fms-2026-3d-nand-innovation-award-v10-bv-nand-pushing-the-boundaries-of-ai-storage-beyond-400-layers/
[^S582]: Kioxia and Sandisk sample shipping 332-layer 3D NAND, Blocks and Files, published 2026-07-03, https://www.blocksandfiles.com/flash/2026/07/03/kioxia-and-sandisk-sample-shipping-332-layer-3d-nand/5266362
[^S592]: Lenovo NVIDIA Vera Rubin NVL72 Product Guide, Lenovo Press, accessed 2026-12-29, no stable page publish date listed, https://lenovopress.lenovo.com/lp2527
[^S593]: Nvidia's Kyber rack for Rubin Ultra reportedly delayed to 2028, Tom's Hardware, published 2026-07-06, https://www.tomshardware.com/pc-components/gpus/nvidias-kyber-rack-for-rubin-ultra-slips-to-2028
[^S594]: AI GPUs will soon need more power than a small country, as HBM memory growth spirals out of control (KAIST roadmap), TechRadar, published 2025-06-19, https://www.techradar.com/pro/ai-gpu-accelerators-with-6tb-hbm-memory-could-appear-by-2035-as-ai-gpu-die-sizes-set-to-shrink-but-theres-far-worse-coming-up
[^S595]: Imec mitigates thermal bottleneck in 3D HBM-on-GPU architectures using a system-technology co-optimization approach, imec, published 2025-12-08, https://www.imec-int.com/en/press/imec-mitigates-thermal-bottleneck-3d-hbm-gpu-architectures-using-system-technology-co
[^S596]: 16Gb DDR5 SDRAM Die Revision D data sheet addendum, Micron Technology (hosted by DigiKey), accessed 2026-12-29, no stable page publish date listed, https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7969/16gb-ddr5-sdram-dierevd.pdf
[^S335]: The current state of Hybrid Bonding in 2026, Tom's Hardware, published 2026-09-02, https://www.tomshardware.com/tech-industry/semiconductors/hybrid-bonding-roadmap-examined
