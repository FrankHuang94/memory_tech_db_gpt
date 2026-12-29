# AI 数据中心需求：算力建设如何拉动 HBM、DRAM、NAND、CXL 与电力

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../10-macro-drivers/01-ai-datacenter-demand.md)

## 核心要点

- 美国五大买家（亚马逊、Alphabet、Meta、微软、SpaceX）2026 年第三季度资本开支约 2,270 亿美元，全年预计达到 8,030 亿至 8,280 亿美元。五家均表示 2027 年会继续增加支出。[^S301]
- 目前对 2027 年的预测差异很大：彭博行业研究（Bloomberg Intelligence）预计增长约 40%，摩根大通预计 44%，摩根士丹利和 TrendForce 10 月的观点则约为 60%。[^S396][^S395]各公司将在 1 月底至 2 月随业绩公布 2027 年预算，届时可见分晓。
- 出货数量增长是较弱的一环。TrendForce 把 2027 年 AI 服务器出货量增速预测从 10 月的约 36% 下调至 12 月的 28% 至 29%，并预计 2028 年仅约 8%。[^S395][^S296]按此计算，2028 年的新增台数比 2027 年少约 64%（推算值）。
- 存储供应商仍认为供应短缺。美光预计 2027 年高带宽内存（HBM）市场规模将增至三倍，接近 2,000 亿美元，并称 2027 年和 2028 年 DRAM 与 NAND 的预计需求都超过其供应能力。[^S271]
- 融资是最先显现的裂痕。彭博行业研究把 2027 至 2030 年新兴算力云厂商与 AI 数据中心出租方的支出预测从 1.27 万亿美元下调至 7,548 亿美元；Nscale 暂停了西弗吉尼亚州一处园区的建设，该项目与 Anthropic 的一份 450 亿美元合同相关。[^S397]
- 推理如今拉动所有存储层级。英伟达（NVIDIA）的上下文内存平台，一台机架管理约 9,600 TB 闪存，用于保存 HBM 已容纳不下的键值缓存（KV cache）。[^S398]

AI 数据中心需求是本轮存储周期背后的宏观驱动力，因为它把模型规模、推理流量和云厂商竞争转化为实实在在的物料清单。需求的单位是一台机架或一个园区：加速器、HBM、CPU 内存、企业级固态硬盘（eSSD）、网络、冷却、变压器和电力合同作为一个系统整体消耗。规模变化很快。2025 年 1 月，微软计划在其财年内投入约 800 亿美元建设 AI 数据中心；OpenAI 与软银宣布“星际之门”（Stargate）计划，拟在四年内投资 5,000 亿美元。[^S260][^S263]到 2026 年底，微软预计该日历年支出约 1,700 亿美元，亚马逊约 2,200 亿美元。[^S301]

```mermaid
flowchart TD
    Models["推理模型与智能体推理"] --> Compute["GPU / TPU / ASIC 集群"]
    Compute --> HBM["每颗加速器的 HBM 容量与带宽"]
    Compute --> SysDRAM["CPU 内存、SOCAMM<br/>DDR5、CXL 内存"]
    Compute --> Storage["企业级 SSD<br/>键值缓存闪存层、检查点"]
    Compute --> Power["电力、冷却、电网接入"]
    HBM --> Supply["内存配额与多年期合同"]
    SysDRAM --> Supply
    Storage --> Supply
    Finance["债务、租赁、供应商担保"] --> Capex["超大规模云厂商与<br/>新兴算力云厂商资本开支"]
    Policy["出口管制、远程访问规则<br/>州与联邦电力法规"] --> Site["园区选址与通电时间"]
    Power --> Site
    Supply --> Capex
    Site --> Capex
    Capex --> Compute
```

建模时最重要的一点是，AI 资本开支要依次通过多个串联瓶颈。HBM 短缺，加速器就无法出货。机架就绪而变压器或电网接入延误，园区就会延期。贷款方撤出，即使芯片已经下单，园区也会停工。2026 年，多数买家的硬约束是内存和封装。到 2028 年，现有证据指向电力、政策和信贷。

## 2026 年底的资本开支与服务器增长

| 指标 | 2026 年 | 2027 年 | 2028 年 | 来源与日期 |
|---|---|---|---|---|
| 美国五大超大规模云厂商资本开支 | 8,030 亿至 8,280 亿美元 | 均表示会“增加” | 未给出 | 公司指引，2026-10-30 汇总[^S301] |
| 全球九大云服务商（CSP）资本开支 | 9,570 亿美元（+106%） | 超过 1.5 万亿美元（+60%） | 未给出 | TrendForce，2026-10-14[^S395] |
| 超大规模云厂商资本开支，摩根士丹利 | 约 1 万亿美元 | 约 1.6 万亿美元 | 放缓“更为明显” | 2026-12-10[^S396] |
| 超大规模云厂商资本开支增速，其他机构 | 基准年 | 40%（彭博行业研究，含新兴算力云厂商）；44%（摩根大通） | 未给出 | 2026-12[^S396] |
| AI 服务器出货量 | +32.2% | +28% 至 29%（10 月预测接近 +36%） | 约 +8% | TrendForce[^S395][^S296] |
| AI 服务器收入 | 约 4,790 亿美元 | 接近 9,200 亿美元 | 未给出 | TrendForce，2026-10-14[^S395] |
| 全部服务器出货量 | 增长接近 20% | 增长接近 20% | 未给出 | 美光，2026-12-17[^S271] |

从表中可以看出三点。第一，各项资本开支数据涵盖的公司不同，不应混用；TrendForce 的九家包括甲骨文和四家中国企业。第二，收入增速远高于出货数量：TrendForce 10 月的数据显示，2027 年 AI 服务器收入增长超过 90%，而出货量预测仅增长 36%，并把内存列为机架涨价的主要原因之一。[^S395]第三，资本开支的部分增量本身就是涨价和预付款；TrendForce 把 10 月的上调归因于系统价格上涨、零部件报价上涨，以及为锁定供应而支付的预付款。[^S395]

存储在这些支出中所占份额异乎寻常。世界半导体贸易统计组织（WSTS）预计 2026 年存储器销售额为 1.02 万亿美元，增长约 345%，超过美国五大超大规模云厂商 2026 年资本开支的总和。[^S279][^S301]两者口径不同，因为存储器还用于手机、PC 和中国服务器，但这一对比说明增长中有多少来自涨价。如此规模的成本，使买家有充分理由削减配置、推迟采购或锁定价格。

第三季度财报也出现了早期的谨慎迹象。微软下调了日历年展望，因为第三方数据中心容量延迟交付；亚马逊隐含的第四季度支出低于第三季度。[^S301]

## 需求的层次

AI 存储需求始于加速器封装。2024 年 3 月推出的 Blackwell GB200 NVL72，在一台液冷机架中集成了 72 颗 GPU、36 颗 CPU 和 30 TB 高速内存。[^S058]其后继产品 Vera Rubin NVL72 仅 HBM4 就有 20.7 TB，AMD 的 Helios 机架为 31 TB。[^S351][^S385]张量计算核心闲置的代价高昂，因此客户愿意为足够的带宽和容量付费，让加速器保持满载。

下一层是加速器周围的内存。美光 2026 年 3 月的新闻稿把三款产品与 Vera Rubin 绑定：36 GB 12 层堆叠 HBM4、48 GB 至 256 GB 的 SOCAMM2 模组，以及 PCIe Gen6 SSD。[^S159]此后，这种覆盖广度变成了约束。英伟达把 Vera Rubin 模组的 SOCAMM 容量减半，因为它预计 LPDDR5X 供应紧张将持续到 2027 年。[^S382]

HBM 需求呈非线性，因为堆叠数量、每个堆叠的容量和出货数量是相乘关系。一个封装从八个堆叠位增加到十二个，即使负载没有变化，需求也会上升。如今反向情形同样存在：英伟达正考虑在 Rubin Ultra 上采用层数更少的堆叠，多家云服务商也在为自研芯片评估较低的 HBM 容量。[^S382]各加速器的数据见[客户生态章节](../03-hbm-deep-dive/05-hbm-customer-ecosystem.md)。

在收入方面，HBM 仍在加速增长。美光预计，2027 日历年 HBM 行业市场规模将增至三倍，接近 2,000 亿美元。[^S271]TrendForce 估计，HBM 占 DRAM 晶圆投片量的比例 2026 年约为 23%，2027 年为 30%，而贡献的位元约占 13%。[^S297]每把一片晶圆转给 HBM，都会减少传统 DRAM 供应，AI 需求就这样传导到普通服务器和 PC 内存的价格。

## 超大规模云厂商、新兴算力云厂商与预订行为

超大规模云厂商把 AI 基础设施视为战略投入，到 2026 年底，它们的预订已转化为合同。SK 海力士与 14 家客户签订长期协议（LTA），覆盖 2027 年和 2028 年一半以上的产能，期限通常为五年，价格在约定区间内浮动。[^S269]美光有 29 份照付不议协议，按最低价格计算，剩余履约义务约为 1,720 亿美元。[^S300]英伟达自身的供应承诺在一个季度内从 2,790 亿美元增至 3,900 亿美元，主要用于多年期内存采购。[^S394]而就在 2026 年 4 月，同样的行为还只是被描述为客户提前数年预订供应。[^S077]

合同降低了数量风险，但没有消除它，而是把风险转移到买家的资产负债表，并通过供应商支持转移给英伟达。截至 2026 年 10 月季度的 CFO 评论列出：对新兴算力云厂商的承诺最高 320 亿美元，在容量完成融资并验收后生效；土地、电力和厂房外壳担保 35 亿美元；电力与系统信用支持 95 亿美元；以及为俄亥俄州一处由 OpenAI 租用的园区提供最高 1,050 亿美元。[^S394]这些担保尚未发生任何付款。

压力首先体现在新兴算力云厂商身上。它们购买 GPU 后转售算力，并以合同作抵押的债务为采购融资，因此其内存需求取决于信贷条件。

- 彭博行业研究把 2027 至 2030 年新兴算力云厂商和 AI 数据中心出租方的支出预测下调约 5,150 亿美元，理由是融资成本上升和许可审批放缓。[^S397]
- Nscale 暂停西弗吉尼亚州的建设，因为项目融资尚未到位。[^S397]
- CoreWeave 第三季度净利息支出为 8.46 亿美元，约为营业利润的四倍，而其收入积压订单约为 1,325 亿美元。[^S397]
- 贷款方仍在为已出租的容量提供资金。CoreWeave 于 12 月 14 日完成一笔 43 亿美元的投资级贷款，利率为担保隔夜融资利率（SOFR）加 300 个基点，以一份投资级客户合同作支持。[^S397]

存储公司已能看到影响。美光称，出口许可、数据中心监管与融资，以及疲软的消费市场，都影响了其需求展望，近期对 NAND 的影响大于 DRAM。美光还表示，其对 2027 年和 2028 年数据中心 DRAM 的预测仍有上调。[^S271]中国云服务商从第四季度初开始削减服务器 DRAM 需求，释放出的供应大部分被北美买家吸收。[^S294]到目前为止，需求在客户之间转移，总量并未收缩。

## 推理改变产品组合

第一波 AI 基础设施源于训练。如今决定内存组合的是推理，因为活跃会话必须保存状态。TrendForce 引用英伟达数据称，自 2024 年下半年以来，每次查询的平均输出量每年增长逾五倍，达到约 3 万至 4 万个词元（token）。[^S398]

其中的机制是键值缓存。它的大小等于 2 × 层数 × KV 头数 × 每头维度 × 序列长度 × 批大小 × 每个数值的字节数。[^S398]以一个 80 层、8 个 128 维 KV 头、数值为 16 位的示例模型计算，每个词元的上下文约需 328 KB。因此，一个 128K 词元的会话约需 43 GB；一颗 288 GB 的 Rubin GPU，即使完全不留权重空间，也容纳不下七个这样的会话。单个百万词元会话就会超过整颗 GPU 的容量（推算值）。量化缓存、前缀共享和稀疏注意力可以降低这些数值，这也解释了为何缓存效率方面的软件工作与硬件同样受到重视。

```mermaid
flowchart LR
    Token["用户词元 / 智能体步骤"] --> Fast["最快解码：片上 SRAM"]
    Token --> Hot["热状态：HBM"]
    Token --> Warm["温状态：SOCAMM / DDR5 / CXL"]
    Token --> Context["Pod 级键值缓存：闪存上下文层"]
    Token --> Cold["冷状态：eSSD / QLC NAND / 对象存储"]
    Fast --> Metric["每词元延迟与成本"]
    Hot --> Metric
    Warm --> Metric
    Context --> Metric
    Cold --> Metric
    Metric --> Revenue["单机架 AI 收入"]
    Revenue --> Reorder["加速器与内存再采购周期"]
```

溢出部分为其他层级带来需求：

- **闪存。** 英伟达的 CMX 平台每个机架用 64 颗 BlueField-4 数据处理器（DPU）管理约 9,600 TB，作为本地 SSD 与共享存储之间的 Pod 级缓存。[^S398]美光称，2026 年行业数据中心 NAND 位元需求有望接近翻倍，并把键值缓存卸载列为 SSD 需求的长期驱动因素。[^S271]
- **CPU 内存。** TrendForce 预计，智能体负载将使 CPU 与 GPU 的配比从 1:4 或 1:8 变为大致 1:1。[^S398]这会提高服务器 DRAM 和 LPDDR 的搭载量，而无需增加任何加速器。
- **计算快速链接（CXL）与池化内存。** 2026 年 6 月的研究论文 ITME 把 CXL 混合内存与 NVMe SSD 用作共享上下文层，在其实验环境中，吞吐量最多提高 35.7%。[^S246]
- **SRAM。** AWS 于 2026 年 12 月推出基于 SRAM 的解码系统，与基于 HBM、负责预填充的 Trainium3 配合使用。[^S390]它从 HBM 分走了一部分受带宽限制的工作。

技术对比见 [HBF、HBM 与 CXL 比较](../04-hbf-emerging-tech/03-hbf-vs-hbm-vs-cxl.md)。从宏观角度看，推理同时拉动所有层级，并随着规模扩大，把需求从 HBM 扩散到更便宜的位元。

## 电力、政策与容量交付时间

已采购的内存何时产生效益，取决于电力。国际能源署（IEA）2025 年的报告估计，2024 年数据中心用电约 415 TWh，占全球用电的 1.5%，并预计到 2030 年达到约 945 TWh。报告认为，约 20% 的规划项目有延期风险；在发达经济体，输电线路建设需要四至八年，变压器和电缆的等待时间在三年内翻了一番。[^S261]麦肯锡 2024 年的分析预计，到 2030 年容量需求为 171 至 219 GW，并指出 GB200 级机架每台最高需要 120 kW，而当时机架平均为 17 kW。[^S262]

2026 年底，政策又增加了新的限制。

- **电网成本由谁承担。** 2026 年 12 月 3 日签署的《两党美国负担能力与就业法》（Bipartisan American Affordability and Jobs Act）要求联邦能源监管机构向数据中心客户收取既有输电成本加增量输电成本，并在 90 天内提出规则草案。该法禁止电力公司把服务数据中心产生的零售增量成本转嫁给其他客户，并允许各州把数据中心列为单独且条件较差的电价类别。[^S399]该法提高了园区成本，同时为接受可中断供电的负荷提供较便宜的服务。
- **算力可以由谁使用。** 2026 年 11 月有关远程访问的临时最终规则，限制向位于四个东南亚国家和巴西的中国客户出租先进算力；美国政府还表示，可能把限制扩大到美国境内的站点。[^S296]《出口管制现代化法案》（Export Controls Modernization Act）于 12 月 21 日获国会通过，总统在 12 月 27 日表示不会签署，但会让其自动成为法律。截至 12 月 28 日，这一步尚未得到确认。[^S289][^S290]
- **园区在哪里获批。** TrendForce 指出，11 月中期选举后，得克萨斯州、佐治亚州和威斯康星州的政治领导层变动，对 2028 年的部署构成风险。[^S296]

液冷也属于同一范畴。麦肯锡称，直达芯片冷却是 60 至 120 kW 机架的常见选择。[^S262]在站点功率上限固定的情况下，内存每省下一瓦，都可让给计算使用。因此，厂商会标明 HBM 的节电幅度，美光也在其 Vera Rubin 新闻稿中把 HBM4 的能效与 SOCAMM2、液冷 SSD 放在一起介绍。[^S159]

## 2027 至 2028 年放缓情景

| 情景 | 成立条件 | AI 服务器出货量 | 对存储的影响 |
|---|---|---|---|
| 供应受限 | 超大规模云厂商预算增幅接近 +60%；新兴算力云厂商留下的缺口由更大的买家填补[^S396] | 2027 年达到或超过 TrendForce 10 月预测的 36%[^S395] | 按美光预计，2027 至 2028 年 DRAM 比 2026 年更紧张；[^S271]按 SK 海力士预计，需求在 2030 年之前持续高于供应[^S269] |
| 基准 | 资本开支增长 40% 至 44%；出货数量增速按上表所示放缓[^S396] | 2027 年 +28% 至 29%，2028 年约 +8%[^S296] | 传统 DRAM 合约价在 2027 年下半年走平，自 2028 年第一季度起各品类全面下跌；NAND 更早下跌[^S294][^S293] |
| 信贷与政策冲击 | 新兴算力云厂商投资下降或整合；出口规则收紧；服务器厂商削减库存[^S294] | 自 2027 年起放缓[^S294] | 传统 DRAM 合约价从 2027 年第四季度开始下跌，2028 年跌幅扩大[^S294] |

基准情景值得细看，因为 8% 的增长听起来并不严重。若把 2026 年 AI 服务器出货量设为 100，按 TrendForce 的路径，2027 年约为 128.5，2028 年约为 139。年度增量从 28.5 降至约 10（推算值）。在这一出货路径下，若要 AI 存储总位元在 2028 年增长 20%，单台服务器搭载量必须提高约 11%（推算值）。当新平台增加 HBM 堆叠位时，这可以实现；美光确实看到，2028 年的规划中每颗加速器使用更多 HBM4E 堆叠位。[^S271]如果客户为节省成本继续削减堆叠高度、SOCAMM 容量和 DIMM 容量，就更难实现。

新增供应也在同一时段到来。TrendForce 预计 2026 至 2028 年 DRAM 位元强劲增长，新增供应将遇上放缓的服务器增长；它把合约价全面下跌的时点定在 2028 年第一季度。[^S294]因此，供应商与预测机构的分歧集中在 2028 年，主要涉及单系统搭载量和融资。价格分析见[供需周期章节](02-supply-demand-cycle.md)。

## 对市场的影响

第一项影响是产品组合。AI 需求提高了 HBM、大容量服务器 DRAM、低功耗模组和企业级 SSD 的收入占比。这些产品需要先进裸片、硅通孔（TSV）、堆叠、控制器、固件和客户认证，因此在同一周期内，AI 存储可以紧缺，而消费类存储走弱。这种分化在 2026 年底已经显现：基准产品 16Gb DDR5 的现货价在 12 月初至 12 月 22 日之间下跌 16%，而美光 2027 年的 HBM 已经售罄。[^S292][^S271]

第二项是搭载率的杠杆作用。每颗加速器的 HBM 或 CPU 内存稍有变化，影响就可能超过低价值产品出货量的大幅变化。有用的分母是每机架内存和每兆瓦内存，因为站点规模由电力决定。

第三项是变现风险。合同、担保和租约都在终端用户收入得到验证之前签订，而英伟达同时是同一批新兴算力云厂商的供应商、投资方、担保方和未来客户。[^S394]如果模型需求不及预期，最先出现的影响可能是 SSD 订单取消、合约价格下限承压，以及新 HBM 产品认证放缓。NAND 风险最大，因为 TrendForce 已预计其合约价将在 2027 年第一季度下滑。[^S293]

与之抗衡的是需求弹性。更小的模型、量化和更好的调度会减少每词元所需内存，但更便宜的词元可能使用量增长得更快。关键指标包括：已部署加速器数量、每颗加速器的 HBM、每机架 SSD 容量、持续利用率，以及为已出租容量融资的信用利差。

## 关键指标观察表

| 指标 | 重要性 | 当前数值 | 对存储的影响 |
|---|---|---|---|
| 2027 年超大规模云厂商预算 | 检验 40% 与 60% 增速之争 | 预计 2027 年 1 月底至 2 月公布[^S396] | HBM、服务器 DRAM、SSD |
| AI 服务器出货量预测 | 需求中的数量因素 | 2027 年 28% 至 29%，2028 年约 8%[^S296] | 位元需求，未计搭载量变化 |
| 每颗加速器的 HBM 堆叠数与高度 | 把路线图转化为裸片需求 | Rubin Ultra 未定[^S382] | DRAM 晶圆分配 |
| 新兴算力云厂商融资 | 为边际买家提供资金 | 预测下调约 5,150 亿美元[^S397] | 先影响 NAND，再影响服务器 DRAM |
| 英伟达供应承诺 | 主要存储买家对未来需求的判断 | 2026 年 10 月为 3,900 亿美元[^S394] | 多年期 HBM 与 LPDDR 采购量 |
| 电网成本与选址规则 | 决定 2028 年园区进度 | 联邦规则草案应在 12 月 3 日起 90 天内提出[^S399] | 推迟实际出货 |
| 长期协议覆盖率 | 显示价格风险由谁承担 | SK 海力士 2027 至 2028 年产能的 50% 以上[^S269] | 减缓现货疲软的传导 |

进入 2027 年，AI 数据中心需求仍是存储市场的主要支撑，合同也使这一年相对可预测。悬念在 2028 年。结果取决于三点：在出货数量增速放缓时，单系统搭载量能否继续上升；五大买家之外的客户能否继续获得信贷；以及电力接入能有多快。

## 来源

[^S058]: NVIDIA Blackwell Platform Arrives to Power a New Era of Computing, NVIDIA Newsroom, published 2024-03-18, https://nvidianews.nvidia.com/news/nvidia-blackwell-platform-arrives-to-power-a-new-era-of-computing
[^S077]: Samsung and SK hynix warn AI-driven memory shortages could last until 2027 and beyond, Tom's Hardware, published 2026-04-30, https://www.tomshardware.com/tech-industry/artificial-intelligence/samsung-and-sk-hynix-warn-ai-driven-memory-shortages-could-last-until-2027-and-beyond-as-hbm-demand-explodes-customers-already-reserving-supply-years-ahead-while-the-wider-dram-market-begins-to-tighten
[^S159]: Micron in High-Volume Production of HBM4 Designed for NVIDIA Vera Rubin, PCIe Gen6 SSD and SOCAMM2, Micron Investor Relations, published 2026-03-16, https://investors.micron.com/news-releases/news-release-details/micron-high-volume-production-hbm4-designed-nvidia-vera-rubin
[^S246]: ITME: Inference Tiered Memory Expansion with Disaggregated CXL-Hybrid Memories, arXiv, published 2026-06-10, https://arxiv.org/abs/2606.12556
[^S260]: The golden opportunity for American AI, Microsoft On the Issues, published 2025-01-03, https://blogs.microsoft.com/on-the-issues/2025/01/03/the-golden-opportunity-for-american-ai/
[^S261]: Energy and AI, International Energy Agency, published 2025, https://www.iea.org/reports/energy-and-ai/executive-summary
[^S262]: AI data center growth: Meeting the demand, McKinsey & Company, published 2024-10-29, https://www.mckinsey.com/industries/technology-media-and-telecommunications/our-insights/ai-power-expanding-data-center-capacity-to-meet-growing-demand
[^S263]: Announcing The Stargate Project, OpenAI, published 2025-01-21, https://openai.com/index/announcing-the-stargate-project/
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S279]: WSTS lifts its 2027 chip market forecast to $2.6 trillion as memory tops $1 trillion, MLQ.ai, published 2026-12-02, https://mlq.ai/news/wsts-lifts-its-2027-chip-market-forecast-to-26-trillion-as-memory-tops-1-trillion/
[^S289]: The Export Controls Modernization Act Passes Congress, Baker McKenzie, published 2026-12-24, https://sanctionsnews.bakermckenzie.com/the-export-controls-modernization-act-passes-congress-tighter-ai-chip-controls-chip-security-requirements-and-more/
[^S290]: Trump says he won't sign chip export control bill but will let it become law, ABC News, published 2026-12-28, https://abcnews.com/Politics/trump-sign-chip-export-control-bill-become-law/story?id=139199507
[^S292]: Memory Spot Price Update: DRAM Selling Pressure Mounts as DDR5 2Gx8 Prices Slide 16% Since Early December, TrendForce, published 2026-12-23, https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S296]: 2027 AI Server Shipment Growth Forecast Cut to 28–29%, TrendForce, published 2026-12-23, https://www.trendforce.com/presscenter/news/20261223-13370.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S300]: Micron Q1 FY 2027 Earnings: $172B Backlog, Futurum Group, published 2026-12-18, https://futurumgroup.com/insights/micron-q1-fy-2027-contracted-backlog-reaches-172-billion/
[^S301]: AI hyperscalers are expected to finish the year spending $828 billion on capex, Business Insider via Yahoo Finance, published 2026-10-30, https://finance.yahoo.com/technology/ai/articles/ai-hyperscalers-expected-finish-spending-081101595.html
[^S382]: DRAM Supply to Remain Tight in 2027, Prompting NVIDIA to Lower HBM Configurations for Rubin Ultra, TrendForce, published 2026-08-04, https://www.trendforce.com/presscenter/news/20260804-13166.html
[^S351]: NVIDIA's Memory Shake-Up: Rubin Ultra Rethinks 12-Hi HBM4E for 8-Hi HBM4, Rubin GPU Bandwidth Cut 13%, TrendForce News, published 2026-10-27, https://www.trendforce.com/news/2026/10/27/news-nvidias-memory-shake-up-rubin-ultra-rethinks-12-hi-hbm4e-for-8-hi-hbm4-rubin-gpu-bandwidth-cut-13/
[^S385]: AMD Instinct MI400 Series GPUs product page, AMD, no publish date listed, accessed 2026-12-29, https://www.amd.com/en/products/accelerators/instinct/mi400.html
[^S390]: AWS Trainium product page, Amazon Web Services, no publish date listed, accessed 2026-12-29, https://aws.amazon.com/ai/machine-learning/trainium/
[^S394]: CFO Commentary on Third Quarter Fiscal 2027 Results, NVIDIA via 6ix, published 2026-11-17, https://6ix.com/news/nvidia-third-quarter-2027-cfo-commentary
[^S395]: CSP CapEx Projected to Exceed US$1.5 Trillion in 2027, with AI Server Revenue Growing Over 90% YoY, TrendForce, published 2026-10-14, https://www.trendforce.com/presscenter/news/20261014-13269.html
[^S396]: "$1.6 Trillion in Hyperscaler Capex" in 2027 per Morgan Stanley's Mike Gapen (also reports JPMorgan and Bloomberg Intelligence forecasts), TIKR via Yahoo Finance, published 2026-12-12, https://finance.yahoo.com/technology/ai/articles/1-6-trillion-hyperscaler-capex-142122704.html
[^S397]: Neocloud Capex Forecast Cut; CoreWeave's Landlords Feel It First (reports Bloomberg Intelligence forecast and CoreWeave filings), TIKR via Yahoo Finance, published 2026-12-16, https://finance.yahoo.com/markets/stocks/articles/neocloud-capex-forecast-cut-1-191725384.html
[^S398]: Why AI Inference Is Quietly Rewriting the Memory Market, TrendForce, published 2026-07-07, https://www.trendforce.com/insights/ai-inference-drives-memory-demand
[^S399]: Bipartisan American Affordability and Jobs Act of 2026: Key Data Center, Power, and Grid Implications, National Law Review, published 2026-12-08, https://natlawreview.com/article/bipartisan-american-affordability-and-jobs-act-2026-key-data-center-power-and-grid
