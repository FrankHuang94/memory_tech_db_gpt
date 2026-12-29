# 交易、上市、诉讼与 2027 年催化事件

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../11-reference/03-deals-litigation-catalysts.md)

本章记录影响存储器估值与供给的交易、法院裁决和已排定事件，说明签了什么、由谁签署、哪些仍未确定。经营业绩见各厂商概况，政策细节见[地缘政治与出口管制](../10-macro-drivers/03-geopolitics-export-controls.md)。

## 核心要点

- 两宗创纪录的上市为 2026 年扩产提供了资金。SK 海力士于 7 月 10 日通过美国存托凭证（ADR）募资 265 亿美元，长鑫存储（CXMT）于 7 月 27 日在上海科创板至少募资 579 亿元人民币。[^S630][^S631]
- 铠侠股权易手。贝恩资本于 2026 年 7 月确认退出，由 SK 海力士出资的特殊目的公司在 8 月以 14.19% 的持股成为第一大股东。[^S429][^S615]
- 客户开始预付款。美光的 29 份战略客户协议（SCA）附带 410 亿美元的客户财务承诺；苹果承诺约 85 亿美元，采购 2028 年起在弗吉尼亚州生产的 LPDDR5X。[^S300][^S621]
- 美国针对三星、SK 海力士和美光的 DRAM 操纵价格诉讼继续推进，法官于 2026 年 11 月驳回了被告的撤案动议。该裁定只认定指控具备合理性，并未认定存在合谋。[^S314]
- 最先需要关注的日期，是中国工厂设备许可证于 2026 年 12 月 31 日到期，以及《出口管制现代化法案》（Export Controls Modernization Act）成为法律的时点，据报道为 2027 年 1 月 1 日。[^S623][^S624]

## 资本市场与股权

| 日期 | 交易 | 条款 | 解读 |
|---|---|---|---|
| 2025 年 2 月 | 闪迪从西部数据分拆 | 西部数据现为硬盘公司 | 闪迪成为纯 NAND 上市公司；见[铠侠、闪迪与西部数据概况](../06-competitive-landscape/04-kioxia-sandisk-wd-profile.md) |
| 2026 年 3 月 | 美光完成收购力积电铜锣厂 | 公布价约 18 亿美元；2027 年年中起出货[^S076][^S272] | 直接买下洁净室，省去新建时间 |
| 2026 年 7 月 8 日 | 贝恩资本退出铠侠 | 贝恩称已不再持股[^S429] | 2018 年收购案收官，股票减持压力解除 |
| 2026 年 7 月 10 日 | SK 海力士 ADR 上市，代码 SKHY | 1.779 亿份 ADR，每份 149 美元，募资 265 亿美元[^S630] | 据《首尔经济日报》，为外国公司在美最大规模上市；用于扩产 |
| 2026 年 7 月 24 日 | 英伟达（NVIDIA）与 SK 集团签署意向书 | 涵盖 AI 数据中心与存储供应，名义金额超过 5,000 亿美元[^S366] | 是跨多年的意向表述，不是具有约束力的 HBM 订单 |
| 2026 年 7 月 25 日 | 三星与博通签署谅解备忘录 | 存储与代工合作，两家公司估计到 2030 年合计超过 2,000 亿美元[^S635] | 不具约束力；把 HBM 供应与 2nm 代工结合起来 |
| 2026 年 7 月 27 日 | 长鑫存储在科创板上市 | 每股 8.66 元，至少募资 579 亿元人民币；首日收于 49 元[^S631][^S632] | 为中国 DRAM 龙头建设新厂提供公开市场资金 |
| 2026 年 8 月 | SK 海力士出资的公司成为铠侠第一大股东 | BCPE Pangea Cayman2 持股 14.19%，东芝 14.12%[^S615] | 表决权仍受限；2018 年协议规定 SK 海力士在 2028 年前不得超过 15%[^S633] |
| 2026 年 8 月 21 日 | 长江存储（YMTC）申请科创板上市 | 截至 10 月未定发行价与估值；路透社消息人士 11 月 4 日称发行已暂缓[^S288][^S510] | 将为三期工厂及进入 DRAM 提供资金；目前更可能在 2027 年上半年完成 |
| 2026 年 11 月 19 日 | 闪迪一拆八 | 收盘后生效[^S285] | 不改变价值，便于员工持股 |
| 2026 年 11 月 20 日 | SK 海力士宣布转换与铠侠挂钩的债券 | 将 1,290 亿日元债券转为特殊目的公司股份，间接持股约 14%；所查资料未确认已完成交割[^S424] | 由财务持有转为股权；SK 海力士称不谋求管理权 |
| 2026 年 12 月 4 日 | 铠侠回购股份并计划赴美上市 | 2027 年 3 月 31 日前回购最多 25% 的股份，金额最高 2.2 万亿日元[^S425] | 若回购股份不再发行，SK 海力士一方的持股可能超过 15% 的表决权上限 |

```mermaid
flowchart LR
    AI["AI 需求与创纪录利润率"] --> EQ["股权融资<br/>SK 海力士 ADR、长鑫存储 IPO"]
    AI --> PRE["客户预付款<br/>SCA、LTA、苹果协议"]
    EQ --> CAP["2026 至 2030 年<br/>晶圆厂与封装资本开支"]
    PRE --> CAP
    CAP --> SUP["2027 年年中起释放新增位元"]
    SUP --> RISK["若需求放缓则有降价风险"]
    POL["出口管制与许可证"] --> CAP
    LIT["操纵价格诉讼"] --> PRE
```

## 已披露条款的供应协议

| 签约方 | 日期 | 披露条款 |
|---|---|---|
| 美光与 29 家客户 | 截至 2026 年 12 月 | 多年期照付不议协议；按最低价格计算，剩余履约义务（RPO）约 1,720 亿美元；客户财务承诺 410 亿美元[^S300] |
| SK 海力士与 14 家客户 | 2026 年 10 月 | 覆盖 2027–2028 年一半以上产能；期限通常为五年；价格在约定区间内浮动[^S269] |
| 苹果与美光 | 2026 年 12 月 16 日 | 约 85 亿美元；2028 年起在弗吉尼亚州马纳萨斯以 1-alpha 节点生产 LPDDR5X[^S621][^S271] |
| 英伟达与 SK 海力士 | 2026 年 6 月与 7 月 | 多年期存储供应与联合开发；未披露数量[^S366] |

合约机制、价格上下限与预付款的对比见[价格与合约跟踪](../10-macro-drivers/04-memory-pricing-contracts-tracker.md)。

## 诉讼与监管案件

| 案件 | 截至 2026 年 12 月 28 日的状态 | 关注点 |
|---|---|---|
| 美国 DRAM 操纵价格集体诉讼（加州北区法院，2026 年 6 月提起） | 11 月撤案动议被驳回。法院认同仅凭转向 HBM 不足以推断合谋，但认为各项指控合并后具备合理性。[^S314] | 证据开示、集体认证、跟进诉讼 |
| Netlist 诉三星 | 2026 年 8 月 5 日和解，签订五年交叉许可与供货协议[^S370] | 双方已无未决诉讼 |
| Netlist 诉美光 | 2026 年 10 月初和解；美光五年内支付 6 亿美元[^S371] | 双方已无未决诉讼 |
| Netlist 向美国国际贸易委员会提起的 HBM 申诉 | 2026 年 9 月下旬提出，被申诉方为美光、博通、Google 和英伟达；美光其后已和解[^S371] | 其余被申诉方是否和解 |
| 联邦巡回上诉法院关于 Netlist 专利的裁决 | 2026 年 11 月维持三项专利无效的认定，这些专利是美光 4.45 亿美元判决的依据[^S372] | 削弱这些专利对其他公司的效力 |
| MonolithIC 3D 诉 SK 海力士与铠侠，美国国际贸易委员会 337-TA-1492 号调查 | 2026 年 3 月立案，尚未裁决；公告将高带宽内存 DRAM 芯片列为被控产品[^S373] | 若禁止进口，受影响的不只是 SK 海力士，还有加速器厂商 |
| 长鑫存储与 1260H 清单 | 五角大楼在 12 月 28 日提交的公告中，将长鑫存储移出中国军事企业清单，理由是 8 月法院对禾赛所提诉讼的裁决[^S622] | 重新列入的风险；中国以外客户的认证 |

操纵价格案不仅关系到赔偿，也关系到合约。法官把三星和 SK 海力士据称拒绝与常规 DRAM 客户签订长期协议一事，列为支持合谋推断的事实之一。[^S314]供应商如今签订此类协议有商业上的理由，或许也有法律上的理由。

## 催化事件日历

| 日期 | 事件 | 意义 |
|---|---|---|
| 2026 年 12 月 31 日 | 向三星和 SK 海力士在华晶圆厂运送设备的美国年度许可证到期；截至 12 月 28 日无 2027 年续期报道[^S623][^S624] | 影响西安 NAND、无锡 DRAM 和大连 NAND 的产出 |
| 约 2027 年 1 月 1 日 | 《出口管制现代化法案》预计在总统不签署的情况下成为法律[^S290][^S624] | 启动针对盟国设备管制的 150 天期限，对应 5 月底或 6 月初 |
| 2027 年 1 月 | 三星公布初步业绩，随后三星与 SK 海力士公布第四季度完整业绩 | 首次看到 2027 年第一季度合约价与 2027 年资本开支 |
| 2027 年 1 月 | 据 SK 海力士，将发布下一版 HBF 规范[^S405] | 可看出介质时序与合规测试是否得到标准化 |
| 2027 年 1 月 10 日 | 美国关联方规则的暂停期届满，除非正式延长[^S645] | 若不再延长，管制将扩及被列名中国企业的子公司 |
| 2027 年 2 月 14–18 日 | ISSCC，旧金山[^S628] | 经同行评审的 HBM、DRAM 与 NAND 论文 |
| 2027 年第一季度 | SK 海力士龙仁一厂第一期目标完工时间[^S273] | 本轮周期首个大型韩国 DRAM 新洁净室 |
| 2027 年 3 月 15–18 日 | 英伟达 GTC，圣何塞[^S626] | Rubin Ultra 内存配置与定制 HBM 计划 |
| 2027 年第二季度 | 按 TrendForce 预测，NAND 合约价开始全面下跌[^S293] | 检验价格下限与多年期协议的约束力 |
| 2027 年 5 月 9–12 日 | IEEE 国际存储器研讨会，蒙特雷[^S629] | 4F²、3D DRAM 与晶圆键合成果 |
| 2027 年年中 | 美光爱达荷 ID1 产出首批晶圆，铜锣厂开始出货[^S271][^S272] | 美国新增 DRAM 产出的起点 |
| 2027 年 7 月 10 日 | 中美贸易休战到期[^S641] | 中国范围最广的稀土出口规则可能恢复 |
| 2027 年下半年 | 美光 1-delta DRAM 与 G11 NAND 放量[^S271] | 美光首款采用晶圆对晶圆键合的 NAND |
| 2027 年第四季度或 2028 年第一季度 | 常规 DRAM 合约价转跌，分别对应 TrendForce 的悲观情景与基准情景[^S294] | 行业估值的核心问题 |
| 2027 年 12 月 23 日 | 美国联邦采购限制长鑫存储与长江存储零部件的规定生效 | 即使移出 1260H 清单仍然有效；见[中国厂商概况](../06-competitive-landscape/05-chinese-vendors-cxmt-yangtze.md) |

## 使用方法

交易签署、完成或失败时新增一行，并保留原始日期。意向书与有约束力的合同要分开，指控与裁定也要分开。催化事件发生后，把结果写入相应章节，并从本表删除该行。

## 来源

[^S269]: SK hynix Announces 3Q26 Financial Results, SK hynix via PR Newswire, published 2026-10-27, https://www.prnewswire.com/news-releases/sk-hynix-announces-3q26-financial-results-302921407.html
[^S271]: Micron FQ1 2027 Financial Results presentation, Micron Technology, published 2026-12-17, https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1-27-Earnings-Deck.pdf
[^S272]: Micron Technology Form 10-Q for the quarter ended December 3, 2026, U.S. SEC, dated 2026-12-17, https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000044/mu-20261203.htm
[^S273]: SK hynix draft registration statement (Form DRS/A), U.S. SEC, submitted 2026-06-11, https://www.sec.gov/Archives/edgar/data/0002120882/000119312526266801/filename1.htm
[^S285]: Sandisk Reports Fiscal First Quarter 2027 Financial Results, Sandisk via Business Wire/Yahoo Finance, published 2026-10-29, https://finance.yahoo.com/markets/stocks/articles/sandisk-reports-fiscal-first-quarter-200500680.html
[^S288]: YMTC Files for Landmark IPO After Climbing to No. 3 in Global NAND Race, With DRAM Next, Counterpoint Research, published 2026-10-13, https://counterpointresearch.com/en/insights/ymtc-files-for-landmark-ipo-after-climbing-to-no-3-in-global-nand-race-with-dram-next
[^S290]: Trump says he won't sign chip export control bill but will let it become law, ABC News, published 2026-12-28, https://abcnews.com/Politics/trump-sign-chip-export-control-bill-become-law/story?id=139199507
[^S293]: TrendForce: NAND contract prices start falling in Q1 2027, DRAM declines risked from Q4 2027, MobiFacts, published 2026-11-27, https://mobifacts.com/trendforce-memory-price-outlook/
[^S294]: Limited Demand Visibility and Growing Supply Chain Caution Heighten Risk of DRAM Contract Price Declines in 2028, TrendForce, published 2026-11-27, https://www.trendforce.com/presscenter/news/20261127-13327.html
[^S300]: Micron Q1 FY 2027 Earnings: $172B Backlog, Futurum Group, published 2026-12-18, https://futurumgroup.com/insights/micron-q1-fy-2027-contracted-backlog-reaches-172-billion/
[^S076]: Micron signs deal to acquire PSMC Tongluo foundry, PC Gamer, published 2026-01-19, https://www.pcgamer.com/hardware/memory/micron-signs-a-deal-to-acquire-a-chip-foundry-in-taiwan-for-usd1-8-billion-though-it-wont-make-a-dent-in-the-memory-supply-crisis-until-2027-at-the-earliest/
[^S429]: Bain Capital exits Kioxia after chip deal yields big returns, The Japan Times, published 2026-07-09, https://www.japantimes.co.jp/business/2026/07/09/companies/bain-exits-kioxia-big-returns/
[^S615]: SK hynix effectively becomes Kioxia's top shareholder, The Korea Herald, published 2026-08-12, https://www.koreaherald.com/article/10838975
[^S370]: Netlist, Samsung settle multi-venue patent dispute, sign five-year memory patent cross-licensing deal, ip fray, published 2026-08-05, https://ipfray.com/netlist-samsung-settle-multi-venue-patent-dispute-sign-five-year-memory-patent-cross-licensing-deal/
[^S371]: Micron and Netlist settle all patent litigation; Micron to pay $600M for 5-year license, ip fray, published 2026-10-06, https://ipfray.com/micron-and-netlist-settle-all-patent-litigation-micron-to-pay-600m-for-5-year-license/
[^S372]: Federal Circuit Voids Netlist Memory Patents Aimed at Micron, Bloomberg Law, published 2026-11-13, https://news.bloomberglaw.com/ip-law/federal-circuit-voids-netlist-memory-patents-aimed-at-micron
[^S314]: U.S. Judge Rejects Samsung, SK hynix, Micron's DRAM Price-Fixing Dismissal Bid, Citing Plausible Collusion, TrendForce News, published 2026-11-16, https://www.trendforce.com/news/2026/11/16/news-u-s-judge-rejects-samsung-sk-hynix-microns-dram-price-fixing-dismissal-bid-citing-plausible-collusion/
[^S366]: Nvidia and SK Group enter $500 billion AI partnership, Tom's Hardware, published 2026-07-25, https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-and-sk-group-enter-usd500-billion-ai-partnership-plan-to-supercharge-ai-infrastructure-with-next-gen-memory-and-massive-ai-factories
[^S621]: Apple inks $8.5B deal with Micron to buy its American-made memory chips, SiliconANGLE, published 2026-12-17, https://siliconangle.com/2026/12/16/apple-agrees-8-5b-deal-with-micron-to-buy-its-american-made-memory-chips/
[^S622]: Pentagon removes Chinese RAM manufacturer CXMT from its blacklist, Engadget, published 2026-12-29, https://engadget.com/2358525/pentagon-removes-cxmt-blacklist
[^S623]: Samsung, SK hynix face tougher fight to sustain China operations, The Korea Times, published 2026-12-22, https://www.koreatimes.co.kr/business/tech-science/20261222/samsung-sk-hynix-face-tougher-fight-to-sustain-china-operations
[^S624]: Trump Won't Sign Chip Export Law; Samsung, SK hynix China Fab Licenses Expire Day Before It Starts, Tech Times, published 2026-12-28, https://www.techtimes.com/articles/333086/20261228/trump-wont-sign-chip-export-law-samsung-sk-hynix-china-fab-licenses-expire-day-before-it-starts.htm
[^S626]: FAQs about the Conference, NVIDIA GTC San Jose 2027, NVIDIA, accessed 2026-12-29, https://www.nvidia.com/gtc/faq/
[^S628]: ISSCC 2027 home page, IEEE Solid-State Circuits Society, accessed 2026-12-29, https://www.isscc.org/
[^S629]: 2027 IEEE International Memory Workshop home page, IEEE Electron Devices Society, accessed 2026-12-29, https://ewh.ieee.org/soc/eds/imw/
[^S630]: SK hynix Debuts on Nasdaq, Pledges U.S. Investment, Seoul Economic Daily, published 2026-07-11, https://en.sedaily.com/finance/2026/07/10/sk-hynix-debuts-on-nasdaq-pledges-us-investment
[^S631]: CXMT's 471% STAR Debut Makes It China's Top Listed Firm, TrendForce News, published 2026-07-27, https://www.trendforce.com/news/2026/07/27/news-cxmts-471-star-debut-makes-it-chinas-top-listed-firm-reshaping-global-memory-dynamics/
[^S632]: CXMT Lists on the STAR Market as China's DRAM Localization Enters a Capital-Intensive Expansion Phase, TrendForce DataTrack, no publish date shown on page, https://datatrack.trendforce.com/blog/content/61608/cxmt-lists-on-the-star-market-as-chinas-dram-localization-enters-a-capital-intensive-expansion-phase
[^S633]: SK hynix is now Kioxia's biggest shareholder, but taking control won't be easy, TechSpot, published 2026-08-14, https://www.techspot.com/news/113474-sk-hynix-now-kioxia-biggest-shareholder-but-taking.html
[^S373]: Certain NAND and DRAM Memory Chips; Institution of Investigation 337-TA-1492, U.S. International Trade Commission via Federal Register, published 2026-03-30, https://www.govinfo.gov/content/pkg/FR-2026-03-30/pdf/2026-06113.pdf
[^S405]: SK hynix to publish new HBF specification in January and expand cooperation with Google (in Korean), iNews24, published 2026-12-02, https://www.inews24.com/view/2033187
[^S424]: SK hynix to convert Kioxia bonds to become Japanese NAND firm's largest indirect shareholder, Korea JoongAng Daily, published 2026-11-20, https://www.koreajoongangdaily.com/business/sk-hynix-to-convert-kioxia-bonds-to-become-japanese-nand-firms-largest-indirect-shareholder/12983073
[^S425]: Kioxia shares surge on $13.7 bln buyback, U.S. listing plans, Investing.com via Yahoo Finance, published 2026-12-07, https://finance.yahoo.com/markets/stocks/articles/kioxia-shares-surge-13-7-035243314.html
[^S635]: Samsung Electronics and Broadcom Expand Strategic Collaboration Across Memory and Foundry Technologies, Samsung Global Newsroom, published 2026-07-25, https://news.samsung.com/global/samsung-electronics-and-broadcom-expand-strategic-collaboration-across-memory-and-foundry-technologies
[^S510]: Chinese chipmaker YMTC puts IPO on hold as weaker markets weigh, sources say, Reuters via The Standard, published 2026-11-04, https://www.thestandard.com.hk/finance/article/347524/Chinese-chipmaker-YMTC-puts-IPO-on-hold-as-weaker-markets-weigh-sources-say
[^S645]: BIS Extends Suspension of the "Affiliates Rule" Through January 10, 2027, Baker McKenzie, published 2026-11-05, https://sanctionsnews.bakermckenzie.com/bis-extends-suspension-of-the-affiliates-rule-through-january-10-2027/
[^S641]: US-China trade truce extension dispels fears of rare earth ban, Asia Times, published 2026-12-24, https://asiatimes.com/2026/12/us-china-trade-truce-extension-dispels-fears-of-rare-earth-ban/
