#!/usr/bin/env python3
"""Build the print PDF of the Simplified Chinese translation.

Usage:  python3 tools/build_zh_pdf.py [--out FILE] [--only 03-hbm-deep-dive]

Needs:  pip install markdown-it-py pymupdf ; npm --prefix tools install
        Chromium for Playwright, and the Noto CJK fonts (fonts-noto-cjk, fonts-noto-cjk-extra).
"""
import argparse, hashlib, html, json, os, re, subprocess, sys
from pathlib import Path
import pymupdf as fitz
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "memory-tech-db"
ZH = DB / "11 Chinese translation"
TOOLS = ROOT / "tools"
CACHE = Path(os.environ.get("ZH_PDF_CACHE", TOOLS / ".cache"))
EDITION = "2026 年 12 月 29 日版"
CUTOFF = "2026 年 12 月 29 日"
TITLE = "存储器技术与半导体设备数据库"

md = MarkdownIt("commonmark", {"html": False, "typographer": False}).enable(["table", "strikethrough"])


def chapters():
    """(folder, intro file, [section files]) in reading order."""
    out = []
    for d in sorted(p for p in ZH.iterdir() if p.is_dir() and re.match(r"\d\d-", p.name)):
        intro = next((f for f in ZH.glob(d.name[:2] + "-*.md")), None)
        out.append((d.name, intro, sorted(d.glob("*.md"))))
    return out


def slug(path: Path) -> str:
    return "f-" + hashlib.md5(str(path.relative_to(ZH)).encode()).hexdigest()[:10]


class Builder:
    def __init__(self, only=None):
        self.only, self.diagrams, self.cited, self.blank = only, {}, set(), set()  # blank: chapter ids that need a preceding blank page
        self.text = {}  # one snapshot of each page, so every pass sees the same text
        self.number = {}  # Chinese page -> (section number, title), so links can print as cross-references
        for folder, _, files in chapters():
            for i, f in enumerate(files, 1):
                m = re.search(r"^# (.+)$", f.read_text(encoding="utf8"), re.M)
                self.number[f.resolve()] = (f"{int(folder[:2])}.{i}", m[1] if m else f.stem)

    # --- Markdown to HTML -------------------------------------------------
    def section(self, path: Path, top: str, sid: str):
        text = self.text.setdefault(path, path.read_text(encoding="utf8"))
        text = re.sub(r"^\[\^S\d+\]:.*$", "", text, flags=re.M)
        text = re.sub(r"^## (来源|资料来源|来源说明|参考来源|来源注释)[^\n]*\s*(?=\Z|^## )", "", text, flags=re.M)
        text = re.sub(r"^> \[?(查看)?英文原文.*$", "", text, flags=re.M)
        text = re.sub(r"^!\[[^\]]*\]\([^)]*\)\s*$", "", text, flags=re.M)              # vendor photos: online only
        text = re.sub(r"^\[[^\]]*\]\(https?://[^)]*(youtu|/us-expansion/)[^)]*\).*$", "", text, flags=re.M)

        def mermaid(m):
            src = m[1].strip()
            if src.startswith("timeline"):
                return self.timeline(src)
            key = hashlib.md5(src.encode()).hexdigest()[:16]
            self.diagrams[key] = src
            return f"\n\nMERMAID{key}\n\n"
        text = re.sub(r"```mermaid\n(.*?)```", mermaid, text, flags=re.S)

        def refs(m):
            ids = re.findall(r"S(\d+)", m[0])
            self.cited.update(ids)
            return "REFOPEN" + ",".join(ids) + "REFCLOSE"
        text = re.sub(r"(?:\[\^S\d+\][ \t]*)+", refs, text)
        h = md.render(text)
        h = re.sub(r"REFOPEN([\d,]+)REFCLOSE", lambda m: '&#8288;<sup class="r">[' + ",".join(
            f'<a href="#s{i}">{int(i)}</a>' for i in m[1].split(",")) + "]</sup>", h)
        h = re.sub(r"<p>MERMAID(\w{16})</p>", lambda m: f'<figure class="dg" data-k="{m[1]}"></figure>', h)

        def link(m):
            href, label = html.unescape(m[1]), m[2]
            if href.startswith("http"):
                return f'<a class="x" href="{m[1]}">{label}</a>'
            tgt = (path.parent / re.sub(r"#.*", "", href).replace("%20", " ")).resolve()
            if tgt not in self.number:
                return label
            num, name = self.number[tgt]
            if re.search(r"\.md|^\d\d-", label) or label.strip("“”《》") == name:
                label = "“" + name.split("：")[0] + "”"  # drop the subtitle in running text
            tail = "" if path.parent == ZH else f"（第 {num} 节）"  # chapter openers list sections already
            return f'<a href="#{slug(tgt)}">{label}{tail}</a>'
        h = re.sub(r'<a href="([^"#]*)">(.*?)</a>', link, h, flags=re.S)
        h = re.sub(r"([，。；：、）”！？])((?:</\w+>)*)[ \t]+", r"\1\2", h)  # no spaces beside full-width punctuation
        h = re.sub(r"[ \t]+((?:<\w[^>]*>)*[（“，。；：、）”])", r"\1", h)
        t = re.search(r"<h1>(.*?)</h1>", h, re.S)
        title = re.sub(r"<[^>]+>", "", t[1]) if t else path.stem
        h = re.sub(r"<h1>.*?</h1>", "", h, count=1, flags=re.S)
        heads, n = [], 0

        def h2(m):
            nonlocal n
            n += 1
            hid = f"{sid}-{n}"
            heads.append((hid, re.sub(r"<[^>]+>", "", m[1])))
            return f'<h3 id="{hid}">{m[1]}</h3>'
        h = re.sub(r"<h3>(.*?)</h3>", r"<h4>\1</h4>", h, flags=re.S)
        h = re.sub(r"<h2>(.*?)</h2>", h2, h, flags=re.S)
        h = re.sub(r"<table>.*?</table>", self.table, h, flags=re.S)
        h = re.sub(r'(<h3 id="[^"]+">(?:核心要点|要点速览|关键要点)</h3>)\s*(<ul>.*?</ul>)', r'<div class="key">\1\2</div>', h, count=1, flags=re.S)
        h = re.sub(r"<blockquote>\s*<p>(<strong>最后更新.*?)</p>\s*</blockquote>", r'<p class="stamp">\1</p>', h, flags=re.S)
        return title, h, heads

    @staticmethod
    def timeline(src):
        """Mermaid timelines are unreadable at page width, so print them as a two-column table."""
        rows, title = [], ""
        for line in map(str.strip, src.splitlines()[1:]):
            if line.startswith("title "):
                title = line[6:]
            elif line.startswith("section "):
                rows.append(f"| **{line[8:]}** | |")
            elif line:
                parts = [x.strip() for x in line.split(" : ")] if " : " in line else [x.strip() for x in line.split(":")]
                if line.startswith(":") and rows:
                    rows[-1] = rows[-1][:-2] + "；" + "；".join(x for x in parts if x) + " |"
                else:
                    rows.append(f"| {parts[0]} | {'；'.join(parts[1:])} |")
        return f"\n\n**{title}**\n\n| 时间 | 事件 |\n|---|---|\n" + "\n".join(rows) + "\n\n"

    @staticmethod
    def table(m):
        rows = [re.findall(r"<t[hd][^>]*>.*?</t[hd]>", r, re.S) for r in m[0].split("</tr>")[:-1]]
        plain = [[re.sub(r"<sup.*?</sup>|<[^>]+>", "", c, flags=re.S).strip() for c in r] for r in rows]
        cols, cells = len(rows[0]), [c for r in plain[1:] for c in r]
        dense = cols >= 8 and sum(map(len, cells)) / max(1, len(cells)) > 10
        cls = "t-land" if dense else "t-wide" if cols >= 7 else "t-mid" if cols >= 5 else "t-std"
        # keep right alignment for figures only
        text_cols = {i for i in range(cols) if max((len(r[i]) for r in plain[1:] if i < len(r)), default=0) > 14}
        out, i = m[0], -1

        def cell(c):
            nonlocal i
            i = (i + 1) % cols
            return c[0].replace("text-align:right", "text-align:left") if i in text_cols else c[0]
        out = re.sub(r"<t[hd]\b[^>]*>", cell, out)
        out = re.sub(r"<td>(约? ?\d{4} 年(?: ?\d+ ?月)?(?: ?\d+ ?日)?(?:第.季度|上半年|下半年|年中|年底)?)</td>", r'<td class="d">\1</td>', out)
        out = f'<table class="{cls}">' + out[7:]
        return f'<div class="land">{out}</div>' if dense else out

    # --- Assembly -----------------------------------------------------------
    def body(self, pages):
        def pg(i):
            return str(pages.get(i, "")) if pages else "000"
        main, toc, css, self.openers = [], [], [], []
        for ci, (folder, intro, files) in enumerate(chapters(), 1):
            if self.only and folder != self.only:
                continue
            num = int(folder[:2])
            ctitle, chtml, _ = self.section(intro, folder, f"c{num}") if intro else (folder, "", [])
            ctitle = re.sub(r"^\d+\s*", "", ctitle)
            cid = slug(intro) if intro else f"c{num}"
            head = f'@top-right{{content:"第 {num} 章　{ctitle}"}}'
            css.append(f"@page ch{num}:right{{{head}}}@page ch{num}w{{size:A4 landscape;margin:19mm 20mm 17mm;{head}}}.c{num} .land{{page:ch{num}w}}")
            toc.append(f'<div class="t1"><a href="#{cid}"><span>第 {num} 章　{ctitle}</span><i></i><b>{pg(cid)}</b></a></div>')
            gap = '<div class="blank"></div>' if cid in self.blank else ""
            self.openers.append(cid)
            parts = [gap + f'<section class="chap c{num}" style="page:ch{num}"><div class="opener" id="{cid}"><p class="cn">第 {num} 章</p><h1>{ctitle}</h1><div class="intro">{chtml}</div></div>']
            for si, f in enumerate(files, 1):
                sid = slug(f)
                title, h, heads = self.section(f, folder, sid)
                toc.append(f'<div class="t2"><a href="#{sid}"><span>{num}.{si}　{title}</span><i></i><b>{pg(sid)}</b></a></div>')
                parts.append(f'<article><h2 id="{sid}"><span class="sn">{num}.{si}</span>{title}</h2>{h}</article>')
            parts.append("</section>")
            main.append("".join(parts))
        # bibliography
        bib = []
        src = (DB / "SOURCES.md").read_text(encoding="utf8")
        for m in re.finditer(r"^\| S(\d+) \| (.*?) \| (\S*) \| (.*?) \|", src, re.M):
            if m[1] in self.cited:
                date = m[4] if re.match(r"\d{4}", m[4]) else "未标注日期"
                bib.append(f'<p id="s{m[1]}"><b>[{int(m[1])}]</b> {html.escape(m[2])}. {date}. <span>{html.escape(m[3])}</span></p>')
        toc.append(f'<div class="t1"><a href="#bib"><span>参考文献</span><i></i><b>{pg("bib")}</b></a></div>')
        have = {re.search(r'id="s(\d+)"', b)[1] for b in bib}
        missing = self.cited - have
        if missing:
            print("WARNING: cited but not in SOURCES.md:", sorted(missing))
        front = f'''
<section class="cover"><div class="ct"><p class="ck">简体中文参考译本</p><h1>{TITLE.replace("与", "与<br>", 1)}</h1>
<p class="cs">DRAM、HBM、NAND、HBF、CXL 与半导体设备生态：<br>技术机制、供应链、竞争格局与周期</p></div>
<div class="cb"><p>{EDITION}</p><p>资料截止日期：{CUTOFF}</p></div></section>
<section class="note"><h2>阅读说明</h2>
<p>本书是英文数据库的简体中文译本，仅供阅读参考。数字、日期、规格与引文如与英文版不一致，以英文版为准。</p>
<p>正文方括号中的上标数字对应书末“参考文献”的编号，与英文数据库 <span class="lat">SOURCES.md</span> 中的 S 编号一致。文献标题保留原文，便于检索。</p>
<p>公司名、产品名、标准号与常用缩写（如 HBM、TSV、CoWoS、LTA）保留英文或在首次出现时附英文。市场份额、价格与预测均注明机构和日期；不同机构口径不同，不宜直接合并计算。</p>
<p>带有“预测”“据报道”“厂商宣称”等字样的内容尚未得到独立证实。本书不构成投资建议。</p>
<p>厂商照片与视频链接仅保留在在线版本中，未收入本书。</p></section>
<section class="toc"><h2>目录</h2>{"".join(toc)}</section>'''
        back = f'<section class="bib" id="bib"><h2>参考文献</h2><p class="bn">编号与英文数据库的来源编号一致；仅列出本书引用的条目。</p><div class="bl">{"".join(bib)}</div></section>'
        return front + "".join(main) + back, "".join(css)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stdout + r.stderr)
    if r.stdout.strip():
        print(r.stdout.strip())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ZH / "存储器技术与半导体设备数据库-中文版.pdf"))
    ap.add_argument("--only")
    a = ap.parse_args()
    CACHE.mkdir(parents=True, exist_ok=True)
    b = Builder(a.only)
    b.body(None)
    (CACHE / "diagrams.json").write_text(json.dumps(b.diagrams, ensure_ascii=False))
    run(["node", str(TOOLS / "render_mermaid.mjs"), str(CACHE)])
    base = (TOOLS / "zh_print.css").read_text(encoding="utf8")
    pages, prev = None, None
    for step in range(5):  # pass 1 finds page numbers, pass 2 adds blank pages so chapters open on the right, then settle
        body, css = b.body(pages)
        def svg(m):
            s = (CACHE / f"{m[1]}.svg").read_text(encoding="utf8")
            w, h = map(float, re.search(r'viewBox="[-\d.]+ [-\d.]+ ([\d.]+) ([\d.]+)"', s).groups())
            mm = min(0.2, 168 / w, 150 / h)  # 0.2 mm per px sets 15px labels at about 8.5pt
            s = re.sub(r"<svg ", f'<svg data-mm="{w * mm:.0f}" ', s, count=1)
            return f'<figure class="dg" style="--w:{w * mm:.1f}mm">{s}</figure>'
        body = re.sub(r'<figure class="dg" data-k="(\w+)"></figure>', svg, body)
        doc = f'<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>{TITLE}（中文版）</title><style>{base}{css}</style></head><body>{body}</body></html>'
        (CACHE / "book.html").write_text(doc, encoding="utf8")
        run(["node", str(TOOLS / "print_pdf.mjs"), str(CACHE / "book.html"), a.out])
        d = fitz.open(a.out)
        pages = {k: v["page"] + 1 for k, v in d.resolve_names().items()}
        if step == 0:
            shift = 0
            for c in b.openers:
                if (pages[c] + shift) % 2 == 0:
                    b.blank.add(c)
                    shift += 1
        elif pages == prev:
            break
        prev = pages
    d = fitz.open(a.out)
    d.set_metadata({"title": f"{TITLE}（中文版）", "subject": f"简体中文参考译本，{EDITION}", "keywords": "HBM, DRAM, NAND, HBF, CXL"})
    tmp = a.out + ".tmp"
    d.save(tmp, garbage=4, deflate=True, clean=False)
    os.replace(tmp, a.out)
    print(f"{a.out}: {d.page_count} pages, {os.path.getsize(a.out)/1e6:.1f} MB, {len(b.diagrams)} diagrams, {len(b.cited)} sources")


if __name__ == "__main__":
    main()
