"""產生 Week 14 的圖：python week14/figs.py"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))
from svgplot import Plot, BLUE, RED, GREEN, ORANGE, GRAY  # noqa: E402


def out(name):
    return HERE / name


# 1. 1/(x²−4) 拆成兩個分式：靠近 x=2 時長得像 (1/4)/(x−2)
f = lambda x: 1 / (x * x - 4) if abs(x * x - 4) > 1e-9 else None
g = lambda x: 0.25 / (x - 2) if abs(x - 2) > 1e-9 else None
h = lambda x: -0.25 / (x + 2) if abs(x + 2) > 1e-9 else None
p = Plot((-4.5, 4.5), (-2.2, 2.2), width=440, height=260, equal=False)
p.vline(2, color=GRAY, dash=True, width=1)
p.vline(-2, color=GRAY, dash=True, width=1)
p.axes(xticks=[(-2, "−2"), 2], yticks=[1, (-1, "−1")])
p.func(g, color=RED, dash=True, width=1.6)
p.func(h, color=GREEN, dash=True, width=1.6)
p.func(f, color=BLUE)
p.text(2.25, 1.9, "1/(x²−4)", color=BLUE)
p.text(2.6, 0.55, "¼/(x−2)", color=RED)
p.text(-4.4, 0.45, "−¼/(x+2)", color=GREEN)
p.save(out("fig-pf.svg"))

# 2. 萬能變換的幾何：從 (−1,0) 連到 (cos x, sin x) 的直線斜率是 tan(x/2)
X = 1.0
cx, sy = math.cos(X), math.sin(X)
p = Plot((-1.45, 1.45), (-1.25, 1.35), width=340)
p.axes(xticks=[], yticks=[])
p.func(lambda x: math.sqrt(max(0, 1 - x * x)), xr=(-1, 1), color=GRAY, width=1.4)
p.func(lambda x: -math.sqrt(max(0, 1 - x * x)), xr=(-1, 1), color=GRAY, width=1.4)
p.segment(0, 0, cx, sy, color=BLUE, width=1.8)
p.segment(-1, 0, cx, sy, color=RED, width=2)
p.segment(cx, 0, cx, sy, color=GRAY, dash=True, width=1.2)
p.point(-1, 0, color=RED)
p.point(cx, sy, color=BLUE)
p.point(0, 0, color=GRAY, r=3)
p.text(0.2, 0.07, "x", color=BLUE, italic=True)
p.text(-0.72, 0.06, "x/2", color=RED, italic=True)
p.text(cx + 0.06, sy + 0.08, "(cos x, sin x)", color=BLUE)
p.text(-1.42, -0.2, "(−1, 0)", color=RED)
p.text(-0.95, 0.95, "斜率 t = tan(x/2)", color=RED)
p.save(out("fig-weier.svg"))

# 3. 萬能變換給的反導函數在 x=π 斷開，接起來才是 [0,2π] 上的反導函數
K = 2 * math.pi / math.sqrt(3)
F = lambda x: 2 / math.sqrt(3) * math.atan(math.tan(x / 2) / math.sqrt(3))
eps = 1e-3
p = Plot((-1.0, 6.9), (-2.3, 4.4), width=440, height=280, equal=False)
p.vline(math.pi, color=GRAY, dash=True, width=1)
p.axes(xticks=[(math.pi, "π"), (2 * math.pi, "2π")], yticks=[(K, "2π/√3")])
p.segment(0, K, 2 * math.pi, K, color=GRAY, dash=True, width=1)
p.func(lambda x: F(x) + K, xr=(math.pi + eps, 2 * math.pi), color=GREEN, width=2.6, dash=True)
p.func(F, xr=(0, math.pi - eps), color=BLUE)
p.func(F, xr=(math.pi + eps, 2 * math.pi), color=BLUE)
p.point(math.pi, math.pi / math.sqrt(3), color=BLUE, open=True)
p.point(math.pi, -math.pi / math.sqrt(3), color=BLUE, open=True)
p.text(0.1, -0.9, "(2/√3)·tan⁻¹(tan(x/2)/√3)", color=BLUE)
p.text(4.3, 2.1, "往上平移 2π/√3", color=GREEN)
p.save(out("fig-jump.svg"))

# 4. sin x / x 與它的一、二階導數，分別被 ±1、±1/2、±1/3 夾住
f0 = lambda x: math.sin(x) / x
f1 = lambda x: (x * math.cos(x) - math.sin(x)) / x**2
f2 = lambda x: -math.sin(x) / x - 2 * math.cos(x) / x**2 + 2 * math.sin(x) / x**3
p = Plot((-0.6, 14.5), (-1.15, 1.2), width=460, height=280, equal=False)
p.axes(xticks=[5, 10], yticks=[1, (-1, "−1"), (0.5, "½"), (-0.5, "−½")])
for c, col in [(1, BLUE), (0.5, RED), (1 / 3, GREEN)]:
    p.segment(0, c, 14.5, c, color=col, dash=True, width=1)
    p.segment(0, -c, 14.5, -c, color=col, dash=True, width=1)
p.func(f0, xr=(0.02, 14.5), color=BLUE)
p.func(f1, xr=(0.02, 14.5), color=RED, width=1.8)
p.func(f2, xr=(0.05, 14.5), color=GREEN, width=1.8)
p.text(1.6, 0.92, "f", color=BLUE, italic=True)
p.text(2.3, -0.55, "f′", color=RED, italic=True)
p.text(4.2, 0.4, "f″", color=GREEN, italic=True)
p.save(out("fig-sinc.svg"))

print("ok")
