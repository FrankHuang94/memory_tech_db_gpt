# HBM 客户生态：英伟达、AMD、Google 与定制内存平台

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../03-hbm-deep-dive/05-hbm-customer-ecosystem.md)

## 核心要点

- 高带宽内存（HBM）的新一代产品 HBM4，已用于两家商用加速器厂商的出货系统。英伟达（NVIDIA）的 Rubin 基础设施在截至 2026 年 10 月 25 日的季度开始放量；AMD 的 MI455X 和 Helios 机架在第三季度首次出货并确认收入。[^S394][^S386]
- 9 月 1 日之后，英伟达把 Rubin 公布的每颗 GPU HBM4 带宽从 22 TB/s 下调至 19.2 TB/s，容量维持 288 GB 不变。新目标所需的单引脚速率约为 9.4 Gbps，而非 10.7 Gbps，能够通过认证的 HBM4 因此增多。[^S351]
- Rubin Ultra 尚未公布最终内存规格。基准方案是 12 层堆叠 HBM4E；TrendForce 称，英伟达还在评估 8 层堆叠 HBM4E、12 层堆叠 HBM4 和 8 层堆叠 HBM4，原因在于 HBM 供应。[^S382]
- 英伟达的供应承诺在一个季度内从 2,790 亿美元增至 3,900 亿美元，主要用于多年期内存采购。[^S394]其他加速器买家只能争夺剩余部分。
- 供应商份额的变化因客户而异。三星是 AMD 的 HBM4 主要合作伙伴，在 Google 的份额也在上升；SK 海力士高度依赖英伟达，其 HBM4 价格则略低。TrendForce 预计，三星将在 2027 年以 40% 的份额领跑 HBM 收入。[^S387][^S389][^S295]
- 部分推理负载正在离开 HBM。AWS 于 2026 年 12 月推出基于 SRAM 的解码系统 Trainium3SR；英伟达则在 Rubin 之外销售 Groq LPU 机架。[^S390][^S384]这些系统目前与 HBM 加速器互补，但会限制客户以 HBM 形式购买的解码带宽。

HBM 需求来自加速器平台，它们把带宽转化为模型吞吐量、词元（token）响应时间、训练步速和数据中心收入。因此，客户生态与厂商路线图同样重要。英伟达、AMD、Google 和定制 ASIC 设计者，会在放量出货前数年就确定堆叠数量、每个堆叠的容量、基底裸片要求、散热上限、认证进度和预订方式。2026 年底已公布名称的平台包括 Blackwell Ultra、Rubin、MI350、MI455X、Ironwood 与 TPU 8、Trainium3、Maia 200、MTIA、OpenAI 的 Jalapeño，以及华为昇腾 950。

```mermaid
flowchart LR
    SKH["SK 海力士<br/>占 2026 年第三季度<br/>HBM 收入的 44%"] --> NV["英伟达<br/>Blackwell Ultra、Rubin"]
    SKH --> MS["微软 Maia 200<br/>据报道为独家供应商"]
    SKH --> GG["Google TPU<br/>v7、8t、8i"]
    SS["三星<br/>35%"] --> AMD["AMD<br/>MI350、MI455X"]
    SS --> GG
    SS --> NV
    MU["美光<br/>21%"] --> NV
    MU --> AS["其他 AI ASIC 客户"]
    UN["供应商未披露"] -.-> META["Meta MTIA"]
    UN -.-> AWS["AWS Trainium3"]
    UN -.-> OAI["OpenAI Jalapeño"]
    UN -.-> HW["华为昇腾 950<br/>HiBL、HiZQ"]
```

图中份额为 Counterpoint 对 2026 年第三季度收入的估算。[^S277]实线表示公司公开确认，或下文所引媒体报道提及的供应关系；虚线表示供应商未公开的客户。

## 为何 HBM 周期由客户主导

HBM 周期由客户主导，因为内存配置在加速器封装设计阶段就已确定。服务器可以更换内存条（DIMM），而配有八个 HBM 堆叠的 GPU，或采用半定制基底裸片的定制 ASIC，却无法在发布前夕更换内存。封装布局、中介层布线、内存控制器、散热方案和固件，都以特定的 HBM 行为为前提，因此认证周期很长。

由此形成的预订市场，在 2026 年变得更加正式。4 月，三星和 SK 海力士警告短缺可能延续到 2027 年，客户已提前数年预订供应；6 月，美光称只能满足约 50% 至 66% 的需求。[^S077][^S071]到 12 月，美光 2027 日历年的 HBM 已经售罄，价格和数量均已锁定；SK 海力士已与 14 家客户签订长期协议（LTA），覆盖其 2027 年和 2028 年各类产品一半以上的产能。[^S271][^S269]买家在最终产品发布前就预订稀缺的堆叠，因为缺少 HBM，就意味着昂贵得多的算力平台无法产生收入。

配额分配也有工程因素。如果 HBM 没有通过平台的电气、散热、固件和可靠性认证，仅有采购承诺还不够。[^S059][^S023]Rubin 的例子说明，门槛可以双向移动：供应紧张时，客户可以放宽规格，让更多产品达标。

客户还会在堆叠高度与出货数量之间取舍。TrendForce 指出，在同一代产品内，DRAM 层数决定了每颗 GPU 的容量与可出货 GPU 数量之间的平衡。[^S382]SK 海力士于 2026 年 12 月 27 日量产 8 层堆叠 32 GB HBM4E，给出的理由相同：客户需要更多堆叠、更少层数。[^S282]2025 年的路线图一味追求更高堆叠，这一取向对 2027 年已不再适用。

## 加速器 HBM 配置表

| 加速器 | 2026 年 12 月底状态 | 单封装 HBM | 单封装带宽 | HBM 供应商（依据） |
|---|---|---|---|---|
| 英伟达 Rubin | 自 2026 年 8 月至 10 月的季度起放量[^S394] | 288 GB HBM4，八个 36 GB 堆叠[^S351] | 19.2 TB/s，最初公布为 22 TB/s[^S351] | 三家均通过认证（英伟达 CEO，据媒体报道）[^S023] |
| 英伟达 Rubin Ultra | 2027 年；内存未最终确定[^S382] | 2026 年 3 月公布为 1 TB HBM4E；正在研究较低配置[^S384][^S382] | 未公布 | 据报道三星和 SK 海力士在准备 8 层堆叠 HBM4[^S351] |
| 英伟达 Feynman | 路线图为 2028 年[^S384] | 定制 HBM；容量未公布[^S384] | 未公布 | 未披露 |
| AMD MI350X / MI355X | 已出货 | 288 GB HBM3E[^S090] | 8 TB/s[^S090] | 三星为主（三星声明）[^S387] |
| AMD MI455X | 2026 年第三季度起批量出货[^S386] | 432 GB HBM4，12 个堆叠[^S385] | 峰值 23.3 TB/s[^S385] | 三星为主（谅解备忘录）[^S387] |
| AMD MI500 | 正与客户接洽；TrendForce 预计 2027 年放量[^S386][^S295] | 未公布 | 未公布 | 预计三星受益（TrendForce）[^S295] |
| Google Ironwood（v7） | 已出货 | 192 GB HBM3E[^S095] | 7.37 TB/s[^S095] | 三星与 SK 海力士（媒体）[^S389] |
| Google TPU 8t | 2026 年 4 月发布[^S388] | 216 GB[^S388] | 6.5 TB/s[^S388] | 三星与 SK 海力士，据报道份额接近均分[^S389] |
| Google TPU 8i | 2026 年 4 月发布[^S388] | 288 GB HBM3E[^S388][^S389] | 8.6 TB/s[^S388] | 同上 |
| Google TPU 8i Max | 2026-11-09 发布[^S389] | 据报道为 384 GB，Google 未确认[^S389] | 17.2 TB/s[^S389] | 同上 |
| AWS Trainium3 | 已出货 | 144 GB HBM3E[^S390] | 4.9 TB/s[^S390] | 未披露 |
| AWS Trainium4 | 开发中 | Trainium3 的 2 倍（AWS 宣称）[^S390] | Trainium3 的 5 倍（AWS 宣称）[^S390] | Annapurna Labs 是首个 NVHBM 合作伙伴[^S298] |
| 微软 Maia 200 | 2026 年 1 月发布[^S391] | 216 GB HBM3E[^S391] | 7 TB/s[^S391] | SK 海力士独家供应（韩国媒体）[^S391] |
| Meta MTIA 400 / 450 / 500 | 400 于 2026 年 3 月通过测试；路线图延续至 2027 年[^S392] | 288 / 288 / 384–512 GB[^S392] | 本文未引用数据 | 未披露 |
| OpenAI Jalapeño | 2026 年 8 月芯片已在实验室运行[^S393] | 216 GB HBM4[^S393] | 最高 15.4 TB/s[^S393] | 未披露 |
| 华为昇腾 950PR | 2026 年 3 月随 Atlas 350 加速卡推出[^S287] | 卡上为 112 GB；路线图为 128 GB HiBL 1.0[^S287] | 路线图为 1.6 TB/s[^S287] | 华为未披露[^S287] |
| 华为昇腾 950DT | 定于 2026 年第四季度推出[^S287] | 144 GB HiZQ 2.0[^S287] | 4 TB/s[^S287] | 华为未披露[^S287] |

从机架口径可以算出堆叠的去向。一台 Vera Rubin NVL72 装有 576 个 HBM4 堆叠，共 20.7 TB；一台装有 72 颗 MI455X GPU 的 Helios 机架装有 864 个堆叠，共 31 TB（堆叠数为推算值）。[^S351][^S385]按 TrendForce 估算，HBM4 价格 2026 年为每 Gb 2.05 美元，2027 年为 3.00 至 5.50 美元。据此，一颗 Rubin GPU 的 HBM 成本目前约为 4,700 美元，明年为 6,900 至 12,700 美元；一颗 MI455X 目前约为 7,100 美元，明年为 10,400 至 19,000 美元（推算值，未计入堆叠高度溢价）。[^S297]内存价格如今已是影响加速器利润率的主要变量。

## 英伟达：平台标准的制定者

英伟达是平台标准的制定者，因为它把 HBM 转化为完整系统：GPU、CPU、交换机、数据处理器（DPU）、网卡（NIC）、机架级互连和软件。2024 年 3 月发布 Blackwell 时，英伟达把 GB200 NVL72 描述为一台机架，内含 72 颗 GPU、36 颗 Grace CPU、液冷、NVLink 和 30 TB 高速内存。[^S058]因此，HBM 是按机架采购的。

如今这样的机架就是 Rubin。英伟达公布，截至 2026 年 10 月 25 日的季度数据中心收入为 1,076 亿美元，并称 Rubin 是其放量最快的架构。[^S394]为支撑放量，库存增至 397 亿美元，供应承诺达到 3,900 亿美元，“主要与多年期内存采购有关”。[^S394]另一个值得注意的事实是 9 月的规格变更。存档网页显示，9 月 1 日 Rubin 标称 22 TB/s，NVL72 机架标称 1,580 TB/s；目前的数值为每颗 GPU 19.2 TB/s。三家存储厂商此前公布的 HBM4 速率都足以满足原定目标，因此这一变更看来是出于良率和数量的考虑。[^S351]

从纸面上看，供应商基础相当广泛。2026 年 6 月，黄仁勋确认三星、SK 海力士和美光均已通过 Vera Rubin 的 HBM4 认证。[^S023]美光的 36 GB 12 层堆叠产品已于 3 月进入量产，每个堆叠超过 2.8 TB/s；Counterpoint 称，三星年内大幅扩大了对英伟达的 HBM4 出货。[^S059][^S277]SK 海力士披露，6 月与英伟达建立技术合作关系，其中也包括供应存储半导体；它还告知潜在投资者，有一家客户占其 2025 年收入的 23.9%。[^S273]英伟达不公布配额分配。市面流传的百分比拆分都是分析师估计，应按估计看待。

SK 海力士与英伟达的关系也有代价。TrendForce 称，双方长期合作使 SK 海力士的 HBM4 定价略低于其他供应商，限制了其 2027 年综合价格的涨幅，而三星和美光的报价处于区间高端。[^S295]

Rubin Ultra 是 2027 年 HBM 需求的最大悬念。2026 年 3 月，英伟达展示的版本配有四颗计算芯粒和 1 TB HBM4E，Kyber 机架装有 144 个封装。[^S384]6 月，媒体报道称四裸片设计已被放弃，改为双 GPU 设计。[^S089]8 月 4 日，TrendForce 报道，英伟达正在评估三种较低配置，最终规格未定。[^S382]10 月，ZDNet Korea 报道，三星和 SK 海力士正准备在 2027 年第二季度出货 8 层堆叠 HBM4，并视机架类型搭配使用 8 层堆叠 HBM4 与 HBM4E。[^S351]I/O 速率取决于最终选择：HBM4E 若按时通过验证，为 14 至 16 Gbps；英伟达若改用优化版 HBM4，则为 11 至 12 Gbps。[^S382]

再往后，Feynman 计划于 2028 年推出，采用裸片堆叠和定制 HBM。[^S384]英伟达已开始界定“定制”的含义。NVHBM 把内存控制器移入 HBM 基底裸片，采用单一的英伟达规格，由多家存储厂商制造；它所依据的技术，与英伟达为自家后续 GPU 规划的技术相同。[^S298]美光把自己的 NVHBM 项目称为业界首个定制 HBM4E 产品。[^S271]对供应商而言，这削弱了基底裸片的差异化；对英伟达而言，多家采购更加容易。

英伟达的需求既是最大的订单来源，也带来集中度风险。封装变更、发布节奏和采购议价能力都可能改变 HBM 用量，而英伟达自身收入依然强劲。周边系统也是如此：TrendForce 报道，由于 LPDDR5X 供应紧张将延续到 2027 年，英伟达把 Vera Rubin 超级芯片模组的 SOCAMM 容量减半。[^S382]

## AMD：Instinct 成为第二大 GPU 需求来源

对 HBM 供应商来说，AMD 是英伟达之外最重要的商用 GPU 客户；在上表已出货的加速器中，AMD 产品的单颗 GPU HBM 搭载量也最高。容量从 MI300X 的 192 GB HBM3 增至 MI325X 的 256 GB HBM3E、MI350X 和 MI355X 的 288 GB，再到 MI455X 的 432 GB HBM4。[^S090][^S385]2026 年 1 月的路线图称，MI455X 机架配有 72 颗 GPU 和 31 TB HBM4。[^S091]实际出货产品维持这一容量，每颗 GPU 标称 23.3 TB/s，比 Rubin 修订后的数值高约 21%（推算值）。[^S385][^S351]

放量确有其事，但仍处早期。AMD 于 2026 年第三季度开始批量出货 MI455X，Anthropic、Meta、微软、OpenAI 和甲骨文（Oracle）已启用首批 Helios 机架。[^S386]管理层预计，随着服务器厂商开始出货，第四季度部署量将大幅增加。关于 HBM 成本，苏姿丰（Lisa Su）表示，AMD 已与部分供应商签订长期协议，并正与客户协商共同分担上涨的内存成本。[^S386]对存储投资者而言，值得注意的是，AMD 把部分涨价转嫁出去，同时把单颗 GPU 搭载量维持在 432 GB。

三星是主要受益者。2026 年 3 月 18 日的谅解备忘录（MOU）确定了三星作为 MI455X 主要 HBM4 供应商的合作方向，并称三星此前已是 AMD 在 MI350X 和 MI355X 上的主要 HBM3E 合作伙伴。[^S387]它只是谅解备忘录，并非已披露数量的合同。

实际吞吐量仍取决于软件。2026 年 2 月的一项基准测试研究了八 GPU 的 MI325X 集群，其 HBM3E 总容量为 2 TB。结果显示，所有受测模型都出现了与内存带宽上限相符的饱和点：短序列约为 500 个并发用户，较长序列约为 100 至 200 个。研究还发现，针对架构的调优必不可少。[^S094]容量和带宽是必要条件，客户能用上多少则取决于软件。

## Google TPU：作为云厂商自有基础设施的 HBM

Google 统一设计加速器、互连、编译器、数据中心冷却和负载组合，TPU 大多在自家云内使用。这一局面开始出现局部变化：TrendForce 援引路透社报道称，TPU 销售对 Alphabet 2026 年第三季度业绩作出了有意义的贡献。[^S389]

Ironwood 奠定了规模。每颗芯片配备 192 GB HBM3E 和 7.37 TB/s 带宽，单个 Pod 可扩展到 9,216 颗芯片，HBM 总量为 1.77 PB。[^S095][^S096]2026 年 4 月发布的第八代产品按负载拆分。用于训练的 TPU 8t 配备 216 GB、6.5 TB/s，可扩展至 9,600 颗芯片；用于推理的 TPU 8i 配备 288 GB、8.6 TB/s，并把片上 SRAM 增至三倍，达到 384 MB，以便在裸片上保存更多键值缓存（KV cache）。[^S388]11 月，Google 又增加了 8tx 和 8i Max。后者在一个封装内组合两颗 8i 芯片，韩国媒体称其为 384 GB 和 17.2 TB/s，但 Google 尚未确认容量。[^S389]

由此可得出两点有关 HBM 的结论。第一，2026 年英伟达和 AMD 转向 HBM4，Google 则留在 HBM3E，使较旧一代产品维持需求。第二，Google 给推理芯片配置的 HBM 容量和带宽都高于训练芯片，因此在这一产品系列中，内存上限已由推理服务决定。

有关供应商的报道彼此矛盾。2026 年 1 月，韩国《每日经济新闻》（Maeil Business Newspaper）称，据信三星占 Google HBM 的较大份额；到 11 月，韩国纽西斯通讯社（Newsis）则称三星和 SK 海力士大致各占 50%，三星对 Google 的出货量预计年内翻倍。[^S391][^S389]TrendForce 12 月的报告指出，Google 的 ASIC 需求支撑了两家公司的 HBM3E 出货。[^S295]另据报道，SK 海力士正在开发面向 TPU 的定制 HBM。[^S389]

Google 的工程论文说明了为何容量一旦通过认证就不易更换。2026 年 6 月一篇涵盖 TPU v2 至 Ironwood 的论文报告，单节点 HBM 容量和带宽增长 10 倍，超级计算机性能增长 3,600 倍；论文还强调了光交换、内建自测试、硬件重放和系统韧性。[^S097]HBM 只是针对已知负载调优的整套系统的一部分，因此更换已通过认证的堆叠代价高昂。

## 其他定制芯片：AWS、微软、Meta、OpenAI

AWS 体现了定制芯片的两面。Trainium3 配备 144 GB HBM3E、4.9 TB/s，高于 Trainium2 的 96 GB 和 2.9 TB/s。[^S390]AWS 称，Trainium4 的内存容量将是 Trainium3 的两倍，内存带宽为五倍，而 4 位精度算力为十倍。[^S390]Annapurna Labs 是英伟达 NVHBM 的首个合作伙伴，将从 Trainium4 起支持 NVLink Fusion。[^S298]2026 年 12 月，AWS 还推出 Trainium3SR，由大容量片上 SRAM 执行解码，Trainium3 则负责预填充。AWS 宣称，它在万亿参数的 Ergo 模型上每秒最多输出 2,200 个词元，最高可达单独使用 Trainium3 的五倍。[^S390]

微软于 2026 年 1 月发布的 Maia 200 采用 216 GB HBM3E、7 TB/s 带宽和 272 MB 片上 SRAM。韩国《每日经济新闻》报道称 SK 海力士是唯一的 HBM 供应商，微软未予确认。[^S391]

Meta 的 MTIA 路线图把 HBM 容量从 MTIA 300 的 216 GB 提高到 MTIA 400 和 450 的 288 GB，再到 MTIA 500 的 384 至 512 GB，到 2027 年全部推出。负责该项目的工程副总裁告诉 CNBC，Meta“绝对担心 HBM 供应”，但已为计划中的部署锁定足够供应。[^S392]

OpenAI 与博通合作开发的 Jalapeño 配备 216 GB HBM4，带宽最高 15.4 TB/s，功耗 700 W，每个机架可扩展到 128 颗芯片。[^S393]在上表中，它的带宽与容量之比最高（推算值），与其标明的推理用途相符。HBM 供应商尚未公布。

ASIC 客户作为整体，已能影响内存配额分配。TrendForce 在 1 月估计，2026 年基于 ASIC 的系统将占 AI 服务器出货量的 27.8%；多家云服务商正在为下一代自研芯片评估较低的 HBM 容量。[^S391][^S382]Meta 和微软也部署 AMD Helios 机架，因此它们的 HBM 需求通过不止一份合同传导至供应商。[^S386]

## 华为与中国面临的限制

在无法买到领先 HBM 的加速器客户中，华为规模最大。自 2024 年 12 月起，美国规则禁止向中国出口 HBM，华为于 2025 年以两种自研设计应对。[^S287]HiBL 1.0 是用于昇腾 950PR 预填充芯片的低成本内存。HiZQ 2.0 是用于 950DT 解码与训练芯片的更快堆叠，规格为 144 GB 和 4 TB/s，定于 2026 年第四季度推出。[^S287]

有两处落差，说明不宜对这些产品期望过高。首款出货的 950PR 加速卡 Atlas 350 配备 112 GB，而路线图为 128 GB。[^S287]华为也不愿透露内存由谁制造。长鑫存储（CXMT）已向华为送样 HBM3，并向数家中国芯片设计公司送样 HBM3E，据报道良率为 20% 至 30%；Tom's Hardware 对中国晶圆厂能否在 2028 年之前批量供应 HBM 持怀疑态度。[^S287]因此，直到 2027 年，国产 HBM 看来仍会限制昇腾产量。

## 定制 HBM 与“逻辑裸片即服务”

2026 年，定制 HBM 从概念走向签约项目。美光 2025 年 10 月的报道描述了带有客户专用逻辑裸片选项的 HBM4E；三星 2026 年 2 月的报道则指向 2027 年的定制样品。[^S002][^S038]到 12 月，美光正与英伟达合作开发 NVHBM，并与一家未具名的大客户启动首个定制 HBM5 项目。[^S271]SK 海力士称，除标准 8 层和 12 层堆叠 HBM4E 外，还将与主要客户共同开发定制 HBM。[^S282]

这一模式让客户无需拥有 DRAM 晶圆厂，就能改变内存子系统。GPU 或 ASIC 设计者可能希望使用自己的控制器、可靠性、可用性与可维护性（RAS）遥测、电源状态、修复策略或版图预留接口，而 DRAM 厂商的核心裸片保持通用。美光预计，这类项目利润率更高，并需要双方工程团队在数年内紧密合作。[^S271]

它还会改变议价能力，方向取决于由谁制定规格。由存储厂商为单一客户设计的基底裸片会提高切换成本，对厂商有利。由英伟达设计、三家厂商制造的基底裸片则恰好相反。目前，第二种模式已有具名产品和具名的首个合作伙伴。[^S298]工程细节见[定制 HBM 与基底裸片](06-hbm4e-custom-hbm-base-die.md)。

## 客户需求矩阵

| 客户 / 平台 | 当前 HBM 地位 | 路线图压力 | 对供应商的影响 |
|---|---|---|---|
| 英伟达 Rubin / Rubin Ultra | 最大的 HBM4 买家；供应承诺 3,900 亿美元，以内存为主[^S394] | 2027 年堆叠高度和代际未定[^S382] | 通过认证的供应商较多；份额取决于配额与价格[^S023][^S295] |
| AMD MI455X / MI500 | 每颗 GPU 432 GB，每个机架 31 TB[^S385] | 第四季度放量；与客户分担内存成本[^S386] | 三星为主；HBM4 放量的第二条渠道[^S387] |
| Google TPU 7 / 8 | 大规模使用 HBM3E，单个 Pod 最多 9,600 颗芯片[^S388] | 推理芯片容量更高[^S389] | 支撑三星和 SK 海力士的 HBM3E 需求[^S295] |
| AWS、微软、Meta、OpenAI | 每颗芯片 144 至 288 GB，正转向 HBM4[^S390][^S391][^S392][^S393] | 到 2027 年采用自研芯片；AWS 采用 SRAM 解码[^S390] | 项目黏性高，但设计者正在测试较低容量[^S382] |
| 华为 | 自研 HBM，容量 112 至 144 GB[^S287] | 国产良率与供应商披露[^S287] | 韩国和美国供应商无法进入 |

## 对不同负载的影响

训练与推理对 HBM 的压力不同。训练大模型需要带宽来处理激活值、梯度、优化器状态和集合通信。推理的压力则来自键值缓存、批大小、上下文长度、混合专家（MoE）路由和词元响应时间。MI325X 研究中的饱和现象说明，即使单台服务器拥有 2 TB HBM3E，在高负载下仍会成为瓶颈。[^S094]

推理本身也在分化。预填充受算力限制，可以使用较便宜的内存；解码则受内存带宽限制。厂商有三种应对方式。英伟达把 Rubin 与将数据保存在 SRAM 中的 Groq LPU 搭配，并把基于 GDDR7 的 Rubin CPX 从路线图中移除。[^S384]AWS 把 Trainium3 与 SRAM 解码芯片搭配。[^S390]OpenAI 在 Hot Chips 上认为，两个阶段的比例变化太大，不宜在硬件中固定，因此只做了一款均衡的 HBM4 芯片。[^S393]如果分离式设计胜出，HBM 仍将保有预填充、长上下文和训练负载，但会失去最快词元流所带来的部分溢价。

HBM 需求还与下层存储相互作用。Rubin 系统将 HBM4 与 SOCAMM2 模组、PCIe Gen6 SSD 组合使用。[^S059]HBM 保存最热的工作集，主机内存、SSD 和网络存储则承载更大的上下文、数据集和检查点。技术对比见 [HBF、HBM 与 CXL 比较](../04-hbf-emerging-tech/03-hbf-vs-hbm-vs-cxl.md)，宏观视角见 [AI 数据中心需求](../10-macro-drivers/01-ai-datacenter-demand.md)。

## 模型的内存经济性

客户愿意为 HBM 付费，是为了提高利用率。加速器昂贵、耗电，所在机架的网络、冷却和场地成本也很高。如果带宽不足导致计算单元空转，或者容量不足迫使客户缩小批次、缩短上下文，整套系统的价值都会受损。

单颗加速器的容量既成为卖点，也成为成本难题。商用加速器的容量竞赛在大约三年内从 192 GB 推进到 288 GB，再到 432 GB。[^S090][^S385]TrendForce 如今观察到，芯片厂商正在权衡反向操作，因为供应有限、价格上涨，使较低容量的配置更有吸引力。[^S382]8 层堆叠每 Gb 的溢价为 10% 至 20%，因为基底裸片成本分摊到的内存更少；但它每个堆叠的成本更低，同样数量的 DRAM 可以装配更多 GPU。[^S297]

内存价值也因模型而异。混合专家模型推理可能受限于路由不均衡和专家权重，长上下文推理受限于键值缓存容量，训练则受限于互连和带宽。

## 供应商认证的逐级筛选

HBM 客户通过逐级筛选来认证供应商。第一阶段是技术送样：堆叠必须满足容量、速度、功耗和信号要求。第二阶段是封装集成，涉及中介层、基板、冷却方案和布局。第三阶段是系统验证，内存错误、热降频、修复和遥测在长时间负载下必须表现正常。第四阶段是供应验证：客户必须相信供应商能按期交付足够数量的合格堆叠。

因此，公开宣称“通过认证”有意义，但并不完整。通过 Vera Rubin 的 HBM4 认证说明技术上合格，配额分配则取决于成本、良率、数量、堆叠高度和客户的风险管理。[^S023]认证还与堆叠高度绑定。三星和 SK 海力士已完成英伟达对 12 层堆叠 HBM4 的认证，其 8 层堆叠版本需要另行认证。[^S351]SK 海力士把首批 8 层堆叠 HBM4E 描述为供多家客户认证的量产级产品，因此该公告中的“量产”早于平台批准。[^S282]

## 商业要点

HBM 供应商由平台路线图选定，而这些路线图在 2026 年变得不如以往稳定。Rubin 的带宽、Rubin Ultra 的堆叠和 Vera 的模组容量，都因内存供应而改变。以单颗 GPU 固定容量为基础的预测，应改用区间。

客户结构如今决定供应商的份额和价格。2026 年第三季度，SK 海力士的份额从一年前的 56% 降至 44%，三星则从 23% 升至 35%。[^S277]TrendForce 对 2027 年的预测是三星 40%、SK 海力士 32%、美光 23%。[^S295]背后的机制是客户敞口：三星获得更多 AMD、Google 和 Rubin Ultra 订单，价格较高；SK 海力士获得更多英伟达订单，价格按约定执行。

市场规模仍在快速扩大。美光预计，2027 年 HBM 市场规模将增至三倍，接近 2,000 亿美元。[^S271]TrendForce 预计 2027 年 HBM 位元出货量增长 50% 至 60%，这意味着美光数据中的价值增长大部分将来自价格和产品组合。[^S382]因此，这一预测对 2027 年已锁定的合约价，以及 2028 年的重新谈判都很敏感。

已锁定配额的客户，在交付 AI 算力方面继续占据优势。对存储供应商而言，风险在于如此规模的承诺集中于少数买家，其中一些还依赖外部融资。这一风险见[需求章节](../10-macro-drivers/01-ai-datacenter-demand.md)。

## 来源

[^S002]: Micron takes the HBM lead with fastest ever HBM4 memory with a 2.8TB/s bandwidth, TechRadar, published 2025-10-02, https://www.techradar.com/pro/micron-takes-the-hbm-lead-with-fastest-ever-hbm4-memory-with-a-2-8tb-s-bandwidth-putting-it-ahead-of-samsung-and-sk-hynix
[^S038]: Samsung says it took the leap with HBM4, TechRadar, published 2026-02-13, https://www.techradar.com/pro/samsung-says-it-took-the-leap-with-hbm4-as-it-starts-shipping-faster-ai-memory-built-on-advanced-process-nodes
[^S058]: NVIDIA Blackwell Platform Arrives to Power a New Era of Computing, NVIDIA Newsroom, published 2024-03-18, https://nvidianews.nvidia.com/news/nvidia-blackwell-platform-arrives-to-power-a-new-era-of-computing
[^S059]: Micron enters high-volume production of HBM4 for Nvidia Vera Rubin, Tom's Hardware, published 2026-03-16, https://www.tomshardware.com/pc-components/dram/micron-enters-high-volume-production-of-hbm4-for-nvidia-vera-rubin
[^S023]: SK hynix passes Samsung as South Korea's most valuable company, Tom's Hardware, published 2026-06-23, https://www.tomshardware.com/tech-industry/sk-hynix-passes-samsung-as-south-koreas-most-valuable-company-on-hbm-demand
[^S071]: The extraordinary rise of chipmaker Micron, The Times, published 2026-06-28, https://www.thetimes.com/business/technology/article/micron-semiconductor-ai-stock-volatile-7ftpl8v2j
[^S077]: Samsung and SK hynix warn AI-driven memory shortages could last until 2027 and beyond, Tom's Hardware, published 2026-04-30, https://www.tomshardware.com/tech-industry/artificial-intelligence/samsung-and-sk-hynix-warn-ai-driven-memory-shortages-could-last-until-2027-and-beyond-as-hbm-demand-explodes-customers-already-reserving-supply-years-ahead-while-the-wider-dram-market-begins-to-tighten
[^S089]: Nvidia reportedly cancels quad-die Rubin Ultra GPU in favor of dual-GPU design, Tom's Hardware, published 2026-06-30, exact day inferred from relative publication age, https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-reportedly-cancels-quad-die-rubin-ultra-gpu-in-favor-of-dual-gpu-design-report-claims-complex-design-purportedly-scrapped-over-manufacturing-execution-concerns
[^S090]: AMD Instinct overview, Wikipedia, Crawled 2026-01, no stable page publish date listed, https://en.wikipedia.org/wiki/AMD_Instinct
[^S091]: AMD touts Instinct MI430X, MI440X, MI455X and Helios rack-scale AI architecture, Tom's Hardware, published 2026-01, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/artificial-intelligence/amd-touts-instinct-mi430x-mi440x-and-mi455x-ai-accelerators-and-helios-rack-scale-ai-architecture-at-ces-full-mi400-series-family-fulfills-a-broad-range-of-infrastructure-and-customer-requirements
[^S094]: Architecture-Aware LLM Inference Optimization on AMD Instinct GPUs, arXiv, published 2026-02-27, https://arxiv.org/abs/2603.10031
[^S095]: Google deploys Axion CPUs and seventh-gen Ironwood TPU, Tom's Hardware, published 2025-11-06, https://www.tomshardware.com/tech-industry/artificial-intelligence/google-deploys-new-axion-cpus-and-seventh-gen-ironwood-tpu-training-and-inferencing-pods-beat-nvidia-gb300-and-shape-ai-hypercomputer-model
[^S096]: Google's Ironwood TPU supercomputer has 1.77PB combined memory, TechRadar, published 2025-09-04, https://www.techradar.com/pro/googles-most-powerful-supercomputer-ever-has-a-combined-memory-of-1-77pb-apparently-a-new-world-record-for-shared-memory-multi-CPU-setups
[^S097]: Google's Training Supercomputers from TPU v2 to Ironwood, arXiv, published 2026-06-14, https://arxiv.org/abs/2606.15870
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S273]: SK hynix draft registration statement (Form DRS/A), U.S. SEC, submitted 2026-06-11, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526266801/filename1.htm
[^S277]: Gap between SK, Samsung in HBM market share narrows to single digits (Counterpoint data), The Korea Times, published 2026-12-13, https://www.koreatimes.co.kr/business/tech-science/20261213/gap-between-sk-samsung-in-hbm-market-share-narrows-to-single-digits
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S295]: Samsung Poised to Reclaim HBM Revenue Leadership in 2027, TrendForce, published 2026-12-24, https://www.trendforce.com/presscenter/news/20261224-13372.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S382]: DRAM Supply to Remain Tight in 2027, Prompting NVIDIA to Lower HBM Configurations for Rubin Ultra, TrendForce, published 2026-08-04, https://www.trendforce.com/presscenter/news/20260804-13166.html
[^S351]: NVIDIA's Memory Shake-Up: Rubin Ultra Rethinks 12-Hi HBM4E for 8-Hi HBM4, Rubin GPU Bandwidth Cut 13%, TrendForce News, published 2026-10-27, https://www.trendforce.com/news/2026/10/27/news-nvidias-memory-shake-up-rubin-ultra-rethinks-12-hi-hbm4e-for-8-hi-hbm4-rubin-gpu-bandwidth-cut-13/
[^S384]: Nvidia updates data center roadmap with Rosa CPU and stacked Feynman GPUs, Tom's Hardware, published 2026-03-17, https://www.tomshardware.com/pc-components/gpus/nvidia-updates-data-center-roadmap-with-rosa-cpu-and-stacked-feynman-gpus-optical-nvlink-groq-lpus-with-nvfp4-and-nvlink-also-on-deck
[^S385]: AMD Instinct MI400 Series GPUs product page, AMD, no publish date listed, accessed 2026-12-29, https://www.amd.com/en/products/accelerators/instinct/mi400.html
[^S386]: AMD Q3 2026 Earnings Call transcript, AMD Investor Relations, published 2026-11-03, https://d1io3yog0oux5.cloudfront.net/_59a10fed42570ba5df5cfc8496b53b1d/amd/db/841/9247/webcast_transcript/AMD_Q3_2026_Earnings_Call.pdf
[^S387]: Samsung and AMD Expand Strategic Collaboration on Next-Generation AI Memory Solutions, Samsung Global Newsroom, published 2026-03-18, https://news.samsung.com/global/samsung-and-amd-expand-strategic-collaboration-on-next-generation-ai-memory-solutions
[^S388]: TPU 8t and TPU 8i technical deep dive, Google Cloud, published 2026-04-22, https://cloud.google.com/blog/products/compute/tpu-8t-and-tpu-8i-technical-deep-dive
[^S389]: Google Marks First 4-TPU Year with 8tx and 8i Max, as 8i Max Doubles HBM Bandwidth to Tackle Memory Wall, TrendForce, published 2026-11-10, https://www.trendforce.com/news/2026/11/10/news-google-marks-first-ever-4-tpu-year-with-8tx-and-8i-max-as-8i-max-doubles-hbm-bandwidth-to-tackle-memory-wall/
[^S390]: AWS Trainium product page, Amazon Web Services, no publish date listed, accessed 2026-12-29, https://aws.amazon.com/ai/machine-learning/trainium/
[^S391]: Microsoft Unveils Maia 200 AI Chip on TSMC 3nm; SK hynix Reportedly Sole HBM3E Supplier, TrendForce, published 2026-01-27, https://www.trendforce.com/news/2026/01/27/news-microsoft-unveils-maia-200-ai-chip-on-tsmc-3nm-sk-hynix-reportedly-sole-hbm3e-supplier/
[^S392]: Meta's In-House AI Chip Push: Four New Accelerators Gear Up Amid Memory Crunch by 2027, TrendForce, published 2026-03-12, https://www.trendforce.com/news/2026/03/12/news-metas-in-house-ai-chip-push-four-new-accelerators-gear-up-amid-memory-crunch-by-2027/
[^S393]: Hot Chips 2026: OpenAI's Jalapeño AI ASIC unpacked, Tom's Hardware, published 2026-08-27, https://www.tomshardware.com/tech-industry/artificial-intelligence/hot-chips-2026-openais-jalapeno-ai-asic-unpacked-accelerator-developed-using-ai-achieves-efficiency-and-throughput-gains-against-power-hungry-blackwell
[^S394]: CFO Commentary on Third Quarter Fiscal 2027 Results, NVIDIA via 6ix, published 2026-11-17, https://6ix.com/news/nvidia-third-quarter-2027-cfo-commentary
