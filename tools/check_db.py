#!/usr/bin/env python3
"""Check the database and, with --write, refresh the generated parts.

  python3 tools/check_db.py            report problems only
  python3 tools/check_db.py --write    also rebuild SOURCES.md, INDEX.md word counts and the PROGRESS.md total,
                                       and copy footnote definitions into the Chinese pages

Checks: footnotes defined and used, one definition per source ID, relative links, Mermaid syntax
(needs `npm --prefix tools install`), and that every Chinese page matches its English page in
headings, tables, diagrams, citations and money amounts.
"""
import collections, os, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB, TOOLS = ROOT / "memory-tech-db", ROOT / "tools"
ZH = DB / "11 Chinese translation"
CONTROL = {"INDEX.md", "PROGRESS.md", "README.md", "SOURCES.md"}
problems = []


def bad(f, msg):
    problems.append(f"{f}: {msg}")


def english():
    return sorted(p for p in DB.glob("*/*.md") if ZH not in p.parents)


def words(p):
    return len(p.read_text(encoding="utf8").split())


def defs(t):
    return dict(re.findall(r"^\[\^(S\d+)\]:[ \t]*(.*)$", t, re.M))


def refs(t):
    return set(re.findall(r"\[\^(S\d+)\](?!:)", t))


def body(t):
    return re.sub(r"^\[\^S\d+\]:.*$", "", t, flags=re.M)


def check_links(p, t):
    for m in re.finditer(r"\]\((?!https?://|#|mailto:)([^)]+)\)", t):
        q = (p.parent / m[1].split("#")[0].replace("%20", " ")).resolve()
        if not q.exists():
            bad(p.relative_to(ROOT), f"broken link {m[1]}")


def check_mermaid(files):
    if not (TOOLS / "node_modules").exists():
        print("note: skipping Mermaid checks, run npm --prefix tools install")
        return
    r = subprocess.run(["node", str(TOOLS / "check_mermaid.mjs"), *map(str, files)], capture_output=True, text=True)
    for line in r.stdout.splitlines():
        problems.append(line)
    if r.returncode and not r.stdout:
        problems.append("mermaid check failed: " + r.stderr[:300])


UNIT = {"trillion": 1e12, "billion": 1e9, "million": 1e6, "T": 1e12, "B": 1e9, "M": 1e6}
CUR = r"(?:US\$|\$|KRW ?|RMB ?|CNY ?|¥|JPY ?|NT\$|€|EUR ?)"


def zh_forms(value):
    out = set()
    for scale, name in ((1e12, "万亿"), (1e8, "亿"), (1e4, "万")):
        x = value / scale
        if 0.09 <= x < 1e6:
            for s in (f"{x:.6f}".rstrip("0").rstrip("."), f"{x:.1f}", f"{x:.2f}"):
                out.add(s + name)
    return out


def check_amounts(name, en, zh):
    flat = re.sub(r"[\s,]", "", zh)
    for m in re.finditer(CUR + r"([\d,]+(?:\.\d+)?)[ -]?(trillion|billion|million|T|B|M)\b", en):
        v = float(m[1].replace(",", "")) * UNIT[m[2]]
        if not any(f.replace(",", "") in flat for f in zh_forms(v)):
            bad(name, f"amount not found in Chinese: {m[0]} (expected one of {sorted(zh_forms(v))[:3]})")


def check_zh(p):
    q = ZH / p.relative_to(DB)
    n = q.relative_to(DB)
    if not q.exists():
        return bad(n, "missing translation")
    en, zh = p.read_text(encoding="utf8"), q.read_text(encoding="utf8")
    for label, rx in (("headings", r"^#{1,4} "), ("table rows", r"^\|"), ("diagrams", r"^```mermaid"), ("bullets", r"^\s*(?:[-*]|\d+\.) ")):
        a, b = len(re.findall(rx, body(en), re.M)), len(re.findall(rx, body(zh), re.M))
        if a != b:
            bad(n, f"{label}: English {a}, Chinese {b}")
    a, b = re.findall(r"\[\^(S\d+)\]", body(en)), re.findall(r"\[\^(S\d+)\]", body(zh))
    ca, cb = collections.Counter(a), collections.Counter(b)
    if ca != cb:
        bad(n, f"citations differ: missing {dict(ca - cb)} extra {dict(cb - ca)}")
    ratio = len(re.findall(r"[\u4e00-\u9fff]", body(zh))) / max(1, len(body(en).split()))
    if ratio < 1.15 and "glossary" not in p.name:
        bad(n, f"looks shortened: {ratio:.2f} Chinese characters per English word")
    check_amounts(n, body(en), body(zh))


def sync_zh(p):
    """Copy footnote definitions from the English page and link back to it."""
    q = ZH / p.relative_to(DB)
    if not q.exists():
        return
    d = defs(p.read_text(encoding="utf8"))
    zh = body(q.read_text(encoding="utf8"))
    zh = re.sub(r"^> \[英文原文\].*\n", "", zh, flags=re.M)
    zh = re.sub(r"^(> \*\*最后更新：.*)$", rf"\1\n> [英文原文](../../{p.relative_to(DB).as_posix()})", zh, count=1, flags=re.M)
    zh = re.sub(r"\n+## 来源\s*\Z", "", zh.rstrip() + "\n").rstrip() + "\n"
    keep = [k for k in d if k in refs(zh)]
    if keep:
        zh += "\n## 来源\n\n" + "\n".join(f"[^{k}]: {d[k]}" for k in keep) + "\n"
    q.write_text(zh, encoding="utf8")


def main():
    write = "--write" in sys.argv
    files, seen, used = english(), {}, collections.defaultdict(list)
    for p in files:
        t = p.read_text(encoding="utf8")
        d, r = defs(t), refs(t)
        n = p.relative_to(DB)
        if r - set(d):
            bad(n, f"undefined footnotes {sorted(r - set(d))}")
        if set(d) - r:
            bad(n, f"unused footnotes {sorted(set(d) - r)}")
        for k, v in d.items():
            used[k].append(str(n))
            if seen.setdefault(k, v) != v:
                bad(n, f"{k} defined differently elsewhere")
        check_links(p, t)
    zh = sorted(ZH.rglob("*.md"))
    for p in zh:
        check_links(p, p.read_text(encoding="utf8"))
    for p in files:
        check_zh(p)
    check_mermaid(files + zh)

    if write:
        for p in files:
            sync_zh(p)
        rows = []
        for k in sorted(seen, key=lambda s: int(s[1:])):
            v = seen[k]
            url = re.search(r"https?://\S+$", v)
            head = v[: url.start()].rstrip(", ") if url else v
            m = re.search(r",\s*(?:published|Published)\s+(\d{4}(?:-\d\d){0,2})", head)
            date = m[1] if m else "No date shown"
            title = re.split(r",\s*(?:published|Published|crawled|Crawled|accessed|Accessed|submitted|dated|no publish date|no stable)\b", head)[0]
            m2 = re.search(r"(?:submitted|dated|released)\s+(\d{4}-\d\d-\d\d)", head)
            rows.append(f"| {k} | {title.replace('|', '/')} | {url[0] if url else ''} | {m2[1] if m2 and not m else date} | {'; '.join(used[k])} |")
        (DB / "SOURCES.md").write_text(SOURCES_HEAD + "\n".join(rows) + "\n", encoding="utf8")
        idx = (DB / "INDEX.md").read_text(encoding="utf8")
        def count(m):
            f = DB / m[2]
            return f"{m[1]}{words(f):,} |" if f.exists() else m[0]
        idx = re.sub(r"(\| \[[^\]]+\]\(([^)]+)\) \| [^|]* \| [^|]* \| )[\d,]+ \|", count, idx)
        total = sum(words(p) for p in files) + words(DB / "README.md")
        idx = re.sub(r"\*\*TOTAL WORD COUNT: [\d,]+\*\*", f"**TOTAL WORD COUNT: {total:,}**", idx)
        (DB / "INDEX.md").write_text(idx, encoding="utf8")
        prog = (DB / "PROGRESS.md").read_text(encoding="utf8")
        prog = re.sub(r"\*\*Running database total: [\d,]+ words\*\*", f"**Running database total: {total:,} words**", prog)
        (DB / "PROGRESS.md").write_text(prog, encoding="utf8")
        print(f"wrote SOURCES.md ({len(rows)} sources), INDEX.md and PROGRESS.md totals ({total:,} words)")
    print(f"{len(files)} English chapters, {len(seen)} sources, {len(problems)} problems")
    print("\n".join(problems))
    sys.exit(bool(problems))


SOURCES_HEAD = """# Master Bibliography

This table is generated from the footnotes in the chapters by `python3 tools/check_db.py --write`. Edit the footnotes, not this file. Every source has one ID across the database. "No date shown" means the page does not carry a publish date.

| ID | Source | URL | Publish Date | Used In |
|---|---|---|---|---|
"""

if __name__ == "__main__":
    main()
