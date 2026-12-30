#!/usr/bin/env python3
"""Draw the six step-by-step explainer pictures of the Chinese executive overview.

Usage: python3 tools/overview_explainers.py
Every position, level and count comes from the small models at the top of each function;
the source of each input is named on the matching page of overview.md.
One color per job and one number per part across all six pictures.
"""
import math

from overview_figures import OUT, Svg as Base

INK, SUB, RULE, RED = "#1b2a41", "#46505b", "#cbd2d9", "#c81e2b"
# role: light, mid, dark line, balloon
ROLE = {
    "memory": ("#bcd7f7", "#257de0", "#1757ac", "#1757ac"),   # DRAM dies, stored charge
    "base": ("#fbd0b5", "#f47230", "#a8430f", "#b34a10"),     # base die
    "logic": ("#c9d5e3", "#1b3a5c", "#0f2540", "#1b3a5c"),    # GPU, amplifier, word line
    "metal": ("#f6e6b4", "#d9ab2e", "#7a5c0b", "#80600c"),    # copper, solder, bit line
    "fill": ("#c4ece2", "#3cc4a7", "#0b7a64", "#0b7a64"),     # mold, film
    "si": ("#f3dfc4", "#dcb98a", "#94683a", "#8a5a1f"),       # silicon interposer, bridge
    "org": ("#e6eaef", "#c3ccd7", "#76859a", "#56657a"),      # organic parts, tools
}


class Svg(Base):
    def __init__(self, w, h, pid):
        super().__init__(w, h)
        self.pid, self.defs, self.hs = pid, [], {}

    def hatch(self, role, bg=None, gap=7):
        k = (role, bg, gap)
        if k not in self.hs:
            i = f"{self.pid}h{len(self.hs)}"
            L, M, D, _ = ROLE[role]
            self.defs.append(f'<pattern id="{i}" width="{gap}" height="{gap}" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="{gap}" height="{gap}" fill="{bg or L}"/><path d="M0 0V{gap}" stroke="{D}" stroke-width=".8" stroke-opacity=".55"/></pattern>')
            self.hs[k] = f"url(#{i})"
        return self.hs[k]

    def path(self, d, fill="none", stroke=INK, sw=1.2, extra=""):
        self.add(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>')

    def pl(self, pts, stroke=INK, sw=1.2, extra="", fill="none", close=False):
        self.path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else ""), fill, stroke, sw, extra)

    def circ(self, x, y, r, fill, stroke=INK, sw=1):
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def arrow(self, pts, col=INK, w=4, head=13):
        """Solid arrow along a polyline with a white halo."""
        (ax, ay), (bx, by) = pts[-2], pts[-1]
        n = math.hypot(bx - ax, by - ay) or 1
        ux, uy = (bx - ax) / n, (by - ay) / n
        k = (bx - ux * head, by - uy * head)
        body = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in [*pts[:-1], (bx - ux * head * .8, by - uy * head * .8)])
        tip = f"M{k[0] - uy * head * .58:.1f} {k[1] + ux * head * .58:.1f}L{bx:.1f} {by:.1f}L{k[0] + uy * head * .58:.1f} {k[1] - ux * head * .58:.1f}Z"
        self.add(f'<path d="{body}" fill="none" stroke="#fff" stroke-width="{w + 4}"/><path d="{tip}" fill="#fff" stroke="#fff" stroke-width="4"/>'
                 f'<path d="{body}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"/><path d="{tip}" fill="{col}"/>')

    def t(self, x, y, s, size=16, weight=400, anchor="start", color=INK, halo=False):
        h = ' stroke="#fff" stroke-width="4" paint-order="stroke" stroke-linejoin="round"' if halo else ""
        s = str(s).replace("&", "&amp;").replace("<", "&lt;")
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{color}"{h}>{s}</text>')

    def tl(self, x, y, rows, size=16, lh=1.4, **k):
        for i, r in enumerate(rows):
            self.t(x, y + i * size * lh, r, size, **k)

    def label(self, num, name, at, pos, role, side="l", size=16):
        """Numbered balloon at pos with a leader line to the part at `at`."""
        (ax, ay), (x, y) = at, pos
        rx = 13 + (5 if len(str(num)) > 2 else 0)
        n = math.hypot(ax - x, ay - y) or 1
        sx, sy = x + (ax - x) / n * rx, y + (ay - y) / n * 13
        d = f"M{sx:.1f} {sy:.1f}L{ax:.1f} {ay:.1f}"
        self.add(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="4" stroke-opacity=".85"/><path class="lead" data-n="{num}" d="{d}" fill="none" stroke="{INK}" stroke-width="1.2"/>'
                 f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="3.2" fill="{INK}" stroke="#fff" stroke-width="1.2"/>'
                 f'<rect x="{x - rx:.1f}" y="{y - 13:.1f}" width="{2 * rx}" height="26" rx="13" fill="{ROLE[role][3]}" stroke="#fff" stroke-width="1.5"/>')
        self.t(x, y + 5.2, num, 15, 700, "middle", "#fff")
        rows = name.split("|")
        if side in "lr":
            y0 = y + 6 - (len(rows) - 1) * size * .6
            self.tl(x + (rx + 6) * (1 if side == "l" else -1), y0, rows, size, 1.2, weight=500, anchor="start" if side == "l" else "end", halo=True)
        elif side == "b":
            self.tl(x, y + 31, rows, size, 1.2, weight=500, anchor="middle", halo=True)
        else:
            self.tl(x, y - 20 - (len(rows) - 1) * size * 1.2, rows, size, 1.2, weight=500, anchor="middle", halo=True)

    def heat(self, x, y, n=3, h=22, gap=11):
        for i in range(n):
            xx = x + (i - (n - 1) / 2) * gap
            self.path(f"M{xx:.1f} {y:.1f}q5 {-h / 4} 0 {-h / 2}t0 {-h / 2}", stroke=RED, sw=2.2)

    def save(self, name):
        self.e.insert(0, "<defs>" + "".join(self.defs) + "</defs>")
        super().save(name)


# ---------------------------------------------------------------- 1. one read
def read_cycle():
    VDD, CS, CB = 1.1, 24, 144                       # DDR5 supply; cell and bit-line capacitance of a published simulation, fF
    half = VDD / 2
    share = lambda v: (CS * v + CB * half) / (CS + CB)    # charge is shared between the two
    one, zero = share(VDD), share(0)
    dv = (one - half) * 1000
    S = Svg(1000, 752, "x1")
    H, BASE, WL = 168, 296, 92                         # px for VDD, tank floor, word line
    Y = lambda v: BASE - H * v / VDD
    CW = 19                                            # tank width is proportional to capacitance, so area is charge
    BW, PIPE = CW * CB / CS, 42
    water, deep = ROLE["memory"][0], ROLE["memory"][1]
    frames = [("① 待机", "开关关着，电容是满的", VDD, half, False), ("② 打开开关", "电荷流进位线，两边拉平", one, one, True),
              ("③ 放大并写回", "放大器拉满位线，电容回满", VDD, VDD, True), ("④ 关闭", "数据复原，位线回到一半", VDD, half, False)]
    for i, (ttl, note, vc, vb, on) in enumerate(frames):
        x0 = 20 + i * 246
        if i:
            S.line(x0 - 12, 14, x0 - 12, 368, RULE, 1.4)
        S.t(x0, 32, ttl, 20, 700); S.t(x0, 56, note, 14.5, color=SUB)
        bx, cx, gy = x0, x0 + BW + PIPE, BASE - 22
        S.rect(bx + BW, gy, PIPE, 14, deep if on else "#ffffff", INK, 0, 1.2)
        for x, w, v, col in ((bx, BW, vb, water), (cx, CW, vc, deep)):
            S.rect(x, Y(VDD) - 18, w, H + 18, "#ffffff", INK, 0, 1.6)
            S.rect(x + .8, Y(v), w - 1.6, BASE - Y(v) - .8, col)
        if on:
            S.rect(bx + BW - 1.4, gy + 1, 3, 12, water); S.rect(cx - 1.4, gy + 1, 3, 12, deep)
        vx, top = bx + BW + PIPE / 2, gy - (28 if on else 5)
        S.rect(vx - 5, top, 10, 24, ROLE["logic"][1], INK, 1, 1)                        # gate lifted or shut
        S.line(vx, top, vx, WL, ROLE["logic"][1], 3)
        S.line(x0, WL, x0 + 212, WL, ROLE["logic"][1], 5 if on else 2.2)
        S.line(bx - 4, Y(half), bx + BW + 6, Y(half), SUB, 1.4, "5 4")
        S.t(bx + BW / 2, Y(vb) + (40 if i == 1 else 24), f"{vb:.2f} V", 16, 600, "middle", ROLE["memory"][2])
        S.t(cx + CW + 6, Y(vc) + 5, f"{vc:.2f} V", 14.5, 600, "start", RED if i == 1 else INK, halo=True)
        ax = bx + BW / 2
        S.pl([(ax - 20, 314), (ax + 20, 314), (ax, 342)], ROLE["logic"][2], 1.4, fill=ROLE["logic"][1 if i == 2 else 0], close=True)
        S.line(ax, BASE, ax, 314, INK, 1.6)
        if i == 1:
            S.add(f'<rect x="{cx}" y="{Y(VDD):.1f}" width="{CW}" height="{Y(one) - Y(VDD):.1f}" fill="none" stroke="{RED}" stroke-width="1.6" stroke-dasharray="4 3"/>')
            S.arrow([(cx + CW / 2, Y(VDD) + 10), (cx + CW / 2, Y(one) - 6)], RED, 3.4, 11)
            S.arrow([(vx + 21, gy + 30), (vx - 23, gy + 30)], deep, 3.4, 11)
        if i == 2:
            S.arrow([(ax + 34, 338), (ax + 34, 304)], ROLE["logic"][1], 4, 12); S.t(ax + 44, 334, "拉高", 15, 600)
            S.arrow([(vx - 21, gy + 30), (vx + 23, gy + 30)], deep, 3.4, 11)
    bx, cx = 20, 20 + BW + PIPE
    S.label(3, "字线", (bx + 60, WL), (bx + 24, 124), "logic", "l", 15)
    S.label(1, "电容", (cx + CW / 2, 190), (cx + 39, 168), "memory", "b", 15)
    S.label(2, "晶体管（开关）", (bx + BW + PIPE / 2, 288), (bx + BW - 6, 328), "logic", "l", 15)
    S.label(4, "位线", (bx + 20, 268), (bx + 14, 356), "metal", "l", 15)
    S.label(5, "灵敏放大器", (bx + BW / 2 + 4, 328), (bx + BW / 2 + 44, 356), "logic", "l", 15)
    S.line(0, 382, 1000, 382, RULE, 1.4)
    # ------------- traces for a stored 1 and a stored 0
    S.t(20, 412, "同一次读取的电压", 18, 700); S.t(20, 435, "蓝线是电容，金线是位线。实线存 1，虚线存 0。", 14.5, color=SUB)
    px, pw, py, ph = 66, 446, 648, 176
    PY = lambda v: py - ph * v / VDD
    ease = lambda a, b, u: a + (b - a) * (1 - math.exp(-4.2 * u)) / (1 - math.exp(-4.2))
    S.rect(px + pw * .25, py - ph - 10, pw * .25, ph + 10, "#fdf0ef")
    for v in (0, half, VDD):
        S.line(px, PY(v), px + pw, PY(v), "#dfe4ea" if v != half else SUB, 1, None if v != half else "5 4"); S.t(px - 8, PY(v) + 5, f"{v:.2f}", 14, anchor="end", color=SUB)
    for start, mid, dash in ((VDD, one, ""), (0, zero, 'stroke-dasharray="6 4"')):
        for cell, col in ((True, deep), (False, ROLE["metal"][1])):
            P, rest = [], start if cell else half
            for k in range(161):
                u = k / 40
                v = rest if u <= 1 else ease(rest, mid, u - 1) if u <= 2 else ease(mid, start, u - 2) if u <= 3 else ease(start, rest, u - 3)
                P.append((px + pw * u / 4, PY(v)))
            S.pl(P, col, 2.8, dash)
    for i, n in enumerate("①②③④"):
        S.t(px + pw * (i + .5) / 4, py + 24, n, 16, 600, "middle")
    S.t(px + pw * .385, PY(one) - 50, f"只差 {dv:.0f} 毫伏", 16, 700, "middle", RED, halo=True)
    S.arrow([(px + pw * .42, PY(one) - 43), (px + pw * .47, PY(one) - 5)], RED, 2, 9)
    # ------------- refresh
    S.line(536, 396, 536, 686, RULE, 1.4)
    S.t(556, 412, "不读也会漏，所以要刷新", 18, 700); S.t(556, 435, "刷新就是把 ② 和 ③ 做一遍，数据不送出芯片。", 14.5, color=SUB)
    qx, qw, hh = 612, 352, 70
    ms = lambda t: qx + qw * t / 64
    for lab, per, yb in (("85 °C 以下：每 32 毫秒一次", 32, 540), ("85 °C 以上：每 16 毫秒一次", 16, 648)):
        S.line(qx, yb, qx + qw, yb, "#9aa5b4", 1); S.t(qx, yb - hh - 9, lab, 15, 600); S.t(qx - 8, yb - hh + 14, "电荷", 14, anchor="end", color=SUB)
        P = [(ms(t0 + per * k / 20), yb - hh * (1 - .27 * k / 20)) for t0 in range(0, 64, per) for k in range(21)]
        S.pl(P + [(ms(64), yb - hh)], deep, 2.6)
        for t0 in range(per, 64, per):
            S.arrow([(ms(t0), yb + 1), (ms(t0), yb - hh + 25)], ROLE["logic"][1], 2.4, 9)
    for v in (0, 32, 64):
        S.t(ms(v), 672, f"{v} 毫秒", 14, anchor="middle", color=SUB)
    S.line(0, 692, 1000, 692, RULE, 1.4)
    S.tl(20, 716, ["水箱宽度代表电容大小，水位代表电压，水的面积就是电荷；位线按电容的 6 倍画。水位由电荷守恒算出。",
                   "1:6 取自一篇论文的仿真假设，并非某款产品。漏电曲线为示意；32 与 16 毫秒来自美光 DDR5 规格。"], 14.5, 1.5, color=SUB)
    S.save("x1_read")
    return dict(dv=round(dv, 1), one=round(one, 3), zero=round(zero, 3), half_cap=round(((CS / 2 * VDD + CB * half) / (CS / 2 + CB) - half) * 1000, 1))


# ---------------------------------------------------------------- 2. two ways to stack
def stacking():
    R = {8: (1.10, 1.00), 12: (1.58, 1.41)}            # SK hynix Hot Chips 2026 slide: TC-NCF, MR-MUF
    S = Svg(1000, 822, "x2")
    DW, DH, GAP, BH, N = 168, 15, 13, 20, 4
    mem, L = S.hatch("memory"), S.label
    fx = lambda i: 20 + i * 246
    xd = lambda i: fx(i) + 22

    def bumps(x, y, done, spread=0):
        for k in range(8):
            cx = x + 14 + k * (DW - 28) / 7
            if done:
                S.rect(cx - 5, y, 10, GAP, ROLE["metal"][1], ROLE["metal"][2], 2, .8)
            else:
                S.circ(cx, y + GAP - 5.5, 5, ROLE["metal"][0], ROLE["metal"][2], .9)

    def dies(i, yb, n, solder, fill=None, warp=None):
        """Base die with n memory dies above it. solder(j) and fill(j) describe the joint under die j."""
        x = xd(i)
        S.rect(x - 8, yb, DW + 16, BH, S.hatch("base"), ROLE["base"][2], 2, 1.1)
        for j in range(n):
            y = yb - (j + 1) * (DH + GAP)
            if fill and fill(j):
                S.rect(x, y + DH, DW, GAP, fill(j))
            bumps(x, y + DH, solder(j))
            if warp == j:
                S.path(f"M{x} {y - 5}Q{x + DW / 2} {y + 6} {x + DW} {y - 5}v{DH}Q{x + DW / 2} {y + DH + 6} {x} {y + DH - 5}Z", mem, ROLE["memory"][2], 1.1)
            else:
                S.rect(x, y, DW, DH, mem, ROLE["memory"][2], 1.5, 1.1)
        return x, yb - n * (DH + GAP)

    def heads(y, ttl, col, items):
        S.t(20, y, ttl, 20, 700); S.t(978, y, col, 15, anchor="end", color=SUB)
        for i, (a, b) in enumerate(items):
            if i:
                S.line(fx(i) - 12, y + 16, fx(i) - 12, y + 268, RULE, 1.4)
            S.t(fx(i), y + 40, a, 17, 600); S.t(fx(i), y + 61, b, 14.5, color=SUB)

    # --- MR-MUF: place everything, heat once, pour
    heads(30, "MR-MUF：先全部放好，再一次焊完，最后灌胶", "SK 海力士", [("① 逐颗摆放", "凸块沾助焊剂，还没焊"), ("② 整体加热一次", "全部凸块同时熔化"), ("③ 灌入液态模塑料", "从四周流进每条缝"), ("④ 固化", "缝隙与外围同时包好")])
    yb = 262
    x, top = dies(0, yb, N, lambda j: False, warp=3)
    S.t(x + DW / 2, top - 22, "薄裸片没有被压住，会翘", 14.5, 600, "middle", RED, halo=True)
    x, top = dies(1, yb, N, lambda j: True)
    for k in (0, 1, 2, 3):
        S.heat(x + 21 + k * 42, top - 8, 1, 20)
    pour = lambda j: S.hatch("fill")
    x, top = dies(2, yb, N, lambda j: True)
    for j in range(N):                                   # partly filled gaps, liquid coming in from both sides
        y = yb - (j + 1) * (DH + GAP) + DH
        for a, b in ((x, x + 44), (x + DW - 44, x + DW)):
            S.path(f"M{a} {y}H{b}" + (f"q9 {GAP / 2} 0 {GAP}" if a == x else "") + f"V{y + GAP}H{a}" + ("" if a == x else f"q-9 {-GAP / 2} 0 {-GAP}") + "Z", ROLE["fill"][1], "none", 0, 'fill-opacity=".62"')
        S.arrow([(x - 21, y + GAP / 2), (x - 1, y + GAP / 2)], ROLE["fill"][2], 3, 9); S.arrow([(x + DW + 21, y + GAP / 2), (x + DW + 1, y + GAP / 2)], ROLE["fill"][2], 3, 9)
    S.t(x + DW / 2, top - 14, "缝越窄，越难灌满", 14.5, 600, "middle", RED, halo=True)
    x = xd(3)
    S.rect(x - 14, yb - N * (DH + GAP) - 13, DW + 28, N * (DH + GAP) + 13, S.hatch("fill"), ROLE["fill"][2], 3, 1.1)
    dies(3, yb, N, lambda j: True, pour)
    S.line(0, 319, 1000, 319, RULE, 1.4)

    # --- TC-NCF: film on the die, press and heat one at a time
    heads(348, "TC-NCF：每放一颗，就压一次、焊一次，薄膜当场填满", "三星", [("① 贴好薄膜的裸片", "膜是固体，先贴在底面"), ("② 热压头压下去", "加热加压，凸块穿过薄膜"), ("③ 下一颗，再来一次", "几层就重复几次"), ("④ 外围包封", "缝隙早已填满")])
    yb, film = 580, S.hatch("fill")

    def press(i, y, down):
        x = xd(i)
        S.rect(x + 12, y - 52, DW - 24, 40, ROLE["org"][1], ROLE["org"][2], 3, 1.2); S.rect(x - 2, y - 13, DW + 4, 12, "#98a4b3", ROLE["org"][2], 2, 1.2)
        if down:
            S.arrow([(x + DW / 2, y - 84), (x + DW / 2, y - 54)], RED, 6, 14)
            S.heat(x + DW / 2, y - 18, 5, 18, 20)
    x, top = dies(0, yb, 0, None)
    y = yb - 96
    S.rect(x, y + DH, DW, GAP, film, ROLE["fill"][2], 1, .9); bumps(x, y + DH, False); S.rect(x, y, DW, DH, mem, ROLE["memory"][2], 1.5, 1.1)
    S.arrow([(x + DW / 2, y + DH + GAP + 12), (x + DW / 2, yb - 8)], SUB, 4, 12)
    x, top = dies(1, yb, 1, lambda j: True, lambda j: film); press(1, top, True)
    S.tl(fx(1) + 2, 623, ["压头把薄裸片压平，所以不怕翘"], 14.5, weight=600, color=ROLE["fill"][2])
    x, top = dies(2, yb, 3, lambda j: True, lambda j: film); press(2, top, True)
    x = xd(3)
    S.rect(x - 14, yb - N * (DH + GAP) - 13, DW + 28, N * (DH + GAP) + 13, ROLE["org"][0], ROLE["org"][2], 3, 1.1)
    dies(3, yb, N, lambda j: True, lambda j: film)
    # labels
    L(6, "DRAM 裸片", (xd(1) + DW - 8, 262 - 2 * (DH + GAP) + 7), (xd(1) + DW + 26, 300), "memory", "r", 15)
    L(7, "基底裸片", (xd(0) + 30, 273), (xd(0) + 4, 299), "base", "l", 15)
    L(9, "微凸块", (xd(0) + 124, 262 - 6), (xd(0) + 124, 299), "metal", "l", 15)
    L("10a", "液态模塑料", (xd(3) - 7, 200), (xd(3) + 6, 299), "fill", "l", 15)
    L("10b", "非导电膜", (xd(0) + 40, yb - 96 + DH + 8), (xd(0) + 14, yb - 122), "fill", "l", 15)
    L(11, "热压头", (xd(1) + 26, yb - 28 - 34), (xd(1) - 8, yb - 104), "org", "l", 15)
    S.line(0, 641, 1000, 641, RULE, 1.4)

    # --- results
    S.t(20, 666, "堆 12 层要加热几次", 18, 700)
    for r, (n, name) in enumerate(((1, "MR-MUF"), (12, "TC-NCF"))):
        y = 690 + r * 36
        S.t(104, y + 17, name, 15, 500, "end")
        for k in range(12):
            S.rect(114 + k * 25, y, 21, 24, RED if k < n else "#ffffff", RED if k < n else "#c3ccd7", 3, 1, None)
        S.t(114 + 12 * 25 + 8, y + 17, f"{n} 次", 16, 700)
    S.line(500, 650, 500, 772, RULE, 1.4)
    S.t(520, 666, "散热有多难（热阻，越短越好）", 18, 700)
    for r, n in enumerate((8, 12)):
        for q, (v, name, col) in enumerate(((R[n][1], "MR-MUF", ROLE["fill"][1]), (R[n][0], "TC-NCF", ROLE["org"][1]))):
            y = 686 + r * 44 + q * 19
            S.t(648, y + 13, name, 14, anchor="end"); S.hbar(656, y, v * 165, 15, col); S.t(656 + v * 165 + 7, y + 13, f"{v:.2f}", 15, 600)
        S.t(520, 686 + r * 44 + 22, f"{n} 层", 16, 600)
    S.line(0, 782, 1000, 782, RULE, 1.4)
    S.t(20, 806, "画了 4 层，真实产品为 8 至 16 层；缝隙与翘曲已放大。热阻为 SK 海力士 Hot Chips 2026 幻灯片数值，以 8 层 MR-MUF 为 1。", 14.5, color=SUB)
    S.save("x2_stacking")
    return {n: f"MR-MUF lower by {1 - b / a:.0%}" for n, (a, b) in R.items()}


# ---------------------------------------------------------------- 3. four ways to wire memory to a GPU
def packaging():
    S = Svg(1000, 868, "x3")
    PIN = {"2048": 2048 * 8 / 8 / 1000, "512": 512 * 32 / 8 / 1000}          # TB/s
    subs, si, L = S.hatch("org"), S.hatch("si"), S.label
    P = [("a", "整片硅中介层（CoWoS-S）", "硅片铺满整个底部，最大约 3.3 个光罩"), ("b", "有机中介层加小硅桥（CoWoS-L）", "只在交界处用硅，可以做得更大"),
         ("c", "硅桥埋进基板（EMIB）", "没有中介层，硅桥嵌在基板的凹槽里"), ("d", "完全不用硅（SPHBM4）", "信号减到四分之一，每条快四倍")]
    for i, (k, ttl, note) in enumerate(P):
        x0, y0 = 20 + (i % 2) * 500, 8 + (i // 2) * 322
        if i % 2:
            S.line(x0 - 18, y0 + 6, x0 - 18, y0 + 304, RULE, 1.4)
        S.t(x0, y0 + 26, f"({k})", 20, 700); S.t(x0 + 38, y0 + 26, ttl, 19, 600); S.t(x0, y0 + 50, note, 15, color=SUB)
        base = y0 + 214                                   # top of the package substrate
        lift = {"a": 40, "b": 40, "c": 12, "d": 14}[k]    # height of whatever sits under the dies
        top = y0 + 68
        die = base - lift                                 # underside of the dies
        far = k == "d"
        gx0, gx1 = x0 + 34, x0 + 214
        hx0 = x0 + (318 if far else 232); hx1 = hx0 + 116
        # substrate, solder balls
        S.rect(x0, base, 460, 32, subs, ROLE["org"][2], 3, 1.2)
        for q in range(13):
            S.circ(x0 + 20 + q * 35, base + 40, 7, ROLE["metal"][1], ROLE["metal"][2])
        if k in "ab":
            S.rect(x0 + 16, base - 28, 372, 16, si if k == "a" else ROLE["org"][0], ROLE["si"][2] if k == "a" else ROLE["org"][2], 2, 1.2)
            for q in range(15):
                S.circ(x0 + 32 + q * 24.5, base - 6, 5.6, ROLE["metal"][1], ROLE["metal"][2], .9)
            for a, b in ((gx0, gx1), (hx0, hx1)):
                for q in range(int((b - a) / 9)):
                    S.rect(a + 4 + q * 9, die, 4, 12, ROLE["metal"][1])
        bridge = (gx1 - 40, hx0 + 42)
        if k == "b":
            S.rect(bridge[0], base - 28, bridge[1] - bridge[0], 12, si, ROLE["si"][2], 1, 1.1)
        if k == "c":
            S.rect(bridge[0], base, bridge[1] - bridge[0], 13, si, ROLE["si"][2], 1, 1.1)
        if k in "cd":                                     # coarse bumps on the substrate, fine ones only above a bridge
            for a, b in ((gx0, gx1), (hx0, hx1)):
                q = a + 9
                while q < b - 5:
                    fine = k == "c" and bridge[0] < q < bridge[1]
                    if fine:
                        S.rect(q - 2, die, 4, 12, ROLE["metal"][1]); q += 9
                    else:
                        S.circ(q, die + lift / 2, 5.6, ROLE["metal"][1], ROLE["metal"][2], .9); q += 18
        # dies: GPU and stack are ground to one height
        S.rect(gx0, top, gx1 - gx0, die - top, ROLE["logic"][1], INK, 2, 1.2)
        S.t((gx0 + gx1) / 2 - 14, (top + die) / 2 + 6, "GPU", 19, 700, "middle", "#ffffff")
        bh, n = 17, 8
        dh = (die - top - bh) / n
        S.rect(hx0, top, 116, die - top, ROLE["fill"][0])
        for q in range(n):
            S.rect(hx0, top + q * dh, 116, dh - 3, S.hatch("memory"), ROLE["memory"][2], 1, .9)
        S.rect(hx0, die - bh, 116, bh, S.hatch("base"), ROLE["base"][2], 1, 1)
        # one signal, from the edge of the GPU to the base die
        deep = {"a": base - 19, "b": base - 21, "c": base + 7, "d": base + 14}[k]
        sx, ex = gx1 - 15, hx0 + 17
        S.arrow([(sx, die - 14), (sx, deep), (ex, deep), (ex, die - bh / 2 - 1)], RED, 3.6, 11)
        if k != "d":
            for q in range(1, 4):
                S.line(sx - 6 * q, deep - 4 + 2.2 * q, ex + 6 * q, deep - 4 + 2.2 * q, ROLE["metal"][2], .8)
        S.t(x0, y0 + 304, ("512 条 × 32 Gb/s" if far else "2,048 条 × 8 Gb/s") + " = 每堆叠 2 TB/s", 16, 600)
        S.t(x0 + 268, y0 + 304, "走线可以更长" if far else "走线必须很短、很密", 15, color=SUB)
    y = 8
    L(6, "DRAM 裸片", (20 + 348, y + 92), (20 + 378, y + 80), "memory", "l", 15)
    L(7, "基底裸片", (20 + 344, y + 164), (20 + 378, y + 146), "base", "l", 15)
    L(12, "硅中介层", (20 + 60, y + 194), (20 + 20, y + 274), "si", "l", 15)
    L(9, "微凸块", (20 + 122, y + 180), (20 + 142, y + 274), "metal", "l", 15)
    L(15, "封装基板", (20 + 300, y + 230), (20 + 262, y + 274), "org", "l", 15)
    x = 520
    L(14, "有机中介层", (x + 60, y + 194), (x + 20, y + 274), "org", "l", 15); L(13, "硅桥", (x + 222, y + 192), (x + 236, y + 274), "si", "l", 15)
    S.line(0, 328, 1000, 328, RULE, 1.4); S.line(0, 650, 1000, 650, RULE, 1.4)
    # ------- panel or wafer: a change of carrier, not of wiring
    a = 70
    def grid(fit):
        best = []
        for ox in range(0, a, 5):
            for oy in range(0, a, 5):
                g = [(x, y) for x in range(-155 - a + ox, 156, a) for y in range(-155 - a + oy, 156, a) if fit(x, y)]
                best = max(best, g, key=len)
        return best
    wafer = grid(lambda x, y: all(math.hypot(x + dx, y + dy) <= 150 for dx in (0, a) for dy in (0, a)))
    panel = grid(lambda x, y: -155 <= x and x + a <= 155 and -155 <= y and y + a <= 155)
    S.t(20, 682, "面板级封装（CoPoS）换的是托盘，不是连线", 19, 700)
    S.tl(20, 710, ["上面四种讲“怎样连”，面板级封装讲“在什么形状的", "托盘上做”。方形面板少浪费圆边，一次能做更多。", f"按边长 {a} 毫米的中介层、整齐排列计算：", f"直径 300 毫米晶圆放 {len(wafer)} 个，310 毫米方形面板放 {len(panel)} 个。"], 15.5, 1.5)
    k = .5
    for cx, cells, round_ in ((600, wafer, True), (838, panel, False)):
        cy = 742
        mx = (min(c[0] for c in cells) + max(c[0] for c in cells) + a) / 2; my = (min(c[1] for c in cells) + max(c[1] for c in cells) + a) / 2
        if round_:
            S.circ(cx, cy, 150 * k, ROLE["si"][0], ROLE["si"][2], 1.4)
        else:
            S.rect(cx - 155 * k, cy - 155 * k, 310 * k, 310 * k, ROLE["org"][0], ROLE["org"][2], 3, 1.4)
        for x, yy in cells:
            S.rect(cx + (x - mx) * k + 1, cy + (yy - my) * k + 1, a * k - 2, a * k - 2, ROLE["memory"][0], ROLE["memory"][2], 2, 1)
    S.t(686, 738, "圆晶圆", 15, 600); S.t(686, 759, f"{len(wafer)} 个", 15); S.t(926, 738, "方面板", 15, 600); S.t(926, 759, f"{len(panel)} 个", 15)
    S.line(0, 832, 1000, 832, RULE, 1.4)
    S.t(20, 856, "厚度方向已放大；GPU 与 HBM 磨到同一高度。红线是同一条信号的走法。面板个数为按尺寸计算的示例，未计边缘与切割损失。", 14.5, color=SUB)
    S.save("x3_packaging")
    return dict(bw=PIN, wafer=len(wafer), panel=len(panel))


# ---------------------------------------------------------------- 4. the height budget
def height():
    B = 60                                               # base die, assumed
    # 12-high: 720 = B + 12(t+g).  16-high: 775 = B + 16(0.9t + 0.5g).   Ratios and totals from SK hynix's slide.
    g = (16 * .9 * (720 - B) / 12 - (775 - B)) / (16 * .4)
    t12 = (720 - B) / 12 - g
    t16, g16 = .9 * t12, .5 * g
    t20 = (775 - B) / 20 - g16
    thy = (775 - B) / 20
    S = Svg(1000, 860, "x4")
    k, floor = .5, 482
    S.t(20, 32, "同一把尺子量堆叠", 20, 700); S.t(20, 56, "高度按比例画，1 毫米的四分之三就是全部预算。", 15, color=SUB)
    Y = lambda um: floor - um * k
    S.line(20, Y(775), 706, Y(775), RED, 2, "7 4"); S.t(20, Y(775) - 8, "上限 775 微米：与旁边的 GPU 齐平，才能共用一块冷板", 15, 600, color=RED)
    S.rect(20, Y(775), 62, 775 * k, ROLE["logic"][1], INK, 2, 1.2); S.t(51, floor - 170, "GPU", 17, 700, "middle", "#ffffff")
    cols = [("12 层", "微凸块", 12, t12, g, "HBM3E，720 微米"), ("16 层", "微凸块", 16, t16, g16, "HBM4"), ("20 层", "微凸块", 20, t20, g16, "推算"), ("20 层", "混合键合", 20, thy, 0, "推算")]
    for i, (n, how, N, t, gp, note) in enumerate(cols):
        x, w, y = 104 + i * 122, 96, 0
        S.rect(x, Y(B), w, B * k, S.hatch("base"), ROLE["base"][2], 1, 1); y = B
        for _ in range(N):
            if gp:
                S.rect(x, Y(y + gp), w, gp * k, ROLE["fill"][1]); y += gp
            S.rect(x, Y(y + t), w, t * k, ROLE["memory"][0], ROLE["memory"][2], 0, .8); y += t
        S.t(x + w / 2, floor + 22, n, 17, 700, "middle"); S.t(x + w / 2, floor + 43, how, 15, 500, "middle"); S.t(x + w / 2, floor + 63, note, 14, 400, "middle", SUB)
        S.t(x + w / 2, floor + 88, f"裸片 {t:.0f}", 16, 700, "middle", ROLE["memory"][2]); S.t(x + w / 2, floor + 109, f"缝隙 {gp:.0f}" if gp else "没有缝隙", 15, 600, "middle", ROLE["fill"][3])
    x = 104 + 4 * 122                                     # what 50 µm dies would need
    for j in range(16):
        S.rect(x, Y((j + 1) * 50), 96, 50 * k, "#ffffff" if (j + 1) * 50 <= 775 else "#f8d5d5", RED if (j + 1) * 50 > 775 else "#9aa5b4", 0, 1, "4 3")
    S.t(x + 48, floor + 22, "16 层", 17, 700, "middle"); S.t(x + 48, floor + 43, "若每层 50", 15, 500, "middle"); S.t(x + 48, floor + 63, "没算底座与缝隙", 14, 400, "middle", SUB)
    S.t(x + 48, floor + 88, "800 > 775", 16, 700, "middle", RED); S.t(x + 48, floor + 109, "放不下", 15, 600, "middle", RED)
    S.t(20, floor + 88, "单位：微米", 14, color=SUB)
    S.line(716, 14, 716, 606, RULE, 1.4)
    # ------- the joint, enlarged
    S.t(734, 32, "放大看一个接点", 20, 700)

    def oxide(y, h):
        S.rect(734, y, 246, h, "#eef4fb", ROLE["memory"][2], 0, 1)
    S.t(734, 66, "微凸块：两片之间有缝", 16, 600)
    S.rect(734, 78, 246, 46, S.hatch("memory"), ROLE["memory"][2], 0, 1); S.rect(734, 176, 246, 46, S.hatch("memory"), ROLE["memory"][2], 0, 1)
    S.rect(734, 124, 246, 52, S.hatch("fill"))
    for cx in (800, 914):
        S.rect(cx - 7, 78, 14, 46, ROLE["metal"][1], ROLE["metal"][2]); S.rect(cx - 7, 176, 14, 46, ROLE["metal"][1], ROLE["metal"][2])
        S.rect(cx - 22, 124, 44, 14, ROLE["metal"][1], ROLE["metal"][2], 1); S.rect(cx - 22, 162, 44, 14, ROLE["metal"][1], ROLE["metal"][2], 1)
        S.path(f"M{cx - 20} 138q-9 12 0 24h40q9 -12 0 -24z", "#dfe5ec", INK, 1.1)
    S.label(9, "微凸块", (914, 152), (872, 246), "metal", "l", 15); S.label(10, "填充料", (752, 150), (752, 246), "fill", "l", 15)
    S.t(734, 304, "混合键合：铜对铜，直接贴合", 16, 600)
    S.rect(734, 316, 246, 40, S.hatch("memory"), ROLE["memory"][2], 0, 1); S.rect(734, 408, 246, 40, S.hatch("memory"), ROLE["memory"][2], 0, 1)
    oxide(356, 26); oxide(382, 26)
    for j in range(5):
        cx = 758 + j * 49
        S.rect(cx - 6, 316, 12, 40, ROLE["metal"][1], ROLE["metal"][2]); S.rect(cx - 6, 408, 12, 40, ROLE["metal"][1], ROLE["metal"][2])
        S.rect(cx - 14, 356, 28, 52, ROLE["metal"][1], ROLE["metal"][2], 1)
        S.line(cx - 14, 382, cx + 14, 382, ROLE["metal"][2], 1, "3 2")
    S.label(8, "硅通孔", (758, 428), (758, 474), "metal", "l", 15); S.label(16, "铜焊盘", (905, 396), (888, 474), "metal", "l", 15)
    S.t(734, 526, "一粒灰尘就会撑开一片", 16, 600, color=RED)
    S.path("M734 546H980V560Q900 560 857 548Q814 560 734 560Z", ROLE["memory"][0], ROLE["memory"][2], 1)
    S.path("M734 586H980V562Q900 562 857 562Q814 562 734 562Z", ROLE["memory"][0], ROLE["memory"][2], 1)
    S.circ(857, 555, 6, RED, INK, 1)
    S.line(0, 616, 1000, 616, RULE, 1.4)
    # ------- thermal result
    S.t(20, 648, "少了缝隙，热更容易出来", 20, 700); S.t(20, 672, "20 层堆叠的热阻，以 8 层 MR-MUF 为 1，越短越好", 15, color=SUB)
    R = (("TC-NCF", 2.8, ROLE["org"][1]), ("MR-MUF", 2.4, ROLE["fill"][1]), ("混合键合", 1.8, ROLE["memory"][1]))
    for j, (n, v, c) in enumerate(R):
        y = 690 + j * 34
        S.t(104, y + 18, n, 16, 500, "end"); S.hbar(114, y, v * 150, 24, c); S.t(114 + v * 150 + 9, y + 18, f"约 {v}", 16, 700)
    lo1, lo2 = 1 - 1.8 / 2.8, 1 - 1.8 / 2.4
    S.tl(640, 706, [f"比 TC-NCF 低约 {lo1 * 100:.0f}%", f"比 MR-MUF 低约 {lo2 * 100:.0f}%"], 18, 1.7, weight=700)
    S.t(640, 770, "幻灯片标注的“约 35%”是前一个比较", 15, color=SUB)
    S.line(0, 806, 1000, 806, RULE, 1.4)
    S.tl(20, 830, ["总高度、厚度比（0.9）与缝隙比（0.5）来自 SK 海力士幻灯片；底座假设为 60 微米，其余由此推算，厂商未公布。", "热阻的 20 层数值读自同一套幻灯片的曲线，虚线段为预测。接点与灰尘未按比例。"], 14.5, 1.5, color=SUB)
    S.save("x4_height")
    return dict(t12=round(t12, 1), g12=round(g, 1), t16=round(t16, 1), g16=round(g16, 1), t20=round(t20, 1), thy=round(thy, 1), gain=round(thy / t20 - 1, 3), max16=round(775 / 16, 1), vsNCF=round(lo1, 3), vsMUF=round(lo2, 3))


# ---------------------------------------------------------------- 5. three shapes of DRAM cell
def cells():
    """F is the smallest printed feature. Footprints and the 20-layer break-even use the assumed sizes of section 9.4."""
    LONG, WIDE, PLANAR = 500, 40, 1000                   # nm, nm, nm²
    F = math.sqrt(PLANAR / 6)
    even = LONG * WIDE / PLANAR
    pitch6, pitch4 = math.sqrt(6 * 2 / math.sqrt(3)), 2  # honeycomb pitch on 6F² per capacitor; square pitch on 4F²
    S = Svg(1000, 862, "x5")
    si, met, L = S.hatch("base", "#fff3ea"), ROLE["metal"], S.label
    cap, capd = ROLE["memory"][0], ROLE["memory"][2]
    wl = ROLE["logic"][1]
    cols = [(20, "现在：6F²", "沟道绕着埋入的字线转弯"), (352, "4F²：晶体管竖起来", "位线走下面，沟道是直立的柱"), (684, "3D：整个单元放倒", "电容横着躺，一层层往上叠")]
    for i, (x, a, b) in enumerate(cols):
        if i:
            S.line(x - 18, 12, x - 18, 398, RULE, 1.4)
        S.t(x, 32, a, 20, 700); S.t(x, 56, b, 15, color=SUB)

    def tall(cx, w, y0, y1):
        S.rect(cx - w / 2, y0, w, y1 - y0, cap, capd, 4, 1.2); S.rect(cx - w / 2 + 4, y0 + 4, w - 8, y1 - y0 - 8, "#ffffff", capd, 3, .9)
        S.rect(cx - w / 2 + 7.5, y0 + 7, w - 15, y1 - y0 - 14, ROLE["memory"][1], "none", 2)
    # --- 6F²: two cells share one bit-line contact, gates sit in trenches
    x = 20
    ys = 282
    S.path(f"M{x} {ys}H{x + 290}V{ys + 96}H{x}Z", si, ROLE["base"][2], 1.2)
    for a, w in ((x, 26), (x + 264, 26)):
        S.rect(a, ys, w, 78, "#eef1f5", ROLE["org"][2], 0, 1)
    for cx in (x + 98, x + 192):
        S.path(f"M{cx - 17} {ys}V{ys + 48}q0 17 17 17t17 -17V{ys}Z", "#eef4fb", INK, 1)
        S.path(f"M{cx - 12} {ys + 18}V{ys + 47}q0 13 12 13t12 -13V{ys + 18}Z", wl, INK, 1)
    S.rect(x + 135, ys - 26, 20, 26, met[1], met[2]); S.rect(x + 126, ys - 46, 38, 22, met[1], met[2], 2, 1.1)
    for cx in (x + 48, x + 242):
        S.rect(cx - 9, ys - 66, 18, 66, met[0], met[2]); tall(cx, 40, 82, ys - 66)
    arc = [(x + 98 - 30 * math.cos(math.pi * u / 20), ys + 48 + 30 * math.sin(math.pi * u / 20)) for u in range(21)]
    S.arrow([(x + 50, ys + 5), (x + 60, ys + 16), *arc, (x + 134, ys + 16), (x + 143, ys + 3)], RED, 3.4, 11)
    S.t(x + 145, ys + 116, "两个单元共用一个位线接点", 14.5, anchor="middle", color=SUB)
    # --- 4F²: bit line at the bottom, pillar channel, gate on both sides, capacitor on top
    x = 352
    S.rect(x, 352, 290, 26, met[1], met[2], 2, 1.2)
    for cx in (x + 48, x + 145, x + 242):
        S.rect(cx - 13, 248, 26, 104, si, ROLE["base"][2], 1, 1.2)
        for s in (-1, 1):
            S.rect(cx + s * 21 - 6, 276, 12, 48, wl, INK, 1, 1)
        S.rect(cx - 9, 232, 18, 16, met[0], met[2]); tall(cx, 34, 82, 232)
        S.arrow([(cx, 346), (cx, 256)], RED, 3.4, 11)
    S.t(x + 145, 398, "同样宽度多放一个单元", 14.5, anchor="middle", color=SUB)
    # --- 3D: cells lie flat and are stacked
    x = 684
    n = 6
    S.rect(x + 8, 82, 22, 296, met[1], met[2], 2, 1.2)
    for j in range(n):
        y = 92 + j * 48
        S.rect(x + 30, y, 86, 20, si, ROLE["base"][2], 1, 1.1)
        for dy in (-9, 21):
            S.rect(x + 54, y + dy, 34, 8, wl, INK, 1, 1)
        S.rect(x + 116, y - 6, 180, 32, cap, capd, 4, 1.2); S.rect(x + 120, y - 2, 172, 24, "#ffffff", capd, 3, .9); S.rect(x + 123, y + 2, 166, 16, ROLE["memory"][1], "none", 2)
        if j == 0:
            S.arrow([(x + 34, y + 10), (x + 112, y + 10)], RED, 3.4, 11)
    S.t(x + 148, 398, "示意 6 层；三星 2026 年发表 16 层", 14.5, anchor="middle", color=SUB)
    # labels
    L(1, "电容", (20 + 48, 130), (20 + 92, 106), "memory", "l", 15); L(4, "位线", (20 + 145, 246), (20 + 145, 200), "metal", "t", 15); L(3, "字线", (20 + 192, 326), (20 + 236, 362), "logic", "l", 15)
    L(2, "晶体管", (352 + 58, 262), (352 + 96, 176), "base", "t", 15)
    S.line(0, 412, 1000, 412, RULE, 1.4)
    # ------- footprint on one grid
    S.t(20, 442, "从上往下看：同一块地能放几个单元", 20, 700); S.t(20, 466, "每个小方格是 1F×1F。圆是电容，一个单元必须有一个。", 15, color=SUB)
    u, y0 = 19, 482
    for x, cw, ch, pit, ttl in ((20, 2, 3, pitch6, "6F²"), (352, 2, 2, pitch4, "4F²")):
        W_, H_ = 12, 6
        for a in range(W_ + 1):
            S.line(x + a * u, y0, x + a * u, y0 + H_ * u, "#d5dbe3", .8)
        for b in range(H_ + 1):
            S.line(x, y0 + b * u, x + W_ * u, y0 + b * u, "#d5dbe3", .8)
        cnt = 0
        for a in range(0, W_, cw):
            for b in range(0, H_, ch):
                S.add(f'<rect x="{x + a * u + 1.5}" y="{y0 + b * u + 1.5}" width="{cw * u - 3}" height="{ch * u - 3}" rx="3" fill="{ROLE["memory"][0]}" fill-opacity=".55" stroke="{capd}" stroke-width="1.2"/>')
                S.circ(x + (a + cw / 2) * u, y0 + (b + ch / 2) * u, .72 * u, ROLE["memory"][1], capd, 1); cnt += 1
        S.t(x + W_ * u + 14, y0 + 30, f"{cnt} 个", 24, 700); S.t(x + W_ * u + 14, y0 + 54, f"每个 {cw}F×{ch}F", 15, color=SUB)
        S.t(x + W_ * u + 14, y0 + 84, "电容间距", 15, color=SUB); S.t(x + W_ * u + 14, y0 + 106, f"约 {pit:.1f}F", 17, 700, color=RED if ttl == "4F²" else INK)
    S.tl(708, 502, ["同样的 F，4F² 多放一半单元，", "但电容要挤得更近。如果电容已经", "不能再近，4F² 就没有额外收益，", "这正是美光跳过它的理由。"], 15.5, 1.5)
    S.line(0, 612, 1000, 612, RULE, 1.4)
    # ------- one lying cell against a row of planar cells, one scale
    px = 1.36                                            # page pixels per nm, for both rows
    S.t(20, 642, "3D 单元一层占多大地方", 20, 700); S.t(20, 666, f"同一比例。假设 3D 单元长 {LONG}、宽 {WIDE} 纳米，平面单元 {PLANAR:,} 平方纳米。", 15, color=SUB)
    end, step = 20 + LONG * px, LONG * px / even          # 20 planar cells are as long as one lying cell
    ph, wh, y1 = 3 * F * px, WIDE * px, 682
    y2 = y1 + ph + 14
    for q in range(int(even)):
        S.rect(20 + q * step + .8, y1, step - 1.6, ph, ROLE["memory"][0], capd, 2, 1); S.circ(20 + (q + .5) * step, y1 + ph / 2, .72 * F * px, ROLE["memory"][1], capd, 1)
    S.rect(20, y2, 18, wh, met[1], met[2], 1); S.rect(38, y2 + 9, 104, wh - 18, si, ROLE["base"][2], 1)
    for dy in (0, wh - 7):
        S.rect(66, y2 + dy, 42, 7, wl, INK, 1, .8)
    S.rect(142, y2, end - 142, wh, cap, capd, 5, 1.2); S.rect(149, y2 + 7, end - 156, wh - 14, ROLE["memory"][1], "none", 3)
    S.t((142 + end) / 2, y2 + wh / 2 + 6, "一个 3D 单元，只存 1 位", 16, 700, "middle", "#ffffff")
    S.t(end + 18, y1 + ph / 2 + 6, f"{even:.0f} 个平面单元", 16, 600)
    S.tl(end + 18, y2 + 12, [f"所以要叠到约 {even:.0f} 层，", "才追平平面密度。", f"16 层只有 {16 / even:.0%}。"], 16, 1.4, weight=600)
    S.line(0, 826, 1000, 826, RULE, 1.4)
    S.t(20, 850, "剖面为示意，未按比例；红箭头是电流经过的沟道。各厂商的 4F² 与 3D 结构细节不同。3D 单元尺寸为假设值，未计台阶与隔离。", 14.5, color=SUB)
    S.save("x5_cells")
    return dict(F=round(F, 1), layers=even, p6=round(pitch6, 2), long_F=round(LONG / F, 1))


# ---------------------------------------------------------------- 6. why live context stays in HBM
def context():
    TOK, KIB = 1_000_000, 69
    GB = TOK * KIB * 1024 / 1e9
    tiers = (("HBM", 288, 19200, "正在生成"), ("LPDDR5X", 1500, 1200, "刚暂停"), ("闪存（CMX）", 16000, None, "可复用"))
    S = Svg(1000, 850, "x6")
    q, kv = ROLE["base"], ROLE["memory"]
    S.t(20, 32, "每写一个新词，都要翻一遍全部笔记", 20, 700); S.t(20, 56, "一个词元对应一张卡片，卡片就是键值缓存。旧卡片只读，新卡片加在末尾。", 15, color=SUB)
    words = ["内存", "为什么", "涨价", "？", "因为", "AI", "需要"]
    for i, (x, n, ttl) in enumerate(((20, 5, "写第 5 个词"), (520, 6, "写第 6 个词"))):
        S.t(x, 92, ttl, 17, 600)
        cw = 62
        for j in range(n):
            new = j == n - 1
            cx = x + j * cw
            S.rect(cx, 208, cw - 8, 30, "#ffffff", q[2] if new else "#9aa5b4", 4, 1.4 if new else 1); S.t(cx + (cw - 8) / 2, 229, words[j], 15, 600 if new else 400, "middle")
            for d in (0, 1, 2):
                S.rect(cx + 3 + d * 3, 146 - d * 3, cw - 20, 40, kv[0] if not new else q[0], kv[2] if not new else q[2], 3, 1, None)
        px = x + (n - 1) * cw + 27
        for j in range(n - 1):
            cx = x + j * cw + 27
            S.path(f"M{cx} {138}C{cx} {104} {px - 8 + j} {104} {px - 6 + j * 2} 134", stroke=RED, sw=1.8)
        S.arrow([(px, 118), (px, 137)], RED, 2.4, 9)
        S.t(x + n * cw + 6, 170, f"读 {n - 1} 张", 16, 700, color=RED); S.t(x + n * cw + 6, 192, "加 1 张", 16, 700, color=q[3])
    S.line(502, 76, 502, 240, RULE, 1.4)
    S.label(17, "旧卡片", (20 + 44, 180), (20 + 59, 266), "memory", "l", 15); S.label(18, "新卡片", (20 + 4 * 62 + 46, 182), (20 + 4 * 62 + 61, 266), "base", "l", 15)
    S.line(0, 292, 1000, 292, RULE, 1.4)
    # ------- capacity, one square per long conversation
    S.t(20, 322, f"能放下几个百万词元的会话（每个约 {GB:.0f} GB）", 20, 700); S.t(20, 346, "每个小方块是一个会话，三层用同一种方块。", 15, color=SUB)
    out = {}
    y = 366
    for name, cap, bw, use in tiers:
        n = int(cap / GB)
        per, s = 57, 12.2
        rows = math.ceil(n / per)
        S.t(150, y + 13, name, 16, 600, "end"); S.t(150, y + 32, f"{cap:,} GB" if cap < 1000 else f"{cap / 1000:g} TB", 14, 400, "end", SUB)
        for k in range(n):
            S.rect(164 + (k % per) * s, y + (k // per) * s, s - 2, s - 2, kv[1] if name == "HBM" else kv[0], kv[2], 1.5, .7)
        S.t(164 + min(n, per) * s + 10, y + 13, f"{n} 个", 17, 700)
        out[name] = n
        y += max(rows * s, 34) + 12
    S.line(0, y + 6, 1000, y + 6, RULE, 1.4)
    # ------- time to go through one conversation once
    y += 38
    S.t(20, y, f"把这 {GB:.0f} GB 从头读一遍要多久", 20, 700); S.t(20, y + 24, "时间轴每格相差十倍", 15, color=SUB)
    rd = (("HBM", 19200, "每颗 Rubin 19.2 TB/s"), ("LPDDR5X", 1200, "每颗 Vera 1.2 TB/s"), ("高速 SSD", 28, "单盘 28 GB/s"))
    x0, x1 = 164, 800
    X = lambda ms: x0 + math.log10(ms) / 4 * (x1 - x0)
    top = y + 44
    for d, lab in enumerate(("1 毫秒", "10 毫秒", "0.1 秒", "1 秒", "10 秒")):
        S.line(X(10 ** d), top, X(10 ** d), top + 118, "#dfe4ea", 1); S.t(X(10 ** d), top + 136, lab, 14, anchor="middle", color=SUB)
    for j, (n, bw, note) in enumerate(rd):
        ms = GB / bw * 1000
        yy = top + 6 + j * 38
        S.t(150, yy + 18, n, 16, 600, "end"); S.hbar(x0, yy, X(ms) - x0, 24, kv[1] if j == 0 else kv[0])
        S.t(X(ms) + 9, yy + 18, (f"{ms:.1f} 毫秒" if ms < 10 else f"{ms:.0f} 毫秒" if ms < 1000 else f"{ms / 1000:.1f} 秒"), 16, 700); S.t(980, yy + 18, note, 14.5, anchor="end", color=SUB)
        out["t " + n] = round(ms, 1)
    y = top + 160
    S.rect(20, y, 470, 54, ROLE["memory"][0], "none", 4); S.rect(510, y, 470, 54, "#eef1f5", "none", 4)
    S.tl(34, y + 23, ["正在生成：每个词都要完整读一遍，", f"放 SSD 就是每 {out['t 高速 SSD'] / 1000:.1f} 秒一个词，所以要留在 HBM"], 15, 1.4, weight=600)
    S.tl(524, y + 23, ["已经暂停：回来时只读一遍，", f"等 {out['t 高速 SSD'] / 1000:.1f} 秒通常可以接受，闪存便宜得多"], 15, 1.4, weight=600)
    y += 72
    S.line(0, y, 1000, y, RULE, 1.4)
    S.tl(20, y + 24, [f"按每词元 {KIB} KiB、每次读取全部缓存计算；稀疏或滑动窗口注意力会少读。多块 SSD 并行可以更快。", "HBM 还要放模型权重，实际能放的会话更少。词元划分为示意。"], 14.5, 1.5, color=SUB)
    S.h = int(y + 62)
    S.save("x6_context")
    out["GB"] = round(GB, 1); out["tok/s"] = round(19200 / GB)
    return out


def main():
    for f in (read_cycle, stacking, packaging, height, cells, context):
        print(f.__name__, f())


if __name__ == "__main__":
    main()
