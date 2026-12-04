# -*- coding: utf-8 -*-
"""Vẽ Hình 3.1 - Sơ đồ ca sử dụng (khớp Bảng 3.2 và 3.3 của báo cáo).
Chạy: python hinh_3_1_use_case.py  -> hinh_3_1_use_case.png (cùng thư mục, 300 dpi, 16 x 21 cm)."""
import math
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, Polygon, Rectangle, Circle
from matplotlib import font_manager

for f in (r"C:\Windows\Fonts\times.ttf", r"C:\Windows\Fonts\timesbd.ttf", r"C:\Windows\Fonts\timesi.ttf"):
    if os.path.exists(f):
        font_manager.fontManager.addfont(f)
plt.rcParams["font.family"] = ["Times New Roman", "DejaVu Serif"]

UCS = [
    ("UC1", "Đăng ký, đăng nhập, đăng xuất"),
    ("UC2", "Tạo và quản lý dự án"),
    ("UC3", "Tải dataset CSV/Excel\n(kể cả CSV lớn)"),
    ("UC4", "Xem thống kê cột, lỗi đã phát hiện\nvà điểm chất lượng"),
    ("UC5", "Ánh xạ tên cột về bộ cột chuẩn"),
    ("UC6", "Nhận và duyệt gợi ý làm sạch\n(quy tắc, AI)"),
    ("UC7", "Soạn, lưu, nhập và xuất quy tắc\ntrong Thư viện quy tắc"),
    ("UC8", "Xem trước và áp dụng thay đổi"),
    ("UC9", "Hoàn tác, làm lại,\nkhôi phục phiên bản"),
    ("UC10", "Xuất dữ liệu CSV/Excel"),
    ("UC11", "Xem nhật ký hoạt động;\nđổi mật khẩu"),
    ("UC12", "Quản lý người dùng (khóa, đổi quyền,\nđặt lại mật khẩu)"),
    ("UC13", "Xem thống kê và nhật ký\ntoàn hệ thống"),
]
W, H = 16.0, 21.0
fig = plt.figure(figsize=(W / 2.54, H / 2.54), dpi=300)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W)
ax.set_ylim(0, H)
ax.axis("off")
LW = 0.8

ax.add_patch(Rectangle((3.7, 0.3), 8.6, 20.4, fill=False, ec="black", lw=1.2))
ax.text(8.0, 20.2, "Data Cleaning Platform", ha="center", va="center", fontsize=12, fontweight="bold")

CX, EW, EH, TOP, STEP = 8.0, 7.9, 1.2, 18.9, 1.4
cent = {}
for i, (code, name) in enumerate(UCS):
    cy = TOP - i * STEP
    cent[code] = (CX, cy)
    ax.add_patch(Ellipse((CX, cy), EW, EH, fc="white", ec="black", lw=LW))
    ax.text(CX, cy, f"{code}: {name}", ha="center", va="center", fontsize=10, linespacing=1.05)


def edge_point(code, target):
    """Điểm trên elip theo hướng tới target."""
    cx, cy = cent[code]
    dx, dy = target[0] - cx, target[1] - cy
    a, b = EW / 2, EH / 2
    t = 1 / math.sqrt((dx / a) ** 2 + (dy / b) ** 2)
    return cx + dx * t, cy + dy * t


def stick(x, y, label, sub=None):
    ax.add_patch(Circle((x, y + 0.62), 0.25, fc="white", ec="black", lw=LW))
    ax.plot([x, x], [y + 0.37, y - 0.25], c="black", lw=LW)
    ax.plot([x - 0.42, x + 0.42], [y + 0.1, y + 0.1], c="black", lw=LW)
    ax.plot([x, x - 0.35], [y - 0.25, y - 0.9], c="black", lw=LW)
    ax.plot([x, x + 0.35], [y - 0.25, y - 0.9], c="black", lw=LW)
    ax.text(x, y - 1.2, label, ha="center", va="center", fontsize=11, fontweight="bold")
    if sub:
        ax.text(x, y - 1.6, sub, ha="center", va="center", fontsize=9, style="italic")


UX, UY = 1.7, cent["UC6"][1] - 0.1
AX_, AY = 14.3, cent["UC6"][1] - 0.1
DX, DY = 1.7, (cent["UC12"][1] + cent["UC13"][1]) / 2
stick(UX, UY, "Người dùng")
stick(DX, DY, "Quản trị viên")
stick(AX_, AY, "AI Provider", "(hệ thống ngoài)")

LEFT = CX - EW / 2  # mép trái elip (các elip cùng cỡ, cùng cột)
BUS = 2.9  # đường trục dọc: gom các nhánh nối để không cắt qua elip nào


def bus(actor_x, actor_y, codes):
    ys = [cent[c][1] for c in codes]
    ax.plot([actor_x + 0.42, BUS], [actor_y + 0.1, actor_y + 0.1], c="black", lw=LW)
    ax.plot([BUS, BUS], [min(ys + [actor_y + 0.1]), max(ys + [actor_y + 0.1])], c="black", lw=LW)
    for c in codes:
        ax.plot([BUS, LEFT], [cent[c][1]] * 2, c="black", lw=LW)


bus(UX, UY, [c for c, _ in UCS[:11]])
bus(DX, DY, ["UC12", "UC13"])
ax.plot([CX + EW / 2, AX_ - 0.42], [cent["UC6"][1]] * 2, c="black", lw=LW)

# Tổng quát hóa: Quản trị viên -> Người dùng (đầu tam giác rỗng ở phía Người dùng)
tip = UY - 1.95
ax.plot([DX, DX], [DY + 0.95, tip - 0.4], c="black", lw=LW)
ax.add_patch(Polygon([[DX, tip], [DX - 0.22, tip - 0.45], [DX + 0.22, tip - 0.45]], closed=True, fc="white", ec="black", lw=LW))

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hinh_3_1_use_case.png")
fig.savefig(out, dpi=300, facecolor="white")
print(out)
