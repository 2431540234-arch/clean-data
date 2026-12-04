# -*- coding: utf-8 -*-
"""Phong cách chung cho Hình 3.2, 3.3, 3.4 (Arial, nền #7AC5EE, viền #3A7DB5, nét đen mảnh, không chữ nghiêng)."""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle

for _f in (r"C:\Windows\Fonts\arial.ttf", r"C:\Windows\Fonts\arialbd.ttf"):
    if os.path.exists(_f):
        font_manager.fontManager.addfont(_f)
_names = {f.name for f in font_manager.fontManager.ttflist}
plt.rcParams["font.family"] = next((n for n in ("Arial", "Liberation Sans", "DejaVu Sans") if n in _names), "DejaVu Sans")

FILL = "#7AC5EE"
EDGE = "#3A7DB5"
GRAY = "#EDEDED"
LW = 0.7
HERE = os.path.dirname(os.path.abspath(__file__))


def canvas(w_cm, h_cm):
    fig = plt.figure(figsize=(w_cm / 2.54, h_cm / 2.54), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w_cm)
    ax.set_ylim(0, h_cm)
    ax.axis("off")
    return fig, ax


def save(fig, name):
    out = os.path.join(HERE, name)
    fig.savefig(out, dpi=300, facecolor="white", bbox_inches="tight", pad_inches=0.06)
    from PIL import Image

    im = Image.open(out)
    print(out, im.size, "px =", round(im.size[0] / 300 * 2.54, 1), "x", round(im.size[1] / 300 * 2.54, 1), "cm")
    return out


def box(ax, cx, cy, w, h, text, fill=FILL, ec=EDGE, dashed=False, fs=8, bold=False, rounded=0.08, lw=LW, z=2):
    p = FancyBboxPatch(
        (cx - w / 2, cy - h / 2), w, h, boxstyle=f"round,pad=0,rounding_size={rounded}",
        fc=fill, ec=ec, lw=lw, ls="--" if dashed else "-", zorder=z,
    )
    ax.add_patch(p)
    if text:
        ax.text(cx, cy, text, ha="center", va="center", fontsize=fs, fontweight="bold" if bold else "normal",
                linespacing=1.15, zorder=z + 1)


def oval(ax, cx, cy, w, h, text, fill="white", fs=8):
    box(ax, cx, cy, w, h, text, fill=fill, fs=fs, rounded=h / 2, bold=True)


def diamond(ax, cx, cy, w, h, text, fill="white", fs=8):
    ax.add_patch(Polygon([[cx, cy + h / 2], [cx + w / 2, cy], [cx, cy - h / 2], [cx - w / 2, cy]],
                         closed=True, fc=fill, ec=EDGE, lw=LW, zorder=2))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs, linespacing=1.1, zorder=3)


def line(ax, pts, dashed=False, color="black", lw=LW):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, c=color, lw=lw, ls="--" if dashed else "-", solid_capstyle="butt", zorder=1)


def arrow(ax, pts, dashed=False, both=False):
    """Đường gấp khúc có đầu mũi tên ở điểm cuối (và điểm đầu nếu both)."""
    if len(pts) > 2:
        line(ax, pts[:-1], dashed)
    a = FancyArrowPatch(pts[-2], pts[-1], arrowstyle="-|>", mutation_scale=7, lw=LW, color="black",
                        ls="--" if dashed else "-", shrinkA=0, shrinkB=0, zorder=4)
    ax.add_patch(a)
    if both:
        ax.add_patch(FancyArrowPatch(pts[1], pts[0], arrowstyle="-|>", mutation_scale=7, lw=LW, color="black",
                                     shrinkA=0, shrinkB=0, zorder=4))


def label(ax, x, y, text, fs=8, ha="center", va="center", bold=False, bg=True):
    ax.text(x, y, text, ha=ha, va=va, fontsize=fs, fontweight="bold" if bold else "normal", linespacing=1.1,
            zorder=6, bbox=dict(fc="white", ec="none", pad=0.6) if bg else None)


def frame(ax, x, y, w, h, title=None, dashed=False, fs=9):
    ax.add_patch(Rectangle((x, y), w, h, fill=False, ec="black", lw=LW + 0.1, ls="--" if dashed else "-", zorder=0))
    if title:
        ax.text(x + 0.2, y + h - 0.25, title, ha="left", va="center", fontsize=fs, fontweight="bold")
