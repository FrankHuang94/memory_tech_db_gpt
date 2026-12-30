#!/usr/bin/env python3
"""Build the Chinese executive overview PDF: one topic per A4 page.

Usage: python3 tools/build_overview_pdf.py [output.pdf]
Needs: markdown-it-py, PyMuPDF, Playwright with Chromium, Noto Serif/Sans CJK SC fonts.
Source: "11 Chinese translation/executive-overview/overview.md" and figures/*.svg
(redraw the figures with tools/overview_figures.py and tools/overview_explainers.py).
"""
import html
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import pymupdf
from markdown_it import MarkdownIt

TOOLS = Path(__file__).resolve().parent
ZH = TOOLS.parent / "memory-tech-db" / "11 Chinese translation"
SRC = ZH / "executive-overview"
OUT = ZH / "存储器产业高管速览.pdf"
TITLE = "存储器产业高管速览"
EDITION = "2026 年 12 月 29 日版"
FIRST = 5  # cover, reading note and a two-page table of contents come first

CSS = """
@page{margin:21mm 17mm 17mm 21mm}@page:left{margin:21mm 21mm 17mm 17mm;@top-left{content:"%s"}}
html{font-size:11pt}body{line-height:1.74}
.topic{break-before:page}
.topic>h2{font-size:19pt;margin:0 0 5mm;padding-bottom:3mm;border-bottom:1pt solid var(--navy);line-height:1.35}
.topic p,.topic li{text-wrap:pretty}.topic p{margin:0 0 .66em}.topic li{margin-bottom:.32em}
.topic table{margin:3mm 0 5mm;font-size:9.4pt;line-height:1.5}
.topic th,.topic td{padding:1.6mm 1.9mm}
figure{margin:1mm 0 4mm;break-inside:avoid}figure svg{display:block;width:100%%;height:auto}
.rem{border-left:3pt solid #8a5a1f;background:#fbf6ee;padding:2.6mm 4mm;margin:3.5mm 0 2.5mm!important;break-inside:avoid;font-family:"Noto Sans CJK SC",sans-serif;font-size:10.4pt;line-height:1.62;text-align:left}
.rem strong{color:#8a5a1f}
.more{font:8.4pt/1.5 "Noto Sans CJK SC",sans-serif;color:#56657a;text-align:left;margin:0!important}
p:has(>strong:only-child):has(+table){font:inherit;color:inherit;margin:0 0 .5em}
strong{font-family:"Noto Sans CJK SC",sans-serif;font-weight:600}
.ten ol{padding-left:1.9em}.ten li{margin-bottom:.62em}
.vis p{font-size:9.6pt;line-height:1.56;margin:0 0 .42em}.vis>h2{margin:0 0 3mm;padding-bottom:2.2mm}.vis>h2+p{font-size:10.4pt}
.vis figure{margin:1mm 0 2.2mm}.vis figure svg{width:100%%}.vis table{margin:1mm 0 2.4mm;font-size:8.6pt;line-height:1.36}.vis th,.vis td{padding:.72mm 1.6mm}
.vis .more{font-size:7.8pt!important;line-height:1.45!important}.vis .more a{color:#1757ac}
.dense table{font-size:9pt;line-height:1.42}.dense th,.dense td{padding:1.1mm 1.7mm}
.toc h2{margin:0 0 4mm}.toc .t1{margin:4.2mm 0 .8mm}.toc .t2{font-size:10pt;line-height:1.75;padding-left:0}
.note h2{margin:0 0 6mm}.note h3{margin:1.2em 0 .4em}.note p{font-size:10.2pt}
.cover{padding:62mm 26mm 30mm 30mm}
.nw{white-space:nowrap}
""" % TITLE

COVER = f"""<section class="cover"><div><p class="ck">简体中文 · 精华版</p><h1>存储器产业<br>高管速览</h1>
<p class="cs">用六十页看懂 DRAM、HBM、NAND 与 AI 存储：<br>技术原理、竞争格局、价格周期与 2027 年判断框架</p></div>
<div class="cb"><p>{EDITION}</p><p>数据截至 2026 年 12 月 28 日</p><p>浓缩自《存储器技术与半导体设备数据库》中文版</p></div></section>"""

NOTE = """<section class="note"><h2>怎样使用本册</h2>
<p>本册把约 370 页的完整数据库压缩成五十一个主题和六幅图解，每页讲一件事。标题就是结论，正文解释原因，页末的“记住”是最该带走的一句。不需要工程背景，新术语在首次出现处解释，书末另有术语表。</p>
<h3>四种读法</h3>
<ul><li><strong>一小时：</strong>先读“十句话”，再翻完全册，只看标题、图和“记住”，最后读“三种情景”。</li>
<li><strong>看图：</strong>六幅“图解”专讲文字难以说清的机制：读取、堆叠、封装、高度、单元与上下文。同一部件在六幅图里编号相同。</li>
<li><strong>半天：</strong>从头读到尾，再做书末的自测。</li>
<li><strong>查阅：</strong>从目录找到主题，按页脚的“深入阅读”转到完整版对应章节。</li></ul>
<h3>数字怎么读</h3>
<p>所有数字取自完整版，逐条来源见完整版脚注。同一项目可能有不同机构的口径，本册会注明机构。请留意三种用词：</p>
<ul><li><strong>公司公布：</strong>来自财报、公告或监管文件，可信度最高。</li>
<li><strong>机构估计或预测：</strong>来自 TrendForce、Counterpoint、WSTS、SEMI 等，可能修订。</li>
<li><strong>据报道：</strong>来自媒体或匿名人士，公司未证实。</li></ul>
<h3>时效</h3>
<p>价格、份额和政策变化最快。《出口管制现代化法案》与韩国厂商在华设备许可证，在本册截稿时都还没有结果，预计在 2027 年 1 月初明朗，阅读时请先核对最新消息。</p>
<h3>用途</h3>
<p>本册用于学习和参考，不构成投资建议。情景概率是本数据库的判断，并非市场共识。</p></section>"""

md = MarkdownIt("commonmark", {"html": True}).enable("table")


def section_no(m):
    """Turn a link to a full-edition chapter into its section number."""
    label, target = m.group(1), m.group(2)
    if target.startswith("http"):
        return m.group(0)                             # outside pages stay clickable
    path = (SRC / target).resolve()
    n = re.match(r"(\d\d)-", path.parent.name)
    if not n:
        return label
    return f"{label}（{int(n[1])}.{sorted(path.parent.glob('*.md')).index(path) + 1}）"  # same order as the full PDF


def topic(title, src, part):
    src = re.sub(r"(?<!!)\[([^\]]+)\]\(([^)]+)\)", section_no, src)
    body = md.render(src)
    body = re.sub(r'<p><img src="figures/([\w]+)\.svg" alt="([^"]*)" ?/?></p>',
                  lambda m: f'<figure role="img" aria-label="{m[2]}">{(SRC / "figures" / (m[1] + ".svg")).read_text(encoding="utf8")}</figure>', body)
    body = body.replace("<p><strong>记住：</strong>", '<p class="rem"><strong>记住：</strong>')
    body = re.sub(r"<p><em>(.*?)</em></p>", r'<p class="more">\1</p>', body, flags=re.S)
    # Keep short row labels such as company names on one line.
    body = re.sub(r"<tr>\s*<td>([^<]{1,13})</td>", r'<tr><td class="nw">\1</td>', body)
    body = re.sub(r"<td>([^<]{1,8})</td>", r'<td class="nw">\1</td>', body)
    cls = "topic" + (" ten" if title.startswith("十句话") else "") + (" vis" if title.startswith("图解") else "") + (" dense" if title.startswith(("关键术语", "二十个", "2027 年日历")) else "")
    return f'<section class="{cls}" style="page:part{part}"><h2>{html.escape(title)}</h2>{body}</section>'


def main():
    out = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else OUT
    parts = []
    for block in re.split(r"^# ", (SRC / "overview.md").read_text(encoding="utf8"), flags=re.M)[1:]:
        name, rest = block.split("\n", 1)
        parts.append((name.strip(), [t.split("\n", 1) for t in re.split(r"^## ", rest, flags=re.M)[1:]]))

    page, toc, body, css = FIRST, [], [], CSS
    titles = []
    for i, (name, topics) in enumerate(parts):
        css += f'@page part{i}{{@top-right{{content:"{name}"}}}}@page part{i}:left{{@top-right{{content:""}}@top-left{{content:"{TITLE}　|　{name}"}}}}\n'
        toc.append(f'<p class="t1">{name}</p>')
        for title, src in topics:
            title = title.strip()
            toc.append(f'<a class="t2"><span>{html.escape(title)}</span><i></i><b>{page}</b></a>')
            body.append(topic(title, src, i))
            titles.append((title, page))
            page += 1

    doc = (f'<!doctype html><html lang="zh-CN"><head><meta charset="utf8"><title>{TITLE}</title><style>'
           + (TOOLS / "zh_print.css").read_text(encoding="utf8") + css + "</style></head><body>" + COVER + NOTE
           + '<section class="toc"><h2>目录</h2>' + "".join(toc) + "</section>" + "".join(body) + "</body></html>")
    with tempfile.TemporaryDirectory() as tmp:
        src, raw = Path(tmp) / "overview.html", Path(tmp) / "raw.pdf"
        src.write_text(doc, encoding="utf8")
        subprocess.run(["node", str(TOOLS / "print_pdf.mjs"), str(src), str(raw)], check=True)
        pdf = pymupdf.open(raw)
        squash = lambda s: re.sub(r"\s", "", s)
        heads = [squash(p.get_text()) for p in pdf]
        bad = [t for t, n in titles if n > len(heads) or squash(t) not in heads[n - 1][:160]]
        pdf.set_metadata({"title": TITLE, "subject": "DRAM、HBM、NAND 与 AI 存储执行摘要", "keywords": "存储器, DRAM, HBM, NAND, HBF, CXL", "author": "", "creator": "tools/build_overview_pdf.py"})
        pdf.save(out, garbage=4, deflate=True)
        print(f"{out.name}: {len(pdf)} pages, {len(titles)} topics, {out.stat().st_size / 1e6:.1f} MB")
    if bad or len(heads) != FIRST - 1 + len(titles):
        print("Topics not on their own single page, so the contents page numbers are wrong:\n  " + "\n  ".join(bad or ["last topic"]))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
