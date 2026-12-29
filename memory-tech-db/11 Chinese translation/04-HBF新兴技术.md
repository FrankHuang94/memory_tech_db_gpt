# 04 HBF 与 AI 存储层

推理需要保存大量键值缓存，HBM 太贵，普通 SSD 又太慢。本章讨论两种补位方案：把 NAND 做成类似 HBM 的高带宽闪存（HBF），以及让企业级 SSD 直接充当上下文存储。首个 HBF 规范已于 2026 年 8 月公布，但截至年底仍未见样品出货的确认消息。

| 小节 | 内容 |
|---|---|
| [HBF 概览](04-hbf-emerging-tech/01-hbf-overview.md) | 架构、推理成本与采用风险 |
| [HBF 标准化](04-hbf-emerging-tech/02-hbf-standardization.md) | OCP 规范、联盟成员与样品时间表 |
| [HBF、HBM 与 CXL 对比](04-hbf-emerging-tech/03-hbf-vs-hbm-vs-cxl.md) | 带宽、容量、延迟、成本与适用负载 |
| [AI 存储与键值缓存](04-hbf-emerging-tech/04-ai-storage-kv-cache-essd.md) | 上下文存储平台、企业级 SSD 分类与供应商 |
