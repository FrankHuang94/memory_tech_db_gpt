# 三星存储业务：规模、HBM 追赶与垂直整合

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../06-competitive-landscape/02-samsung-memory-profile.md)

## 核心要点

- **HBM 重整见效。** 2026 年第三季度 HBM4 营收环比增至三倍以上，占 HBM 销售额的 60%。Counterpoint 数据显示，三星 2026 年第三季度占 HBM 营收的 35%，高于一年前的 23%；TrendForce 预测其 2027 年份额为 40%，位居第一。[^S346][^S277][^S295]
- **利润几乎全部来自存储器。** 2026 年第三季度营业利润为 107.4 万亿韩元，其中芯片部门贡献 106.5 万亿韩元。手机、电视和家电业务因存储器成本上升而亏损。[^S270]
- **重回 DRAM 第一。** 按 TrendForce 数据，三星 2026 年第三季度占 DRAM 营收的 37.8%，占 NAND 营收的 27.9%。[^S274][^S276]
- **HBM4E 是下一场考验。** 三星于 2026 年 5 月率先送样，并指引 2027 年上半年量产。SK 海力士则于 2026 年 12 月 27 日宣布量产 8 层版本。[^S346][^S282]
- **产能分步到位。** P4 第三个洁净室已于 2026 年 10 月启用，P5 首个洁净室计划于 2028 年上半年启用，温阳（Onyang）新建的首条 HBM 封装线定于 2028 年 6 月投产。[^S468][^S465]
- **人力如今成为一项显性成本。** 按 2026 年 5 月达成的劳资协议，芯片部门员工在十年内可获得相当于部门营业利润 12% 的奖金，但须达到利润目标。[^S487]

三星电子是 AI 基础设施周期中业务覆盖面最广的存储竞争者。它同时拥有 DRAM、NAND、代工、逻辑基底裸片和先进封装能力，资本开支规模也位居行业前列。进入 HBM3E 世代时，三星在客户认证上落后于 SK 海力士。到 2026 年底，它已重夺 DRAM 营收首位，补上了 HBM 的大部分差距，并成为首家单季营业利润超过 100 万亿韩元的科技公司。[^S270]争论的焦点已经从三星能否通过英伟达（NVIDIA）认证，转向其定价优势能维持多久，以及扩产将如何影响 2028 年的供应。

![三星 HBM4 产品照片](https://img.kr.news.samsung.com/kr/wp-content/uploads/2026/02/12151545/%EC%82%BC%EC%84%B1%EC%A0%84%EC%9E%90-%EB%B0%98%EB%8F%84%EC%B2%B4-HBM4-%EC%96%91%EC%82%B0-%EC%B6%9C%ED%95%98-1.jpg)

![三星 HBM4 产品与基底裸片](https://img.kr.news.samsung.com/kr/wp-content/uploads/2026/02/12151559/%EC%82%BC%EC%84%B1%EC%A0%84%EC%9E%90-%EB%B0%98%EB%8F%84%EC%B2%B4-HBM4-%EC%96%91%EC%82%B0-%EC%B6%9C%ED%95%98-2.jpg)

![三星 HBM4 量产出货](https://img.kr.news.samsung.com/kr/wp-content/uploads/2026/02/12151658/%EC%82%BC%EC%84%B1%EC%A0%84%EC%9E%90-%EB%B0%98%EB%8F%84%EC%B2%B4-HBM4-%EC%96%91%EC%82%B0-%EC%B6%9C%ED%95%98-4.jpg)

[三星新闻中心 YouTube 频道](https://www.youtube.com/SamsungNewsroom/) - 三星官方频道，发布产品、高管讲话和公司公告。

[三星半导体全球 YouTube 频道](https://www.youtube.com/@SamsungSemiconductorGlobal) - 官方半导体频道，提供存储、代工和器件解决方案的产品视频。

[三星半导体 HBM4 产品页](https://semiconductor.samsung.com/dram/hbm/hbm4/) - 官方 HBM4 交互式发布页面，介绍产品定位与技术参数。

```mermaid
flowchart TB
    AI["AI 加速器需求"] --> HBM["目前 HBM4<br/>2027 年上半年起 HBM4E"]
    AI --> ServerDRAM["8,000 Mbps 服务器 DDR5、SOCAMM2、GDDR7"]
    AI --> NAND["PCIe Gen6 TLC 与大容量 QLC SSD"]
    HBM --> Core["1c DRAM 核心裸片<br/>平泽 P3 / P4，随后 P5"]
    HBM --> Base["4nm 基底裸片<br/>三星代工"]
    HBM --> Pack["天安与温阳封装<br/>温阳新线 2028 年 6 月"]
    Core --> Customers["英伟达、AMD、Google ASIC 项目"]
    Base --> Customers
    Pack --> Customers
    Base --> Taylor["得克萨斯州泰勒<br/>2nm 逻辑、基底裸片、封装"]
    NAND --> Xian["西安 V9 转换，2027 年底前"]
    NAND --> PT["平泽 V9 与 V10"]
```

## 2026 年第三季度后的财务状况

| 指标 | 2025 年第四季度 | 2025 财年 | 2026 年第三季度 | 来源说明 |
|---|---:|---:|---:|---|
| 合并营收（万亿韩元） | 93.8 | 333.6 | 195.3 | 公司业绩[^S151][^S270] |
| 合并营业利润（万亿韩元） | 20.1 | 43.6 | 107.4 | 公司业绩[^S151][^S270] |
| DS 部门营收（万亿韩元） | 44.0 | 无数据 | 147.1 | 公司业绩[^S151][^S270] |
| DS 部门营业利润（万亿韩元） | 16.4 | 无数据 | 106.5 | 公司业绩[^S151][^S270] |
| DS 营业利润率 | 37% | 无数据 | 72% | 推算值 |
| 资本开支总额（万亿韩元） | 无数据 | 52.7 | 29.0 | 2025 财年数据由 2026 年指引推算[^S270][^S346] |

2026 年第三季度的增长主要来自涨价。DRAM 位元出货量增长低至中个位数百分比，价格上涨约 20%；NAND 位元出货量增长中个位数百分比，价格涨幅接近 20%。[^S346]汇率变动使营业利润较上季度减少约 10 万亿韩元。[^S346]对于 2026 年第四季度，公司指引 DRAM 位元增长 15% 至接近 20%，NAND 位元增长约 15%。[^S346]截至 12 月 28 日，2026 年第四季度初步业绩尚未公布。

负责手机、电视和家电的设备体验（DX）部门同季亏损 0.8 万亿韩元，管理层预计零部件成本将在整个 2027 年持续拖累该部门。[^S270][^S346]因此，三星内部存在部分对冲：存储器降价会减轻 DX 的压力，同时损害负责半导体的 DS 部门，但两者的规模相差悬殊。

## 战略地位

三星是 HBM 市场中的一体化供应商。它主张，未来的 HBM 是一种需要多环节协同的产品，涵盖存储单元、逻辑基底裸片、代工工艺、封装、供电和散热路径。2026 年 2 月发布 HBM4 时，三星称自己是唯一覆盖上述全部环节的制造商，并认为基底裸片的重要性逐代上升。[^S152]

2026 年的业绩支持其中一部分说法。三星以自家 4 nm 工艺共同开发 HBM4 基底裸片，其代工业务称基底裸片销售改善了盈利。[^S270][^S346]公司在 2026 年第三季度实现了 HBM 份额与整体 DRAM 份额持平的目标，处于原定下半年计划的前段。[^S346]时点也有帮助：签约较晚的合同价格更高，而 SK 海力士与英伟达的长期安排使其 HBM4 价格略低。[^S295][^S467]10 月的媒体报道称，三星 HBM 报价约为每 Gb 4.50 美元，SK 海力士为 3.60–3.80 美元，美光为 4 美元，但未披露规格或条款。[^S467]

目前的证据尚不能说明，一体化本身就能赢得订单。供应紧张、HBM4 良率得到验证以及签约较晚，对任何通过认证的厂商都会有利。

## 产品组合

| 产品系列 | 2026 年底状态 | 竞争焦点 |
|---|---|---|
| HBM4 | 占 2026 年第三季度 HBM 销售额的 60%；2027 年 HBM 已按约定价格售罄[^S346] | SK 海力士和美光的 HBM4 扩大供应后，能否守住价格 |
| HBM4E | 2026 年 5 月送样；计划 2027 年上半年量产，下半年放量[^S346] | 加速器配置仍未确定；买家正在考虑减少单颗器件的 HBM 用量[^S297] |
| HBM3E | 据 TrendForce，受 Google ASIC 需求带动而增长[^S295] | 涨价年份中的老产品 |
| 服务器 DDR5、SOCAMM2、GDDR7 | 重点发展 8,000 Mbps 及更快的 DDR5[^S346] | 最大的利润来源；易受合约价转向影响 |
| 企业级 SSD | 2026 年第二季度营收份额 35.1%，在 TrendForce 排名中居首[^S469] | 预计 NAND 合约价自 2027 年第一季度起下跌[^S293] |
| 代工基底裸片 | 4 nm 已量产；下一代开发中[^S346] | 英伟达的 NVHBM 将把控制器逻辑移入客户自定义的基底裸片[^S298] |

三星产品页标注 HBM4 速率最高 13 Gbps，带宽 3,300 GB/s，约为上一代的 2.7 倍，I/O 引脚为 2,048 个。[^S153]该页面还宣称能效提高约 40%，热阻降低 10%，散热能力提高 30%。[^S153]发布公告给出的稳定工作速率为 11.7 Gbps，12 层堆叠容量为 24–36 GB，并可扩展至 16 层 48 GB。[^S152]以上均为厂商数据。

## HBM 的追赶与重整

恢复过程分为四步。2025 年第三季度，HBM3E 已供应所有相关客户，HBM4 同步送样。[^S154]2026 年 2 月，三星宣布 HBM4 量产并出货。[^S152]随后，HBM4 营收在 2026 年第三季度增至三倍以上。[^S346]12 月，Counterpoint 的市场数据证实了份额变化。[^S277]

良率是其中最不确定的一环。韩国媒体报道称，到 9 月初，HBM4 良率已接近 80%，六个月前约为 60%；三星未披露具体数字。[^S482]同一批报道称，三星 HBM 晶圆投片量约为 15 万片/月，其中一半用于 HBM4。[^S482]

HBM4E 的时间表有所提前。三星指引 2027 年上半年量产，下半年放量。[^S346]12 月的媒体报道称，量产时间已提前到 2027 年 3 月，首批核心裸片晶圆已经投片。[^S468]Aju Press 报道称，三星将投资 20 万亿韩元以上，在 P3、P4 和 P5 为 HBM4E 提供最高 16 万片/月的产能；但一名消息人士告诉该媒体，这两个数字都无法证实。[^S467]SK 海力士 12 月 27 日的公告使三星无法再以率先量产自居，不过两家公司的放量都取决于同一批加速器的上市时间。[^S282]

对于 HBM5，三星在 Computex 2026 上展示了采用 Heat Path Block 散热技术的样机，这是一种把热量从堆叠中导出的导热柱结构；公司还表示，基底裸片将采用自家 2 nm 工艺。[^S062]《首尔经济日报》（Seoul Economic Daily）报道称，HBM5 的目标时间为 2028 年。[^S480]

## 制造布局

平泽（Pyeongtaek）是三星存储器生产的中心。P4 的空间可容纳四个洁净室：第三个已于 2026 年 10 月启用，第四个尚待建设。[^S468]《韩国时报》（The Korea Times）称，P4 第三期和第四期产能各为 5 万片/月，P5 第一期为 10 万片/月。[^S470]三星在 HBM4 发布时称 P5 将从 2028 年起成为核心 HBM 基地，目前的报道则称其首个洁净室将于 2028 年上半年启用。[^S152][^S468]Aju Press 估计，2026 年底三星 DRAM 总产能为 75 万片/月。[^S467]

封装是第二个制约因素。2026 年 11 月 12 日，三星在温阳动工建设规划中五条 HBM 产线的第一条。该计划总投资 46 万亿韩元，其中 40 万亿韩元用于设备，首条产线定于 2028 年 6 月投产。[^S465]在此之前，2027 年的 HBM 增长只能依靠天安（Cheonan）和温阳的现有空间。

泰勒（Taylor）工厂与存储业务的关联在于基底裸片。三星表示，泰勒的洁净室已投入运行，设备正在安装，并已投入晶圆进行产线调试，将于 2027 年投产。[^S346][^S270]这晚于公司在 2025 年 10 月所说、2026 年 4 月媒体再次引述的 2026 年启动时间。[^S154][^S070]2026 年 12 月 16 日，三星把得克萨斯州的计划投资从 370 亿美元提高到最多 1,330 亿美元，其中 750 亿美元用于在泰勒再建三座晶圆厂，生产 2 nm 以下逻辑芯片、HBM 基底裸片和先进封装产品。[^S466]按该计划，DRAM 生产仍留在韩国。

更长期的承诺金额更大，但确定性较低。作为韩国政府 2026 年 6 月计划的一部分，三星和 SK 海力士各承诺投资 400 万亿韩元，在韩国西南部新建晶圆厂，但未给出开工日期。[^S156][^S470]

## NAND 与 AI 存储

三星仍是最大的 NAND 供应商，2026 年第三季度营收为 280 亿美元。[^S276]管理层认为 AI 需求有两个来源：键值缓存（KV cache）增长带动高速 TLC 硬盘；个人 AI 智能体为每位用户配置虚拟机，则更适合采用 QLC。[^S346]

路线图分为三部分：

- **V9** 是目前的主力量产节点。一款 256 TB 硬盘计划于 2027 年初推出，采用 2 Tb V9 QLC 裸片，每个堆叠含 32 颗裸片。[^S346]
- **V10** 采用晶圆键合。管理层称，截至 2026 年第三季度，V10 TLC 已具备量产条件。[^S346]公司尚未给出放量时间。
- **西安**工厂正在转换为 V9。报道称，到 2027 年 11 月，二厂的 V9 产出将从约 1 万片/月提高到 5 万片/月，总产能不增加。[^S469]

西安工厂面临监管风险。据《首尔经济日报》报道，当地两座晶圆厂的产能约为 10 万片/月，平泽的 NAND 产能则为 20 万片/月。[^S469]设备须取得美国年度许可，截至资料截止日，2027 年的许可状态尚未确认。[^S265]待生效的《出口管制现代化法案》（Export Controls Modernization Act）包含一项豁免，西安工厂作为现有外资晶圆厂可能符合条件。[^S291]

NAND 业务应按周期性业务建模。TrendForce 预计合约价从 2027 年第一季度起下跌，并从第二季度起进入全面下跌。[^S293]

## 竞争定位

与 SK 海力士相比，三星目前在 DRAM 营收上领先，并被预测将在 HBM 上领先。SK 海力士在 2026 年第三季度仍占有更大的 HBM 份额，利润率高于 DS 部门（后者包含代工业务），并率先量产 HBM4E。[^S277][^S269][^S282]

与美光相比，三星以韩国为主的制造布局是一项政治风险。美国官员向两家韩国厂商施压，要求在美国生产存储器；三星的回应是在美国生产逻辑芯片、基底裸片和封装产品。[^S466]美光则从 2027 年起向客户提供美国制造的 DRAM。[^S271]

与长鑫存储（CXMT）相比，三星的风险在于 PC、移动和传统 DRAM，这家中国厂商在 2026 年第三季度占全球市场的 9.1%。[^S275]

内部结构复杂仍是一项代价。存储业务要与代工、显示面板和终端设备业务争夺资本，奖金协议也拉大了部门之间的薪酬差距。[^S487]

## 财务与资本配置

三星预计 2026 年资本开支为 84.4 万亿韩元，其中 DS 部门 76.8 万亿韩元，较 2025 年增加 29.3 万亿韩元。[^S270][^S346]DS 数据包含代工和存储，公司不单独公布存储部分。

这些支出换来的更多是厂房空间，而非近期的位元产量。美国银行（BofA）估计，三星 2026 年 DRAM 资本开支为 300 亿美元，2027 年再增长 32%；另一份引用 Omdia 数据的 IBK 报告则显示，2027 年三星 DRAM 晶圆产出仅增长 1.3%，SK 海力士为 11.9%，美光为 8.3%。[^S489]三星自己的说法与此相近：建筑成本上升、设备预付款增加以及 HBM 裸片面积变大，意味着 2027 年的资本开支对 2028 年位元产量的贡献有限。[^S346]

股东回报随现金流增加。公司估计 2026 年总回报为 90 万亿至 110 万亿韩元。截至 10 月，已计划或完成 35 万亿韩元，其中包括 2026 年第三季度 30 万亿韩元的股息，每股 4,601 韩元。余额以及 2027 年起的政策将在 2027 年 1 月的董事会会议上确定。[^S270]

多年期合同是业绩能见度的主要支撑。截至 10 月，三星已与 10 家主要客户签约，正与另外 10 家谈判，并计划以滚动条款把 60–70% 的中长期产能纳入合同。[^S346]

## 关键指标看板

| 指标 | 最新读数 | 观察要点 |
|---|---|---|
| HBM 营收份额 | 2026 年第三季度 35%（Counterpoint）[^S277] | 要达到 TrendForce 预测的 2027 年 40%，价格和出货量都须提升[^S295] |
| HBM4E 量产 | 计划 2027 年上半年[^S346] | 客户认证，以及 8 层与 12 层产品的比例 |
| 合同覆盖率 | 已签约 10 家客户[^S346] | 向产能的 60–70% 推进的进度 |
| P4 与 P5 | P4 第三个洁净室已启用；P5 为 2028 年上半年[^S468] | 设备交付，尤其是极紫外光刻机（EUV） |
| 温阳产线 | 2028 年 6 月[^S465] | 若核心裸片产量先行上升，2027 年将出现封装缺口 |
| 泰勒 | 2027 年投产[^S270] | 在美国生产基底裸片的进展与代工亏损 |
| 西安许可 | 2027 年状态未确认 | 据报道，V9 设备将于 2027 年 2 月搬入[^S469] |

最重要的指标是 HBM 实现价格与同行的对比。靠供应紧缺赢得的份额，可能随供应追上而消退；如果价格溢价能维持到 2028 年以后，才说明客户认可一体化的价值。

## 运营风险

**多环节协同。** HBM4 要求核心裸片、基底裸片、组装、测试和客户认证同步到位。一体化省去了外部协调，却增加了内部依赖：竞争对手可以把 DRAM 和封装转向别处，而三星代工部门的基底裸片一旦延误，自家的 DRAM 和封装就会闲置。

**劳资关系。** 2026 年 5 月，三星在为期 18 天的总罢工开始前约 90 分钟达成协议，避免了停工。此前 4 月的一次集会有四万多名工人参加，已使夜班晶圆厂产出下降 58%。获批的协议规定，把芯片部门营业利润的 10.5% 以股票形式、1.5% 以现金形式发放，另加平均 6.2% 的加薪。[^S487]简单推算，按 2026 年第三季度的利润水平，12% 的分成每季度将超过 12 万亿韩元。

**散热余量。** 2,048 位接口提高了功率密度。三星公布的能效和散热数据针对的正是这一制约，但加速器厂商认证的是持续负载下的表现，而产品页面并未提供这类数据。[^S153]

**反垄断。** 2026 年 11 月 14 日，三星、SK 海力士和美光未能让美国法院驳回一项指控其限制 DRAM 供应的拟议集体诉讼。法官认为相关指控具有合理性；目前并未认定存在违法行为。[^S314]在公司扩产之际，证据开示可能使产能和配额分配的决策公开。

## 客户认证与商业验证

直到 2026 年年中，一直缺少产品进入客户系统的出货证据。如今从整体上看，证据已经具备：HBM4 占 HBM 营收的大部分，Counterpoint 把份额上升归因于对英伟达和其他大客户的出货，2027 年的订单也已排满。[^S277][^S346]仍未披露的是各客户的占比。TrendForce 认为，2027 年前景取决于英伟达 Rubin Ultra、AMD MI500 系列和 Google ASIC。[^S295]

截至资料截止日，Rubin Ultra 的内存配置尚未公布。TrendForce 称，由于供应紧缺，GPU 和 ASIC 厂商正在考虑减少单颗器件的 HBM 用量，并预计 2027 年 8 层堆叠的每 Gb 价格将比 12 层高 10–20%。[^S297]若转向层数较少的堆叠，单颗加速器的 HBM 支出会下降，而三星每位元所需的基底裸片和封装工序会增加。

## 技术路线图

| 时间 | HBM 与 DRAM | NAND | 逻辑与封装 |
|---|---|---|---|
| 2026 年 | 基于 1c DRAM 的 HBM4；HBM4E 送样[^S346] | V9 量产；V10 具备量产条件[^S346] | 4 nm 基底裸片 |
| 2027 年 | HBM4E 量产；据报道以 1d DRAM 为目标[^S486] | 256 TB QLC 硬盘；西安 V9 转换[^S346][^S469] | 泰勒投产[^S270] |
| 2028 年 | 据报道以 HBM5 为目标；P5 产出[^S480][^S468] | V10 爬坡，日期未披露 | 温阳产线 6 月投产[^S465] |
| 更远期 | 4F² 与 3D DRAM 方案[^S299] | V10 之后的层数未披露 | 2 nm 基底裸片；泰勒新增晶圆厂[^S062][^S466] |

如果 HBM 保持标准化，份额将由封装良率和价格决定。如果 HBM 走向客户定制，基底裸片设计能力的价值将上升，三星的竞争对手除存储厂商外，还将包括台积电以及英伟达自行设计的控制器。

## 即使 HBM 份额落后，三星为何仍然重要

2026 年已公布的每个季度，三星的 HBM 营收都落后，但 DRAM 总营收仍居首位。[^S474]供应紧缺时，客户需要多个货源，而三星拥有最大的 DRAM 晶圆产能。它也是唯一在 HBM、服务器 DRAM、GDDR、LPDDR 和 SSD 上都大规模销售，同时自行制造基底裸片的供应商。即使 2027 年的预测落空、SK 海力士保住 HBM 领先地位，三星仍将决定常规 DRAM 的边际供应和价格。

## 对半导体设备的启示

三星几乎涉及所有设备类别。HBM4 和 HBM4E 需要 1c 图形化、硅通孔（TSV）、晶圆减薄、堆叠、底部填充、量测和测试。V10 使 NAND 设备清单新增晶圆键合。仅温阳一地，就分阶段规划了 40 万亿韩元的设备支出。[^S465]据报道，三星已在洁净室落成前为 P5 订购光刻设备；同一报道称，设备交期已延长一倍。[^S486]

## 投资争议

看多理由：2027 年 DRAM 和 HBM 同时居首，HBM 按约定价格售罄，合同覆盖率上升，基底裸片业务盈利，以及 1 月将作出的大规模资本回报决定。

看空理由：DS 部门超过 70% 的利润率前所未有，且依赖价格。TrendForce 预计 DRAM 合约价将在 2028 年下跌，最早可能始于 2027 年第四季度；NAND 价格已经转向；而 P4、P5、温阳和泰勒恰在这一时期增加固定成本。[^S294][^S293]与利润挂钩的奖金可略微缓冲下行，但也会固定分走一部分上行收益。

在本数据库中，三星是与 SK 海力士抗衡的一体化厂商。2026 年的表现说明，规模与耐心可以追回失去的一代产品；2027 年将检验这能否转化为持久的定价能力。

## 来源

[^S151]: Samsung Electronics Announces Fourth Quarter and FY 2025 Results, Samsung Global Newsroom, published 2026-01-29, https://news.samsung.com/global/samsung-electronics-announces-fourth-quarter-and-fy-2025-results
[^S152]: Samsung Electronics begins mass production and shipment of HBM4, Samsung Newsroom Korea, published 2026-02-12, https://news.samsung.com/kr/%EC%82%BC%EC%84%B1%EC%A0%84%EC%9E%90-%EC%84%B8%EA%B3%84-%EC%B5%9C%EC%B4%88-%EC%97%85%EA%B3%84-%EC%B5%9C%EA%B3%A0-%EC%84%B1%EB%8A%A5%EC%9D%98-hbm4-%EC%96%91%EC%82%B0-%EC%B6%9C%ED%95%98
[^S153]: Samsung HBM4 product page, Samsung Semiconductor Global, Accessed 2026-07-06, no stable page publish date listed, https://semiconductor.samsung.com/dram/hbm/hbm4/
[^S154]: Samsung Electronics Announces Third Quarter 2025 Results, Samsung Global Newsroom, published 2025-10-30, https://news.samsung.com/global/samsung-electronics-announces-third-quarter-2025-results
[^S062]: Samsung shows first HBM5 mockup with Heat Path Block cooling, Tom's Hardware, published 2026-06-03, https://www.tomshardware.com/tech-industry/semiconductors/samsung-shows-first-hbm5-mockup-at-computex-with-heat-path-block-cooling
[^S156]: South Korea unveils $520 billion Samsung/SK hynix memory investment plan, Tom's Hardware, published 2026-06-29, https://www.tomshardware.com/tech-industry/semiconductors/south-korea-unveils-usd520-billion-investment-plan-with-samsung-and-sk-hynix-to-expand-memory-chip-dominance-plan-includes-four-new-fabs-and-hbm-facilities-amid-strong-government-support
[^S070]: Samsung inches closer to opening $17B Taylor, Texas chip factory, MySA, published 2026-04-30, https://www.mysanantonio.com/business/article/samsung-chip-factory-taylor-texas-22232085.php
[^S265]: U.S. grants Samsung and SK hynix 2026 licenses for chipmaking tool shipments to China, Tom's Hardware, published 2025-12-30, https://www.tomshardware.com/tech-industry/us-grants-samsung-and-sk-hynix-2026-licenses-for-chipmaking-tool-shipments-to-china
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S270]: Samsung Electronics Announces Third Quarter 2026 Results, Samsung Global Newsroom, published 2026-10-29, https://news.samsung.com/global/samsung-electronics-announces-third-quarter-2026-results
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S275]: SK hynix gains DRAM share as industry revenue jumps 24.5% to $192.6 billion (reproduces TrendForce ranking table), MLQ.ai, published 2026-12-01, https://mlq.ai/news/sk-hynix-gains-dram-share-as-industry-revenue-jumps-245-to-1926-billion/
[^S276]: Global Top Five NAND Flash Suppliers' Combined Revenue Rose by 25.2% QoQ in 3Q26, TrendForce, published 2026-12-02, https://www.trendforce.com/presscenter/news/20261202-13336.html
[^S277]: Gap between SK, Samsung in HBM market share narrows to single digits (Counterpoint data), The Korea Times, published 2026-12-13, https://www.koreatimes.co.kr/business/tech-science/20261213/gap-between-sk-samsung-in-hbm-market-share-narrows-to-single-digits
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S291]: US Senate Passes Tighter Chip Equipment Export Controls on China, The Elec, published 2026-12-22, https://www.thelec.net/news/articleView.html?idxno=16622
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S295]: Samsung Poised to Reclaim HBM Revenue Leadership in 2027, TrendForce, published 2026-12-24, https://www.trendforce.com/presscenter/news/20261224-13372.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S298]: Nvidia unveils NVHBM to design HBM controller in-house, Digital Today, published 2026-08-27, https://www.digitaltoday.co.kr/en/view/97038/nvidia-unveils-nvhbm-to-design-hbm-controller-in-house
[^S299]: Micron's Technology Webinar Routes DRAM Scaling to 3D, Futurum Group, published 2026-10-26, https://futurumgroup.com/insights/micron-accelerates-3d-dram-from-a-fifth-consecutive-node-of-process-leadership/
[^S346]: Samsung Electronics Q3 2026 Earnings Call Transcript, ROIC AI, published 2026-10-29, https://www.roic.ai/quote/KRX-005930/transcripts/2026-year/3-quarter
[^S465]: AI bust? Korea presses on with chip republic despite Huang setback, Aju Press, published 2026-11-13, https://www.ajupress.com/view/20261113111917578
[^S466]: Samsung Electronics raises Texas chip investment to 180 trillion won, The Kyunghyang Shinmun, published 2026-12-17, https://www.khan.co.kr/en/article/202612171728027/
[^S467]: Samsung's slow start in the HBM race may pay off, Aju Press, published 2026-12-22, https://www.ajupress.com/view/20261222162622116
[^S468]: Samsung Pulls HBM4E Launch Forward by Three Months, Eyes 43% Share in 2027, Seoul Economic Daily, published 2026-12-14, https://en.sedaily.com/business/2026/12/14/samsung-pulls-hbm4e-launch-forward-by-three-months-to
[^S469]: Samsung Reportedly to Complete Xi'an Fab Upgrade for V9 NAND by Late 2027 amid Rising AI SSD Demand, TrendForce News, published 2026-11-24, https://www.trendforce.com/news/2026/11/24/news-samsung-reportedly-to-complete-xian-fab-upgrade-for-v9-nand-by-late-2027-amid-rising-ai-ssd-demand/
[^S470]: Samsung, SK chip investment timelines leave room for adjustment, The Korea Times, published 2026-06-30, https://www.koreatimes.co.kr/business/companies/20260630/samsung-sk-chip-investment-timelines-leave-room-for-adjustment
[^S314]: U.S. Judge Rejects Samsung, SK hynix, Micron's DRAM Price-Fixing Dismissal Bid, Citing Plausible Collusion, TrendForce News, published 2026-11-16, https://www.trendforce.com/news/2026/11/16/news-u-s-judge-rejects-samsung-sk-hynix-microns-dram-price-fixing-dismissal-bid-citing-plausible-collusion/
[^S474]: Global DRAM and HBM Market Share: Quarterly, Counterpoint Research, published 2026-12-10, https://counterpointresearch.com/en/insights/global-dram-and-hbm-market-share
[^S480]: Samsung Set to Overtake SK hynix in HBM After DRAM Reversal (Counterpoint data), Seoul Economic Daily, published 2026-12-26, https://en.sedaily.com/business/2026/12/26/samsung-set-to-overtake-sk-hynix-in-hbm-after-dram-reversal
[^S482]: Micron Reportedly to Add 60K HBM Wafers/M, Reaching 100K by Year-End, TrendForce News, published 2026-09-04, https://www.trendforce.com/news/2026/09/04/news-micron-reportedly-to-add-60k-hbm-wafersm-reaching-100k-by-year-end-to-narrow-gap-with-samsung-sk-hynix/
[^S486]: Samsung, SK hynix Reportedly Race for ASML EUV Amid 2027–2028 Shortages, TrendForce News, published 2026-11-10, https://www.trendforce.com/news/2026/11/10/news-samsung-sk-hynix-reportedly-race-for-asml-euv-amid-2027-2028-shortages-orders-worth-up-to-krw-20t-each/
[^S487]: Samsung chip workers vote to accept $340,000 average bonus, ending months-long strike threat, Tom's Hardware, published 2026-05-27, https://www.tomshardware.com/tech-industry/samsung-chip-workers-vote-to-accept-340000-average-bonus-ending-months-long-strike-threat
[^S489]: Samsung's DRAM investment to nearly triple as production gains lag, The Korea Herald, published 2026-12-02, https://www.koreaherald.com/article/10956800
