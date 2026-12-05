"""產生 Week 13 的圖：python week13/figs.py"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))
from svgplot import Plot, _f, BLUE, RED, GREEN, ORANGE, GRAY  # noqa: E402


def out(name):
    return HERE / name


def region(p, pts, color, opacity=0.28):
    d = "M" + " L".join(f"{_f(p.X(x))},{_f(p.Y(y))}" for x, y in pts) + " Z"
    p.items.append(f'<path d="{d}" fill="{color}" fill-opacity="{opacity}" stroke="none" '
                   f'clip-path="url(#clip)"/>')


# 1. 分部積分的面積意義：∫v du + ∫u dv = 大矩形 − 小矩形
g = lambda u: u * u / 4 + 0.75          # 曲線 v = g(u)，u 從 1 到 3，v 從 1 到 3
U1, U2 = 1, 3
V1, V2 = g(U1), g(U2)
n = 120
curve = [(U1 + (U2 - U1) * i / n, g(U1 + (U2 - U1) * i / n)) for i in range(n + 1)]
p = Plot((-0.3, 3.8), (-0.3, 3.6), width=380)
region(p, [(U1, 0)] + curve + [(U2, 0)], BLUE, 0.22)
region(p, [(0, V1)] + curve + [(0, V2)], RED, 0.22)
p.segment(U1, 0, U1, V1, color=GRAY, dash=True, width=1.2)
p.segment(U2, 0, U2, V2, color=GRAY, dash=True, width=1.2)
p.segment(0, V1, U1, V1, color=GRAY, dash=True, width=1.2)
p.segment(0, V2, U2, V2, color=GRAY, dash=True, width=1.2)
p.axes(xticks=[(U1, "u(a)"), (U2, "u(b)")], yticks=[(V1, "v(a)"), (V2, "v(b)")], xlabel="u", ylabel="v")
p.func(g, xr=(U1, U2), color=GRAY, width=2.4)
p.text(2.05, 0.75, "∫ v du", color=BLUE, anchor="middle", italic=True)
p.text(0.75, 2.35, "∫ u dv", color=RED, anchor="middle", italic=True)
p.save(out("fig-ibp.svg"))


# 2. 三角代換的三種三角形
def tri(p, ox, base, height, labels, theta_at_left=True):
    """直角在右下的三角形：左下角 (ox,0)，右下 (ox+base,0)，右上 (ox+base,height)。"""
    A, B, C = (ox, 0), (ox + base, 0), (ox + base, height)
    for (x1, y1), (x2, y2) in [(A, B), (B, C), (C, A)]:
        p.segment(x1, y1, x2, y2, color=BLUE, width=2)
    s = 0.18
    p.segment(B[0] - s, 0, B[0] - s, s, color=GRAY, width=1.2)
    p.segment(B[0] - s, s, B[0], s, color=GRAY, width=1.2)
    hyp, opp, adj, title = labels
    p.text(ox + 0.42, 0.12, "θ", color=RED, italic=True)
    p.text(ox + base / 2 - 0.15, height / 2 + 0.12, hyp, anchor="end", size=13)
    p.text(B[0] + 0.1, height / 2, opp, size=13, dy=4)
    p.text(ox + base / 2, -0.32, adj, anchor="middle", size=13)
    p.text(ox + base / 2, height + 0.45, title, anchor="middle", color=GRAY, size=13)


p = Plot((-0.3, 11.6), (-0.7, 2.9), width=640)
tri(p, 0.0, 2.2, 1.6, ("a", "x", "√(a²−x²)", "x = a sin θ"))
tri(p, 4.2, 2.2, 1.6, ("√(a²+x²)", "x", "a", "x = a tan θ"))
tri(p, 8.2, 2.2, 1.6, ("x", "√(x²−a²)", "a", "x = a sec θ"))
p.save(out("fig-trig.svg"))


# 3. 題 10：x = g(y) = 2^(y/2) − y 有兩支，x ≥ 0 時每條水平線都交兩次
gy = lambda t: 2 ** (t / 2) - t
p = Plot((-1.6, 7.4), (-0.7, 4.3), width=420, equal=False)
p.segment(-1.6, 1.5, 7.4, 1.5, color=GRAY, dash=True, width=1.2)
p.axes(xticks=[2, (3.06, ""), 4], yticks=[], xlabel="y", ylabel="x")
p.func(gy, xr=(-1.6, 2), color=RED, width=2.4)
p.func(gy, xr=(2, 3.06), color=GRAY, width=2, dash=True)
p.func(gy, xr=(3.06, 7.4), color=BLUE, width=2.4)
p.point(2, 0, color=RED)
p.point(4, 0, color=BLUE)
p.text(-1.4, 1.62, "x = 1.5", color=GRAY, size=12, dy=-4)
p.text(-0.4, 3.0, "y ≤ 2 這支", color=RED, size=13)
p.text(5.3, 3.0, "y ≥ 4 這支", color=BLUE, size=13, anchor="middle")
p.text(3.06, -0.35, "最低點 y≈3.06", color=GRAY, size=12, anchor="middle", dy=10)
p.save(out("fig-two-branch.svg"))


# 4. ∫₀^x √(1−t²) dt = 扇形 θ/2 + 三角形 x√(1−x²)/2
X0 = 0.6
H0 = math.sqrt(1 - X0 * X0)
TH = math.asin(X0)
p = Plot((-0.15, 1.25), (-0.15, 1.22), width=340)
arc = [(math.sin(TH * i / 60), math.cos(TH * i / 60)) for i in range(61)]   # 從 (0,1) 到 (X0,H0)
region(p, [(0, 0)] + arc, RED, 0.22)
region(p, [(0, 0), (X0, 0), (X0, H0)], BLUE, 0.25)
p.axes(xticks=[(X0, "x"), (1, "1")], yticks=[(1, "1")], xlabel="t", ylabel="")
p.func(lambda t: math.sqrt(max(0.0, 1 - t * t)), xr=(0, 1), color=GRAY, width=2.4)
p.segment(0, 0, X0, H0, color=GRAY, width=1.4)
p.segment(X0, 0, X0, H0, color=GRAY, width=1.4)
p.text(0.05, 0.3, "θ", color=RED, italic=True, size=14)
p.text(0.2, 0.62, "扇形", color=RED, size=13, anchor="middle")
p.text(0.42, 0.14, "三角形", color=BLUE, size=13, anchor="middle")
p.text(0.85, 0.75, "√(1−t²)", color=GRAY, size=13)
p.save(out("fig-circle-area.svg"))
