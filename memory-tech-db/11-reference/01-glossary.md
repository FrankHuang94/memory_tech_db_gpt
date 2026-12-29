# Glossary: English And Simplified Chinese Terms

> **Last refreshed:** 2026-12-29 · **Evidence cut-off:** 2026-12-29

This glossary defines the terms used across the database and fixes the Simplified Chinese wording used in the reference translation. Abbreviations stay in English in Chinese text; the Chinese term appears on first use. Definitions describe usage in this database, not formal standards language.

## Memory Types And Tiers

| Term | 简体中文 | Meaning here |
|---|---|---|
| DRAM | 动态随机存取存储器（DRAM） | Volatile memory that stores a bit as charge on a capacitor and must be refreshed |
| SRAM | 静态随机存取存储器（SRAM） | Six-transistor volatile memory used for on-chip caches |
| NAND flash | NAND 闪存 | Non-volatile memory read by page and erased by block |
| NOR flash | NOR 闪存 | Non-volatile memory with fast random reads, used for code storage |
| HBM (High Bandwidth Memory) | 高带宽内存（HBM） | DRAM dies stacked with TSVs on a base die and placed beside a processor |
| HBF (High Bandwidth Flash) | 高带宽闪存（HBF） | NAND dies stacked in an HBM-like package to sit between HBM and SSDs |
| SPHBM4 | 标准封装 HBM4（SPHBM4） | HBM4 DRAM with a serialized 512-signal interface for organic substrates |
| Custom HBM (cHBM) | 定制 HBM | HBM whose base die carries customer-specific logic |
| NVHBM | NVHBM（英伟达定制 HBM） | NVIDIA design that places its memory controller in the HBM base die |
| vHBM / zHBM | 垂直堆叠 HBM（vHBM/zHBM） | Memory stacked directly on the processor; names used by Micron and Samsung |
| LPDDR | 低功耗 DRAM（LPDDR） | Low-power DRAM family for phones, PCs and increasingly servers |
| GDDR | 图形 DRAM（GDDR） | Graphics DRAM with high per-pin speed on a circuit board |
| RDIMM | 带寄存器的内存条（RDIMM） | Registered server memory module |
| MRDIMM | 多路复用双列内存条（MRDIMM） | DDR5 module that drives two ranks at once to double interface speed |
| SOCAMM2 | 小型压缩附加内存模组（SOCAMM2） | Replaceable LPDDR5X module for AI servers |
| CXL (Compute Express Link) | 计算快速链接（CXL） | Cache-coherent interconnect over PCIe used to add or pool memory |
| MRAM / ReRAM / PCM | 磁阻存储器（MRAM）/ 阻变存储器（ReRAM）/ 相变存储器（PCM） | Non-volatile memories based on magnetism, resistance change and phase change |
| Storage-class memory (SCM) | 存储级内存（SCM） | Tier between DRAM and NAND in latency and cost |
| eSSD | 企业级固态硬盘（eSSD） | Enterprise or data-center SSD |
| PIM / PNM | 存内计算（PIM）/ 近存计算（PNM） | Compute placed inside, or next to, memory arrays |

## Cells, Arrays And Process

| Term | 简体中文 | Meaning here |
|---|---|---|
| Die | 裸片 | One chip cut from a wafer |
| Wafer | 晶圆 | Silicon disc on which dies are made |
| Bank | 存储库（bank） | Independently addressable section of a DRAM die |
| Channel / pseudo-channel | 通道 / 伪通道 | Independent data path into a memory device |
| Wordline / bitline | 字线 / 位线 | Row-select and data lines of a memory array |
| Sense amplifier | 灵敏放大器 | Circuit that detects the charge stored in a cell |
| Cell capacitor | 单元电容 | Capacitor that holds a DRAM bit |
| 6F² / 4F² cell | 6F²/4F² 单元 | Cell area in units of minimum feature size squared |
| VCT / vertical gate | 垂直沟道晶体管（VCT）/ 垂直栅（VG） | Transistor turned upright so that a 4F² cell becomes possible |
| 3D DRAM | 3D DRAM | DRAM whose cells are stacked vertically |
| 1b, 1c / 1-gamma, 1-delta | 1b、1c / 1γ、1δ 节点 | Suppliers' names for successive 10nm-class DRAM nodes |
| EUV / High-NA EUV | 极紫外光刻（EUV）/ 高数值孔径 EUV | 13.5nm lithography and its higher-resolution successor |
| DUV immersion | 浸没式深紫外光刻（DUV） | 193nm immersion lithography |
| HKMG | 高介电金属栅（HKMG） | High-k metal gate transistors used in DRAM periphery |
| Channel hole | 沟道孔 | Deep hole through a 3D NAND stack that forms the cell string |
| Staircase | 阶梯接触区 | Stepped edge that exposes each NAND wordline for contact |
| Charge trap / floating gate | 电荷陷阱 / 浮栅 | Two ways of storing charge in a NAND cell |
| SLC / TLC / QLC / PLC | 单层/三层/四层/五层单元 | One, three, four or five bits per NAND cell |
| CBA (CMOS bonded to array) | CMOS 键合阵列（CBA） | Logic wafer bonded to a NAND array wafer |
| Xtacking | Xtacking（晶栈） | YMTC's bonded NAND architecture |
| Cryogenic etch | 低温刻蚀 | Etching at very low temperature for deep, straight holes |
| ALD / CVD / PVD | 原子层沉积 / 化学气相沉积 / 物理气相沉积 | Film deposition methods |
| CMP | 化学机械抛光（CMP） | Planarization by slurry and pad |
| BEOL / FEOL | 后道金属互连（BEOL）/ 前道器件（FEOL） | Wiring steps and transistor steps in the fab |
| Wafer sort | 晶圆测试（CP） | Electrical test before dicing |
| Yield | 良率 | Share of dies or stacks that pass test |
| wpm | 片/月 | Wafer starts per month |

## Packaging And Test

| Term | 简体中文 | Meaning here |
|---|---|---|
| Base die | 基底裸片 | Logic die at the bottom of an HBM stack |
| TSV (through-silicon via) | 硅通孔（TSV） | Vertical electrical connection through a die |
| Microbump | 微凸块 | Small solder joint between stacked dies |
| Hybrid bonding | 混合键合 | Direct copper-to-copper and dielectric bonding without solder |
| W2W / D2W | 晶圆对晶圆 / 裸片对晶圆键合 | Bonding whole wafers, or placed dies onto a wafer |
| MR-MUF | 批量回流模制底部填充（MR-MUF） | SK hynix process that reflows a stack and fills gaps with molding compound |
| TC-NCF | 热压非导电膜（TC-NCF） | Thermo-compression bonding through a film, used by Samsung and Micron |
| TC bonder | 热压键合机 | Tool that places and bonds dies with heat and pressure |
| KGD (known good die) | 已知良品裸片（KGD） | Die tested well enough to enter a stack |
| Interposer | 中介层 | Silicon or organic layer that routes signals between dies |
| CoWoS / EMIB / SoIC | CoWoS / EMIB / SoIC | TSMC and Intel advanced-packaging platforms |
| Substrate, ABF | 封装基板，味之素积层膜（ABF） | Organic carrier under the package and its build-up film |
| T-glass | 低热膨胀玻璃布（T-glass） | Low-expansion glass cloth used in large substrates |
| 8-high / 12-high / 16-high | 8 层 / 12 层 / 16 层堆叠 | Number of DRAM dies in a stack |
| OSAT | 封装测试代工厂（OSAT） | Outsourced assembly and test company |
| Burn-in | 老化测试 | Stress test that screens early failures |
| Warpage | 翘曲 | Bending of a thin die, wafer or package |

## AI Systems

| Term | 简体中文 | Meaning here |
|---|---|---|
| Accelerator | 加速器 | GPU, TPU or custom chip for AI |
| Training / inference | 训练 / 推理 | Building a model and running it |
| KV cache | 键值缓存（KV cache） | Stored attention state that grows with context length and users |
| Token | 词元（token） | Unit of text processed by a model |
| Scale-up / scale-out | 纵向扩展 / 横向扩展 | Linking accelerators as one system, or many systems over a network |
| NVLink Fusion | NVLink Fusion | NVIDIA program that opens NVLink to partner chips |
| UCIe | 通用芯粒互连（UCIe） | Open chiplet interface |
| Chiplet | 芯粒 | Small die combined with others in one package |
| Hyperscaler / CSP | 超大规模云厂商 / 云服务商（CSP） | Largest cloud operators |
| Neocloud | 新兴算力云厂商 | Companies that rent out GPU capacity |

## Market And Contract Terms

| Term | 简体中文 | Meaning here |
|---|---|---|
| Bit shipments / bit growth | 位元出货量 / 位元增长 | Volume measured in bits instead of units |
| ASP | 平均售价（ASP） | Average selling price |
| Contract price / spot price | 合约价 / 现货价 | Negotiated price, and price in the open trading market |
| LTA | 长期协议（LTA） | Multi-year supply agreement |
| SCA | 战略客户协议（SCA） | Micron's name for its multi-year take-or-pay agreements |
| Take-or-pay | 照付不议 | Customer pays for committed volume whether or not it is taken |
| Price floor / ceiling | 价格下限 / 价格上限 | Limits inside which a contract price can move |
| RPO | 剩余履约义务（RPO） | Contracted revenue not yet delivered |
| Trade ratio | 晶圆消耗比（trade ratio） | Wafers needed for an HBM bit relative to a conventional DRAM bit |
| WFE | 晶圆厂设备（WFE） | Wafer fabrication equipment spending |
| Capex | 资本开支 | Capital expenditure |
| TAM | 潜在市场规模（TAM） | Total addressable market |
| QoQ / YoY | 环比 / 同比 | Change from the previous quarter, or from a year earlier |
| Allocation | 配额分配 | How a supplier divides scarce output among customers |

## Policy Terms

| Term | 简体中文 | Meaning here |
|---|---|---|
| BIS | 美国商务部工业与安全局（BIS） | U.S. agency that administers export controls |
| Entity List | 实体清单 | Parties that need a license to receive U.S. technology |
| Section 1260H list | 1260H 清单（中国军事企业清单） | Pentagon list of companies linked to China's military |
| VEU | 经验证最终用户（VEU） | Former blanket authorization for foreign-owned fabs in China |
| FDPR | 外国直接产品规则（FDPR） | Rule that extends U.S. control to foreign products made with U.S. technology |
| MATCH Act | MATCH 法案 | Bill provisions that press allies to match U.S. equipment controls |
| Section 232 | 232 条款 | U.S. national-security tariff authority |

## Company Names In Chinese Text

| English | 简体中文 |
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
