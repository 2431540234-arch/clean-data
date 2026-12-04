# -*- coding: utf-8 -*-
"""Hình 3.3 - Lưu đồ luồng xử lý chính. Chạy: python hinh_3_3_luong_xu_ly.py -> hinh_3_3_luong_xu_ly.png"""
from hinh_style import *  # noqa
from matplotlib.patches import Circle

GAP = 0.26
MX, MW = 4.9, 6.4          # cột chính
RX, RW = 12.3, 5.4         # cột phải
NODES = [  # (khóa, loại, chiều cao)
    ("start", "o", 0.55), ("upload", "r", 0.74), ("d1", "d", 0.94), ("read", "r", 0.95),
    ("prof", "r", 0.74), ("d2", "d", 0.94), ("gen", "r", 0.74), ("d3", "d", 0.94),
    ("merge", "r", 0.74), ("d5", "d", 0.94), ("queue", "r", 0.74), ("prev", "r", 0.74),
    ("d6", "d", 0.94), ("apply", "r", 0.74), ("d7", "d", 0.94), ("newv", "r", 0.74),
    ("d8", "d", 0.94), ("export", "r", 0.74), ("end", "o", 0.55),
]
TEXT = {
    "start": "Bắt đầu",
    "upload": "Tải tệp CSV/Excel lên\n(CSV lớn: giao diện tách phần 8 MB)",
    "d1": "Tệp hợp lệ?\n(loại tệp, giới hạn)",
    "read": "Dò bảng mã, dấu phân cách, tiêu đề;\nđọc dữ liệu; lưu tệp gốc + Parquet;\ntạo phiên bản 1",
    "prof": "Tổng quan: profiling cột + 9 bộ phát hiện\nlỗi, tính điểm chất lượng",
    "d2": "Ánh xạ tên cột?\n(bước tùy chọn)",
    "gen": "Sinh gợi ý theo quy tắc\n(luôn chạy)",
    "d3": "Có khóa API AI?",
    "merge": "Gộp và lưu gợi ý\n(trạng thái chờ duyệt)",
    "d5": "Người dùng\nchấp nhận gợi ý?",
    "queue": "Hàng đợi áp dụng duy nhất\n(thêm quy tắc có sẵn / tự viết)",
    "prev": "Xem trước thay đổi (dry-run, diff từng ô)\ngiao diện bắt buộc bước này",
    "d6": "Xác nhận áp dụng?",
    "apply": "Rule Engine thực thi từng bước\ntrên phiên bản hiện tại",
    "d7": "Quy tắc chạy được và\nkết quả còn dòng?",
    "newv": "Lưu Parquet, tạo phiên bản mới,\nghi cleaning_operations",
    "d8": "Làm gì tiếp?",
    "export": "Xuất CSV (UTF-8 BOM)\nhoặc Excel (3 sheet)",
    "end": "Kết thúc",
}
total = sum(h for _, _, h in NODES) + GAP * (len(NODES) - 1)
H = total + 1.35
fig, ax = canvas(16.2, H)
Y, HT, KIND = {}, {}, {}
y = H - 0.3
for k, kind, h in NODES:
    Y[k], HT[k], KIND[k] = y - h / 2, h, kind
    y -= h + GAP

for k, kind, h in NODES:
    if kind == "o":
        oval(ax, MX, Y[k], 2.2, h, TEXT[k])
    elif kind == "d":
        diamond(ax, MX, Y[k], MW, h, TEXT[k])
    else:
        box(ax, MX, Y[k], MW, h, TEXT[k])


def top(k):
    return Y[k] + HT[k] / 2


def bot(k):
    return Y[k] - HT[k] / 2


L, R = MX - MW / 2, MX + MW / 2
# mũi tên dọc cột chính
seq = [n[0] for n in NODES]
for a, b in zip(seq, seq[1:]):
    arrow(ax, [(MX, bot(a)), (MX, top(b))])

# --- cột phải ---
def rbox(k, text, dashed=False, fill=FILL, w=RW, x=RX, row=None):
    box(ax, x, Y[row or k], w, 0.78 if "\n" in text and text.count("\n") < 2 else 0.95, text, dashed=dashed, fill=fill)


# D1: lỗi
box(ax, RX, Y["d1"], RW, 0.78, "Báo lỗi (HTTP 422),\nkhông tạo dữ liệu", fill=GRAY)
arrow(ax, [(R, Y["d1"]), (RX - RW / 2, Y["d1"])]); label(ax, R + 0.5, Y["d1"] + 0.22, "Không", bg=False)
label(ax, MX + 0.35, bot("d1") - GAP / 2, "Có", bg=False, ha="left")
arrow(ax, [(RX, Y["d1"] + 0.39), (RX, Y["upload"]), (R, Y["upload"])])
# D2: ánh xạ
box(ax, RX, Y["d2"], RW, 0.78, "Ánh xạ cột: người dùng nhập bộ cột chuẩn,\nxác nhận tạo bước rename_column", dashed=True, fill="white")
arrow(ax, [(R, Y["d2"]), (RX - RW / 2, Y["d2"])]); label(ax, R + 0.5, Y["d2"] + 0.22, "Có", bg=False)
label(ax, MX + 0.35, bot("d2") - GAP / 2, "Không / bỏ qua", bg=False, ha="left")
arrow(ax, [(RX, Y["d2"] - 0.39), (RX, Y["gen"]), (R, Y["gen"])])
# D3: AI
box(ax, RX, Y["d3"], RW, 0.78, "Gọi AI (dữ liệu đã che thông tin cá nhân),\nnhận quy tắc JSON", dashed=True, fill="white")
arrow(ax, [(R, Y["d3"]), (RX - RW / 2, Y["d3"])]); label(ax, R + 0.5, Y["d3"] + 0.22, "Có", bg=False)
label(ax, MX + 0.35, bot("d3") - GAP / 2, "Không: chỉ gợi ý quy tắc", bg=False, ha="left")
diamond(ax, RX, Y["merge"], RW, 0.94, "AI trả lời hợp lệ?\n(qua Validator)")
arrow(ax, [(RX, bot("d3") + 0.0 - 0.0 + (-0.0)), (RX, top("merge"))]) if False else None
arrow(ax, [(RX, Y["d3"] - 0.37), (RX, Y["merge"] + 0.47)])
arrow(ax, [(RX - RW / 2, Y["merge"]), (R, Y["merge"])]); label(ax, (R + RX - RW / 2) / 2, Y["merge"] + 0.22, "Có", bg=False)
arrow(ax, [(RX, Y["merge"] - 0.47), (RX, Y["merge"] - 0.6), (R - 0.9, Y["merge"] - 0.6), (R - 0.9, bot("merge"))])
label(ax, RX + 0.15, Y["merge"] - 0.6, "Không: dùng quy tắc", bg=False, ha="left")
# D5: từ chối
box(ax, RX, Y["d5"] - 0.08, RW, 0.6, "Từ chối: loại khỏi hàng đợi", fill=GRAY)
arrow(ax, [(R, Y["d5"]), (RX - RW / 2, Y["d5"])]); label(ax, R + 0.5, Y["d5"] + 0.22, "Không", bg=False)
label(ax, MX + 0.35, bot("d5") - GAP / 2, "Có", bg=False, ha="left")
# D6: sửa hàng đợi
arrow(ax, [(R, Y["d6"]), (R + 0.8, Y["d6"]), (R + 0.8, Y["queue"]), (R, Y["queue"])])
label(ax, R + 0.9, Y["d6"] + 0.25, "Không: sửa\nhàng đợi", bg=False, ha="left")
label(ax, MX + 0.35, bot("d6") - GAP / 2, "Có", bg=False, ha="left")
# D7: lỗi
box(ax, RX, Y["d7"], RW, 0.78, "Báo lỗi (HTTP 422),\nkhông tạo phiên bản", fill=GRAY)
arrow(ax, [(R, Y["d7"]), (RX - RW / 2, Y["d7"])]); label(ax, R + 0.5, Y["d7"] + 0.22, "Không", bg=False)
label(ax, MX + 0.35, bot("d7") - GAP / 2, "Có", bg=False, ha="left")
arrow(ax, [(RX + RW / 2, Y["d7"]), (15.75, Y["d7"]), (15.75, Y["queue"] + 0.15), (R + 0.8, Y["queue"] + 0.15)])
# D8: ba hướng
box(ax, RX, Y["d8"], RW, 0.95, "Lịch sử phiên bản: hoàn tác / làm lại /\nkhôi phục (đổi phiên bản hiện tại)")
arrow(ax, [(R, Y["d8"]), (RX - RW / 2, Y["d8"])]); label(ax, R + 0.5, Y["d8"] + 0.22, "Xem lịch sử", bg=False)
label(ax, MX + 0.35, bot("d8") - GAP / 2, "Xuất dữ liệu", bg=False, ha="left")
arrow(ax, [(RX + RW / 2, Y["d8"]), (16.0, Y["d8"]), (16.0, Y["prof"]), (R, Y["prof"])])
arrow(ax, [(L, Y["d8"]), (0.85, Y["d8"]), (0.85, Y["prof"]), (L, Y["prof"])])
ax.text(0.5, (Y["d8"] + Y["prof"]) / 2, "Làm sạch tiếp: phân tích lại phiên bản mới", rotation=90, ha="center", va="center", fontsize=8)

# --- dấu ghi nhật ký ---
DARK = "#1F3864"
def mark(x, y):
    ax.add_patch(Circle((x, y), 0.11, fc=DARK, ec=DARK, zorder=7))
for k in ("read", "merge", "newv", "export"):
    mark(R - 0.15, top(k) - 0.15)
mark(MX + 2.0, Y["d5"] + 0.1)
mark(RX + RW / 2 - 0.15, top("d8") + 0.0 - 0.0 + 0.0) if False else mark(RX + RW / 2 - 0.15, Y["d8"] + 0.475 - 0.15)

# chú giải
ly = 0.55
mark(0.9, ly)
ax.text(1.15, ly, "Bước ghi nhật ký hoạt động (audit log)", va="center", fontsize=8)
box(ax, 9.3, ly, 0.9, 0.5, "", dashed=True, fill="white")
ax.text(9.95, ly, "Tùy chọn / thành phần ngoài", va="center", fontsize=8)
save(fig, "hinh_3_3_luong_xu_ly.png")
