# HBM 厂商路线图：SK 海力士、三星与美光

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../03-hbm-deep-dive/03-hbm-vendor-roadmaps.md)

## 核心要点

- SK 海力士仍在高带宽内存（HBM）市场领先，但领先幅度迅速缩小。Counterpoint 数据显示，2026 年第三季度营收份额为 SK 海力士 44%、三星 35%、美光 21%；一年前两家韩国供应商分别为 56% 和 23%。[^S277]TrendForce 预测，三星将在 2027 年以 40% 取得营收第一，SK 海力士为 32%，美光为 23%。[^S295]
- 三家供应商 2027 年的 HBM 都已售罄。三星称已按商定的目标价格售罄；美光已锁定价格和数量；SK 海力士完成了 2027 年谈判，并称直至 2029 年的 DRAM 和 HBM 产量实际上都已售罄。[^S346][^S271][^S345]
- 2027 年的供应增量来自已有厂址：SK 海力士的 M15X 和 P&T6 改造，三星的 P4 和产线转换，以及美光的铜锣厂和新加坡封装厂。[^S345][^S355][^S348][^S271]
- 新建晶圆厂主要从 2028 年开始产生影响。龙仁（Yongin）首个洁净室定于 2027 年 2 月启用，三星 P5 为 2028 年上半年，美光 ID2 为 2028 年底，广岛厂为 2028 年底。[^S361][^S348][^S271][^S368]
- 基底裸片已与晶圆和封装一样成为约束。据报道，三星存储部门 2027 年每月需要约 3 万片 4nm 等效基底裸片晶圆，是 2026 年的两倍。[^S365]
- 美国的 HBM 生产要到 2029–2031 年才能实现。SK 海力士计划 2029 年下半年在印第安纳州量产；美光选定纽约州马西（Marcy）建设 250 亿美元的封装基地，约 2031 年起投产。[^S350][^S271]

HBM 供应涉及三个层面：前道 DRAM 晶圆、堆叠与封装产能，以及针对客户的认证。厂商可能公布了带宽，却没有足够的堆叠产能；可能建了晶圆厂，却没有足够的封装能力；也可能达到了标准，却仍在等待指名加速器的认证。真正有意义的比较，是看哪家供应商能把晶圆投片、基底裸片、堆叠组装、测试和客户配额转化为通过认证的出货量。

公开的份额估计因方法和时期而异，阅读时应连同日期一起看。对于 2025 年，一份报道给出 SK 海力士 61%、美光 21%、三星 17%，另一份给出 SK 海力士约 57%，而 SK 海力士注册声明文件引用的 IDC 数据为 63.2%。[^S023][^S067][^S273]2026 年的整体走向比任何单一数字都清楚：三星凭借 HBM4 恢复，美光保持约五分之一的市场，SK 海力士让出份额，不过 TrendForce 预计其 2027 年 HBM 营收仍会增长。[^S277][^S295]

```mermaid
gantt
    title HBM 产能与平台时间线（截至 2026 年 12 月）
    dateFormat  YYYY-MM
    axisFormat  %Y
    section SK 海力士
    M15X 爬坡至满产                 :done, sk1, 2026-02, 2026-12
    宣布 HBM4E 8 层量产             :milestone, sk2, 2026-12, 0d
    P&T6 封装改造与爬坡             :sk3, 2026-06, 2027-06
    龙仁 Y1 首个洁净室              :milestone, sk4, 2027-02, 0d
    P&T7 封装与测试厂建设           :sk5, 2026-04, 2028-02
    印第安纳封装厂建设              :sk6, 2026-08, 2028-10
    龙仁 Y2 建设至首个洁净室        :sk7, 2027-07, 2029-06
    印第安纳 HBM 量产               :milestone, sk8, 2029-07, 0d
    section 三星
    HBM4 开始量产                   :milestone, ss1, 2026-02, 0d
    HBM4E 从送样到认证              :ss2, 2026-05, 2027-03
    HBM4E 上半年至下半年爬坡        :ss3, 2027-03, 2027-12
    泰勒一厂投产                    :milestone, ss4, 2027-06, 0d
    P5 首个洁净室（预计）           :milestone, ss5, 2028-03, 0d
    大规模混合键合窗口期            :ss6, 2029-01, 2030-12
    section 美光
    新加坡 HBM 封装首批产出         :milestone, mu1, 2027-01, 0d
    爱达荷 ID1 首批晶圆             :milestone, mu2, 2027-06, 0d
    铜锣厂产品出货                  :milestone, mu3, 2027-06, 0d
    马西项目在租用洁净室试产        :mu4, 2028-01, 2030-12
    爱达荷 ID2 洁净室就绪           :milestone, mu5, 2028-11, 0d
    广岛首批产出                    :milestone, mu6, 2028-11, 0d
    纽约州克莱首批晶圆              :milestone, mu7, 2030-06, 0d
    马西 HBM 封装投产               :milestone, mu8, 2031-06, 0d
```

如果公司只给出半年度或季节，图中的条形和里程碑取其中点。以上为截至 2026 年 12 月下旬的指引。

## 战略格局

新闻标题常把三种约束混在一起。DRAM 晶圆产能决定能生产多少先进裸片，因此向 HBM 分配晶圆会使 DDR、LPDDR 和 GDDR 供应趋紧。后道产能决定有多少裸片可以完成减薄、硅通孔（TSV）连接、堆叠、模塑或底部填充、测试和出货。平台认证则决定哪些堆叠可以供给英伟达（NVIDIA）、AMD、博通、Google、亚马逊、微软或 Meta。

因此，产能新闻容易误导。新建晶圆厂可能两年内都不会影响 HBM。封装厂可以增加 HBM 产出，却不增加晶圆投片。一次认证成功则可能改变现有晶圆的去向。2026 年 3 月，SK 集团会长崔泰源表示，行业晶圆供应比需求低 20% 以上，短缺可能持续四到五年，同时警告过度专注 HBM 会加剧常规 DRAM 短缺。[^S067]到 10 月，SK 海力士已指引供不应求将持续到 2030 年。[^S269]

HBM 占用的晶圆不断增加。TrendForce 估计，HBM 占 DRAM 晶圆投片的比例在 2026 年约为 23%，2027 年约为 30%，届时位元占比约为 13%。[^S297]美光预计，每个 HBM 位元所需晶圆将从 HBM3E 时约为标准 DRAM 的 3 倍，升至 HBM4E 的接近 4 倍和 HBM5 的 5 倍以上。[^S271]因此，仅仅为了维持位元产出，每一代都需要更多产能。

三家供应商进入 HBM4E 时的技术选择也不同。SK 海力士采用 1c DRAM、12nm 基底裸片和 Advanced MR-MUF（批量回流模制底部填充）；三星采用 1c DRAM、自家 4nm 基底裸片和热压非导电膜（TC-NCF）；美光转向 1γ DRAM，基底裸片交由外部代工厂制造。[^S282][^S344][^S347][^S271]这些选择的比较，以及向 8 层堆叠和定制 HBM 的转变，见 [HBM4E、定制 HBM 与基底裸片](06-hbm4e-custom-hbm-base-die.md)。

### 2026 年下半年发生了哪些变化

| 主题 | 2026 年年中的情况 | 2026 年 12 月下旬的情况 |
|---|---|---|
| HBM 领先地位 | SK 海力士遥遥领先；三星被描述为正从 HBM3E 延误中恢复。[^S023] | 2026 年第三季度营收份额差距为 9 个百分点；TrendForce 预测三星 2027 年居首。[^S277][^S295] |
| 领先的 HBM4E 产品 | 两家韩国供应商的 48 GB 12 层样品。[^S344][^S282] | 首个宣布量产的是 32 GB 8 层产品；12 层继续推进。[^S282] |
| 龙仁首座晶圆厂 | 预计 2027 年 5 月投产。[^S064] | 首个洁净室定于 2027 年 2 月；第二座晶圆厂已获批。[^S361] |
| 三星泰勒 | 一期目标为 2026 年底。[^S070] | 2027 年投产；正在装机，并投入用于产线调试的晶圆。[^S270][^S346] |
| 美光美国 HBM 封装 | 被认为位于爱达荷州。[^S072] | 纽约州马西，约 2031 年；此前从 2028 年起使用租用洁净室。[^S271] |
| 美光铜锣厂 | 2027 年下半年形成可观产出。[^S073] | 2027 年年中产品出货。[^S271][^S272] |
| 基底裸片 | 厂商内部的设计选择。 | 成为代工产能分配问题；据报道三星出现短缺，英伟达要求采用台积电 3nm。[^S365] |
| 混合键合 | 三星 2025 年曾承诺用于 HBM4；两家韩国供应商都让它停留在开发阶段。[^S336] | SK 海力士已排除在 HBM4E 上采用；预计三星在 2029–2030 年前后批量采用。[^S336][^S364] |

共同点是：DRAM 产出时间保持不变或提前，混合键合和美国厂址则推迟。

## 产能结构：哪些环节必须扩张

HBM 扩产分为六层，同样一美元资本开支在每一层得到的东西并不相同。

1. **先进 DRAM 晶圆。** HBM4 和 HBM4E 需要在速率、漏电和修复特性上表现良好的领先节点。新晶圆厂要经过洁净室竣工、设备搬入、工艺认证、良率爬坡和客户验证，才能增加供应。HBM 裸片也比标准 DRAM 裸片大，三星预计 HBM4E 和 HBM5 的裸片面积和金属层数还会增加。[^S346]
2. **TSV 与裸片制备。** 裸片要减薄，通孔要成形并填充，还要管理禁布区。SK 海力士的 16 层 HBM4 把核心裸片减薄至 50 µm 以下。[^S336]这一环节的良率损失会相乘，因为一颗坏裸片或一处坏连接就可能毁掉整个堆叠。
3. **基底裸片。** 在 HBM4 之前，这只是次要投入。采用逻辑制程后，它成为代工产能的分配问题；而且在 DRAM 产出相同的情况下，堆叠越矮，所需基底裸片越多。[^S345][^S365]
4. **堆叠与封装。** P&T6、P&T7、印第安纳、美光新加坡和马西都属于这一层。它们不增加晶圆投片，但当晶圆充足而成品堆叠不足时，就可能成为限制环节。
5. **高速测试与已知良品裸片物流。** 堆叠要在裸片、堆叠、封装等层面测试，往往还要在客户板卡上测试。接口位宽、堆叠高度、错误管理和温度筛选都会延长测试时间；定制基底裸片增加的功能，也无法用通用存储测试流程筛查。
6. **客户配额分配。** HBM 提前数年预订。SK 海力士与 14 家客户签有长期协议（LTA），覆盖其 2027 年和 2028 年一半以上的产能。[^S269]美光披露了 29 份照付不议协议，按最低价格计算的剩余履约义务约为 1,720 亿美元，涵盖所有存储产品。[^S300]

## 按瓶颈比较厂商

| 瓶颈 | SK 海力士 | 三星 | 美光 |
|---|---|---|---|
| 2026 年第三季度 HBM 营收份额（Counterpoint） | 44%。[^S277] | 35%。[^S277] | 21%。[^S277] |
| 2027 年份额预测（TrendForce） | 32%，2026 年为 45%。[^S295] | 40%，此前为 34%。[^S295] | 23%，此前为 21%。[^S295] |
| 近期 DRAM 晶圆 | M15X 于 2026 年底满产。[^S269] | P4 第三洁净室于 2026 年 10 月启用；产线转换。[^S348] | 铜锣厂 2027 年年中起出货；ID1 于 2027 年年中产出首批晶圆。[^S271][^S272] |
| 下一批 DRAM 晶圆 | 龙仁 Y1 自 2027 年 2 月起；Y2 自 2029 年 6 月起。[^S361] | P5 首个洁净室预计 2028 年上半年。[^S348] | ID2 洁净室 2028 年底；广岛 2028 年底产出；克莱 2030 年。[^S271][^S368] |
| 封装与测试 | P&T6 于 2027 年上半年爬坡；P&T7 为 2027 年底至 2028 年初；印第安纳为 2029 年下半年。[^S355][^S350] | 自有产能；计划在平泽建设约 50 台设备的混合键合产线。[^S364] | 新加坡 2027 年初；马西约 2031 年。[^S368][^S271] |
| 基底裸片 | 标准 HBM4E 用 12nm；据报道定制版用 3nm。[^S282][^S353] | 自家 4nm；据报道短缺；HBM5 用 2nm。[^S344][^S365][^S062] | HBM4 为自研；HBM4E 起用外部代工厂。[^S353] |
| 2027 年承诺 | 谈判已完成。[^S345] | 已售罄。[^S346] | 已售罄，价格和数量锁定。[^S271] |
| 主要风险敞口 | 与英伟达的供货安排使 HBM4 定价偏低。[^S295] | 在基底裸片短缺时，把 HBM4E 和定制样品转为批量。 | 多个厂址同时推进；美国封装时间较晚。 |

三家的优势对应不同瓶颈。SK 海力士的量产记录最深厚，近期产能也最明确。三星可调配的晶圆基础最大，并拥有自家代工厂。美光的地域布局最广，2027 年订单已经锁定。

按年份整理同样的信息，可以看出为什么供应会紧张到 2027 年，以及为什么 2028 年是需要做压力测试的一年：

| 年份 | 与 HBM 相关的前道新增产能 | 与 HBM 相关的后道新增产能 |
|---|---|---|
| 2026 年 | M15X 达到满产；三星 P4 第三洁净室与 1c 转换。[^S269][^S348] | 现有产线；P&T6 改造进行中。[^S355] |
| 2027 年 | 龙仁 Y1 首个洁净室；ID1 首批晶圆；铜锣厂出货。[^S361][^S271] | 美光新加坡厂年初产出；P&T6 上半年全面运营；P&T7 首个区域年底启用。[^S368][^S355] |
| 2028 年 | P5 首个洁净室；龙仁 Y1 放量；广岛年底首批产出。[^S348][^S064][^S368] | P&T7 晶圆级封装；印第安纳洁净室；美光在纽约州的租用洁净室。[^S355][^S350][^S271] |
| 2029–2031 年 | 龙仁 Y2；ID2 产出；克莱 2030 年首批晶圆。[^S361][^S271] | 印第安纳量产；马西约 2031 年；三星混合键合形成批量。[^S350][^S271][^S364] |

## SK 海力士：守住份额的领先者

SK 海力士的领先地位，来自它在 2023 年下行周期中持续投资，而三星因 HBM3E 延误失去了在英伟达的势头。[^S023]如今这一领先更多依靠规模和可靠性，而不是独家供应。公司在 2026 年第三季度开始全面出货 HBM4，并预计第四季度 HBM4 的出货量和营收都将超过 HBM3E。[^S269]公司称 HBM4 良率超出计划，客户需求量是其供应能力的两倍以上。[^S345]

份额仍在下降，原因有两点。三星此前难以让 HBM3E 通过英伟达认证，如今 HBM4 已批量出货，美光也在下半年加入。[^S277]TrendForce 还把 SK 海力士 HBM4 价格略低归因于它与英伟达长期以来的供货安排，因此即使出货量扩大，2027 年的营收增长也会受限。[^S295]2026 年 1 月的报道称，它获得了英伟达 Vera Rubin HBM 订单的约 70%。[^S336]两家集团 2026 年 7 月签署的意向书，包括一份与英伟达的多年供应与联合开发协议。意向书 5,000 亿美元以上的总额还涵盖 AI 数据中心，不应视为 HBM 在手订单。[^S366]

### 清州：M15X、P&T6 与 P&T7

M15X 是 2026 年和 2027 年 HBM DRAM 增量的主要来源。该厂定于 2026 年 2 月开始晶圆生产，公司计划年底达到满产。[^S068][^S269]公司指引 2026 年第四季度 DRAM 位元出货量环比增长约 25%，并把 M15X 爬坡和 1c 转换列为原因。[^S345]

后道分两步跟上。P&T6 由原 M8 厂改造而成，据报道 2027 年上半年全面运营，满产后可增加每月 2 万片以上的 HBM 晶圆处理能力。[^S355]P&T7 规模更大，是投资 19 万亿韩元的封装测试厂，2026 年 4 月开工，目标在 2027 年底完工。[^S065]韩媒 The Bell 报道，其晶圆测试区定于 2027 年 10 月启用，晶圆级封装产线定于 2028 年 2 月启用。[^S355]如果 P&T7 延期，M15X 和龙仁的晶圆就无法按计划速度转化为成品堆叠。

M17 不应再计入 HBM 产能。2026 年 7 月的规划提出 100 万亿韩元的清州项目，兼顾 NAND 与 HBM 封装。[^S064]董事会 8 月的批准则把 M17 定为 NAND 晶圆厂，投入 19.1 万亿韩元，2027 年 2 月开工，首个洁净室于 2028 年 12 月启用。[^S361]

### 龙仁

龙仁是长期 DRAM 基地，项目总额 600 万亿韩元，四座晶圆厂的建成时间从 2045 年提前到 2033 年。[^S064]第一座晶圆厂 Y1 的目标是 2027 年 2 月启用首个洁净室；7 月的规划则把投产时间定在 2027 年 5 月。[^S361][^S064]DRAM 晶圆厂通常需要一年到十八个月爬坡，因此对市场的影响将出现在 2028 年和 2029 年。[^S064]

第二座晶圆厂 Y2 于 2026 年 8 月获批，投资 35.2 万亿韩元，用于 HBM 和下一代 DRAM。2027 年 7 月开工，2029 年 6 月启用首个洁净室。[^S361]SK 海力士表示正在加快厂房外壳建设，但洁净室将分阶段启用，设备投入与需求匹配。[^S345]这相当于保留了一项选择权：厂房已经承诺，而如果周期转向，大部分设备支出仍可推迟。

### 印第安纳

SK 海力士于 2026 年 8 月 27 日在西拉法叶（West Lafayette）为封装厂破土动工。洁净室定于 2028 年 10 月启用，HBM 于 2029 年下半年量产，使用从韩国运来的 DRAM 晶圆。[^S350]投资约 38.7 亿美元，获得最高 4.58 亿美元的《芯片法案》补助和 5.7 亿美元贷款支持。[^S350][^S273]它为美国客户提供本土的后段工序，但不改变晶圆供应。

### HBM4E 及以后

12 月 27 日宣布量产 8 层 HBM4E，使 SK 海力士成为这一代首家宣称投产的厂商。[^S282]观察人士认为这批产出属于客户样品，公司此前的指引也是 2027 年全面生产 HBM4E。[^S347]公司在 HBM4E 上继续采用 MR-MUF，并表示混合键合赶不上这一代。[^S336]

## 三星：从恢复转向扩张

一年前，三星 HBM 业务的主题还是重新认证，如今它已成为增长最快的一家。2026 年第三季度，HBM4 销售额环比增至三倍以上，占其 HBM 销售额的 60%；管理层称，HBM 份额已提前追上其整体 DRAM 份额。[^S346]该季度其 DRAM 份额为 37.8%。[^S274]

### HBM4 与 HBM4E 产品路线图

三星于 2026 年 2 月 12 日开始量产并商业出货 HBM4，采用 1c DRAM 和 4nm 基底裸片，速率 11.7 Gb/s，每个堆叠最高 3.3 TB/s。[^S152]直接采用最新的 DRAM 和逻辑节点有风险，但取得了成功。公司称无需重新设计即实现稳定良率。[^S152]6 月，英伟达表示三家供应商都已通过 Vera Rubin 的 HBM4 认证。[^S023]

HBM4E 随后很快跟进。三星于 2026 年 5 月交付 48 GB 的 12 层样品，速率 14 Gb/s，可扩展至 16 Gb/s，并规划 32 GB 的 8 层和 64 GB 的 16 层版本。[^S344]公司指引为 2027 年上半年量产、下半年放量；《首尔经济日报》报道 3 月开始。[^S346][^S348]《韩国经济新闻》（Hankyung）报道，12 层产品已于 9 月底完成英伟达认证，三星未予确认。[^S348]商业上的问题是，在多家客户评估 8 层产品之际，客户是否仍需要批量采购 12 层版本。

韩国媒体援引的业内估计显示，三星 HBM 晶圆投片将从 2026 年的约 18 万片/月增至 2027 年的约 25 万片/月，HBM4 系列产品占其 HBM 出货的比例从约 40% 升至 80%。[^S365]另一项估计认为，2026 年第四季度 HBM DRAM 产能接近 20 万片/月，2028 年升至 30 万片/月。[^S348]两者定义不同，都不是公司数据。

### 平泽 P4 与 P5

近期增量来自 P4。三星于 2026 年 10 月启用该厂第三洁净室，为 HBM 增加 DRAM 产能。[^S348]下一步是 P5：首个洁净室正在建设，预计 2028 年上半年投入运营。[^S348]这与 2026 年 3 月称 P5 将于 2028 年投产的报道一致。[^S067]据报道，三星还计划把 P5 的一部分专门用于制造基底裸片，这不在原计划之内。[^S365]

混合键合设备的部署早于需求。三星正在平泽筹备一条约 50 台裸片对晶圆键合机的产线，Besi 为首选供应商；不过截至 7 月订单尚未最终敲定，大规模生产预计在 2029 年或 2030 年。[^S364]

### 代工、泰勒厂与基底裸片约束

三星的结构性优势在于，一家公司可以同时制造 DRAM 裸片、基底裸片和封装。HBM4 印证了这一点：4nm 基底裸片销售是 2026 年第三季度代工营收增长的动力之一。[^S346]同样的成功也造成了短缺。预计 2027 年存储部门的需求将翻倍至每月约 3 万片 4nm 等效晶圆，三星正在考虑利用器兴（Giheung）、P5 和泰勒第二座晶圆厂的产能。[^S365]

泰勒厂不应计入近期 HBM 产能。第一座晶圆厂已开始运行洁净室、安装设备并投入产线调试用晶圆，定于 2027 年投产。[^S346][^S270]这晚于 4 月重申的 2026 年底目标。[^S070]第二座晶圆厂暂定用于 HBM5 基底裸片，时间接近 2030 年。[^S365]

定制 HBM 将检验这种一体化能延伸多远。三星计划 2027 年推出定制样品，据报道正在为 Meta 开发一款采用 2nm 基底裸片的产品。[^S152][^S365]不过就英伟达的 NVHBM 而言，据报道三星被要求采用台积电 3nm 制程，自家 2nm 作为备选。[^S365]

## 美光：2027 年订单已满，建设项目广泛铺开

2026 年市场扩大，美光的 HBM 份额保持在 21% 左右。[^S277]公司预计 2027 年行业 HBM 营收将增至三倍，接近 2,000 亿美元，自身全年产量已售罄。[^S271]TrendForce 认为其报价处于市场区间的高端。[^S295]

### 产品地位

美光批量出货的 HBM4 是 36 GB 的 12 层产品，带宽超过 2.8 TB/s，采用 1β DRAM，面向 Vera Rubin 设计；48 GB 的 16 层样品也已交付。[^S159][^S158]按位元计，HBM4 应在 2027 年初超过 HBM3E。[^S271]HBM4E 正向多家客户送样，采用 1γ 32 Gb 裸片和外部代工厂制造的基底裸片，速率最高 16 Gb/s。[^S271]

2026 年年中以来最显著的变化是定制业务。美光正与英伟达共同开发 NVHBM，并与另一家大客户签下首个定制 HBM5 项目。[^S271]这类项目需要数年联合工程开发，使排名第三的供应商获得了一个不那么依赖既往份额的切入点。

### 亚洲：铜锣、新加坡与广岛

亚洲项目最先交付。美光于 2026 年 3 月完成 18 亿美元的铜锣厂收购，预计 2027 年年中形成可观的产品出货，早于签约时给出的 2027 年下半年。[^S272][^S073]该厂址带有 30 万平方英尺洁净室，但没有生产设备。[^S076]

新加坡 HBM 封装厂是近期提升 HBM 供应的直接手段，2027 年初首批产出；截至 9 月，洁净室准备工作进度快于计划。[^S368]另一座独立的新加坡 NAND 晶圆厂将于 2028 年下半年开始产出，不应计入 HBM。[^S368]

广岛项目已从规划进入建设阶段。美光于 2026 年夏季为 DRAM 扩建项目破土动工，预计 2028 年底首批产出。[^S368]此前报道称该项目投资 96 亿美元。[^S067]它服务于 HBM4E 和 HBM5，而不是 2027 年的需求。

### 美国：爱达荷与纽约

爱达荷是美国最先增加晶圆产出的地点。在截至 2026 年 12 月 3 日的季度，ID1 开始搬入设备，首批晶圆定于 2027 年年中产出。[^S271]ID2 需要仔细阅读：9 月美光指引 2028 年底产出晶圆，12 月则指引 2028 年底洁净室就绪。[^S368][^S271]洁净室就绪通常比产出早几个季度，因此较新的措辞意味着 ID2 要到 2029 年才能供货。

纽约计划现有两个厂址。克莱（Clay）是晶圆厂，目标在 2030 年产出首批晶圆。[^S271]马西是新的先进封装基地：投资 250 亿美元，约从 2031 年起支持 HBM、vHBM 和边缘推理内存，2028 年起先在租用的 Wolfspeed 洁净室开展开发。[^S271]这确定了美光在美国封装承诺的落地位置，而 2025 年的报道曾把它与爱达荷联系在一起。[^S072]

地域分散有利于重视供应韧性和美国本土含量的客户。但这也意味着，在设备交期延长之际，有六个以上项目同时推进，美光自己也提示了这一点。[^S271]公司指引 2027 财年上半年资本开支约为 240 亿美元。[^S272]

## 合约与资本纪律

这轮扩产的融资方式不同于以往 DRAM 周期，因为客户承担了部分风险。SK 海力士的协议期限通常为五年，价格在约定区间内浮动，并设有预付款等保障措施。[^S269][^S345]美光的协议采用照付不议方式，客户的财务承诺为 410 亿美元。[^S300]三星 2027 年的 HBM 产量已按约定价格售出。[^S346]

这些条款改变了解读扩产公告的方式。SK 海力士预计，为给龙仁配置设备并扩大 1c DRAM，2027 年资本开支将大幅上升，同时承诺 2026 年股东回报约 100 万亿韩元。[^S345][^S269]能够两者兼顾的供应商，是用合约锁定的现金流为扩产提供资金。真正的考验在 2028 年及以后，届时协议之外的产量将与新增晶圆产能同时进入市场。SK 海力士打算把协议覆盖率保持在产能的一半左右，另一半则暴露于市场价格。[^S345]

HBM 利润率也需要放在背景中理解。2026 年 HBM 的利润低于常规 DRAM：一家券商估计 HBM 占 SK 海力士营业利润的 8.4%，另一项估计为三星的 7%。[^S360]同一组估计认为，2027 年 SK 海力士的 HBM 利润将增至三倍以上，占总额的 16.4%。[^S360]因此，与 2026 年相比，2027 年供应商份额提升对盈利的影响更大。

## 2027 年展望

2027 年的需求假设与价格假设非常吻合。TrendForce 预计 HBM 位元出货量增长 50–60%，综合均价上涨 121%。[^S349][^S297]两者相乘，意味着营收将达到约 3.3 至 3.5 倍，接近美光关于市场规模增至三倍的预期。[^S271]由于数量和价格大多已签约，2027 年的不确定性更多在执行和产品结构，而不在需求。

| 供应商 | 2027 年必须做到什么 | 什么会改变预测 |
|---|---|---|
| SK 海力士 | P&T6 在上半年爬坡；HBM4 良率保持稳定；HBM4E 在下半年转为批量。 | 非英伟达订单定价更好，会提高营收份额；Rubin Ultra 若延期，对其冲击最大。 |
| 三星 | 年中前量产 HBM4E；基底裸片供应翻倍；HBM3E 继续供给 Google。 | 即使有 DRAM，基底裸片不足也会限制堆叠产量。 |
| 美光 | 新加坡厂年初产出；HBM4 实现交叉；HBM4E 年底放量。 | 新加坡厂更快爬坡会增加供应；基底裸片代工若延误，会拖慢 HBM4E。 |

堆叠高度是产品结构的主要变量。如果更多客户选定 8 层，各供应商就能用同样的 DRAM 产出交付更多堆叠，但需要更多基底裸片、键合次数和测试时间。SK 海力士表示已为这部分负荷做了规划。[^S345]三星在基底裸片上的风险最大，因为在行业普遍转向 8 层之前，它就已被预测出现短缺。[^S365]美光从 HBM4E 起依赖外部代工厂，因此风险在于供应商的产能分配。[^S353]TrendForce 预计，2027 年 8 层产品每 Gb 售价将比 12 层高 10–20%，可以抵消部分新增成本。[^S297]

风险来自 HBM 合约之外。TrendForce 把 2027 年 AI 服务器出货增长预测下调至 28–29%。[^S296]它还预计，常规 DRAM 合约价在 2027 年下半年走平，从 2028 年第一季度开始下跌；在悲观情景下，下跌从 2027 年第四季度开始。[^S294]这对 HBM 很重要，因为 2028 年的条款将在 2027 年谈判。客户结构也在变化：Omdia 估计，随着 Google、AMD 和其他买家增长，英伟达占 HBM 需求的比例将从 2025 年的 71% 降至 2026 年的 57% 和 2027 年的 43%。[^S362]需求来源更广，可以降低对单一平台的依赖，但各供应商需要通过的认证数量也会成倍增加。

## 对比启示

时间仍是投资上的关键。从现在到 2027 年底，已公布的产能主要来自产线转换、设备填充和封装。大规模新增晶圆产出要到 2028 年和 2029 年才出现，而在 TrendForce 的基准情景中，届时常规产品价格正在下跌。[^S294]SK 海力士和三星都表示，将提前完成洁净室，再按需求安装设备。[^S345][^S346]这种做法降低了过度建设的风险，也意味着下一轮周期中供应的反应速度可能快于本轮。

HBM 资本开支继续使常规 DRAM 供应趋紧。2026 年 4 月的报道已提到，供应商把产能和工程资源转向 AI 内存，挤压了其他产品。[^S077]晶圆消耗比上升会延长这一影响，美光预计 HBM 增长将在 2027 年和 2028 年持续抑制 DRAM 位元供应。[^S271]

基础设施是变化更慢的约束。仅美光的新加坡 NAND 项目就可能需要 400 至 500 台电力变压器，而一般晶圆厂为 100 至 150 台。[^S078]即使设备已经订购，电力、水、熟练技工和装机团队不足仍可能拖延晶圆厂。

## 关注事项

**SK 海力士**
- 2027 年 2 月龙仁首个洁净室启用，以及随后设备搬入的速度。
- 2027 年上半年 P&T6 的产出，以及 P&T7 的完工顺序。
- HBM4E 的商业出货，以及 8 层与 12 层的比例。
- 非英伟达 HBM4 的定价，它决定营收份额是否会降到 TrendForce 预计的水平。

**三星**
- HBM4E 量产时间，对照据报道的 2027 年 3 月和官方指引的 2027 年上半年。
- 器兴和 P5 的基底裸片新增产能。
- 公开具名的定制 HBM 客户，以及所用的代工厂。
- 2028 年上半年 P5 洁净室是否就绪，以及混合键合机订单是否敲定。

**美光**
- 2027 年初新加坡 HBM 厂的首批产出。
- 2027 年年中 ID1 的首批晶圆，以及 ID2 的措辞是否再有变化。
- NVHBM 的里程碑，以及定制 HBM5 客户的身份。
- 铜锣厂面向客户出货的认证。

**政策**
- 美国国会 2026 年 12 月通过的出口管制立法，把热压键合机、TSV 设备和混合键合机纳入设备管制范围。截至资料截止日，尚未确认其已成为法律。[^S289][^S290]本节所述 HBM 产线位于韩国、台湾、日本、新加坡和美国，因此直接影响的是中国 HBM 新进入者和设备厂商。
- 三星和 SK 海力士中国厂的设备供应，依靠美国 2026 年年度许可，有效期为一年；如果供应中断，常规 DRAM 和 NAND 将更加紧张，并争夺同一批工程资源。[^S265]

## 来源

[^S062]: Samsung shows first HBM5 mockup with Heat Path Block cooling, Tom's Hardware, published 2026-06-03, https://www.tomshardware.com/tech-industry/semiconductors/samsung-shows-first-hbm5-mockup-at-computex-with-heat-path-block-cooling
[^S064]: SK hynix to invest $712.5 billion in South Korean operations, Tom's Hardware, published 2026-07-02, https://www.tomshardware.com/pc-components/dram/sk-hynix-to-invest-usd712-5-billion-in-south-korean-operations-cheongju-nand-expansion-yongin-semiconductor-cluster-for-dram-detailed
[^S065]: SK hynix announces nearly $13 billion AI packaging facility, PC Gamer, published 2026-01-13, https://www.pcgamer.com/hardware/memory/in-a-bid-to-meet-the-memory-supply-crisis-head-on-sk-hynix-announces-it-will-invest-nearly-usd13-billion-into-fresh-ai-packaging-facility/
[^S023]: SK hynix passes Samsung as South Korea's most valuable company, Tom's Hardware, published 2026-06-23, https://www.tomshardware.com/tech-industry/sk-hynix-passes-samsung-as-south-koreas-most-valuable-company-on-hbm-demand
[^S067]: SK Group chairman says memory chip shortage will last until 2030, Tom's Hardware, published 2026-03-18, https://www.tomshardware.com/pc-components/dram/sk-group-chairman-says-memory-chip-shortage-will-last-until-2030
[^S068]: SK hynix accelerates 2027 fab plans and starts M15X wafer production, PC Gamer, published 2026-01/02, exact day not captured in accessed search result, https://www.pcgamer.com/hardware/memory/to-meet-tremendous-and-humongous-demand-from-ai-customers-sk-hynix-accelerates-2027-fab-plans-by-three-months-with-an-even-fresher-fab-beginning-wafer-production-next-month/
[^S070]: Samsung inches closer to opening $17B Taylor, Texas chip factory, MySA, published 2026-04-30, https://www.mysanantonio.com/business/article/samsung-chip-factory-taylor-texas-22232085.php
[^S072]: Micron says New York fabs remain on revised timeline and accelerates Idaho, Tom's Hardware, published 2025-11-11, https://www.tomshardware.com/pc-components/dram/microns-new-york-chipmaking-fabs-by-five-years-but-accelerates-second-fab-in-idaho-and-reallocates-chips-act-funding
[^S073]: Micron to buy Taiwanese chip fab for $1.8 billion, Investor's Business Daily, published 2026-01-20, https://www.investors.com/news/technology/micron-to-buy-taiwanese-chip-fab-1-8-billion-ai-demand-dram/
[^S076]: Micron signs deal to acquire PSMC Tongluo foundry, PC Gamer, published 2026-01-19, https://www.pcgamer.com/hardware/memory/micron-signs-a-deal-to-acquire-a-chip-foundry-in-taiwan-for-usd1-8-billion-though-it-wont-make-a-dent-in-the-memory-supply-crisis-until-2027-at-the-earliest/
[^S077]: Samsung and SK hynix warn AI-driven memory shortages could last until 2027 and beyond, Tom's Hardware, published 2026-04-30, https://www.tomshardware.com/tech-industry/artificial-intelligence/samsung-and-sk-hynix-warn-ai-driven-memory-shortages-could-last-until-2027-and-beyond-as-hbm-demand-explodes-customers-already-reserving-supply-years-ahead-while-the-wider-dram-market-begins-to-tighten
[^S078]: Micron's $24 billion Singapore fab could need 500 transformers, Tom's Hardware, published 2026-03-25, https://www.tomshardware.com/pc-components/dram/microns-24-billion-singapore-fab-could-need-500-transformers
[^S152]: Samsung Electronics begins mass production and shipment of HBM4, Samsung Newsroom Korea, published 2026-02-12, https://news.samsung.com/kr/%EC%82%BC%EC%84%B1%EC%A0%84%EC%9E%90-%EC%84%B8%EA%B3%84-%EC%B5%9C%EC%B4%88-%EC%97%85%EA%B3%84-%EC%B5%9C%EA%B3%A0-%EC%84%B1%EB%8A%A5%EC%9D%98-hbm4-%EC%96%91%EC%82%B0-%EC%B6%9C%ED%95%98
[^S158]: Micron Technology, Inc. Reports Record Results for the Third Quarter of Fiscal 2026, Micron Investor Relations, published 2026-06-24, https://investors.micron.com/news-releases/news-release-details/micron-technology-inc-reports-record-results-third-quarter
[^S159]: Micron in High-Volume Production of HBM4 Designed for NVIDIA Vera Rubin, PCIe Gen6 SSD and SOCAMM2, Micron Investor Relations, published 2026-03-16, https://investors.micron.com/news-releases/news-release-details/micron-high-volume-production-hbm4-designed-nvidia-vera-rubin
[^S265]: U.S. grants Samsung and SK hynix 2026 licenses for chipmaking tool shipments to China, Tom's Hardware, published 2025-12-30, https://www.tomshardware.com/tech-industry/us-grants-samsung-and-sk-hynix-2026-licenses-for-chipmaking-tool-shipments-to-china
[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S270]: Samsung Electronics Announces Third Quarter 2026 Results, Samsung Global Newsroom, published 2026-10-29, https://news.samsung.com/global/samsung-electronics-announces-third-quarter-2026-results
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S272]: Micron Technology Form 10-Q for the quarter ended December 3, 2026, U.S. SEC, dated 2026-12-17, https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000044/mu-20261203.htm
[^S273]: SK hynix draft registration statement (Form DRS/A), U.S. SEC, submitted 2026-06-11, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526266801/filename1.htm
[^S274]: Global DRAM Industry Revenue Rises 24.5% QoQ in 3Q26, TrendForce, published 2026-12-01, https://www.trendforce.com/presscenter/news/20261201-13333.html
[^S277]: Gap between SK, Samsung in HBM market share narrows to single digits (Counterpoint data), The Korea Times, published 2026-12-13, https://www.koreatimes.co.kr/business/tech-science/20261213/gap-between-sk-samsung-in-hbm-market-share-narrows-to-single-digits
[^S282]: SK hynix Completes Development and Begins Mass Production of HBM4E, SK hynix Newsroom, published 2026-12-27, https://news.skhynix.com/en/mass-production-hbm4e/
[^S289]: The Export Controls Modernization Act Passes Congress, Baker McKenzie, published 2026-12-24, https://sanctionsnews.bakermckenzie.com/the-export-controls-modernization-act-passes-congress-tighter-ai-chip-controls-chip-security-requirements-and-more/
[^S290]: Trump says he won't sign chip export control bill but will let it become law, ABC News, published 2026-12-28, https://abcnews.com/Politics/trump-sign-chip-export-control-bill-become-law/story?id=139199507
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S295]: Samsung Poised to Reclaim HBM Revenue Leadership in 2027, TrendForce, published 2026-12-24, https://www.trendforce.com/presscenter/news/20261224-13372.html
[^S296]: 2027 AI Server Shipment Growth Forecast Cut to 28–29%, TrendForce, published 2026-12-23, https://www.trendforce.com/presscenter/news/20261223-13370.html
[^S297]: HBM4 Memory Price Forecast: TrendForce Sees $3 to $5.50 Per Gigabit Next Year, Tech Times, published 2026-11-18, https://www.techtimes.com/articles/331031/20261118/hbm4-memory-price-forecast-trendforce-sees-3-550-per-gigabit-next-year-205-now.htm
[^S300]: Micron Q1 FY 2027 Earnings: $172B Backlog, Futurum Group, published 2026-12-18, https://futurumgroup.com/insights/micron-q1-fy-2027-contracted-backlog-reaches-172-billion/
[^S344]: Samsung Electronics Begins Shipment of Industry-First HBM4E Samples, Samsung Global Newsroom, published 2026-05-29, https://news.samsung.com/global/samsung-electronics-begins-shipment-of-industry-first-hbm4e-samples
[^S345]: SK hynix Q3 2026 Earnings Call Transcript, The Motley Fool, published 2026-10-28, https://www.fool.com/earnings/call-transcripts/2026/10/28/sk-hynix-skhy-q3-2026-earnings-call-transcript/
[^S346]: Samsung Electronics Q3 2026 Earnings Call Transcript, ROIC AI, published 2026-10-29, https://www.roic.ai/quote/KRX-005930/transcripts/2026-year/3-quarter
[^S347]: SK hynix Hits HBM4E Mass Production Milestone, Betting on 8-High over 12-High as NVIDIA Demand Reportedly Shifts, TrendForce News, published 2026-12-28, https://www.trendforce.com/news/2026/12/28/news-sk-hynix-hits-hbm4e-mass-production-milestone-betting-on-8-high-over-12-high-as-nvidia-demand-reportedly-shifts/
[^S348]: Samsung reportedly fast-tracks 48GB HBM4E to March 2027, Tom's Hardware, published 2026-12-15, https://www.tomshardware.com/pc-components/dram/samsung-reportedly-fast-tracks-48gb-hbm4e-to-march-2027-second-straight-head-start-over-sk-hynix-despite-nvidias-reported-rubin-ultra-cuts
[^S349]: DRAM Supply to Remain Tight in 2027, Prompting NVIDIA to Lower HBM Configurations for Rubin Ultra, TrendForce via DRAMeXchange, published 2026-08-04, https://www.dramexchange.com/WeeklyResearch/Post/2/12789.html
[^S350]: 'Made in USA' HBM: SK hynix to Start Output in 2029, Seoul Economic Daily, published 2026-08-28, https://en.sedaily.com/international/2026/08/28/made-in-usa-hbm-sk-hynix-to-start-output-in-2029
[^S353]: NVIDIA's NVHBM Reshapes Base Die Strategies: How Micron, Samsung Are Bringing TSMC Into the Fold, TrendForce News, published 2026-10-09, https://www.trendforce.com/news/2026/10/09/news-nvidias-nvhbm-reshapes-memory-makers-base-die-strategies-as-micron-samsung-turn-to-external-foundries/
[^S355]: SK hynix Reportedly Plans New HBM4 Equipment Orders, with P&T6 in Focus Despite NVIDIA Uncertainty, TrendForce News, published 2026-11-16, https://www.trendforce.com/news/2026/11/16/news-sk-hynix-reportedly-plans-new-hbm4-equipment-orders-with-pt6-in-focus-despite-nvidia-uncertainty/
[^S360]: HBM Profit Share at Samsung, SK hynix Reportedly to Fall Below 10% in 2026: Will 2027 Mark a Turning Point?, TrendForce News, published 2026-12-22, https://www.trendforce.com/news/2026/12/22/news-hbm-profit-share-at-samsung-and-sk-hynix-reportedly-to-fall-below-10-in-2026-will-2027-mark-a-turning-point
[^S361]: SK hynix to Invest 54.3 Trillion Won in New Semiconductor Fabs, The Elec, published 2026-08-10, https://www.thelec.net/news/articleView.html?idxno=12918
[^S362]: Nvidia's Grip on AI Memory Is Set to Slip From 71% to 43% (Omdia data), 24/7 Wall St. via Yahoo Finance, published 2026-12-28, https://finance.yahoo.com/technology/ai/articles/nvidia-grip-ai-memory-set-130304358.html
[^S364]: Samsung Reportedly Builds Hybrid Bonding Mass Production Line; Full-Scale Deployment Seen in 2029–2030, TrendForce News, published 2026-07-22, https://www.trendforce.com/news/2026/07/22/news-samsung-reportedly-builds-hybrid-bonding-mass-production-line-full-scale-deployment-seen-in-2029-2030/
[^S365]: Samsung Grapples with HBM Base Die Crunch as Internal Demand Seen Doubling to 30K per Month in 2027, TrendForce News, published 2026-11-25, https://www.trendforce.com/news/2026/11/25/breaking-samsung-grapples-with-hbm-base-die-crunch-as-internal-wafer-demand-seen-doubling-to-30k-per-month-in-2027/
[^S366]: Nvidia and SK Group enter $500 billion AI partnership, Tom's Hardware, published 2026-07-25, https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-and-sk-group-enter-usd500-billion-ai-partnership-plan-to-supercharge-ai-infrastructure-with-next-gen-memory-and-massive-ai-factories
[^S368]: Micron FQ4 2026 Financial Results presentation, Micron Technology, published 2026-09-30, https://s25.q4cdn.com/621799436/files/doc_financials/2026/q4/Q4-26-Earnings-Deck.pdf
[^S336]: Hot Chips 2026: SK hynix pushes hybrid bonding to HBM5 as AI memory hits 775-micron ceiling, Tom's Hardware, published 2026-08-24, https://www.tomshardware.com/tech-industry/semiconductors/sk-hynix-says-hybrid-bonding-wont-be-ready-for-hbm4e-as-ai-memory-runs-into-a-775-micron-ceiling
