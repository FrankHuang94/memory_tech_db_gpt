# 3D XPoint 与傲腾（Optane）复盘

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../05-other-emerging-memory/04-3d-xpoint-optane-postmortem.md)

## 核心要点

- **傲腾败在商业，而非器件。** 直到 2025 年，其最好的 SSD 仍被评为响应最快的硬盘；此时距英特尔宣布逐步退出并计提 5.59 亿美元库存减值已有三年。[^S139][^S459]
- **美光在 2021 年 3 月给出了最清楚的诊断：** “市场验证不足”，无法支撑 3D XPoint 大规模商业化所需的投资。独特的存储介质需要有大批量市场来分摊其晶圆厂成本。[^S458]
- **两家推动者都把 CXL 称为后继路线。** CXL 解除了对单一 CPU 平台的绑定，但五年过去，其量产用途主要还是单主机上的回收 DRAM，池化只有一例具名部署。[^S458][^S459][^S412]
- **2026 年的闪存新层级避开了傲腾最大的错误。** 高带宽闪存（HBF）、XL-FLASH 模组和英伟达（NVIDIA）的 CMX 上下文层都建立在已大批量出货的 NAND 之上，并且瞄准同一个买家需求，即 AI 推理内存。[^S284][^S412][^S452]
- **它们尚未通过傲腾的其他考验。** HBF 已有两家供应商推动的公开规范，但没有确认样品出货，软件路径也未经验证。[^S284]

3D XPoint 是少有的达到较大商业化生产规模的新兴存储器。英特尔与美光于 2015 年 7 月发布它，称其为介于 DRAM 与 NAND 之间的新一类非易失性存储器，并宣称速度最高为 NAND 的 1,000 倍，密度为 DRAM 的十倍。[^S137]英特尔自 2017 年 4 月起以傲腾品牌销售，直到 2022 年 7 月停止后续开发。[^S136][^S459]

```mermaid
timeline
    title 3D XPoint / 傲腾的商业历程
    2015 年 : 英特尔与美光发布 3D XPoint
         : 早期宣传瞄准 NAND 的延迟与耐久性缺口
    2017 年 : 英特尔傲腾 SSD 上市
         : 开始定位企业级 SSD
    2019 年 : 傲腾数据中心持久内存模组商业化
         : DIMM 插槽持久内存带来新的软件模型
    2021 年 : 美光 3 月退出 3D XPoint 开发
         : Lehi 晶圆厂售予德州仪器
    2022 年 : 英特尔 7 月逐步停止傲腾业务
         : 3D XPoint 失去最后一家产品推动者
    2025 年 : 傲腾 P5800X 仍被视为延迟领先者
    2026 年 : HBF、XL-FLASH 与上下文层重新瞄准同一缺口
```

## 3D XPoint 原本要解决什么问题

核心论点是“内存与存储之间的缺口”。DRAM 速度快、可按字节寻址，但具有易失性，而且昂贵。NAND 非易失，每位成本低，但按块管理，速度相对较慢，耐久性也有限。3D XPoint 试图居于两者之间：它采用交叉点阵列，在字线与位线的交点存储位元，每个单元不需要晶体管。[^S137][^S138]

“介于 DRAM 与 NAND 之间”听起来市场很大，但买家并不是同一批人。存储买家在每 TB 价格、吞吐量、耐久性和尾延迟上，拿傲腾 SSD 与 NAND SSD 比较。服务器内存买家在带宽、延迟、兼容性和平台绑定上，拿傲腾持久内存与 DRAM 比较。软件买家则要考虑，为了字节级持久性，是否值得采用新的数据结构、恢复逻辑和操作流程。

这种分裂让“通用存储器”的定位落空。作为存储设备，傲腾技术出色，但价格高。作为内存，它密度更高、具备持久性，却比 DRAM 慢。作为软件抽象，它要求开发者理解缓存刷写、排序、持久域和故障原子性。

## 器件与产品架构

公开技术资料把 3D XPoint 描述为电阻变化型交叉点存储器，采用可堆叠的网格阵列，并具有双向阈值开关（OTS）特性。[^S136]英特尔与美光在发布时没有完整披露材料细节，由此引发多年争论：它与相变存储器、阻变存储器（ReRAM）究竟是什么关系。对市场分析而言，特性比分类重要：它非易失，比 NAND 耐用，比 NAND SSD 快，由犹他州 Lehi 的一座晶圆厂以专用工艺制造。[^S136][^S143]

英特尔的傲腾产品主要有两种形态。P4800X、P5800X 等傲腾 SSD 是块设备，用于缓存、日志和元数据。傲腾数据中心持久内存（PMem）是插在内存总线上的 DIMM，有 128 GB、256 GB 和 512 GB 三种模组，只能搭配受支持的 Xeon 平台；它既可用作易失性内存扩展，也可用作应用程序可寻址的持久内存。[^S136]

SSD 可以直接放进现有的块存储栈。PMem 则需要平台支持、BIOS 配置和操作系统支持，App Direct 模式还要求修改应用程序。Memory Mode 以 DRAM 作缓存，隐藏了复杂性，但持久性随之丧失，产品沦为单纯的容量层。

## 性能不是失败的主因

2025 年，P5800X 仍被评价为实际使用响应速度无可匹敌：随机读写 IOPS 超过 450 万，延迟经常低于 10 微秒，尽管 PCIe Gen5 NAND SSD 的顺序吞吐量更高。[^S139]傲腾能够赢下最难的延迟测试，却仍然输掉了生意。

PMem 的数据则更为复杂。2020 年的一篇测评论文报告，随机读延迟约 374 ns，交织模组的读带宽约 38 GB/s，而涉及写回的带宽仅约 3 GB/s。[^S140]这些数字远好于 SSD 块 I/O，但还达不到 DRAM 的水平。软件必须既利用其容量和持久性，又避开写带宽骤降的问题。

数据库研究得出的正是这一结论。2020 年的一项数据库管理系统（DBMS）评估认为，非易失性存储器改变了访问方法、缓冲区管理、日志和恢复，因此简单替换是不够的。[^S141]2022 年的一篇缓存论文显示，傲腾上的写操作会严重拖累读操作，不加区分的准入策略可能毁掉吞吐量。[^S142]傲腾要求买家理解一个全新的层级，包括不对称的读写特性、持久化语义和平台限制。

## 商业时间线与战略破裂

合作关系先于产品走弱。2019 年，美光买断了英特尔在合资公司 IM Flash 中的股份。[^S143]2021 年 3 月 16 日，美光宣布立即停止 3D XPoint 开发，把资源转向支持 CXL 的内存，并出售 Lehi 晶圆厂。[^S458]同年，德州仪器以 9 亿美元买下该厂，改造为模拟与嵌入式处理芯片生产线。[^S143]

美光此前是唯一的大批量制造商，这笔出售使英特尔失去生产来源，只能依靠已制成的晶圆。[^S459]英特尔首先停售消费级傲腾产品。2022 年 7 月，公司以产品组合战略和行业转向 CXL 为由，宣布停止后续开发，并计提 5.59 亿美元库存减值。[^S136][^S459]最后一代模组 Crow Pass 计划用现有库存供应。[^S459]

时机同样关键。NAND SSD 进步很快，PCIe Gen4 和 Gen5 提升了顺序带宽，DRAM 价格周期又不时缩小 DRAM 与傲腾的价差。随后，CXL 为内存扩展提供了开放路线，而傲腾 PMem 是专有技术，只能用于特定平台。[^S105]

## 傲腾为何失败

1. **每位成本。** 傲腾既没有便宜到能替代 NAND，也没有快到能替代 DRAM。夹在两大学习曲线巨头之间的产品，必须独占一个规模足够大且明确的痛点。多数买家看重的是容量、价格和简单。
2. **软件阻力。** SSD 模式改动最少，却要与 NAND 竞争。App Direct 模式有差异化，但需要新软件。Memory Mode 使用简便，却放弃了持久性。三种卖点相互削弱。
3. **平台依赖。** PMem 只能用于特定几代 Xeon。这让英特尔掌握了垂直控制权，却缩小了生态，产品也承受了英特尔 CPU 路线图的所有问题。
4. **晶圆厂利用率不足。** 新兴存储器需要专门的工艺学习、材料控制和良率提升。没有产量，晶圆厂的成本结构便难以为继。Lehi 工厂最终作为模拟芯片厂更有价值。[^S143]

## 各产品线及其教训

消费级缓存模组是最弱的切入点。小容量傲腾 M.2 模组可以加速机械硬盘，但 TLC 和 QLC SSD 足够便宜之后，依赖驱动程序的缓存模组便失去了意义。新层级必须经得起现有层级学习曲线的冲击。

企业级傲腾 SSD 在技术上是最强的产品线。它不要求重写应用，解决的是真实瓶颈，例如预写日志、元数据和低队列深度的事务型 I/O。[^S139]弱点在于市场规模。数据库机队也许会为日志买一些硬盘，但不足以填满一座专用介质晶圆厂。

持久内存是抱负最大的产品线，采用负担也最重。测试表明它确实处于中间位置：远快于存储，但比 DRAM 慢，读写也更不对称。[^S140][^S141]“替代 DRAM”并不成立，“替代 SSD”又浪费了它按字节寻址的能力。教训是，新层级应当只有一个主要的买家理由。

## 反事实推演

如果 CXL 来得更早，傲腾介质本可做成多厂商供应的扩展器，而不是接在 Xeon 上的 DIMM。这会减轻对平台绑定的反对，但解决不了介质成本、写带宽或晶圆厂利用率的问题。

如果美光留下，第二家供应商或许有助于增强 OEM 信心并积累量产经验。美光自己的声明表明，它没有看到足以支撑这样做的需求。[^S458]

如果英特尔只保留企业级 SSD，傲腾也许能作为小众产品存续更久，但小众市场养不起介质路线图。这正是新兴存储器的核心陷阱：能够验证介质的利基市场可能太小，养不起它；养得起它的大市场，又可能要求生态做出过大的改变。

如果云厂商统一采用原生支持 PMem 的数据库，普及本可加快。但超大规模云厂商会避开专有层级，除非成本优势明确无疑且跨平台可得。傲腾问世时，跨厂商的持久内存生态尚不存在，也没有哪家大买家有理由围绕单一供应商去建立它。

还有一种反事实涉及 AI 需求的时机。傲腾在 2022 年被取消，当时推理上下文尚未让内存容量成为硬约束，2025–26 年的 DRAM 短缺也还没有发生。放在今天，高密度、可按字节寻址的层级会有更强的价格支撑。反方观点是，这种介质仍需要专用晶圆厂，要与如今利润率极高的 DRAM 和 NAND 产线争夺资本；美光最近一个季度的毛利率为 87%。[^S271]

## 用傲腾的考验衡量 2026 年的新层级

傲腾瞄准的缺口再度出现，这一次在 HBM 与 SSD 之间。可以用傲腾未能通过的考验来衡量新的候选方案。

| 考验 | 傲腾 | CXL DRAM 扩展 | HBF | CXL 闪存（铠侠 XL1） | 上下文层（英伟达 CMX） |
|---|---|---|---|---|---|
| 介质的产量基础 | 专用晶圆厂，单一产品系列 | 通用或回收 DRAM | 主流 NAND 工艺，堆叠 | XL-FLASH，NAND 的衍生品 | 标准 NVMe SSD |
| 接口 | 专有 DIMM 协议 | 开放标准 | 基于 UCIe 的开放规范 | 开放标准 | 以太网与 NVMe，英伟达软硬件栈 |
| 供应商 | 一家 | 多家 | 目前为 SK 海力士和闪迪 | 一家 | 多家 SSD 厂商，一家平台拥有者 |
| 买家理由 | 三个 | 容量与 DRAM 成本 | 在 HBM 旁增加推理容量 | 把冷页面移出 DRAM | 共享键值缓存（KV cache） |
| 主要未决风险 | 2022 年已终止 | DRAM 价格周期 | 无确认样品、耐久性、软件 | 延迟、无量产日期 | 依赖单一厂商平台 |

来源：SK 海力士、Tom's Hardware、ServeTheHome 和英伟达。[^S284][^S412][^S441][^S452]

HBF 最接近于继承傲腾的抱负。首个规范于 2026 年 8 月通过开放计算项目（OCP）发布，每个堆叠容量最高 512 GB，分三个等级，约 0.4 至 3.0 TB/s；Google 和 Tenstorrent 已加入联盟。[^S284]它沿用 NAND 单元，因此产量难题在封装，不在介质。其风险与 PMem 相似：加速器厂商和模型服务软件必须学会把数据放在一个读得快、写得慢的层级中。

XL-FLASH 显示了闪存能逼近到什么程度，又还差多远。2026 年展示的一款 512 GB 铠侠 XL1 模组，带宽略低于 1 GB/s，延迟 755 ns。[^S441]傲腾 PMem 在 2020 年测得的延迟约 374 ns，交织模组带宽 38 GB/s，因此这是拿单个早期样品与成熟产品相比。[^S140]铠侠也在通过块接口推广 XL-FLASH，其面向 GPU 直接发起访问的 1,000 万 IOPS 硬盘于 2025 年首次披露细节。[^S044]这等于用更便宜的介质和更大的客户群，重启了傲腾 SSD 的利基市场。

CXL 吸取了平台绑定的教训，但没有解决软件问题。已投产的内存扩展之所以可行，是因为 Meta 的内核分层机制隐藏了慢速层；池化仍在等待交换机和管理软件。[^S412][^S432]持久性本身几乎已从卖点中消失。Everspin 演示的 CXL 连接 MRAM 是目前少数仍在提供持久性的尝试之一，容量很小。[^S443]

## 退出的代价

| 相关方 | 结果 |
|---|---|
| 美光 | 2021 年 3 月停止开发，出售专用于单一介质的晶圆厂[^S458] |
| 德州仪器 | 以 9 亿美元收购 300 mm 晶圆厂，改用于模拟和嵌入式产品[^S143] |
| 英特尔 | 2022 年第二季度计提 5.59 亿美元库存减值，对应晶圆厂易手前积累的存货[^S459] |
| 客户 | PMem 软件投入搁浅，最后一代模组由库存供应[^S459] |

这种损失形态值得记住。减值落在库存和晶圆厂资产上，因为这种介质无法转用于其他产品。CXL 后面的 DRAM，或 HBF 堆叠中的 NAND，即使该层级不及预期，也可以卖到别处。这种退路降低了 2026 年各候选方案的失败成本，也部分解释了为什么多家供应商愿意同时尝试。

## 对各方的启示

**存储器供应商：** 介质差异化必须与量产路径挂钩。MRAM 和 ReRAM 能在 3D XPoint 做不到的利基市场成功，因为嵌入式代工 IP 所需的产量远低于独立介质。HBF 沿用主流 NAND，遵循的是同一条规则。

**CPU 与平台厂商：** 专有内存接口能带来早期性能优势，但也把内存绑在一条路线图上。英伟达的 CMX 和自研 HBM 控制器让加速器面临同样的问题，不过英伟达的平台地位远强于当年的英特尔。[^S452][^S298]

**软件厂商：** 持久性不是免费的。它需要崩溃一致性、刷写排序、恢复测试，以及针对不对称写入的策略。[^S141][^S142]

**投资者：** 要把技术优势与生态时机分开看。一款器件可以在延迟基准测试中领先，但如果市场分裂、软件路径困难、平台支持狭窄，晶圆厂所需产量又超过利基市场的容量，它仍会失败。

## 傲腾证明了什么

傲腾证明，不靠电荷存储的存储器可以制造出来、通过认证，并卖进企业系统。它证明，即使 NAND 顺序性能不断提高，超低延迟的持久存储仍有价值；也证明按字节寻址的持久性有用，但运维要求高。它还证明，仅凭器件物理无法确立一个层级。

对后继者来说，五个条件必须同时成立：好的存储单元、可信的成本曲线、标准接口、可行的软件路径，以及足够看重这一层级、愿意改变采购方式的工作负载。傲腾具备其中几项，却从未同时具备全部。

对半导体设备的启示由此而来。新型存储器可能需要特殊的沉积、选择器、刻蚀和量测，但设备强度高并不保证市场成功。仅选择器存储器是与 3D XPoint 最接近的器件，目前仍停留在研究报告中，2026 年一篇论文报告其耐久性超过 5 x 10^10 次。[^S442]技术进展还不能证明它有商业前景。

## 审视任何新层级的尽调问题

傲腾仍是检验新兴存储器商业可行性的最佳压力测试。凡是宣称“DRAM 般的速度、NAND 般的持久性、更低的成本”，都应面对傲腾答不上来或只答对一半的问题：

1. 有负载时的延迟是多少？读写混合时表现如何？
2. 在工作温度下，耐久性和数据保持的极限是多少？
3. 应用是否需要修改？由谁承担这项工作的费用？
4. 哪些处理器、加速器和操作系统支持它？是否有第二个平台？
5. 还有谁制造这种介质？晶圆厂或晶圆还能用于什么？
6. 产品的预算出自哪一项：内存、存储还是加速器？
7. 如果 DRAM 或 NAND 价格下跌 40–50%，商业论证是否仍然成立？

最后一个问题，是 2026 年新层级的买家在短缺时期最不可能提出的。未来的胜出者更可能从嵌入式 IP、CXL 连接的容量或堆叠的通用介质切入，而不是独立的通用存储器。

## 傲腾之后的关注点

1. **HBF 样品与具名加速器。** 没有设计导入，它就只是一份规范。
2. **CXL 软件成熟度。** 页面放置和故障处理决定 CXL 产品是否会重蹈 PMem 的采用难题。
3. **键值缓存最终落在哪里。** 以太网连接的闪存、CXL 内存和 HBF 正在争夺同一批数据。
4. **存储器价格。** DRAM 昂贵时，中间层级最有优势。TrendForce 的基准情景预计，常规 DRAM 合约价从 2028 年第一季度起下跌；届时每个新层级都将经受考验，正如当年 DRAM 和 NAND 降价考验傲腾一样。[^S294]
5. **买家理由的整合。** 同时以内存、存储和平台名义销售的产品，理应受到傲腾曾经招致的那种怀疑。

## 来源

[^S044]: Kioxia preps XL-Flash SSD that's 3x faster than any SSD available, Tom's Hardware, published 2025-06-07, https://www.tomshardware.com/pc-components/ssds/kioxia-works-with-nvidia-to-prep-xl-flash-ssd-thats-3x-faster-than-any-ssd-available-10-million-iops-drive-has-peer-to-peer-gpu-connectivity-for-ai-servers
[^S105]: Compute Express Link overview, Wikipedia, Crawled 2026-05, no stable page publish date listed, https://en.wikipedia.org/wiki/Compute_Express_Link
[^S136]: 3D XPoint overview and discontinuation history, Wikipedia, Crawled 2026-04, no stable page publish date listed, https://en.wikipedia.org/wiki/3D_XPoint
[^S137]: Intel's New Memory Chips Are Faster, Store Way More Data, Wired, published 2015-07-28, https://www.wired.com/2015/07/3d-xpoint
[^S138]: The Deceptive Simplicity of Intel's New Memory Tech, Wired, published 2015-07-29, https://www.wired.com/2015/07/deceptive-simplicity-intels-new-memory-tech
[^S139]: Intel Optane P5800X remains fastest real-world SSD, TechRadar, published 2025-05-24, https://www.techradar.com/computing/cloud-computing/an-obscure-4-year-old-intel-ssd-is-still-the-worlds-fastest-despite-wd-black-sn8100s-outstanding-performance-in-benchmarks
[^S140]: A Prompt Report on the Performance of Intel Optane DC Persistent Memory Module, arXiv, published 2020-02-13, https://arxiv.org/abs/2002.06018
[^S141]: Lessons learned from the early performance evaluation of Intel Optane DC Persistent Memory in DBMS, arXiv, published 2020-05-15, https://arxiv.org/abs/2005.07658
[^S142]: Writes Hurt: Lessons in Cache Design for Optane NVRAM, arXiv, published 2022-05-24, https://arxiv.org/abs/2205.14122
[^S143]: IM Flash Technologies overview and Lehi fab sale, Wikipedia, Crawled 2026-04, no stable page publish date listed, https://en.wikipedia.org/wiki/IM_Flash_Technologies
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S284]: SK hynix Unveils First HBF Standard Specifications with Sandisk at FMS 2026, SK hynix Newsroom, published 2026-08-04, https://news.skhynix.com/en/hbf-at-fms-2026/
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S412]: The CXL state of play in 2026, Tom's Hardware, published 2026-12-15, https://www.tomshardware.com/pc-components/dram/the-cxl-state-of-play-in-2026-ddr4-returns-to-servers-no-certified-switches-yet-and-memory-pooling-limited-to-one-confirmed-deployment
[^S432]: Vistara: Making CXL Real - Full Path from ASIC Design and OS Support to Hyperscale Deployment, Meta, ISCA 2026 industry session, published 2026-06-29, https://aisystemcodesign.github.io/papers/isca26/vistara_camera_ready.pdf
[^S441]: Kioxia XL1 CXL XL-FLASH NAND Device Shown, ServeTheHome, published 2026-09-19, https://www.servethehome.com/kioxia-xl1-cxl-xl-flash-nand-device-shown/
[^S442]: 2026 IEDM Technical Program (version 3, abstracts for the 12-16 December 2026 conference), IEEE IEDM, published 2026-11, exact day not listed, https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf
[^S443]: Everspin (MRAM) Q3 2026 Earnings Call Transcript, The Motley Fool via Yahoo Finance, published 2026-10-29, https://finance.yahoo.com/markets/stocks/articles/everspin-mram-q3-2026-earnings-154454269.html
[^S452]: NVIDIA CMX Context Memory Storage Platform product page, NVIDIA, accessed 2026-12-29, no stable page publish date listed, https://www.nvidia.com/en-us/data-center/ai-storage/cmx/
[^S458]: Micron Updates Data Center Portfolio Strategy, Micron Technology, published 2021-03-16, https://investors.micron.com/news-releases/news-release-details/micron-updates-data-center-portfolio-strategy-address-growing
[^S459]: Intel Kills Optane Memory Business Entirely, Pays $559 Million to Exit, Tom's Hardware, published 2022-07-28, https://www.tomshardware.com/news/intel-kills-optane-memory-business-for-good
