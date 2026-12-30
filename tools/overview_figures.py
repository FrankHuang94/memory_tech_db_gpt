#!/usr/bin/env python3
"""Draw the figures of the Chinese executive overview as SVG files.

Usage: python3 tools/overview_figures.py
All numbers come from the chapters named in the captions of overview.md.
"""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "memory-tech-db/11 Chinese translation/executive-overview/figures"
FONT = "'Noto Sans CJK SC','PingFang SC','Microsoft YaHei',sans-serif"
INK, SUB, GRID, AXIS, NAVY, TINT = "#1b2a41", "#56657a", "#e4e8ee", "#9aa5b4", "#1b3a5c", "#eef2f7"
BLUE, ORANGE, AQUA, GRAY, OCHRE = "#257de0", "#f47230", "#00b894", "#b4bcc7", "#8a5a1f"
LBLUE = "#9dc8f7"


class Svg:
    def __init__(self, w, h):
        self.w, self.h, self.e = w, h, []

    def add(self, s):
        self.e.append(s)

    def text(self, x, y, s, size=15, anchor="start", color=INK, weight=400, rot=None):
        tr = f' transform="rotate({rot} {x} {y})"' if rot else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{color}" font-weight="{weight}"{tr}>{s}</text>')

    def lines(self, x, y, rows, size=14, lh=1.45, **k):
        for i, r in enumerate(rows):
            self.text(x, y + i * size * lh, r, size, **k)

    def rect(self, x, y, w, h, fill=TINT, stroke="none", r=0, sw=1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def line(self, x1, y1, x2, y2, color=AXIS, sw=1, dash=None, arrow=False):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        a = ' marker-end="url(#a)"' if arrow else ""
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{sw}"{d}{a}/>')

    def column(self, x, base, w, h, fill):
        """Column growing up from the baseline with a rounded data end."""
        r = min(4, abs(h) / 2, w / 2)
        if h >= 0:
            self.add(f'<path d="M{x:.1f},{base:.1f}v{-(h - r):.1f}q0,{-r} {r},{-r}h{w - 2 * r:.1f}q{r},0 {r},{r}v{h - r:.1f}z" fill="{fill}"/>')

    def hbar(self, x, y, w, h, fill):
        r = min(4, w / 2, h / 2)
        self.add(f'<path d="M{x:.1f},{y:.1f}h{w - r:.1f}q{r},0 {r},{r}v{h - 2 * r:.1f}q0,{r} {-r},{r}h{-(w - r):.1f}z" fill="{fill}"/>')

    def key(self, x, y, items, size=14):
        for fill, label in items:
            self.rect(x, y - 11, 13, 13, fill, r=2)
            self.text(x + 19, y, label, size, color=SUB)
            x += 19 + sum(size if ord(c) > 255 else size * 0.58 for c in label) + 22

    def save(self, name):
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" font-family="{FONT}">'
                f'<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L8,4L0,8z" fill="{SUB}"/></marker></defs>'
                f'<rect width="{self.w}" height="{self.h}" fill="#ffffff"/>')
        (OUT / f"{name}.svg").write_text(head + "".join(self.e) + "</svg>\n", encoding="utf8")


def chain():
    s = Svg(900, 330)
    cols = [("材料与设备", ["光刻、刻蚀、沉积", "气体、光刻胶、硅片", "ASML、应用材料", "泛林、东京电子"], "EUV 光刻机、六氟化钨"),
            ("存储芯片制造", ["DRAM、HBM、NAND", "三星、SK 海力士、美光", "铠侠、闪迪", "长鑫存储、长江存储"], "先进 DRAM 晶圆、洁净室"),
            ("封装与测试", ["堆叠、基板、测试", "台积电、安靠、日月光", "揖斐电、欣兴电子", "爱德万测试、泰瑞达"], "基板、T-glass、探针卡"),
            ("加速器与服务器", ["GPU、TPU、定制芯片", "英伟达、AMD、Google", "博通、AWS", "服务器厂商"], "HBM 配额、基板配套"),
            ("云与终端", ["超大规模云厂商", "新兴算力云厂商", "手机与 PC 厂商", "汽车与工业"], "电力、融资、物料成本")]
    w, g = 160, 22
    for i, (t, rows, neck) in enumerate(cols):
        x = 6 + i * (w + g)
        s.rect(x, 10, w, 40, NAVY, r=4)
        s.text(x + w / 2, 36, t, 16, "middle", "#ffffff", 600)
        s.rect(x, 54, w, 128, TINT, r=4)
        s.lines(x + 10, 80, rows, 13.5, 1.95, color=INK)
        s.rect(x, 218, w, 70, "#fdf3e7", "#e3c08f", 4)
        words = neck.split("、")
        s.lines(x + w / 2, 247 if len(words) > 1 else 258, ["、".join(words[:-1]) + "、", words[-1]] if len(words) > 1 else [neck], 14, 1.5, anchor="middle", color=INK, weight=600)
        if i < 4:
            s.line(x + w + 3, 118, x + w + g - 3, 118, SUB, 1.6, arrow=True)
    s.text(6, 208, "2026 年底最紧的环节", 14, color=OCHRE, weight=600)
    s.text(6, 318, "资金反向流动：客户用预付款和长期协议支持晶圆厂与基板扩产，美光也向 ASML 预付款锁定光刻机。", 14, color=SUB)
    s.save("chain")


def hierarchy():
    s = Svg(900, 372)
    x0, x1 = 190, 660
    lx = lambda ns: x0 + (math.log10(ns)) / 9 * (x1 - x0)
    for d, lab in ((0, "1 纳秒"), (3, "1 微秒"), (6, "1 毫秒"), (9, "1 秒")):
        x = x0 + d / 9 * (x1 - x0)
        s.line(x, 34, x, 338, GRID)
        s.text(x, 24, lab, 13, "middle", SUB)
    s.text(690, 24, "在 AI 系统里做什么", 13, color=SUB)
    rows = [("SRAM 缓存", 1, 20, "芯片内部，保存正在用的数据"), ("HBM", 40, 200, "加速器旁，存权重与活跃上下文"), ("DDR5 / LPDDR5X", 40, 200, "CPU 主存，承接较冷的数据"),
            ("CXL 内存", 65, 320, "扩展 CPU 内存容量"), ("HBF（未上市）", 1e3, 3e4, "只读为主的权重与前缀"), ("NAND SSD", 1e4, 1e6, "键值缓存溢出、检查点、数据集"), ("机械硬盘", 3e6, 3e8, "冷数据与归档")]
    for i, (n, a, b, role) in enumerate(rows):
        y = 48 + i * 42
        s.text(178, y + 16, n, 15, "end", INK, 600)
        w = lx(b) - lx(a)
        fill = LBLUE if "未上市" in n else BLUE
        s.rect(lx(a), y + 1, w, 20, fill, r=4)
        s.text(690, y + 16, role, 14)
    s.line(x0, 338, x1, 338, AXIS)
    s.text(x0, 362, "访问延迟（对数刻度，量级示意）。越靠左越快，每 GB 成本也越高。", 13.5, color=SUB)
    s.save("hierarchy")


def dram():
    s = Svg(900, 318)
    s.text(10, 24, "电路：一个晶体管加一个电容", 15, weight=600)
    s.line(40, 80, 400, 80, BLUE, 4)
    s.text(404, 85, "字线", 14)
    s.line(110, 46, 110, 250, ORANGE, 4)
    s.text(110, 272, "位线", 14, "middle")
    s.line(110, 150, 190, 150, INK, 2.5); s.line(230, 150, 300, 150, INK, 2.5)
    s.line(190, 132, 190, 168, INK, 2.5); s.line(230, 132, 230, 168, INK, 2.5); s.line(186, 124, 234, 124, INK, 4)
    s.line(210, 80, 210, 124, INK, 2.5)
    s.text(210, 192, "访问晶体管", 14, "middle")
    s.line(300, 150, 300, 178, INK, 2.5); s.line(276, 178, 324, 178, INK, 5); s.line(276, 190, 324, 190, INK, 5); s.line(300, 190, 300, 222, INK, 2.5)
    for k, w in enumerate((18, 11, 5)):
        s.line(300 - w, 222 + k * 6, 300 + w, 222 + k * 6, INK, 2)
    s.text(334, 190, "电容：有电荷为 1", 14)
    s.text(10, 304, "字线打开开关，位线读出电荷；读取会破坏电荷，须立即写回。", 14, color=SUB)
    s.text(500, 24, "剖面：自下而上的制造顺序", 15, weight=600)
    lay = [("金属互连", "#d8dee7", 34), ("电容（最难的模块）", "#cfe3fb", 74), ("存储节点接触", "#e6ebf2", 26), ("位线", "#fbd9c5", 26), ("埋入式字线与晶体管", "#bcd7f7", 40), ("硅衬底与隔离", "#e6ebf2", 34)]
    y = 40
    for i, (n, c, h) in enumerate(lay):
        s.rect(500, y, 290, h - 2, c, r=2)
        s.text(645, y + h / 2 + 4, n, 14, "middle")
        s.text(806, y + h / 2 + 4, f"第 {len(lay) - i} 步", 13, color=SUB)
        y += h
    s.text(500, 304, "电容做得越高，电荷越多，刻蚀与沉积也越难。", 14, color=SUB)
    s.save("dram")


def nand():
    s = Svg(900, 330)
    s.text(10, 24, "结构：存储阵列与逻辑电路分别制造，再键合", 15, weight=600)
    for i in range(12):
        s.rect(60, 44 + i * 13, 330, 10.5, BLUE if i % 2 == 0 else "#d6e6fa")
    for k in range(6):
        s.rect(86 + k * 54, 40, 14, 164, "#ffffff", INK, 6, 1.6)
    s.text(402, 74, "字线层：数百层", 14); s.text(402, 124, "沟道孔：贯穿全部层，", 14); s.text(402, 144, "形成一串存储单元", 14)
    s.line(60, 213, 390, 213, ORANGE, 3, "7 4"); s.text(402, 218, "键合界面", 14, weight=600)
    s.rect(60, 222, 330, 40, "#fbe3d5", r=2); s.text(225, 247, "CMOS 逻辑晶圆（读写与控制电路）", 14, "middle")
    s.text(10, 296, "层数增加容量，键合让两片晶圆各用最合适的工艺。", 14, color=SUB)
    s.text(590, 24, "每个单元存几位", 15, weight=600)
    s.text(650, 52, "电压状态数", 13, color=SUB)
    for i, (n, st, use) in enumerate([("SLC", 2, "1 位，最快最耐用"), ("TLC", 8, "3 位，主流"), ("QLC", 16, "4 位，大容量"), ("PLC", 32, "5 位，开发中")]):
        y = 68 + i * 48
        s.text(640, y + 16, n, 15, "end", INK, 600)
        s.hbar(650, y + 1, st * 5, 20, BLUE)
        s.text(650 + st * 5 + 8, y + 16, str(st), 14)
        s.text(650, y + 38, use, 13, color=SUB)
    s.text(590, 296, "状态越多越便宜，也越慢、越不耐写。", 14, color=SUB)
    s.save("nand")


def hbm():
    s = Svg(900, 330)
    s.rect(30, 270, 640, 28, "#dfe5ec", r=2); s.text(350, 290, "有机封装基板", 14, "middle")
    s.rect(50, 226, 600, 36, "#f3dfc4", r=2); s.text(350, 254, "中介层：在 HBM 与处理器之间布线", 14, "middle")
    for k in range(26):
        s.rect(60 + k * 22.7, 263, 9, 6, SUB, r=3)
    s.rect(250, 61, 200, 157, NAVY, r=3); s.text(350, 134, "GPU / 加速器", 17, "middle", "#ffffff", 600); s.text(350, 158, "计算裸片", 14, "middle", "#dbe6f3")
    s.text(350, 46, "两者顶面齐平，共用冷板", 14, "middle", SUB)
    for x in (70, 476):
        s.rect(x, 194, 150, 24, ORANGE, r=2); s.text(x + 75, 211, "基底裸片（逻辑）", 13, "middle", INK, 600)
        for i in range(8):
            s.rect(x, 194 - (i + 1) * 17, 150, 14, "#bcd7f7", r=2)
        for k in range(7):
            s.line(x + 15 + k * 20, 60, x + 15 + k * 20, 194, BLUE, 2.2)
    s.text(140, 46, "8 层 DRAM 裸片", 14, "middle"); s.text(562, 46, "竖线为硅通孔", 14, "middle")
    for a, b in ((74, 216), (254, 446), (480, 622)):         # microbumps between the dies and the interposer
        for k in range(int((b - a) / 9) + 1):
            s.rect(a + k * 9, 218, 4, 8, SUB)
    for x0, x1 in ((206, 268), (490, 432)):                   # signals drop into the interposer and come back up
        s.add(f'<path d="M{x0} 208V235H{x1}V212" fill="none" stroke="#fff" stroke-width="5.5"/><path d="M{x0} 208V235H{x1}V212" fill="none" stroke="#c81e2b" stroke-width="2.6"/>'
              f'<path d="M{x1 - 5} 212L{x1} 202L{x1 + 5} 212Z" fill="#c81e2b" stroke="#fff" stroke-width="1"/>')
    s.rect(700, 40, 190, 252, TINT, r=4)
    s.text(714, 66, "带宽怎么算", 15, weight=600)
    s.lines(714, 94, ["接口宽度 × 单引脚速率", "÷ 8", "", "HBM4 标准：", "2,048 位 × 8 Gb/s ÷ 8", "≈ 2 TB/s", "", "HBM4E（16 Gb/s）：", "≈ 4 TB/s"], 14, 1.5)
    s.text(30, 321, "层数决定容量，不改变带宽；接口宽度和引脚速率决定带宽。红线是信号的走法。", 14, color=SUB)
    s.save("hbm")


def yield_chart():
    s = Svg(900, 300)
    X = {8: 120, 12: 300, 16: 480, 20: 660}
    Y = lambda v: 240 - (v - 50) / 50 * 200
    for v in (50, 60, 70, 80, 90, 100):
        s.line(90, Y(v), 690, Y(v), GRID if v > 50 else AXIS); s.text(80, Y(v) + 5, f"{v}%", 13, "end", SUB)
    for n, x in X.items():
        s.text(x, 262, f"{n} 层", 14, "middle", SUB)
    for p, col, lab in ((0.995, BLUE, "每层 99.5%"), (0.99, ORANGE, "每层 99%"), (0.97, AQUA, "每层 97%")):
        pts = [(X[n], Y(100 * p ** n)) for n in X]
        s.add(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{col}" stroke-width="2.4" stroke-linejoin="round"/>')
        for n in X:
            a, b = X[n], Y(100 * p ** n)
            s.add(f'<circle cx="{a}" cy="{b:.1f}" r="5" fill="{col}" stroke="#fff" stroke-width="2"/>')
        s.text(704, Y(100 * p ** 20) + 5, f"{lab}：20 层时 {100 * p ** 20:.0f}%", 14)
        s.text(X[8], Y(100 * p ** 8) + (22 if p == 0.99 else -11), f"{100 * p ** 8:.0f}%", 13, "middle", SUB)
    s.text(90, 26, "整个堆叠的良率", 14, color=SUB)
    s.text(90, 290, "按“每层良率的层数次方”计算，仅作示意，并非厂商数据。", 13.5, color=SUB)
    s.save("yield")


def wafer_bits():
    s = Svg(900, 236)
    s.text(10, 24, "2027 年 HBM 在 DRAM 中的占比（TrendForce）", 15, weight=600)
    for i, (n, v) in enumerate((("晶圆投入", 30), ("位元产出", 13))):
        y = 48 + i * 58
        s.text(84, y + 17, n, 14, "end")
        s.rect(94, y, 340 * v / 100 - 1, 24, ORANGE, r=0); s.rect(94 + 340 * v / 100 + 1, y, 340 * (1 - v / 100) - 1, 24, "#d9dfe7")
        s.text(94 + 340 * v / 200, y + 17, f"{v}%", 14, "middle", INK, 600)
        s.text(94 + 340 * (v / 100 + (1 - v / 100) / 2), y + 17, "常规 DRAM", 13, "middle", SUB)
    s.text(94, 180, "三成晶圆只换来一成多的位元，", 14, color=SUB); s.text(94, 202, "常规 DRAM 因此更紧。", 14, color=SUB)
    s.text(510, 24, "同样位元所需晶圆，常规 DRAM = 1（美光）", 15, weight=600)
    for i, (n, v, lab) in enumerate((("常规 DRAM", 1, "1"), ("HBM3E", 3, "约 3"), ("HBM4E", 4, "接近 4"), ("HBM5", 5, "5 以上"))):
        y = 48 + i * 38
        s.text(596, y + 16, n, 14, "end"); s.hbar(606, y, v * 42, 22, GRAY if i == 0 else BLUE); s.text(606 + v * 42 + 8, y + 16, lab, 14)
    s.save("wafer_bits")


def hbm_share():
    s = Svg(900, 262)
    s.key(140, 24, [(BLUE, "三星"), (ORANGE, "SK 海力士"), (AQUA, "美光"), (GRAY, "未说明")])
    data = [("2025 年第三季度", "Counterpoint", (23, 56, 21, 0)), ("2026 年第三季度", "Counterpoint", (35, 44, 21, 0)), ("2027 年预测", "TrendForce", (40, 32, 23, 5))]
    for i, (n, src, vals) in enumerate(data):
        y, x = 46 + i * 62, 140
        s.text(128, y + 13, n, 14, "end", INK, 600); s.text(128, y + 31, src, 12.5, "end", SUB)
        for v, c in zip(vals, (BLUE, ORANGE, AQUA, GRAY)):
            if v:
                w = v * 7.3
                s.rect(x, y, w - 2, 32, c); s.text(x + w / 2 - 1, y + 21, f"{v}%", 15, "middle", "#ffffff" if c == BLUE else INK, 600)
                x += w
    s.text(140, 250, "按营收计算。前两行与预测来自不同机构，方向比具体幅度更可靠。", 13.5, color=SUB)
    s.save("hbm_share")


def market():
    s = Svg(900, 300)
    Y = lambda v: 244 - v / 16000 * 200
    for v in (0, 4000, 8000, 12000, 16000):
        s.line(100, Y(v), 620, Y(v), GRID if v else AXIS); s.text(90, Y(v) + 5, f"{v:,}", 13, "end", SUB)
    s.text(100, 24, "销售额，亿美元", 13.5, color=SUB); s.key(250, 24, [(BLUE, "存储器"), (GRAY, "逻辑芯片")])
    for i, (y, m, l) in enumerate((("2025 年", 2300, 3000), ("2026 年预测", 10230, 4640), ("2027 年预测", 15350, 6910))):
        x = 150 + i * 165
        s.column(x, 244, 46, 244 - Y(m), BLUE); s.column(x + 50, 244, 46, 244 - Y(l), GRAY)
        s.text(x + 23, Y(m) - 7, f"{m:,}", 14, "middle", INK, 600); s.text(x + 73, Y(l) - 7, f"{l:,}", 13, "middle", SUB)
        s.text(x + 48, 266, y, 14, "middle")
    s.rect(660, 44, 230, 200, TINT, r=4)
    s.text(676, 72, "增长从哪里来", 15, weight=600)
    s.lines(676, 100, ["2026 年存储器销售额", "增长约 345%", "DRAM 位元只增长接近 30%", "平均售价约为 2025 年的", "3.5 倍（推算）", "", "价格回落时，收入也会快速", "回落"], 14, 1.35)
    s.text(100, 292, "来源：WSTS 2026 年秋季预测。", 13.5, color=SUB)
    s.save("market")


def shares():
    s = Svg(900, 296)
    for x0, title, rows in ((0, "DRAM 营收份额，2026 年第三季度", (("三星", 37.8), ("SK 海力士", 28.7), ("美光", 20.6), ("长鑫存储", 9.1), ("南亚科技", 2.2), ("华邦电子", 0.8))),
                            (460, "NAND 营收份额，2026 年第三季度", (("三星", 27.9), ("SK 海力士集团", 17.6), ("铠侠", 15.0), ("美光", 14.5), ("长江存储*", 13.0), ("闪迪", 11.0)))):
        s.text(x0 + 6, 24, title, 15, weight=600)
        for i, (n, v) in enumerate(rows):
            y = 44 + i * 35
            s.text(x0 + 112, y + 16, n, 14, "end"); s.hbar(x0 + 122, y, v * 6.4, 22, BLUE); s.text(x0 + 122 + v * 6.4 + 8, y + 16, f"{v}%", 14)
    s.text(6, 282, "来源：TrendForce；*长江存储为 Counterpoint 口径，未列入 TrendForce 的上市厂商排名，不宜与其他数值相加。", 13.5, color=SUB)
    s.save("shares")


def fabs():
    s = Svg(900, 470)
    x0, x1, t0, t1 = 250, 880, 2026.0, 2031.9
    X = lambda t: x0 + (t - t0) / (t1 - t0) * (x1 - x0)
    for y in range(2026, 2032):
        s.line(X(y), 34, X(y), 440, GRID); s.text(X(y) + 4, 26, str(y), 13.5, color=SUB)
    groups = [("DRAM 与 HBM", BLUE, [("SK 海力士 M15X 满产", 2026.0, 2026.95), ("三星 P4 第三洁净室", 2026.75, 2027.95), ("SK 海力士龙仁一厂", 2027.1, 2027.95), ("美光爱达荷 ID1", 2027.45, 2028.45), ("美光铜锣厂", 2027.45, 2028.45), ("三星 P5 首个洁净室", 2028.0, 2028.95), ("美光广岛", 2028.5, 2029.45), ("美光 ID2 洁净室", 2028.8, 2029.95), ("美光纽约克莱", 2030.0, 2031.45)]),
              ("NAND", ORANGE, [("长江存储三厂", 2026.95, 2027.95), ("美光新加坡 NAND", 2028.5, 2029.95), ("SK 海力士 M17", 2028.95, 2030.45), ("铠侠北上 K3", 2029.3, 2030.2)]),
              ("HBM 封装", AQUA, [("美光新加坡封装", 2027.05, 2027.95), ("SK 海力士 P&amp;T7", 2027.95, 2028.95), ("三星温阳", 2028.45, 2029.45), ("SK 海力士印第安纳", 2028.55, 2029.95), ("美光马西", 2031.0, 2031.9)])]
    y = 44
    for g, c, rows in groups:
        s.text(8, y + 14, g, 14, color=OCHRE, weight=600)
        for n, a, b in rows:
            s.text(x0 - 10, y + 14, n, 13.5, "end"); s.rect(X(a), y + 3, X(b) - X(a), 14, c, r=4)
            y += 21
        s.line(8, y + 2, x1, y + 2, GRID); y += 9
    s.text(8, 462, "条形从已公布的里程碑开始，长度示意一般爬坡时间，并非公司指引。", 13.5, color=SUB)
    s.save("fabs")


def semi():
    s = Svg(900, 262)
    for x0, title, vals, c in ((0, "DRAM 设备销售额，亿美元", (279, 461, 660, 788), BLUE), (460, "NAND 设备销售额，亿美元", (106, 166, 200, 208), BLUE)):
        s.text(x0 + 6, 24, title, 15, weight=600)
        Y = lambda v: 212 - v / 800 * 164
        s.line(x0 + 20, 212, x0 + 410, 212, AXIS)
        for i, (n, v) in enumerate(zip(("2025", "2026 预测", "2027 预测", "2028 预测"), vals)):
            x = x0 + 46 + i * 94
            s.column(x, 212, 44, 212 - Y(v), GRAY if i == 0 else c); s.text(x + 22, Y(v) - 7, str(v), 14, "middle", INK, 600); s.text(x + 22, 232, n, 13.5, "middle", SUB)
    s.text(6, 256, "来源：SEMI 2026 年 12 月预测；2025 年与 2027 年数值按其公布的增速推算。", 13.5, color=SUB)
    s.save("semi")


def contract():
    s = Svg(900, 372)
    q = ["25Q1", "25Q2", "25Q3", "25Q4", "26Q1", "26Q2", "26Q3", "26Q4", "27Q1", "27Q2", "27Q3", "27Q4"]
    dram = [(-13, -8), (-5, 0), (10, 15), (45, 50), (93, 98), (58, 63), (13, 18), (10, 15), (3, 10), (3, 8), (0, 5), (0, 5)]
    nand = [(-15, -10), None, (5, 10), None, (85, 90), (70, 75), (10, 15), (8, 13), (-5, 0), "↓", "↓", "↓"]
    for x0, title, data, c in ((0, "常规 DRAM 合约价，环比", dram, BLUE), (460, "NAND 合约价，环比", nand, ORANGE)):
        s.text(x0 + 6, 24, title, 15, weight=600)
        Y = lambda v: 262 - v / 100 * 200
        for v in (-20, 0, 25, 50, 75, 100):
            s.line(x0 + 48, Y(v), x0 + 424, Y(v), AXIS if v == 0 else GRID); s.text(x0 + 42, Y(v) + 5, f"{v:+d}%" if v else "0%", 12.5, "end", SUB)
        s.rect(x0 + 48 + 8 * 31.2, 44, 4 * 31.2, 262, "#f3f5f8"); s.text(x0 + 48 + 10 * 31.2, 60, "预测", 13, "middle", SUB)
        for v in (0,):
            s.line(x0 + 48, Y(v), x0 + 424, Y(v), AXIS)
        for i, d in enumerate(data):
            x = x0 + 48 + i * 31.2 + 7
            s.text(x + 9, 322, q[i], 11.5, "middle", SUB)
            if d is None:
                s.text(x + 9, Y(0) - 8, "无数据", 9.5, "middle", SUB)
            elif d == "↓":
                s.text(x + 9, Y(0) + 20, "跌", 13, "middle", INK)
            else:
                s.rect(x, Y(d[1]), 18, max(4, Y(d[0]) - Y(d[1])), c, r=3)
        hi = data[4]
        s.text(x0 + 48 + 4 * 31.2 + 30, Y(hi[1]) + 12, f"+{hi[0]}% 至 +{hi[1]}%", 13)
    s.text(6, 350, "条形表示 TrendForce 公布的区间。2025 年第四季度和 2026 年第一季度的 DRAM 为实际结果，其余多为当季前的预测。", 13, color=SUB)
    s.text(6, 368, "NAND 2027 年第二季度起只公布方向。", 13, color=SUB)
    s.save("contract")


def spot():
    s = Svg(900, 270)
    T = lambda d, x0: x0 + 60 + d / 361 * 320          # days after 2025-12-25
    for x0, title, pts, top, ticks, c, note in (
            (0, "512Gb TLC NAND 晶圆现货价，美元", ((0, 13.055), (299, 18.592), (348, 10.069), (361, 9.236)), 25, (0, 5, 10, 15, 20, 25), ORANGE, 22),
            (460, "DDR4 8Gb 现货价，美元", ((0, 23.746), (299, 46.357), (348, 40.80), (361, 38.56)), 50, (0, 10, 20, 30, 40, 50), BLUE, None)):
        Y = lambda v: 214 - v / top * 166
        s.text(x0 + 6, 24, title, 15, weight=600)
        for v in ticks:
            s.line(x0 + 50, Y(v), x0 + 400, Y(v), GRID if v else AXIS); s.text(x0 + 44, Y(v) + 5, str(v), 13, "end", SUB)
        if note:
            s.line(x0 + 50, Y(note), x0 + 400, Y(note), SUB, 1.5, "6 4"); s.text(x0 + 56, Y(note) - 6, "本轮高点约 22 美元", 13, color=SUB)
        P = [(T(d, x0), Y(v)) for d, v in pts]
        s.add(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in P)}" fill="none" stroke="{c}" stroke-width="2.4" stroke-linejoin="round"/>')
        for (a, b), (d, v) in zip(P, pts):
            s.add(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="5" fill="{c}" stroke="#fff" stroke-width="2"/>')
        s.text(P[0][0] + 12, P[0][1] + 24, f"{pts[0][1]:.1f}", 14, "middle"); s.text(P[1][0] - 4, P[1][1] - 11, f"{pts[1][1]:.1f}", 14, "middle"); s.text(P[3][0] + 2, P[3][1] + 22, f"{pts[3][1]:.1f}", 14, "middle", INK, 600)
        s.text(x0 + 60, 236, "2025 年 12 月", 13, "middle", SUB); s.text(P[1][0] - 8, 236, "10 月", 13, "middle", SUB); s.text(P[3][0] + 4, 236, "2026 年 12 月", 13, "middle", SUB)
    s.text(6, 262, "来源：TrendForce 四个日期的读数，两点之间以直线相连，不代表中间走势。", 13.5, color=SUB)
    s.save("spot")


def ai_demand():
    s = Svg(900, 262)
    s.text(6, 24, "九大云服务商资本开支，亿美元", 15, weight=600); s.text(466, 24, "AI 服务器出货量增速", 15, weight=600)
    s.line(20, 212, 410, 212, AXIS); s.line(480, 212, 870, 212, AXIS)
    for i, (n, v, lab) in enumerate((("2026 年", 9570, "9,570"), ("2027 年预测", 15000, "超过 15,000"))):
        x = 100 + i * 160; h = v / 16000 * 160
        s.column(x, 212, 56, h, BLUE); s.text(x + 28, 212 - h - 8, lab, 14, "middle", INK, 600); s.text(x + 28, 232, n, 13.5, "middle", SUB)
    for i, (n, v, lab) in enumerate((("2026 年", 32.2, "+32%"), ("2027 年预测", 28.5, "+28–29%"), ("2028 年预测", 8, "约 +8%"))):
        x = 520 + i * 120; h = v / 36 * 160
        s.column(x, 212, 56, h, ORANGE); s.text(x + 28, 212 - h - 8, lab, 14, "middle", INK, 600); s.text(x + 28, 232, n, 13.5, "middle", SUB)
    s.text(6, 256, "来源：TrendForce（资本开支为 2026 年 10 月预测，出货增速为 2026 年 12 月预测）。", 13.5, color=SUB)
    s.save("ai_demand")


def kv():
    s = Svg(900, 252)
    tiers = [("HBM", "正在生成的会话", "Rubin 每颗 GPU 288 GB", BLUE, "#ffffff"), ("LPDDR5X", "刚暂停的会话", "每颗 Vera CPU 最高 1.5 TB", LBLUE, INK), ("CMX 闪存层", "可跨会话复用的上下文", "每颗 GPU 最高 16 TB", "#fbc9ae", INK), ("SSD 与对象存储", "长期保存的历史与数据", "每盘最高 245 TB", "#dfe5ec", INK)]
    for i, (n, use, cap, c, tc) in enumerate(tiers):
        x, h = 8 + i * 224, 88
        s.rect(x, 40, 200, h, c, r=5); s.text(x + 100, 76, n, 18, "middle", tc, 600); s.text(x + 100, 104, use, 14, "middle", tc)
        s.text(x + 100, 154, cap, 14, "middle")
        if i < 3:
            s.line(x + 203, 84, x + 221, 84, SUB, 2, arrow=True)
    s.text(8, 24, "对话暂停后，键值缓存逐级下移；用户回来时再取回，省去重新计算", 14.5, weight=600)
    s.line(20, 184, 880, 184, SUB, 1.6, arrow=True)
    s.text(20, 206, "快、贵、容量小", 14, color=SUB); s.text(880, 206, "慢、便宜、容量大", 14, "end", SUB)
    s.text(8, 242, "容量为厂商公布的上限。CMX 是英伟达上下文存储平台的名称，2026 年 3 月前称 ICMS。", 13.5, color=SUB)
    s.save("kv")


def basedie():
    s = Svg(900, 306)
    P = [("标准 HBM", "JEDEC 定义接口", ("内存控制器", "宽接口 PHY"), ("标准基底裸片",), "2,048 位标准总线", "存储厂商设计基底裸片，可换供应商"),
         ("NVHBM", "英伟达定义接口", ("更多计算单元",), ("内存控制器", "英伟达设计"), "窄而快的裸片间链路", "存储厂商按图制造，规格由英伟达掌握"),
         ("UCIe.mem", "行业联盟定义接口", ("更多计算单元",), ("内存控制器", "任何厂商"), "开放芯粒链路", "2026 年 11 月才有规范，尚无产品")]
    for i, (n, who, gpu, base, link, note) in enumerate(P):
        x = 6 + i * 300
        s.rect(x, 6, 284, 292, "#ffffff", "#c5cedb", 6)
        s.text(x + 142, 34, n, 17, "middle", NAVY, 600); s.text(x + 142, 56, who, 13.5, "middle", OCHRE)
        s.rect(x + 14, 90, 108, 128, NAVY, r=4); s.text(x + 68, 112, "计算裸片", 13.5, "middle", "#dbe6f3")
        for k, g in enumerate(gpu):
            hot = "控制器" in g
            s.rect(x + 22, 126 + k * 42, 92, 32, ORANGE if hot else "#33557c", r=3); s.text(x + 68, 147 + k * 42, g, 13, "middle", INK if hot else "#ffffff", 600 if hot else 400)
        for k in range(4):
            s.rect(x + 162, 90 + k * 14, 108, 11, "#bcd7f7", r=2)
        s.rect(x + 162, 150, 108, 68, "#dfe5ec" if i == 0 else ORANGE, r=4)
        s.lines(x + 216, 188 if len(base) == 1 else 178, base, 13.5, 1.5, anchor="middle", weight=600)
        s.line(x + 124, 184, x + 160, 184, SUB, 4 if i == 0 else 2)
        s.text(x + 142, 242, link, 13.5, "middle", SUB)
        s.lines(x + 142, 266, [note[:note.find("，") + 1], note[note.find("，") + 1:]], 13.5, 1.45, anchor="middle")
    s.save("basedie")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for f in (chain, hierarchy, dram, nand, hbm, yield_chart, wafer_bits, hbm_share, market, shares, fabs, semi, contract, spot, ai_demand, kv, basedie):
        f()
    print(f"wrote {len(list(OUT.glob('*.svg')))} figures to {OUT}")


if __name__ == "__main__":
    main()
