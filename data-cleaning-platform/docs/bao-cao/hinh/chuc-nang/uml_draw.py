# -*- coding: utf-8 -*-
"""Module dùng chung: vẽ biểu đồ hoạt động (làn bơi) và mô hình tuần tự (kiểu Visual Paradigm).
Dùng lại màu/nét/font của hinh_style.py (thư mục cha). Không dùng chữ nghiêng."""
import os
import sys

OUTDIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(OUTDIR))
from hinh_style import *  # noqa: E402,F401,F403
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, Polygon, Rectangle  # noqa: E402

FS = 8


def save_png(fig, name):
    out = os.path.join(OUTDIR, name)
    fig.savefig(out, dpi=300, facecolor="white", bbox_inches="tight", pad_inches=0.06)
    from PIL import Image

    im = Image.open(out)
    w, h = round(im.size[0] / 300 * 2.54, 1), round(im.size[1] / 300 * 2.54, 1)
    print(name, im.size, w, "x", h, "cm")
    return w, h


def open_arrow(ax, p, q, dashed=False, z=5):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="->", mutation_scale=8, lw=LW, color="black",
                                 ls="--" if dashed else "-", shrinkA=0, shrinkB=0, zorder=z))


def solid_arrow(ax, p, q, z=5):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=8, lw=LW, color="black",
                                 shrinkA=0, shrinkB=0, zorder=z))


# =====================================================================================
#  BIỂU ĐỒ HOẠT ĐỘNG CÓ LÀN BƠI
# =====================================================================================
class Activity:
    def __init__(self, lanes, pitch=1.35, top=0.8, bottom=0.5):
        """lanes: [(tiêu đề, chiều rộng cm, số cột)]"""
        self.lanes = lanes
        self.pitch, self.top, self.bottom = pitch, top, bottom
        self.nodes = {}
        self.edges = []
        self.W = sum(w for _, w, _ in lanes)
        self.x0 = [sum(w for _, w, _ in lanes[:i]) for i in range(len(lanes))]

    # ---- nút ----
    def node(self, nid, kind, lane, row, text="", col=0, w=None, h=None, dx=0.0):
        _, lw_, ncols = self.lanes[lane]
        cx = self.x0[lane] + (col + 0.5) * lw_ / ncols + dx
        lines = text.count("\n") + 1
        if kind == "act":
            w = w or min(lw_ / ncols - 0.4, 4.4)
            h = h or 0.3 + 0.29 * lines
        elif kind == "dec":
            w = w or min(lw_ / ncols - 0.3, 3.9)
            h = h or 0.6 + 0.28 * lines
        elif kind in ("start", "end"):
            w = h = 0.5
        self.nodes[nid] = dict(kind=kind, cx=cx, row=row, text=text, w=w, h=h)

    def pos(self, nid):
        n = self.nodes[nid]
        return n["cx"], self.cy(n["row"])

    def cy(self, row):
        return self.top + row * self.pitch + 0.2

    def anchor(self, nid, side):
        n = self.nodes[nid]
        x, y = self.pos(nid)
        hw, hh = n["w"] / 2, n["h"] / 2
        return {"T": (x, y - hh), "B": (x, y + hh), "L": (x - hw, y), "R": (x + hw, y)}[side]

    # ---- cạnh ----
    def edge(self, a, b, sa="B", sb="T", label=None, lpos=None, mid=None, via=None):
        self.edges.append(dict(a=a, b=b, sa=sa, sb=sb, label=label, lpos=lpos, mid=mid, via=via))

    def loop_back(self, srcs, dst, dst_side="R", dx=0.3, label=None):
        """Nhiều khối lỗi cùng quay lại một bước: các đường nhập vào một trục dọc chung rồi tới một đầu mũi tên."""
        tx = max(self.anchor(n, "R")[0] for n in srcs) + dx
        ty = self.anchor(dst, dst_side)[1]
        for n in srcs:
            y = self.anchor(n, "R")[1]
            self.edge(n, dst, "R", dst_side, via=[(tx, y), (tx, ty)])

    def loop_top(self, srcs, dst, dy=0.35, dx=0.3):
        """Khối lỗi quay lại phía trên bước nhập: đi theo trục dọc bên phải rồi nhập vào đường ngang sát đỉnh bước đích."""
        tx = max(self.anchor(n, "R")[0] for n in srcs) + dx
        tgt = self.anchor(dst, "T")
        ym = tgt[1] - dy
        for n in srcs:
            y = self.anchor(n, "R")[1]
            self.edge(n, dst, "R", "T", via=[(tx, y), (tx, ym), (tgt[0], ym)])

    def _path(self, e):
        p, q = self.anchor(e["a"], e["sa"]), self.anchor(e["b"], e["sb"])
        if e["via"]:
            return [p] + list(e["via"]) + [q]
        va, vb = e["sa"] in "TB", e["sb"] in "TB"
        if va and vb:
            if abs(p[0] - q[0]) < 1e-6:
                return [p, q]
            ym = e["mid"] if e["mid"] is not None else (p[1] + q[1]) / 2
            return [p, (p[0], ym), (q[0], ym), q]
        if not va and not vb:
            if abs(p[1] - q[1]) < 1e-6:
                return [p, q]
            xm = e["mid"] if e["mid"] is not None else (p[0] + q[0]) / 2
            return [p, (xm, p[1]), (xm, q[1]), q]
        if va and not vb:
            return [p, (p[0], q[1]), q]
        return [p, (q[0], p[1]), q]

    # ---- vẽ ----
    def draw(self, name):
        maxrow = max(n["row"] for n in self.nodes.values())
        H = self.top + maxrow * self.pitch + 0.2 + self.bottom + 0.6
        fig, ax = canvas(self.W, H)
        ax.invert_yaxis()  # y tăng xuống dưới
        for i, (title, w, _) in enumerate(self.lanes):
            ax.add_patch(Rectangle((self.x0[i], 0), w, H, fill=False, ec="black", lw=0.9, zorder=0))
            ax.add_patch(Rectangle((self.x0[i], 0), w, 0.6, fc="white", ec="black", lw=0.9, zorder=0))
            ax.text(self.x0[i] + w / 2, 0.3, title, ha="center", va="center", fontsize=9, fontweight="bold")
        for nid, n in self.nodes.items():
            x, y = self.pos(nid)
            if n["kind"] == "start":
                ax.add_patch(Circle((x, y), 0.22, fc="black", ec="black", zorder=3))
            elif n["kind"] == "end":
                ax.add_patch(Circle((x, y), 0.27, fc="white", ec="black", lw=0.9, zorder=3))
                ax.add_patch(Circle((x, y), 0.17, fc="black", ec="black", zorder=4))
            elif n["kind"] == "act":
                box(ax, x, y, n["w"], n["h"], n["text"], fs=FS, z=3)
            else:
                diamond(ax, x, y, n["w"], n["h"], n["text"], fill=FILL, fs=FS)
        heads = set()
        for e in self.edges:
            pts = self._path(e)
            key = (round(pts[-1][0], 2), round(pts[-1][1], 2))
            if key in heads:
                line(ax, pts)  # gộp vào đường đã có đầu mũi tên
            else:
                heads.add(key)
                if len(pts) > 2:
                    line(ax, pts[:-1])
                open_arrow(ax, pts[-2], pts[-1])
            if e["label"]:
                p0, p1 = pts[0], pts[1]
                if e["lpos"]:
                    lx, ly, ha = e["lpos"]
                else:
                    if abs(p1[0] - p0[0]) > abs(p1[1] - p0[1]):  # đi ngang
                        sgn = 1 if p1[0] > p0[0] else -1
                        lx, ly, ha = p0[0] + sgn * 0.12, p0[1] - 0.2, ("left" if sgn > 0 else "right")
                    else:
                        lx, ly, ha = p0[0] + 0.12, (p0[1] + p1[1]) / 2, "left"
                ax.text(lx, ly, e["label"], ha=ha, va="center", fontsize=FS, zorder=6)
        return save_png(fig, name)


# =====================================================================================
#  MÔ HÌNH TUẦN TỰ
# =====================================================================================
def _icon(ax, kind, x, y, r=0.38):
    """Biểu tượng tác nhân / boundary / control / entity với tâm (x, y) (y hướng lên)."""
    if kind == "actor":
        ax.add_patch(Circle((x, y + 0.4), 0.2, fc=FILL, ec=EDGE, lw=LW, zorder=4))
        ax.plot([x, x], [y + 0.2, y - 0.25], c=EDGE, lw=LW + 0.2, zorder=4)
        ax.plot([x - 0.35, x + 0.35], [y + 0.05, y + 0.05], c=EDGE, lw=LW + 0.2, zorder=4)
        ax.plot([x, x - 0.3], [y - 0.25, y - 0.7], c=EDGE, lw=LW + 0.2, zorder=4)
        ax.plot([x, x + 0.3], [y - 0.25, y - 0.7], c=EDGE, lw=LW + 0.2, zorder=4)
        return y - 0.75
    ax.add_patch(Circle((x, y), r, fc=FILL, ec=EDGE, lw=LW + 0.2, zorder=4))
    if kind == "boundary":
        ax.plot([x - r - 0.28, x - r], [y, y], c=EDGE, lw=LW + 0.2, zorder=4)
        ax.plot([x - r - 0.28, x - r - 0.28], [y - 0.25, y + 0.25], c=EDGE, lw=LW + 0.2, zorder=4)
    elif kind == "control":
        ax.add_patch(Polygon([[x - 0.1, y + r + 0.12], [x + 0.1, y + r + 0.04], [x - 0.1, y + r - 0.06]],
                             closed=False, fill=False, ec=EDGE, lw=LW + 0.2, zorder=5))
    elif kind == "entity":
        ax.plot([x - r, x + r], [y - r - 0.1, y - r - 0.1], c=EDGE, lw=LW + 0.2, zorder=4)
    return y - r - 0.1


class Sequence:
    STEP = 0.47

    def __init__(self, parts, width=16.0):
        """parts: [(id, loại, tên)]  loại: actor|boundary|control|entity"""
        self.parts = parts
        self.W = width
        n = len(parts)
        self.px = {pid: 1.1 + (width - 2.2) * i / (n - 1) for i, (pid, _, _) in enumerate(parts)}
        self.ev = []

    def msg(self, a, b, text, ret=False):
        self.ev.append(("msg", a, b, text, ret))

    def selfmsg(self, a, text):
        self.ev.append(("self", a, text))

    def on(self, who):
        self.ev.append(("on", who))

    def off(self, who):
        self.ev.append(("off", who))

    def frame(self, kind, cond):
        self.ev.append(("fb", kind, cond))

    def other(self, cond):
        self.ev.append(("fe", cond))

    def endframe(self):
        self.ev.append(("ff",))

    def gap(self, d=0.3):
        self.ev.append(("gap", d))

    def draw(self, name):
        # --- tính vị trí y (y hướng xuống, gốc ở dưới đầu đối tượng) ---
        HEAD = 2.1
        y = HEAD + 0.85
        rows = []
        stack = []
        acts = {}
        frames = []
        seps = []
        for e in self.ev:
            t = e[0]
            if t == "msg":
                lines = e[3].count("\n") + 1
                y += 0.15 + 0.3 * (lines - 1)
                rows.append((e, y))
                y += self.STEP
            elif t == "self":
                lines = e[2].count("\n") + 1
                y += 0.1
                rows.append((e, y))
                y += 0.85 + 0.3 * (lines - 1)
            elif t == "on":
                acts.setdefault(e[1], []).append([y, None])
            elif t == "off":
                for seg in reversed(acts.get(e[1], [])):
                    if seg[1] is None:
                        seg[1] = y
                        break
            elif t == "fb":
                y += 0.15
                stack.append([e[1], e[2], y])
                y += 0.74
            elif t == "fe":
                y += 0.05
                seps.append((stack[-1], y, e[1]))
                y += 0.55
            elif t == "ff":
                y += 0.1
                f = stack.pop()
                frames.append((f, y, len(stack)))
                y += 0.2
            elif t == "gap":
                y += e[1]
        H = y + 0.4
        fig, ax = canvas(self.W, H)
        ax.invert_yaxis()
        # --- đầu đối tượng (vẽ trong hệ y lên rồi đổi: dùng trục đảo nên vẽ y xuống) ---
        for pid, kind, label in self.parts:
            x = self.px[pid]
            self._icon_down(ax, kind, x, 0.9)
            ax.text(x, 1.95, label, ha="center", va="top", fontsize=FS, fontweight="bold", linespacing=1.1)
            ax.plot([x, x], [HEAD + 0.35, H - 0.2], c="black", lw=LW, ls=(0, (4, 3)), zorder=1)
        # --- thanh kích hoạt ---
        for pid, segs in acts.items():
            x = self.px[pid]
            for y0, y1 in segs:
                y1 = y1 if y1 is not None else H - 0.3
                ax.add_patch(Rectangle((x - 0.1, y0), 0.2, y1 - y0, fc=FILL, ec=EDGE, lw=LW, zorder=3))
        # --- khung alt/opt/loop ---
        for (kind, cond, y0), y1, depth in frames:
            xl, xr = 0.35 + depth * 0.2, self.W - 0.35 - depth * 0.2
            ax.add_patch(Rectangle((xl, y0), xr - xl, y1 - y0, fill=False, ec="black", lw=0.9, zorder=2))
            ax.add_patch(Polygon([[xl, y0], [xl + 0.8, y0], [xl + 0.8, y0 + 0.2], [xl + 0.65, y0 + 0.36], [xl, y0 + 0.36]],
                                 closed=True, fc="white", ec="black", lw=0.9, zorder=3))
            ax.text(xl + 0.35, y0 + 0.18, kind, ha="center", va="center", fontsize=FS, fontweight="bold", zorder=4)
            ax.text(xl + 1.0, y0 + 0.18, cond, ha="left", va="center", fontsize=FS, zorder=6, bbox=dict(fc="white", ec="none", pad=0.4))
        for (kind, cond, y0), ys, c2 in seps:
            # đường ngăn nét đứt: tìm khung tương ứng để lấy độ sâu
            depth = 0
            for (k2, cd2, y02), y12, d2 in frames:
                if y02 == y0 and k2 == kind:
                    depth = d2
            xl, xr = 0.35 + depth * 0.2, self.W - 0.35 - depth * 0.2
            ax.plot([xl, xr], [ys, ys], c="black", lw=LW, ls=(0, (5, 3)), zorder=2)
            ax.text(xl + 1.0, ys + 0.2, c2, ha="left", va="center", fontsize=FS, zorder=6, bbox=dict(fc="white", ec="none", pad=0.4))
        # --- thông điệp ---
        for e, yy in rows:
            if e[0] == "msg":
                _, a, b, text, ret = e
                xa, xb = self.px[a], self.px[b]
                s = 1 if xb > xa else -1
                p, q = (xa + s * 0.1, yy), (xb - s * 0.1, yy)
                if ret:
                    open_arrow(ax, p, q, dashed=True)
                else:
                    solid_arrow(ax, p, q)
                ax.text((p[0] + q[0]) / 2, yy - 0.12, text, ha="center", va="bottom", fontsize=FS,
                        linespacing=1.1, zorder=6, bbox=dict(fc="white", ec="none", pad=0.5))
            else:
                _, a, text = e
                x = self.px[a] + 0.1
                lines = text.count("\n") + 1
                hh = 0.4 + 0.3 * (lines - 1)
                line(ax, [(x, yy), (x + 0.55, yy), (x + 0.55, yy + hh)])
                open_arrow(ax, (x + 0.55, yy + hh), (x, yy + hh))
                ax.text(x + 0.65, yy + hh / 2, text, ha="left", va="center", fontsize=FS, linespacing=1.1, zorder=6,
                        bbox=dict(fc="white", ec="none", pad=0.5))
        return save_png(fig, name)

    @staticmethod
    def _icon_down(ax, kind, x, y):
        """Vẽ biểu tượng khi trục y hướng xuống (đảo dấu các độ lệch dọc)."""
        r = 0.38
        if kind == "actor":
            ax.add_patch(Circle((x, y - 0.4), 0.2, fc=FILL, ec=EDGE, lw=LW, zorder=4))
            ax.plot([x, x], [y - 0.2, y + 0.25], c=EDGE, lw=LW + 0.2, zorder=4)
            ax.plot([x - 0.35, x + 0.35], [y - 0.05, y - 0.05], c=EDGE, lw=LW + 0.2, zorder=4)
            ax.plot([x, x - 0.3], [y + 0.25, y + 0.7], c=EDGE, lw=LW + 0.2, zorder=4)
            ax.plot([x, x + 0.3], [y + 0.25, y + 0.7], c=EDGE, lw=LW + 0.2, zorder=4)
            return
        ax.add_patch(Circle((x, y), r, fc=FILL, ec=EDGE, lw=LW + 0.2, zorder=4))
        if kind == "boundary":
            ax.plot([x - r - 0.28, x - r], [y, y], c=EDGE, lw=LW + 0.2, zorder=4)
            ax.plot([x - r - 0.28, x - r - 0.28], [y - 0.25, y + 0.25], c=EDGE, lw=LW + 0.2, zorder=4)
        elif kind == "control":
            ax.add_patch(Polygon([[x - 0.12, y - r - 0.13], [x + 0.14, y - r], [x - 0.12, y - r + 0.13]],
                                 closed=True, fc=EDGE, ec=EDGE, lw=LW, zorder=6))
        elif kind == "entity":
            ax.plot([x - r, x + r], [y + r + 0.1, y + r + 0.1], c=EDGE, lw=LW + 0.2, zorder=4)
