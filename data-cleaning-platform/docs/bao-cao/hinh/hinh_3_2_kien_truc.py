# -*- coding: utf-8 -*-
"""Hình 3.2 - Sơ đồ kiến trúc tổng thể. Chạy: python hinh_3_2_kien_truc.py -> hinh_3_2_kien_truc.png"""
from hinh_style import *  # noqa

fig, ax = canvas(16.2, 15.4)
frame(ax, 2.75, 2.5, 13.35, 9.7, "Docker Compose")

box(ax, 1.0, 7.2, 2.0, 1.3, "Người dùng\n(trình duyệt)", fill="white")

# Container frontend
box(ax, 4.5, 7.2, 2.9, 6.2, "", fill="white", rounded=0.1)
ax.text(4.5, 9.95, "Container frontend", ha="center", fontsize=8, fontweight="bold")
box(ax, 4.5, 8.7, 2.5, 1.1, "Streamlit :8501\n14 trang")
box(ax, 4.5, 7.2, 2.5, 1.1, "api_client.py\nhttpx + JWT")
box(ax, 4.5, 5.7, 2.5, 1.1, "Giao diện sáng,\ntiếng Việt")

# Container backend
BX, BW = 9.5, 5.0
box(ax, BX, 7.2, BW, 8.6, "", fill="white", rounded=0.1)
ax.text(BX, 10.95, "Container backend\n(FastAPI :8000)", ha="center", va="center", fontsize=8, fontweight="bold")
LW_ = 4.4
box(ax, BX, 9.55, LW_, 0.95, "api/v1\n13 router REST")
box(ax, BX, 7.75, LW_, 1.75, "services\ningestion · profiling\ndetectors · rules · ai\nversioning · quality · storage")
box(ax, BX, 5.95, LW_, 0.95, "repositories\ntruy vấn cơ sở dữ liệu")
box(ax, BX, 4.55, LW_, 0.95, "models\n16 model SQLAlchemy")
box(ax, BX, 3.3, LW_, 0.7, "core: cấu hình · JWT · quyền")
for ya, yb in ((9.07, 8.63), (6.87, 6.43), (5.47, 5.03)):
    arrow(ax, [(BX, ya), (BX, yb)])

# Cột phải
box(ax, 14.5, 9.4, 3.1, 2.1, "Kho lưu tệp\n(thư mục local)\nvolume dcp_storage:\ntệp gốc + Parquet\ntừng phiên bản")
box(ax, 14.5, 5.6, 3.1, 2.1, "PostgreSQL 16\nvolume\ndcp_postgres_data:\nsiêu dữ liệu")

arrow(ax, [(2.0, 7.2), (3.05, 7.2)], both=True)
label(ax, 2.37, 6.85, "HTTP", fs=7.5, bg=False)
arrow(ax, [(5.95, 7.2), (7.0, 7.2)], both=True)
label(ax, 6.47, 7.85, "REST\nAPI\n/api/v1", fs=8, bg=False)
arrow(ax, [(11.7, 5.95), (12.95, 5.95)], both=True)
label(ax, 12.32, 6.25, "SQL", fs=8, bg=False)
arrow(ax, [(11.7, 7.75), (12.4, 7.75), (12.4, 9.0), (12.95, 9.0)])
label(ax, 12.45, 7.45, "tệp", fs=8, bg=False)

# Thành phần tùy chọn bên ngoài khung (nét đứt)
box(ax, BX, 14.6, 5.4, 1.0, "AI Provider (Anthropic/OpenAI)\ntùy chọn", dashed=True, fill="white")
arrow(ax, [(BX, 11.5), (BX, 14.1)], dashed=True)
ax.text(BX + 0.25, 13.25, "gửi tóm tắt đã che dữ liệu,\nnhận về quy tắc JSON", ha="left", va="center", fontsize=8)
box(ax, BX, 1.1, 5.8, 1.0, "Dịch vụ lưu trữ tương thích S3\ntùy chọn (khi đặt STORAGE_ENDPOINT)", dashed=True, fill="white")
arrow(ax, [(BX, 2.9), (BX, 1.6)], dashed=True)
ax.text(BX + 0.25, 2.2, "thay cho thư mục local", ha="left", va="center", fontsize=8)
save(fig, "hinh_3_2_kien_truc.png")
