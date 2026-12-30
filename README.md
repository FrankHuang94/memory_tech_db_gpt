# Memory Technology And Semicap Database

A sourced reference on DRAM, HBM, NAND, High Bandwidth Flash, CXL and the equipment, packaging, materials and policy around them. Written for semiconductor investors, corporate development teams and supply-chain operators.

**Edition:** 29 December 2026 · **Evidence cut-off:** 29 December 2026

| Start here | |
|---|---|
| [What changed, July to December 2026](memory-tech-db/01-overview/00-latest-developments.md) | The six-month update on two pages |
| [Index](memory-tech-db/INDEX.md) | Every chapter with scope and word count |
| [How the database is written](memory-tech-db/README.md) | Evidence rules, structure and maintenance |
| [Master bibliography](memory-tech-db/SOURCES.md) | Every source, one ID each |
| [高管速览 PDF（中文，61 页）](memory-tech-db/11%20Chinese%20translation/存储器产业高管速览.pdf) | Executive overview in Chinese: one topic per page with six step-by-step picture pages, for learning the subject quickly |
| [中文参考译本](memory-tech-db/11%20Chinese%20translation/README.md) | Full Simplified Chinese translation, for reference |
| [中文版 PDF（A4，可打印）](memory-tech-db/11%20Chinese%20translation/存储器技术与半导体设备数据库-中文版.pdf) | Print edition of the Chinese translation |

The English files are authoritative. If the Chinese text or the PDF differs, follow the English.

## Maintenance

```bash
npm --prefix tools install && pip install markdown-it-py pymupdf
```

```bash
python3 tools/check_db.py --write
```

```bash
python3 tools/build_zh_pdf.py
```

```bash
python3 tools/overview_figures.py && python3 tools/overview_explainers.py && python3 tools/build_overview_pdf.py
```

The first command installs what the tools need. The second checks citations, links, diagrams and the Chinese text against the English, then rebuilds the bibliography and word counts. The third rebuilds the full Chinese PDF and the fourth the executive overview; both need Playwright with Chromium and the Noto CJK fonts.

Nothing here is investment advice.
