# 晶圆厂产能与资本开支跟踪

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../06-competitive-landscape/07-fab-capacity-capex-tracker.md)

## 核心要点

- **2027 年增加的是厂房空间，2028 年增加的是位元产量。** M15X、P4 第三个洁净室、龙仁（Yongin）首个洁净室、爱达荷州（Idaho）ID1 和铜锣（Tongluo）都在 2026 年底至 2027 年间启动或爬坡。P5、广岛（Hiroshima）、美光新加坡 NAND 晶圆厂、M17 和温阳（Onyang）新线则都在 2028 年。[^S269][^S468][^S272][^S465]
- **资本开支增速快于产出增速。** 2026 年 DRAM 设备支出预计为 461 亿美元（增长 65%），2027 年再增长 43.2%；而 IBK 引用的 Omdia 数据显示，2027 年 DRAM 晶圆产出的增幅，三星仅为 1.3%，美光为 8.3%，SK 海力士为 11.9%。[^S280][^S489]
- **中国厂商在同一时期扩产。** 据报道，长鑫存储（CXMT）到 2027 年将把产能从约 32 万片/月提高到 42 万片/月，长江存储（YMTC）三厂将在 2026 年底前后启用。[^S485]
- **极紫外光刻（EUV）是最难绕开的瓶颈。** ASML 表示，2027 年和 2028 年的计划供应量都将低于需求。[^S486]
- **供应潮遇上转弱的价格前景。** 在 TrendForce 的基准情景中，DRAM 合约价从 2028 年第一季度起下跌。[^S294]

本章按公司跟踪存储晶圆厂和先进封装厂区，并遵循三条规则。产能以 300 mm 晶圆的月投片量（片/月）计；每项数据都注明属于公司披露、分析师估计还是媒体报道；已宣布的投资与已批准的支出分开列示，洁净室启用也不等同于产出，因为设备安装、认证和良率提升通常还需要几个季度。

```mermaid
gantt
    title 存储器新增产能里程碑，2026 年至 2031 年
    dateFormat YYYY-MM
    axisFormat %Y
    section DRAM 与 HBM
    SK 海力士 M15X 爬坡至满产           :2026-01, 2026-12
    三星 P4 第三个洁净室设备搬入        :2026-10, 2027-12
    SK 海力士龙仁一厂第一期             :2027-02, 2027-12
    美光爱达荷 ID1 首批晶圆             :2027-06, 2028-06
    美光铜锣出货                        :2027-06, 2028-06
    南亚科技 Fab 5A 第一期              :2027-07, 2029-12
    三星 P5 首个洁净室                  :2028-01, 2028-12
    美光广岛洁净室                      :2028-07, 2029-06
    美光爱达荷 ID2 洁净室               :2028-10, 2029-12
    SK 海力士龙仁 Y2                    :2029-06, 2030-12
    美光克莱首批晶圆                    :2030-01, 2031-06
    section NAND
    长江存储三厂启用                    :2026-12, 2027-12
    三星西安 V9 转换                    :2027-02, 2027-11
    美光新加坡 NAND                     :2028-07, 2029-12
    SK 海力士 M17                       :2028-12, 2030-06
    铠侠 K3                             :2029-04, 2030-03
    section 封装
    美光新加坡 HBM 封装                 :2027-01, 2027-12
    SK 海力士 PT7 首个洁净室            :2027-12, 2028-12
    三星温阳 5 号线                     :2028-06, 2029-06
    SK 海力士印第安纳                   :2028-07, 2029-12
    美光马西自有厂房                    :2031-01, 2031-12
```

条形从报道的里程碑时间开始，长度表示典型的爬坡周期，并非公司指引。

## 当前产能

| 公司 | 2026 年 DRAM 产能（片/月） | 2026 年 HBM 投片量（片/月） | NAND 产能（片/月） | 来源标注 |
|---|---:|---:|---:|---|
| 三星 | 72 万–75 万 | 第四季度约 20 万 | 第二季度约 30 万 | 媒体估计[^S476][^S467][^S468][^S469] |
| SK 海力士 | 约 59.5 万 | 15 万–20 万 | 大连约 10 万；清州未见报道 | 媒体估计[^S476][^S482][^S287] |
| 美光 | 约 37 万 | 年底约 10 万 | 未见报道 | 媒体估计[^S476][^S482] |
| 长鑫存储 | 约 32 万 | 尚未量产 | 无 | 媒体报道[^S485] |
| 长江存储 | 约 5,000，开发中 | 无 | 约 20 万 | 媒体报道[^S287] |
| 华邦电子 | 1.5 万，2026 年底增至 2.4 万 | 无 | 仅利基型产品 | 公司表态，经媒体转述[^S463] |

三大厂商均不公布投片量。估计值因来源和日期而异：2026 年 6 月，The Elec 称 SK 海力士约为 55 万片/月，其中无锡约 20 万片/月。[^S464]HBM 数据是分配给 HBM 的晶圆，已包含在 DRAM 总量中。

## 三星

| 厂区 | 产品 | 状态 | 下一次产出 | 产能 | 资本开支与风险 |
|---|---|---|---|---|---|
| 平泽（Pyeongtaek）P1–P3 | DRAM、NAND | 生产中 | P3 产线转为 1c，用于 HBM4E | 据报道转换 3 万–4 万片/月[^S467] | 转换期间停机 |
| 平泽 P4 | 1c DRAM | 第三个洁净室 2026 年 10 月启用；第四个仍空置[^S468] | 第三期 2027 年，第四期 2028 年 | 各 5 万片/月[^S470] | EUV 交付 |
| 平泽 P5 | 用于 HBM 的 DRAM | 在建 | 首个洁净室 2028 年上半年[^S468] | 第一期 10 万片/月[^S470] | 投产时恰逢预测的降价期 |
| 华城（Hwaseong）、器兴（Giheung） | DRAM、逻辑、研发 | 生产中 | 下一代节点开发 | 未见报道 | 2030 年前在器兴投资 20 万亿韩元建研发园区[^S465] |
| 西安 X1 与 X2 | NAND | 转换为 V9；设备 2027 年 2 月到位 | 2027 年 11 月前 V9 达 5 万片/月 | 合计约 10 万片/月，不变[^S469] | 美国年度许可 |
| 温阳与天安（Cheonan） | HBM 封装 | 温阳新线 2026 年 11 月 12 日动工 | 2028 年 6 月[^S465] | 未披露 | 五条产线共 46 万亿韩元[^S465] |
| 得克萨斯州泰勒（Taylor） | 逻辑、HBM 基底裸片 | 洁净室已运行，设备安装中[^S346] | 2027 年投产[^S270] | 未披露 | 计划提高到 1,330 亿美元[^S466] |

泰勒并非 DRAM 晶圆厂。列入本表，是因为基底裸片属于 HBM 供应的一部分，而且 2026 年 12 月的计划包含先进封装。[^S466]据报道，三星的目标是把 HBM 专用 DRAM 产能从 2026 年第四季度的 20 万片/月提高到 2028 年的约 30 万片/月。[^S468]

## SK 海力士

| 厂区 | 产品 | 状态 | 下一次产出 | 产能 | 资本开支与风险 |
|---|---|---|---|---|---|
| 利川（Icheon）M14、M16 | DRAM | 分别自 2015 年和 2021 年起生产[^S273] | 1c 转换 | 未按厂拆分 | 厂房空间有限 |
| 清州（Cheongju）M15X | HBM、DRAM | 2026 年第一季度起投片[^S273] | 2026 年底达到最大产能[^S269] | 5 万–8 万片/月[^S470][^S464] | 2027 年 HBM 增长的主要来源 |
| 龙仁一厂 | DRAM | 第一期定于 2027 年第一季度 | 第二至第六期 2030 年底前[^S273] | 每个洁净室 6 万片/月，规划六个[^S464] | 31.0 万亿韩元，仅含厂房[^S460] |
| 龙仁 Y2 | DRAM | 2026 年 8 月获批 | 首个洁净室 2029 年 6 月 | 未披露 | 35.2 万亿韩元[^S465] |
| 清州 M17 | NAND[^S064] | 2026 年 8 月获批 | 首个洁净室 2028 年 12 月 | 未披露 | 19.1 万亿韩元[^S465] |
| 清州 P&T7 | HBM 封装 | 在建 | 首个洁净室 2027 年底 | 未披露 | 19.0 万亿韩元，含设备[^S460] |
| 印第安纳州（Indiana） | HBM 封装 | 在建 | 首个洁净室 2028 年下半年 | 未披露 | 5.9 万亿韩元；用地规划诉讼[^S273] |
| 无锡 | DRAM | 生产中 | 1a 节点，EUV 工序在韩国完成[^S287] | 约 20 万片/月[^S464] | 美国年度许可 |
| 大连 | NAND（Solidigm） | 192 层；寻求升级 | 未排期 | 约 10 万片/月[^S287] | 许可延误导致纽约州晶圆厂计划终止[^S471] |

管理层打算在五年内将晶圆产能翻倍。[^S273]The Elec 报道的面向供应商的时间表显示，到 2030–2031 年将达到约 100 万片/月。[^S464]

## 美光

| 厂区 | 产品 | 状态 | 下一次产出 | 资本开支与风险 |
|---|---|---|---|---|
| 博伊西（Boise）ID1 | DRAM | 首批设备已搬入 | 2027 年年中产出首批晶圆[^S271] | 设备交期 |
| 博伊西 ID2 | DRAM | 2026 年起施工 | 洁净室 2028 年底就绪[^S272] | 9 月指引曾称届时已有产出[^S368] |
| 纽约州克莱（Clay） | DRAM，最多四座晶圆厂 | 2026 年 7 月浇筑地基 | 2030 年产出首批晶圆[^S272] | 两项法院申诉[^S272] |
| 纽约州马西（Marcy） | HBM 与 vHBM 封装 | 2028 年起租用洁净室 | 自有厂房约 2031 年[^S271] | 250 亿美元 |
| 马纳萨斯（Manassas） | 1α DDR4、LPDDR5X | DDR4 于 2026 年投产[^S272] | LPDDR5X 自 2028 年起[^S271] | 苹果项目 |
| 台中（Taichung） | DRAM、HBM | 生产中 | 节点转换 | 美光大部分 DRAM 在台湾生产[^S272] |
| 桃园（Taoyuan）Fab 11E | DRAM、HBM | 2026 年 11 月暂停施工 | 原定 2028 年[^S484] | 45 亿美元；利润分享争议 |
| 铜锣 | DRAM | 2026 年 3 月购自力积电 | 2027 年年中出货；第二个洁净室已开工[^S272] | 收购价 18 亿美元[^S076] |
| 广岛 | 先进 DRAM | 2026 年 7 月动工 | 2028 年下半年[^S272] | 支持节点转换 |
| 新加坡封装厂 | HBM | 9 月时进度快于计划[^S368] | 2027 年初[^S272] | 对 2027 年 HBM 产量至关重要 |
| 新加坡 NAND 厂 | NAND | 2026 年 1 月动工 | 2028 年下半年[^S272] | 十年 240 亿美元[^S167] |
| 古吉拉特邦萨南德（Sanand） | 封装与测试 | 2026 年商业出货[^S272] | 爬坡中 | 仅后道 |

美光 2026 年 DRAM 产出的大部分来自台湾。[^S272]美国、日本和新加坡的项目要到 2028 年以后才能降低这一比例。

## 铠侠与闪迪

| 厂区 | 状态 | 下一步 |
|---|---|---|
| 四日市（Yokkaichi，Y7） | 生产中；在现有晶圆厂扩产[^S286] | BiCS8 占比上升 |
| 北上（Kitakami）K1、K2 | 生产中；在 K2 扩产[^S286] | 先填满剩余空间 |
| 北上 K3 | 场地准备 | 计划 2029 财年投产，按需求分期推进[^S286] |

铠侠把 2026 财年总资本开支提高到约 4,700 亿日元，上一财年为 2,837 亿日元，主要用于第八代和第十代设备；公司称 2027 自然年的产能已全部分配完毕。[^S286]铠侠不公布晶圆产能。四日市和北上的合资协议有效期至 2034 年底。[^S173]

## 中国

| 公司与厂区 | 产品 | 状态 | 产能 | 风险 |
|---|---|---|---|---|
| 长鑫存储合肥，两座晶圆厂 | DRAM | 生产中 | 各约 10 万片/月[^S287] | 没有 EUV |
| 长鑫存储北京 | DRAM | 生产中；二厂处于融资谈判阶段 | 约 10 万片/月[^S287] | 设备管制 |
| 长鑫存储上海与合肥新厂 | DRAM | 2026 年下半年起进设备，2027 年量产 | 可能使总产能超过 60 万片/月[^S287] | 《出口管制现代化法案》（Export Controls Modernization Act） |
| 长江存储一厂与二厂，武汉 | NAND；LPDDR5 开发 | 生产中 | 合计约 20 万片/月[^S287] | 实体清单 |
| 长江存储三厂，武汉 | NAND 与 DRAM | 设备安装中 | 2027 年 5 万片/月，全面达产后 10 万片/月[^S287] | 一半以上设备为国产[^S188] |

该法案于 2026 年 12 月 21 日获国会通过，截至资料截止日尚未确认成为法律。法案涵盖浸没式深紫外光刻（DUV）、热压键合机和维护服务，对中国厂商扩产的拖累，将大于对现有外资晶圆厂的影响。[^S289][^S291]

## 台湾利基型供应商

- **南亚科技**批准在 2026–2029 年向 Fab 5A 投资最多 3,466 亿元新台币。该厂定于 2027 年下半年投片，2028 年达到 3 万片/月，2029 年达到 3.59 万片/月；完整规划为 4.5 万片/月。其 2026 年预算提高到 697 亿元新台币。[^S488]
- **华邦电子**正把高雄（Kaohsiung）厂产能提高到 2.4 万片/月，并规划兴建 Module B 晶圆厂，2029 年投产。[^S463]
- **力积电**已将铜锣厂出售给美光，目前仍是小型 DRAM 供应商，2026 年第三季度自有产品 DRAM 营收为 2 亿美元。[^S272][^S274]

## 公司资本开支

| 公司 | 2025 年 | 2026 年 | 2027 年 | 备注 |
|---|---:|---:|---:|---|
| 三星 DS 部门 | 47.5 万亿韩元 | 指引 76.8 万亿韩元 | 未给指引 | 包含代工；集团合计 84.4 万亿韩元[^S270][^S346] |
| 三星，仅 DRAM | 约 200 亿美元，推算 | 约 300 亿美元 | +32% | 美国银行（BofA）估计[^S489] |
| SK 海力士 | 30.2 万亿韩元 | 指引 40 万亿至 50 万亿韩元区间的上段 | “大幅”增加 | 截至 9 月已支出 31.2 万亿韩元[^S478][^S345] |
| 美光，财年 | 138 亿美元 | 274 亿美元 | 上半年约 240 亿美元，下半年更高 | 扣除补助后净额[^S368][^S272] |
| 铠侠，财年 | 2,837 亿日元 | 指引 4,700 亿日元 | 未给指引 | 总额[^S286] |
| 南亚科技 | 未列出 | 最多 697 亿元新台币 | 属于 3,466 亿元新台币计划的一部分 | 董事会批准[^S488] |

行业总量也指向同一方向。SEMI 预计 DRAM 设备销售额 2026 年为 461 亿美元，2028 年为 788 亿美元；NAND 设备分别为 166 亿美元和 208 亿美元。[^S280]TrendForce 预计 2027 年 NAND 资本开支为 299 亿美元，增长 26.7%。[^S293]这些序列不能相加：公司数据包含厂房，而 SEMI 只统计设备。

## 新增产出时间表

| 时段 | 新增产能 | 对供应的影响 |
|---|---|---|
| 2026 年 | M15X；节点转换；封装测试代工厂（OSAT）与现有封装产线 | HBM4 放量；常规 DRAM 新增很少 |
| 2027 年 | P4 第三期、龙仁第一期、ID1、铜锣、长鑫存储上海厂、长江存储三厂、南亚科技 5A | 首批新增晶圆，集中在下半年 |
| 2028 年 | P4 第四期、P5、广岛、新加坡 NAND、温阳、印第安纳州，年底 M17 | 单年增量最大 |
| 2029 年 | Y2、ID2 产出、K3、华邦电子 Module B | 第二波 DRAM 增量 |
| 2030 年及以后 | 克莱、龙仁其余各期、马西，以及未定日期的韩国西南部晶圆厂[^S470] | 取决于 2028 年前可见的需求 |

## 瓶颈

**洁净室。** 据 KB 证券（KB Securities），新建晶圆厂的工期已从约 18 个月延长到三年以上。[^S489]因此，供应商提前建设厂房，并收购铜锣这类现成厂区。

**EUV。** SK 海力士披露了一份 11.95 万亿韩元的订单，2027 年底前交付；据报道，设备交期已延长一倍。[^S486]美光已向 ASML 预付款，以锁定到本十年末的产能。[^S271]1c、1γ 和 1δ 的爬坡与先进逻辑制程争夺同一批设备。

**后道设备。** 据报道，键合机及相关设备的积压订单已排到两至三年后。[^S486]在位元量相同的情况下，8 层 HBM4E 需要更多堆叠，从而增加键合机和测试设备的需求。

**氦气。** 在 2026 年的冲突导致拉斯拉凡（Ras Laffan）停产之前，卡塔尔供应全球约 30% 的氦气；2025 年，韩国氦气进口的三分之二来自卡塔尔。[^S223]液氦只能储存约六周，因此供应商多元化比囤货更重要。[^S223]

**劳资关系。** 2026 年 5 月，三星在计划中的罢工开始前数小时达成协议。[^S487]美光桃园工程暂停表明，利润分享争议如今也会延误产能建设。[^S484]

**HBM 晶圆消耗比（trade ratio）。** 美光称，HBM4E 每位元消耗的晶圆约为标准 DRAM 的四倍，HBM5 将升至五倍以上。[^S271]HBM 占比上升，会使新增晶圆在进入常规市场之前就被消化。

## 供应潮对 2028 年及以后意味着什么

供应商与预测机构如今公开持不同看法。SK 海力士预计到 2030 年需求都将超过供应。[^S269]美光认为 2027 年和 2028 年 DRAM 供应将比 2026 年更紧张。[^S271]TrendForce 的基准情景则是，合约价在 2027 年下半年走平，从 2028 年第一季度起 DRAM 各品类全面下跌，悲观情景从 2027 年第四季度开始。[^S294]它预计 NAND 将最先转向，价格从 2027 年第一季度起下跌。[^S293]

以下三点有助于理解这些分歧。

1. **分期节奏。** SK 海力士和三星都表示会提前建成厂房，并按需求安装设备。[^S345][^S346]已宣布的厂房空间只是供应上限，真正值得关注的信号是设备订单。
2. **合同。** SK 海力士 2027–2028 年一半以上的产能已签长期协议（LTA）。[^S269]已签约的数量能保障产能利用率，但无法保障高于约定下限的价格。
3. **HBM 的吸收作用。** 如果 HBM 增速持续高于常规 DRAM，更高的晶圆消耗比会消化新增晶圆。如果加速器需求放缓，同样的晶圆将转回 DDR5，每减少一个 HBM 位元，就会增加三到四个常规位元。美光在 10-Q 报告中把这种转移列为风险。[^S272]

风险最集中的时期是 2028 年下半年至 2029 年，届时 P5、广岛、ID2、M17 和 Y2 将与中国厂商的新增产能同时释放。如果投资者只需要一个早期指标，应比较 P4、龙仁和 ID1 每季度的设备搬入进度与 2028 年的合同覆盖率。如果设备搬入快于签约量增长，供应过剩的风险会早在现货价反映之前就已上升。

## 更新规则

- 只有在公司申报文件、业绩电话会或具名媒体报道提供依据时，才修改里程碑；若推迟，保留原日期。
- 洁净室启用、首批晶圆和实质性产出，应作为不同事件分别记录。
- 不要把不同机构发布的产能数字相加。
- 份额数据见[市场份额跟踪](06-market-share-tracker.md)；设备需求见 [07-semicap-ecosystem](../07-semicap-ecosystem/03-testing-equipment.md)。

## 来源

[^S064]: SK hynix to invest $712.5 billion in South Korean operations, Tom's Hardware, published 2026-07-02, https://www.tomshardware.com/pc-components/dram/sk-hynix-to-invest-usd712-5-billion-in-south-korean-operations-cheongju-nand-expansion-yongin-semiconductor-cluster-for-dram-detailed
[^S167]: Micron starts building new 3D NAND fab in Singapore, Tom's Hardware, published 2026-01-28, https://www.tomshardware.com/pc-components/ssds/micron-starts-building-new-3d-nand-fab-in-singapore-fab-10b-promises-to-more-than-double-the-companys-local-flash-production-capacity
[^S076]: Micron signs deal to acquire PSMC Tongluo foundry, PC Gamer, published 2026-01-19, https://www.pcgamer.com/hardware/memory/micron-signs-a-deal-to-acquire-a-chip-foundry-in-taiwan-for-usd1-8-billion-though-it-wont-make-a-dent-in-the-memory-supply-crisis-until-2027-at-the-earliest/
[^S173]: Regarding Extension of Yokkaichi Joint Venture Agreement, Kioxia Holdings, published 2026-01-30, https://ssl4.eir-parts.net/doc/285A/tdnet/2745765/00.pdf
[^S188]: China's premier memory-maker YMTC plans two additional Wuhan fabs using homegrown chipmaking tools, Tom's Hardware, published 2026-05, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/semiconductors/ymtc-planms-two-additional-wuhan-fabs
[^S223]: Air Liquide opens Taiwan factory as helium shortage tightens around chip makers, Tom's Hardware, published 2026-04, exact day not captured in accessed search result, https://www.tomshardware.com/tech-industry/semiconductors/air-liquide-opens-taiwan-factory-as-helium-shortage-tightens-around-chip-makers
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S270]: Samsung Electronics Announces Third Quarter 2026 Results, Samsung Global Newsroom, published 2026-10-29, https://news.samsung.com/global/samsung-electronics-announces-third-quarter-2026-results
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S272]: Micron Technology Form 10-Q for the quarter ended December 3, 2026, U.S. SEC, dated 2026-12-17, https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000044/mu-20261203.htm
[^S273]: SK hynix draft registration statement (Form DRS/A), U.S. SEC, submitted 2026-06-11, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526266801/filename1.htm
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S280]: SEMI Forecasts 35.1% Growth in Global Chip Equipment Market This Year, DRAM Tools Up 65%, The Elec, published 2026-12-16, https://www.thelec.net/news/articleView.html?idxno=16486
[^S286]: Kioxia Holdings FY2026 Q2 results presentation, Kioxia, published 2026-10-30, https://ssl4.eir-parts.net/doc/285A/ir_material_for_fiscal_ym4/216829/00.pdf
[^S287]: The state of China's memory industry in 2026, Tom's Hardware, published 2026-11-25, https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache
[^S289]: The Export Controls Modernization Act Passes Congress, Baker McKenzie, published 2026-12-24, https://sanctionsnews.bakermckenzie.com/the-export-controls-modernization-act-passes-congress-tighter-ai-chip-controls-chip-security-requirements-and-more/
[^S291]: US Senate Passes Tighter Chip Equipment Export Controls on China, The Elec, published 2026-12-22, https://www.thelec.net/news/articleView.html?idxno=16622
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S460]: SK hynix Inc. prospectus (Form 424B4), U.S. SEC, dated 2026-07-09, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526299963/d32785d424b4.htm
[^S345]: SK hynix Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-28, https://www.fool.com/earnings/call-transcripts/2026/10/28/sk-hynix-skhy-q3-2026-earnings-call-transcript/
[^S346]: Samsung Electronics Q3 2026 Earnings Call Transcript, ROIC AI, published 2026-10-29, https://www.roic.ai/quote/KRX-005930/transcripts/2026-year/3-quarter
[^S463]: Winbond Says Customers Seek LTAs Through 2030; Adata Expects Even Tighter DRAM Supply in 2027, TrendForce News, published 2026-08-07, https://www.trendforce.com/news/2026/08/07/news-winbond-says-customers-seek-ltas-through-2030-adata-expects-even-tighter-dram-supply-in-2027/
[^S464]: SK hynix Plans to Double DRAM Wafer Capacity by 2030-2031, The Elec, published 2026-06-05, https://www.thelec.net/news/articleView.html?idxno=11059
[^S465]: AI bust? Korea presses on with chip republic despite Huang setback, Aju Press, published 2026-11-13, https://www.ajupress.com/view/20261113111917578
[^S466]: Samsung Electronics raises Texas chip investment to 180 trillion won, The Kyunghyang Shinmun, published 2026-12-17, https://www.khan.co.kr/en/article/202612171728027/
[^S467]: Samsung's slow start in the HBM race may pay off, Aju Press, published 2026-12-22, https://www.ajupress.com/view/20261222162622116
[^S468]: Samsung Pulls HBM4E Launch Forward by Three Months, Eyes 43% Share in 2027, Seoul Economic Daily, published 2026-12-14, https://en.sedaily.com/business/2026/12/14/samsung-pulls-hbm4e-launch-forward-by-three-months-to
[^S469]: Samsung Reportedly to Complete Xi'an Fab Upgrade for V9 NAND by Late 2027 amid Rising AI SSD Demand, TrendForce News, published 2026-11-24, https://www.trendforce.com/news/2026/11/24/news-samsung-reportedly-to-complete-xian-fab-upgrade-for-v9-nand-by-late-2027-amid-rising-ai-ssd-demand/
[^S470]: Samsung, SK chip investment timelines leave room for adjustment, The Korea Times, published 2026-06-30, https://www.koreatimes.co.kr/business/companies/20260630/samsung-sk-chip-investment-timelines-leave-room-for-adjustment
[^S471]: Solidigm cancels planned $45bn memory chip fab in Marcy New York, DatacenterDynamics, published 2026-12, exact day not listed on page, https://www.datacenterdynamics.com/en/news/solidigm-cancels-planned-45bn-memory-chip-fab-in-marcy-new-york/
[^S476]: Perennial No. 3 bets big on US chip revival to close gap with Samsung, SK hynix, The Herald Business, published 2026-12-02, https://biz.heraldcorp.com/article/10956983
[^S478]: Six in 10 SK hynix sales dollars came from U.S. in 2026, Aju Press, published 2026-11-16, https://www.ajupress.com/view/20261116195120572
[^S368]: Micron FQ4 2026 Financial Results presentation, Micron Technology, published 2026-09-30, https://s25.q4cdn.com/621799436/files/doc_financials/2026/q4/Q4-26-Earnings-Deck.pdf
[^S482]: Micron Reportedly to Add 60K HBM Wafers/M, Reaching 100K by Year-End, TrendForce News, published 2026-09-04, https://www.trendforce.com/news/2026/09/04/news-micron-reportedly-to-add-60k-hbm-wafersm-reaching-100k-by-year-end-to-narrow-gap-with-samsung-sk-hynix/
[^S484]: Ongoing labor dispute sees Micron pause construction at its $4.5bn memory fab in Taoyuan Taiwan, DatacenterDynamics, published 2026-11-06, https://www.datacenterdynamics.com/en/news/ongoing-labor-dispute-sees-micron-pause-construction-at-its-45bn-memory-fab-in-taoyuan-taiwan-report/
[^S485]: CXMT, YMTC Ramp Memory Capacity, but China's AI, Cloud Boom Could Soak Up New Supply Through 2027, TrendForce News, published 2026-09-24, https://www.trendforce.com/news/2026/09/24/news-cxmt-ymtc-ramp-memory-capacity-but-chinas-ai-cloud-boom-could-soak-up-new-supply-through-2027/
[^S486]: Samsung, SK hynix Reportedly Race for ASML EUV Amid 2027–2028 Shortages, TrendForce News, published 2026-11-10, https://www.trendforce.com/news/2026/11/10/news-samsung-sk-hynix-reportedly-race-for-asml-euv-amid-2027-2028-shortages-orders-worth-up-to-krw-20t-each/
[^S487]: Samsung chip workers vote to accept $340,000 average bonus, ending months-long strike threat, Tom's Hardware, published 2026-05-27, https://www.tomshardware.com/tech-industry/samsung-chip-workers-vote-to-accept-340000-average-bonus-ending-months-long-strike-threat
[^S488]: Nanya Tech Unveils Up to US$10.7B Fab 5A Investment Plan Through 2029; Targets 10nm-Class DRAM with EUV, TrendForce News, published 2026-08-06, https://www.trendforce.com/news/2026/08/06/news-nanya-unveils-up-to-us10-7b-fab-5a-investment-plan-through-2029-targets-10nm-class-dram-with-euv/
[^S489]: Samsung's DRAM investment to nearly triple as production gains lag, The Korea Herald, published 2026-12-02, https://www.koreaherald.com/article/10956800
