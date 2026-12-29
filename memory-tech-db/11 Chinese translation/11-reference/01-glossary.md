# 术语表：中英对照

> **最后更新：** 2026-12-29 · **资料截止：** 2026-12-29
> [英文原文](../../11-reference/01-glossary.md)

本表定义数据库中使用的术语，并统一中文译本的用词。缩写在中文行文中保留英文，首次出现时附中文。释义说明的是本数据库中的用法，并非标准文件中的正式定义。

## 存储器类型与层级

| 英文 | 简体中文 | 释义 |
|---|---|---|
| DRAM | 动态随机存取存储器（DRAM） | 以电容上的电荷存储数据位、需要定期刷新的易失性存储器 |
| SRAM | 静态随机存取存储器（SRAM） | 由六个晶体管构成单元的易失性存储器，用作片上缓存 |
| NAND flash | NAND 闪存 | 按页读取、按块擦除的非易失性存储器 |
| NOR flash | NOR 闪存 | 随机读取较快的非易失性存储器，用于存放代码 |
| HBM (High Bandwidth Memory) | 高带宽内存（HBM） | 用硅通孔把多颗 DRAM 裸片堆叠在基底裸片上，并放置在处理器旁边 |
| HBF (High Bandwidth Flash) | 高带宽闪存（HBF） | 以类似 HBM 的封装堆叠 NAND 裸片，定位在 HBM 与 SSD 之间 |
| SPHBM4 | 标准封装 HBM4（SPHBM4） | 采用 512 个信号串行接口、可用有机基板的 HBM4 DRAM |
| Custom HBM (cHBM) | 定制 HBM | 基底裸片中加入客户专用逻辑的 HBM |
| NVHBM | NVHBM（英伟达定制 HBM） | 英伟达把自家内存控制器放入 HBM 基底裸片的设计 |
| vHBM / zHBM | 垂直堆叠 HBM（vHBM/zHBM） | 直接堆叠在处理器上的内存；分别为美光和三星的命名 |
| LPDDR | 低功耗 DRAM（LPDDR） | 用于手机、PC，并越来越多用于服务器的低功耗 DRAM |
| GDDR | 图形 DRAM（GDDR） | 安装在电路板上、单引脚速率较高的图形 DRAM |
| RDIMM | 带寄存器的内存条（RDIMM） | 带寄存器的服务器内存模组 |
| MRDIMM | 多路复用双列内存条（MRDIMM） | 同时驱动两个存储列、使接口速率翻倍的 DDR5 模组 |
| SOCAMM2 | 小型压缩附加内存模组（SOCAMM2） | 用于 AI 服务器、可更换的 LPDDR5X 模组 |
| CXL (Compute Express Link) | 计算快速链接（CXL） | 基于 PCIe 的缓存一致性互连，用于扩展或池化内存 |
| MRAM / ReRAM / PCM | 磁阻存储器（MRAM）/ 阻变存储器（ReRAM）/ 相变存储器（PCM） | 分别基于磁性、电阻变化和相变的非易失性存储器 |
| Storage-class memory (SCM) | 存储级内存（SCM） | 延迟和成本介于 DRAM 与 NAND 之间的层级 |
| eSSD | 企业级固态硬盘（eSSD） | 面向企业或数据中心的 SSD |
| PIM / PNM | 存内计算（PIM）/ 近存计算（PNM） | 把计算放在存储阵列内部，或放在其旁边 |

## 单元、阵列与工艺

| 英文 | 简体中文 | 释义 |
|---|---|---|
| Die | 裸片 | 从晶圆上切割下来的单颗芯片 |
| Wafer | 晶圆 | 制造裸片所用的硅片 |
| Bank | 存储库（bank） | DRAM 裸片中可独立寻址的区块 |
| Channel / pseudo-channel | 通道 / 伪通道 | 进出存储器件的独立数据通路 |
| Wordline / bitline | 字线 / 位线 | 存储阵列的行选择线与数据线 |
| Sense amplifier | 灵敏放大器 | 检测单元所存电荷的电路 |
| Cell capacitor | 单元电容 | 保存 DRAM 数据位的电容 |
| 6F² / 4F² cell | 6F²/4F² 单元 | 以最小特征尺寸平方为单位的单元面积 |
| VCT / vertical gate | 垂直沟道晶体管（VCT）/ 垂直栅（VG） | 将晶体管竖起，使 4F² 单元成为可能 |
| 3D DRAM | 3D DRAM | 单元垂直堆叠的 DRAM |
| 1b, 1c / 1-gamma, 1-delta | 1b、1c / 1γ、1δ 节点 | 各厂商对连续几代 10nm 级 DRAM 节点的命名 |
| EUV / High-NA EUV | 极紫外光刻（EUV）/ 高数值孔径 EUV | 13.5nm 波长光刻技术及其分辨率更高的后续版本 |
| DUV immersion | 浸没式深紫外光刻（DUV） | 193nm 浸没式光刻 |
| HKMG | 高介电金属栅（HKMG） | 用于 DRAM 外围电路的高介电金属栅晶体管 |
| Channel hole | 沟道孔 | 贯穿 3D NAND 堆叠、形成存储单元串的深孔 |
| Staircase | 阶梯接触区 | 露出各层 NAND 字线以便接触的阶梯状边缘 |
| Charge trap / floating gate | 电荷陷阱 / 浮栅 | NAND 单元存储电荷的两种方式 |
| SLC / TLC / QLC / PLC | 单层/三层/四层/五层单元 | 每个 NAND 单元分别存储一、三、四、五位 |
| CBA (CMOS bonded to array) | CMOS 键合阵列（CBA） | 逻辑晶圆与 NAND 阵列晶圆键合 |
| Xtacking | Xtacking（晶栈） | 长江存储的键合式 NAND 架构 |
| Cryogenic etch | 低温刻蚀 | 在极低温度下刻蚀，以得到又深又直的孔 |
| ALD / CVD / PVD | 原子层沉积 / 化学气相沉积 / 物理气相沉积 | 薄膜沉积方法 |
| CMP | 化学机械抛光（CMP） | 用研磨液和抛光垫实现平坦化 |
| BEOL / FEOL | 后道金属互连（BEOL）/ 前道器件（FEOL） | 晶圆厂中的布线工序与晶体管工序 |
| Wafer sort | 晶圆测试（CP） | 切割前的电性测试 |
| Yield | 良率 | 通过测试的裸片或堆叠所占比例 |
| wpm | 片/月 | 每月投片量 |

## 封装与测试

| 英文 | 简体中文 | 释义 |
|---|---|---|
| Base die | 基底裸片 | HBM 堆叠最底部的逻辑裸片 |
| TSV (through-silicon via) | 硅通孔（TSV） | 贯穿裸片的垂直电连接 |
| Microbump | 微凸块 | 堆叠裸片之间的微小焊点 |
| Hybrid bonding | 混合键合 | 不用焊料，铜与铜、介质与介质直接键合 |
| W2W / D2W | 晶圆对晶圆 / 裸片对晶圆键合 | 整片晶圆键合，或把裸片逐颗键合到晶圆上 |
| MR-MUF | 批量回流模制底部填充（MR-MUF） | SK 海力士工艺，堆叠整体回流后以模塑料填充间隙 |
| TC-NCF | 热压非导电膜（TC-NCF） | 通过薄膜进行热压键合，三星和美光采用 |
| TC bonder | 热压键合机 | 以热和压力放置并键合裸片的设备 |
| KGD (known good die) | 已知良品裸片（KGD） | 经过充分测试、可以进入堆叠的裸片 |
| Interposer | 中介层 | 在裸片之间布线的硅或有机层 |
| CoWoS / EMIB / SoIC | CoWoS / EMIB / SoIC | 台积电和英特尔的先进封装平台 |
| Substrate, ABF | 封装基板，味之素积层膜（ABF） | 封装下方的有机载板及其积层膜 |
| T-glass | 低热膨胀玻璃布（T-glass） | 大尺寸基板使用的低膨胀玻璃布 |
| 8-high / 12-high / 16-high | 8 层 / 12 层 / 16 层堆叠 | 一个堆叠中的 DRAM 裸片数量 |
| OSAT | 封装测试代工厂（OSAT） | 外包封装与测试的企业 |
| Burn-in | 老化测试 | 筛除早期失效的应力测试 |
| Warpage | 翘曲 | 薄裸片、晶圆或封装的弯曲变形 |

## AI 系统

| 英文 | 简体中文 | 释义 |
|---|---|---|
| Accelerator | 加速器 | 用于 AI 的 GPU、TPU 或定制芯片 |
| Training / inference | 训练 / 推理 | 构建模型与运行模型 |
| KV cache | 键值缓存（KV cache） | 存储的注意力状态，随上下文长度和用户数增长 |
| Token | 词元（token） | 模型处理文本的单位 |
| Scale-up / scale-out | 纵向扩展 / 横向扩展 | 把加速器连成一个系统，或通过网络连接多个系统 |
| NVLink Fusion | NVLink Fusion | 英伟达向合作伙伴芯片开放 NVLink 的计划 |
| UCIe | 通用芯粒互连（UCIe） | 开放的芯粒接口 |
| Chiplet | 芯粒 | 与其他裸片组合在同一封装中的小裸片 |
| Hyperscaler / CSP | 超大规模云厂商 / 云服务商（CSP） | 规模最大的云运营商 |
| Neocloud | 新兴算力云厂商 | 出租 GPU 算力的公司 |

## 市场与合约

| 英文 | 简体中文 | 释义 |
|---|---|---|
| Bit shipments / bit growth | 位元出货量 / 位元增长 | 以位元而非颗数衡量的数量 |
| ASP | 平均售价（ASP） | 平均销售单价 |
| Contract price / spot price | 合约价 / 现货价 | 协商确定的价格，以及公开交易市场的价格 |
| LTA | 长期协议（LTA） | 多年期供应协议 |
| SCA | 战略客户协议（SCA） | 美光对其多年期照付不议协议的称呼 |
| Take-or-pay | 照付不议 | 客户无论是否提货，都要为承诺数量付款 |
| Price floor / ceiling | 价格下限 / 价格上限 | 合约价可以浮动的上下界 |
| RPO | 剩余履约义务（RPO） | 已签约但尚未交付的收入 |
| Trade ratio | 晶圆消耗比（trade ratio） | 生产同样位元的 HBM 与常规 DRAM 所需晶圆之比 |
| WFE | 晶圆厂设备（WFE） | 晶圆制造设备支出 |
| Capex | 资本开支 | 用于固定资产的支出 |
| TAM | 潜在市场规模（TAM） | 可触及的市场总额 |
| QoQ / YoY | 环比 / 同比 | 与上一季度相比，或与上年同期相比 |
| Allocation | 配额分配 | 供应商如何在客户之间分配稀缺产出 |

## 政策

| 英文 | 简体中文 | 释义 |
|---|---|---|
| BIS | 美国商务部工业与安全局（BIS） | 负责美国出口管制的机构 |
| Entity List | 实体清单 | 需要许可证才能获得美国技术的主体 |
| Section 1260H list | 1260H 清单（中国军事企业清单） | 五角大楼认定与中国军方有关联的公司名单 |
| VEU | 经验证最终用户（VEU） | 过去给予外资在华晶圆厂的整体授权 |
| FDPR | 外国直接产品规则（FDPR） | 把美国管制延伸到使用美国技术制造的外国产品的规则 |
| MATCH Act | MATCH 法案 | 要求盟国与美国设备管制保持一致的法案条款 |
| Section 232 | 232 条款 | 美国基于国家安全征收关税的授权 |

## 公司中文名称

| 英文 | 简体中文 |
|---|---|
| SK hynix | SK 海力士 |
| Samsung Electronics | 三星电子 |
| Micron | 美光 |
| Kioxia | 铠侠 |
| Sandisk | 闪迪 |
| Western Digital | 西部数据 |
| CXMT | 长鑫存储（CXMT） |
| YMTC | 长江存储（YMTC） |
| NVIDIA | 英伟达（NVIDIA） |
| Broadcom | 博通 |
| Marvell | 美满电子（Marvell） |
| TSMC | 台积电 |
| Intel | 英特尔 |
| Applied Materials | 应用材料 |
| Lam Research | 泛林集团 |
| Tokyo Electron | 东京电子 |
| Advantest | 爱德万测试 |
| Teradyne | 泰瑞达 |
| Amkor | 安靠 |
| ASE | 日月光 |
| Hanmi Semiconductor | 韩美半导体 |
| Nanya / Winbond / PSMC | 南亚科技 / 华邦电子 / 力积电 |
