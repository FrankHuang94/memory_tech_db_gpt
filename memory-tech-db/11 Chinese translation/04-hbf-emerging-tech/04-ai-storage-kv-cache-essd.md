# AI 存储层：KV cache 卸载、上下文内存存储与企业级 SSD

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../04-hbf-emerging-tech/04-ai-storage-kv-cache-essd.md)

## 核心要点

- 企业级固态硬盘（eSSD）已成为 NAND 业务中最大的部分。2026 年第三季度，前五大品牌销售额为 557 亿美元，单季增长 48%，使该品类约占行业 NAND 营收的 60%。[^S417][^S276]
- 键值缓存（KV cache）卸载是新的需求驱动力。英伟达（NVIDIA）如今把相应平台称为 CMX（原名 ICMS），其参考 pod 支持每颗 GPU 最高 16TB 的闪存上下文，约为一颗 Rubin 加速器所配 288GB HBM4 的 56 倍。[^S413][^S415][^S297]
- 价格周期已经转向。TrendForce 预计 NAND 合约价在 2027 年第一季度下跌 0 至 5%，并从第二季度起全品类下跌，原因是中国云厂商削减的 2027 年 eSSD 订单超过了美国公司增加的订单。[^S419]
- 供应商不认同这一判断。美光预计 2027 至 2028 年 NAND 将与 2026 年一样紧张，铠侠则称其 2027 年产能已售罄。[^S271][^S286]
- 1 亿 IOPS 的 SSD 需要 PCIe 7.0，还必须设法绕开 140 至 180W 的功耗估算。目前公开的最佳 PCIe 6.0 概念验证为 2,700 万 IOPS。[^S416]
- QLC SSD 在机架密度和功耗上胜过机械硬盘，在价格上则不然。近线硬盘大多已按长期协议（LTA）售出，因此供应短缺仍会把部分需求推向 QLC。[^S418][^S421]

过去，AI 存储指的是向 GPU 输送训练数据。推理又增加了第二项任务：在轮次、会话和智能体之间保存模型的工作内存。这项任务介于 DRAM 与传统存储之间，2026 年主要由以新方式组织的普通 eSSD 承担。本章介绍的就是这一层级。处理器旁的堆叠式 NAND 是另一种更晚的产品，见 [01-hbf-overview.md](01-hbf-overview.md)。

## 推理为什么需要存储层

语言模型会为读过的每个词元（token）保存一个键向量和一个值向量。有了这份 KV cache，模型在生成下一个词元时，不必重新计算整段对话。其大小取决于注意力机制的设计。如果每个词元保存 69 KiB，100 万词元的上下文约需 71GB；如果保存 128 KiB，则约需 131GB。[^S406]几个这样的会话就能占满任何一款加速器的高带宽内存（HBM）。

此时，运营商有四种选择：限制上下文长度；在用户返回时重新计算缓存；购买更多 HBM；或者把缓存移到更便宜的层级，需要时再取回。智能体负载强烈倾向于最后一种。智能体在调用工具时会暂停，运行步骤很多，还常常与数千个其他会话共用一段很长的系统提示词，因此同一份缓存值得保留。

供应商的预测给出了很大的数字。闪迪预计，到本十年末，KV cache 将约占 AI 数据中心闪存的三分之一，并估计 2030 年企业级数据中心闪存需求为 1.2 ZB。[^S402][^S427]铠侠展示的 TechInsights 数据显示，闪存总需求将从 2025 年的 997 EB 增至 2028 年的 1,807 EB，其中数据中心从 295 EB 升至 909 EB，推理需求每年增长 86%。[^S422]这些估计来自利益相关方，且作出时间早于 2026 年底的价格转向。

## KV cache 卸载的经济性

采用闪存的理由取决于替代方案的价格。下表采用 TrendForce 的价格，并以 71GB 的上下文计算。

| 上下文存放位置 | 介质价格依据 | 保存 71GB 的成本 |
|---|---|---:|
| HBM4，2026 年 | 每 Gb 2.05 美元，即每 GB 16.4 美元[^S297] | 约 1,160 美元 |
| HBM4，2027 年预测 | 每 Gb 3.00 至 5.50 美元，即每 GB 24 至 44 美元[^S297] | 约 1,700 至 3,100 美元 |
| TLC NAND，晶圆现货（原始容量） | 每 512Gb 9.236 美元，即每 GB 0.14 美元[^S292] | 约 10 美元 |

闪存的数字是按低迷现货价计算的裸片原始成本。成品企业级 SSD 还要加上控制器、DRAM、预留空间、组装和利润，合约价也与现货价不同。即使成本是裸片的数倍，闪存仍比 HBM 便宜一个数量级以上。

价格只是第一道检验。要让卸载划算，还须满足三个条件。缓存必须得到复用，否则写入就是浪费。读回缓存所需的时间和能耗，必须少于重新计算。闪存还必须承受得住这些写入。

第三个条件比厂商资料所暗示的更难满足。一项独立研究分析了四组生产负载轨迹，发现每一组中对闪存层的写入都多于读取，因为经常复用的热缓存留在 DRAM 或 HBM 中，向下流动的是冷的剩余部分。[^S407]这意味着 KV cache 更适合用 TLC，而不是 QLC。这也与闪迪的说法一致：该公司称已与客户就 SLC 闪存展开早期讨论，动机是寿命，不是速度。[^S402]它还使软件的作用十分重要：如果策略能跳过不太可能复用的缓存，就能同时节省磨损和带宽。

已公布的收益大多来自卖方。英伟达宣称，其上下文层级的每秒词元数最高可达传统存储的 5 倍，能效也可达 5 倍。[^S413]闪迪称，使用 SSD 的系统与仅用易失性内存的系统相比，词元吞吐量约为 3 倍，能耗低 75%。[^S402]在本章所用资料中，两者都未经独立复现。

## 英伟达的上下文内存平台

该产品在 2026 年改了名，较早的资料容易造成混淆。英伟达于 2026 年 1 月在 CES 上预览了推理上下文内存存储平台（ICMS 或 ICMSP）。[^S415]3 月，该公司将产品改名为 **CMX**，意为上下文内存存储。CMX 是 **STX** 的首个机架级实现，STX 则是围绕 BlueField-4 处理器存储版本构建的 AI 存储参考架构。[^S413][^S414]英伟达不销售成品设备，而是由合作伙伴制造。

```mermaid
flowchart TB
    G1["G1：GPU HBM<br/>活跃 KV cache"] --> G2["G2：主机 DRAM<br/>暂存与缓冲"]
    G2 --> G3["G3：本地 SSD<br/>温 KV，仅限单节点"]
    G3 --> G35["G3.5：CMX<br/>全 pod 共享的以太网闪存"]
    G35 --> G4["G4：共享对象与文件存储<br/>持久化，毫秒级延迟"]
    BF["BlueField-4 STX<br/>NVMe、加密、KV 读写"] --- G35
    DY["Dynamo + NIXL + DOCA Memos<br/>放置与预先就位"] -. "控制" .-> G2
    DY -. "控制" .-> G35
```

该平台在本地 SSD 与共享存储之间增加了名为 G3.5 的层级。它是通过以太网连接、由整个 pod 共享的闪存，只用于 KV cache。由于缓存可以重新计算，这一层不提供快照、复制等企业存储服务。[^S415]英伟达的 Dynamo 与 NIXL 软件会在解码需要之前，把数据块移回主机内存或 GPU 内存。[^S413]

其规模对 NAND 需求有重要意义。英伟达告诉 Blocks & Files，每颗 BlueField-4 管理 150TB，一个存储机架容纳 64 颗，共 9.6PB；一个由 1,152 颗 Rubin GPU 组成的 pod，每颗 GPU 最高可配 16TB，合计 18.4PB。[^S415]按 16TB 满配计算，100 万颗 GPU 需要 16 EB。按铠侠展示的 TechInsights 趋势，这略高于 2026 年闪存需求的 1%。[^S422]因此，CMX 对 NAND 需求是有意义的增量，但单凭它不足以造成短缺。更广泛的影响来自它周围的本地 SSD、向量存储和生成数据。

英伟达点名的早期采用者包括 CoreWeave、Crusoe、Lambda、Mistral AI、Nebius、甲骨文和 Vultr，存储合作伙伴包括戴尔、DDN、HPE、IBM、NetApp、VAST Data 和 WEKA。合作伙伴的平台原定 2026 年下半年推出。[^S414]截至 12 月下旬，本章所用资料尚未确认规模部署。CMX 也不是唯一路线。Mooncake 式 KV 池等软件可以在标准服务器和 SSD 上运行。[^S407]

## 企业级 SSD 的类别

“AI SSD”如今至少涵盖四类不同产品。

| 类别 | 示例 | 2026 年 12 月已核实状态 | 最佳用途 |
|---|---|---|---|
| PCIe 6.0 TLC | 美光 9650、三星 PM1763、铠侠 CM10 | 美光自 2 月起量产，约 28 GB/s，4K 读取 550 万 IOPS；三星自 7 月起量产，写入最高 21.9 GB/s；铠侠送样中[^S416] | KV cache、检查点、GPU 本地存储 |
| 大容量 QLC | 美光 6600 ION、铠侠 LC9、三星 BM1773、闪迪 256TB、SK 海力士 PS1101 | 美光 245TB 自 5 月起出货；铠侠 245.76TB 已量产；其他仅已发布或未给出日期[^S416][^S422] | 数据湖、向量存储、对象存储 |
| 高 IOPS SLC 型 | 铠侠 GP1 / GP2、SK 海力士 AIN P、美光高 IOPS 类 | GP1 展示 512 字节 1,000 万 IOPS；GP2 标称超过 1,800 万，2027 年底前送样；SK 海力士概念验证达 2,700 万[^S416] | GPU 发起的小块读取、向量搜索 |
| CXL 闪存模组 | 采用 XL-FLASH 的铠侠 XL1 | 正与超大规模云厂商评估[^S412] | 可容忍延迟的内存扩展 |

PCIe 6.0 SSD 是 2026 至 2027 年的放量主力，因为它们可用于现有服务器，也适合 KV cache 高带宽、写入密集的模式。铠侠用 TLC 承载上下文内存，用 SLC 型 XL-FLASH 承担 GPU 内存扩展和向量搜索，用 QLC 存储生成数据。[^S422]

QLC SSD 有明显局限。StorageReview 实测发现，美光 245TB SSD 的读取性能接近同类最高水平，但其标称顺序写入仅为 3.0 GB/s，随机写入为 42,000 IOPS，4K 条件下每日全盘写入次数为 0.075。盘片不再处于全新状态后，检查点写入时间变长。[^S418]重建风险也在上升，因为在速度相同的情况下，容量翻倍的 SSD 需要两倍的重建时间。[^S416]

### Storage-Next 与 1 亿 IOPS 目标

英伟达的 Storage-Next 计划要求 SSD 厂商提供可由 GPU 以 512 字节为单位直接读取、无须 CPU 参与的 SSD。一颗 GPU 运行数千个线程，能够发出的小请求远多于服务器 CPU，因此瓶颈从带宽变为 IOPS。2026 年 11 月，铠侠与英伟达展示了一项概念验证：在 GB200 NVL72 机架中使用 144 块 SSD、约 1.1PB 闪存，通过英伟达 SCADA 软件以 512 字节为单位读取。[^S416]

公开目标是每块 SSD 达到 1 亿 IOPS。按 512 字节计算约为 51 GB/s，超出 PCIe 6.0 x4 链路约 31 GB/s 的上限，因此这一目标依赖 PCIe 7.0。群联的首席技术官估计，在现有 NAND 上把 IOPS 提高到八倍，功耗将达 140 至 180W，他认为这过高。[^S416]已报道的时间也有所松动。2025 年时，目标年份是 2027 年；铠侠 2026 年 11 月的声明没有给出年份，其日期最近的产品是一款 1,800 万 IOPS 的 SSD，将于 2027 年底前送样。SK 海力士 2027 年底的目标则是 2025 年 10 月提出的。[^S416]

### 存储级内存的回归

在 DRAM 紧缺之际，速度快、密度低的 NAND 重新受到关注。有三个信号指向同一方向。铠侠正在开发 SSD 和 CXL 两种形态的 XL-FLASH 产品。[^S422][^S412]闪迪称，客户正在询问 NAND 能在哪些地方取代 DRAM，其中 SLC 因寿命优势受到考虑，但尚未带来销售。[^S402]美光介绍了一类 2,500 万至 1 亿 IOPS 的高 IOPS 产品，未给出日期。[^S416]在 DRAM 紧缺期间，这一经济逻辑成立。SLC 每单元存储的比特数是 QLC 的四分之一，因此，如果 DRAM 价格在 2028 年下跌（TrendForce 视之为基准情景），这一品类将受到考验。[^S294]

## 控制器

NAND 厂商的许多旗舰 SSD 使用自研控制器。在云厂商自行设计 SSD 或 NAND 来自多个供应商的情况下，独立控制器厂商才有市场空间。Tom's Hardware 在 2026 年 12 月统计，拥有 PCIe 6.0 企业级 SSD 控制器的独立供应商共有四家。[^S416]

| 供应商 | PCIe 6.0 产品 | 状态与厂商宣称 |
|---|---|---|
| FADU | Sierra FC6161 | 计划 2026 年下半年交付；最高 28.5 GB/s、690 万 IOPS |
| 美满电子（Marvell） | Bravera SC6 | 预计 2026 年第四季度开始送样；未公布性能数据 |
| 群联 | X3 | 预计 2026 年底前送样；仅在自有 Pascari 参考设计中展示 |
| 慧荣科技 | SM8466 | 已流片，即将送样；预计搭载该控制器的 SSD 在 2027 年底或 2028 年初推出 |

长期供应企业级 SSD 控制器的微芯科技（Microchip）不在这四家之列。[^S416]控制器路线图也在向盘内承担更多工作的方向发展：SK 海力士正在加入小型定制核心来处理常规任务，群联则展示了一款带有神经网络处理器和 64GB 内存的 SSD。[^S416]在中国 SSD 方面，Counterpoint 认为群联、大普微（DapuStor）、慧荣科技、得瑞领新（DERA）和平头哥（T-Head）可能是长江存储（YMTC）的控制器合作伙伴。[^S288]

## 近线硬盘与 QLC

QLC 将取代近线硬盘的说法，需要分三项分别检验。

**密度与功耗有利于 QLC。** 按美光的比较，720 块 245.76TB SSD 使每机架容量达到 176.9PB，同样数量的 44TB 硬盘为 31.7PB；每瓦容量为 8.2TB，硬盘约为 4.4TB。[^S418]

**采购价格有利于 HDD。** 西部数据在 9 月当季以 44 亿美元售出 248 EB，按其全部产品组合计算约为每 TB 18 美元。[^S420]按 12 月现货价，TLC 裸片原始容量约为每 TB 144 美元。[^S292]QLC 每位元成本低于 TLC，但在加上控制器和组装之前，差距仍有数倍。

**供应情况好坏参半。** 希捷称，其近线产品的绝大部分供应已按 LTA 分配至 2028 日历年。[^S421]西部数据称，前七大客户的需求能见度延伸至 2030 至 2031 年，每 TB 价格一年内上涨 28%。[^S420]云厂商如果缺少硬盘，可能会溢价采购 QLC，因为另一种选择就是不保存这些数据。

结论是，替代确实存在，但推动因素是电力、机房空间和供应短缺。如果 NAND 合约价在 2027 年持续下跌而 HDD 价格上涨，替代将加速。如果 HAMR 硬盘按期放量，替代将放缓，西部数据预计在 2027 年上半年实现批量出货。[^S420]

## 供应商、份额与结构

```mermaid
pie showData
    title 2026 年第三季度企业级 SSD 营收，前五大品牌（亿美元）
    "三星" : 192
    "SK 海力士 + Solidigm" : 135
    "美光" : 116
    "铠侠" : 66
    "闪迪" : 48
```

| 供应商 | 2026 年第三季度 eSSD 份额与增长 | NAND 业务中的数据中心占比 | 地位 |
|---|---|---|---|
| 三星 | 接近 32%；环比 +34%[^S417] | 预计 eSSD 占 2026 年 NAND 营收的 60% 以上[^S404] | PCIe 6.0 已放量；计划 2026 年下半年 QLC SSD 出货量增长一倍以上[^S404] |
| SK 海力士 + Solidigm | 22.4%；环比 +56%[^S417] | 2026 年第二季度 SSD 约占 NAND 营收的 70%[^S404] | Solidigm 在超大容量 QLC 领先；375 层 eSSD 预计 2027 年初推出[^S417][^S284] |
| 美光 | 19.3%；环比 +66%[^S417] | 数据中心 SSD 占 NAND 营收的 75% 以上，11 月当季接近 130 亿美元[^S271] | 最早推出 PCIe 6.0；较早退出中国服务器市场[^S416][^S417] |
| 铠侠 | 11%；环比 +42%[^S417] | 数据中心与企业客户占 SSD 与存储营收的 65% 左右[^S286] | 产品覆盖 XL-FLASH 至 245TB QLC[^S416] |
| 闪迪 | 8%；环比 +61%[^S417] | 110 亿美元营收中数据中心为 48 亿美元[^S402] | QLC 正在放量；2027 财年一半位元已签约[^S427] |
| 长江存储 | 未进入前五 | 2024 年服务器营收接近零，预计 2028 年接近 39%[^S288] | 位元出货量第三，营收第五，占 13%；列入美国实体清单[^S302][^S287] |

用三星 2026 年第三季度 NAND 营收除以其份额，可得出行业总额约 1,000 亿美元；五大品牌的 eSSD 份额则意味着 eSSD 市场约为 600 亿美元。[^S276][^S417]上文 60% 的数字即由此得出。

产品结构比产量更重要。美光在 NAND 总体市场的份额低于其 eSSD 份额，长江存储则相反。长江存储的位元出货量同比增长 49.8%，三星为 1.5%。[^S302]如果长江存储恰好在中国云厂商削减订单时通过其认证，国外供应商就会在这一市场受到双重损失。

## 2027 年价格反转

TrendForce 于 2026 年 11 月 19 日改变了判断。它把 2026 年第四季度合约价预测下调为上涨 8% 至 13%，预计 2027 年第一季度下跌 0 至 5%，并预计从第二季度起全品类下跌，年内跌幅逐步扩大。它预计 2027 年位元供应增长 25% 至 30%，快于需求；NAND 资本开支增长 26.7%，达到 299 亿美元。[^S419]现货价先行变化：512Gb TLC 晶圆从 22 美元的高点跌至 12 月 21 日的 9.236 美元，并初步显现筑底迹象。[^S292]

触发因素是中国云需求。TrendForce 提到 GPU 短缺、库存高企和词元价格竞争，并称中国订单的削减幅度超过美国公司的增量。[^S419]它还指出，美国限制在东南亚建设数据中心和租用算力。[^S417]美国商务部工业与安全局（BIS）于 11 月发布了关于远程访问的临时规则，国会此后又通过了范围更广的出口管制法案。[^S289]可用 GPU 减少，与之配套的 SSD 也会减少。

供应商部分认同这一判断。美光称，出口许可、数据中心监管和消费市场疲软对近期 NAND 需求的影响比对 DRAM 更明显，但其对数据中心 NAND 的预测直到 2028 年基本不变。[^S271]闪迪预计，2027 年数据中心位元需求增长约 40%，占市场的比重超过 55%。[^S402]铠侠预计市场位元增长在 20% 出头。[^S286]对照 25% 至 30% 的供应增长，即便按供应商的预测，除非供应低于预期，市场也会趋于宽松。

合约改变了风险由谁承担。闪迪已与八家客户签约，约覆盖 2027 财年位元的一半和 2028 财年位元的三分之二，并附有最低财务担保。[^S427]铠侠称，多年期协议覆盖其 2028 年出货量的一半以上，且远超一半。[^S286]这些合约保护了出货量和部分价格。未签约的产出、模组厂商和消费类 SSD 将首先承受损失，而 2028 至 2029 年的续约情况将表明客户是否仍然看重有保障的供应。

## 观察清单

- **2026 年第四季度与 2027 年第一季度 eSSD 营收。** TrendForce 预计，在第三季度跃升 48% 之后，第四季度将明显放缓。[^S417]
- **TLC 与 QLC eSSD 合约价**，且与消费类 NAND 分开统计。两者走势分化将支持供应商的判断。
- **CMX 出货。** 是否有公开点名的云厂商披露已部署的 PB 数和实测复用率。
- **中国库存。** TrendForce 认为，中国云厂商去库存和海外 GPU 访问规则是主要的摇摆因素。[^S419]
- **长江存储认证**，即在中国超大规模云厂商的认证进展，以及其第三座晶圆厂的爬坡。
- **PCIe 7.0 与高 IOPS 样品。** 首款给出日期、达到或超过 2,500 万 IOPS 并标明功耗的产品。
- **512TB SSD。** 2025 年的报道称，三星和闪迪都计划在 2027 年推出，此后没有更新的日期。[^S416]
- **HDD 每 TB 价格与 HAMR 出货量**，两者决定了 QLC 替代的上限。
- **合约行为。** 是否有客户对长期 NAND 协议重新谈判、推迟或付费退出。

## 总体判断

AI 存储层真实存在，正在出货，并已占 NAND 营收的大部分。但它的增长不再保证价格坚挺，因为供应正在作出反应，而两大采购地区之一已经收缩。就 2027 年而言，更值得问的是：当 NAND 平均价格下跌时，哪些供应商拥有企业级产品结构、控制器实力和合约来守住利润率。美光、三星和 Solidigm 在现有产品和结构上领先。闪迪和铠侠披露的合约覆盖一直延伸到 2028 年。长江存储则是供应方面的主要不确定因素。

铠侠与闪迪合作关系的供应商详情见 [04-kioxia-sandisk-wd-profile.md](../06-competitive-landscape/04-kioxia-sandisk-wd-profile.md)，逐层对比见 [03-hbf-vs-hbm-vs-cxl.md](03-hbf-vs-hbm-vs-cxl.md)。

## 来源

[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S276]: Global Top Five NAND Flash Suppliers' Combined Revenue Rose by 25.2% QoQ in 3Q26, TrendForce, published 2026-12-02, https://www.trendforce.com/presscenter/news/20261202-13336.html
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
[^S286]: Kioxia Holdings FY2026 Q2 results presentation, Kioxia, published 2026-10-30, https://ssl4.eir-parts.net/doc/285A/ir_material_for_fiscal_ym4/216829/00.pdf
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S288]: YMTC Files for Landmark IPO After Climbing to No. 3 in Global NAND Race, With DRAM Next, Counterpoint Research, published 2026-10-13, https://counterpointresearch.com/en/insights/ymtc-files-for-landmark-ipo-after-climbing-to-no-3-in-global-nand-race-with-dram-next
[^S289]: The Export Controls Modernization Act Passes Congress, Baker McKenzie, published 2026-12-24, https://sanctionsnews.bakermckenzie.com/the-export-controls-modernization-act-passes-congress-tighter-ai-chip-controls-chip-security-requirements-and-more/
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S302]: World NAND revenue of the top five listed suppliers rose 25.2% q/q (reproduces Counterpoint bit-shipment and LTA data), Custer Contexo Group, published 2026-12-03, https://custerconsulting.com/world-nand-flash-memory-revenue-of-the-top-five-listed-suppliers-rose-25-2-q-q-to-more-than-us-86-25-billion-in-the-third-quarter-of-2026-with-kioxia-up-40/
[^S402]: SanDisk (SNDK) Q1 2027 Earnings Call Transcript, The Motley Fool, published 2026-10-30, https://www.fool.com/earnings/call-transcripts/2026/10/30/sandisk-sndk-q1-2027-earnings-call-transcript/
[^S404]: NAND's 2026 Playbook: Samsung, SK hynix Chase Upgrades and SSD Mix Over Volume, TrendForce News, published 2026-07-31, https://www.trendforce.com/news/2026/07/31/news-nands-2026-playbook-samsung-sk-hynix-chase-upgrades-and-ssd-mix-over-volume/
[^S406]: A Discrete-Event Simulation Framework for High-Bandwidth Flash, arXiv, published 2026-12-03, https://arxiv.org/abs/2612.04793
[^S407]: HBF Sucks? A Full-Stack Characterization of High-Bandwidth Flash for KV-Centric LLM Serving, arXiv, published 2026-08-12 (v5 2026-12-06), https://arxiv.org/abs/2608.11668
[^S412]: The CXL state of play in 2026, Tom's Hardware, published 2026-12-15, https://www.tomshardware.com/pc-components/dram/the-cxl-state-of-play-in-2026-ddr4-returns-to-servers-no-certified-switches-yet-and-memory-pooling-limited-to-one-confirmed-deployment
[^S413]: Introducing NVIDIA BlueField-4-Powered CMX Context Memory Storage Platform for the Next Frontier of AI, NVIDIA Technical Blog, published 2026-03-16, https://developer.nvidia.com/blog/introducing-nvidia-bluefield-4-powered-inference-context-memory-storage-platform-for-the-next-frontier-of-ai/
[^S414]: NVIDIA Launches BlueField-4 STX Storage Architecture With Broad Industry Adoption, NVIDIA Newsroom, published 2026-03-16, https://nvidianews.nvidia.com/news/nvidia-launches-bluefield-4-stx-storage-architecture-with-broad-industry-adoption
[^S415]: Nvidia's basic context memory extension infrastructure, Blocks & Files, published 2026-01-12, https://www.blocksandfiles.com/2026/01/12/nvidias-basic-context-memory-extension-infrastructure/4090541
[^S416]: Enterprise SSD roadmaps examined: 245TB drives shipping now, 512TB dated for 2027, and the race to 100 million IOPS rests on PCIe 7.0, Tom's Hardware, published 2026-12-04, https://www.tomshardware.com/pc-components/ssds/enterprise-ssd-roadmaps-examined-245tb-drives-shipping-now-512tb-dated-for-2027-and-the-race-to-100-million-iops-rests-on-pcie-7-0
[^S417]: Combined Revenue of the Global Top Five Enterprise SSD Brands Grew by 48.2% QoQ in 3Q26, TrendForce, published 2026-12-07, https://www.trendforce.com/presscenter/news/20261207-13341.html
[^S418]: Micron 6600 ION 245TB SSD Review: A Quarter Petabyte Per Drive Bay, StorageReview, published 2026-06-02, https://www.storagereview.com/review/micron-6600-ion-245tb-ssd-review-a-quarter-petabyte-per-drive-bay
[^S419]: NAND Flash Prices Set to Decline in 2027 as Chinese CSP Order Cuts Outweigh North American Demand Growth, TrendForce, published 2026-11-19, https://www.trendforce.com/presscenter/news/20261119-13314.html
[^S420]: WDC (WDC) Q1 2027 Earnings Call Transcript, The Motley Fool, published 2026-10-22, https://www.fool.com/earnings/call-transcripts/2026/10/22/wdc-wdc-q1-2027-earnings-call-transcript/
[^S421]: Seagate (STX) Q1 2027 Earnings Call Transcript, The Motley Fool, published 2026-10-28, https://www.fool.com/earnings/call-transcripts/2026/10/28/seagate-stx-q1-2027-earnings-call-transcript/
[^S422]: Kioxia Investor Day 2026 presentation with script, Kioxia Holdings, published 2026-06-02, https://www.kioxia-holdings.com/content/dam/kioxia-hd/en-jp/ir/library/event/asset/Kioxia_Investor_Day_2026_en_script.pdf
[^S427]: Sandisk Details Growth Strategy and Long-Term Financial Model at 2026 Investor Day, Sandisk, published 2026-08-13, https://www.sandisk.com/company/newsroom/press-releases/2026/2026-08-13-sandisk-investor-day-2026
