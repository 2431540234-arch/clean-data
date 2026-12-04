# -*- coding: utf-8 -*-
"""Biểu đồ hoạt động - UC10: Xuất dữ liệu CSV/Excel."""
from uml_draw import Activity

NL = chr(10)
a = Activity([("Người dùng", 4.6, 1), ("Hệ thống", 11.4, 2)], pitch=1.3)
UW = 3.6
a.node("s", "start", 0, 0)
a.node("u1", "act", 0, 1, "Mở trang Xuất dữ liệu," + NL + "chọn phiên bản xuất", w=UW)
a.node("h1", "act", 1, 1, "Hiển thị điểm chất lượng, thẻ CSV" + NL + "và thẻ Excel, lịch sử xuất", col=0, w=5.4)
a.node("dU", "dec", 0, 2, "Chọn định dạng", w=3.7)
# CSV
a.node("u2", "act", 0, 3, "Nhấn Tạo tệp CSV", w=UW)
a.node("d1", "dec", 1, 3, "Phiên bản tồn tại," + NL + "có quyền?", col=0, w=3.9)
a.node("x1", "act", 1, 3, "Báo lỗi 404 / 403", col=1, w=4.4)
a.node("h2", "act", 1, 4, "GET /export/{id}/csv: đọc Parquet," + NL + "vô hiệu công thức, tạo CSV UTF-8-BOM," + NL + "lưu exports, ghi dataset.export", col=0, w=5.5)
a.node("h3", "act", 1, 5, "Hiển thị nút Tải xuống (kích thước)", col=0, w=5.2)
a.node("u3", "act", 0, 5, "Nhấn Tải xuống", w=UW)
a.node("e1", "end", 1, 6, col=0)
# Excel
a.node("u4", "act", 0, 7, "Nhấn Tạo tệp Excel", w=UW)
a.node("d2", "dec", 1, 7, "Số dòng ≤ 1.048.575?", col=0, w=4.4)
a.node("x2", "act", 1, 7, "Giao diện báo vượt giới hạn," + NL + "khóa nút, gợi ý xuất CSV", col=1, w=4.6)
a.node("d3", "dec", 1, 8, "Phiên bản tồn tại," + NL + "có quyền?", col=0, w=3.9)
a.node("x3", "act", 1, 8, "Báo lỗi 404 / 403", col=1, w=4.4)
a.node("h4", "act", 1, 9, "GET /export/{id}/excel: lấy điểm chất lượng," + NL + "danh sách lỗi; tạo 3 sheet (Dữ liệu, Báo" + NL + "cáo chất lượng, Lỗi đã phát hiện)", col=0, w=5.6)
a.node("h5", "act", 1, 10, "Lưu exports, ghi dataset.export;" + NL + "hiển thị nút Tải xuống", col=0, w=5.2)
a.node("u5", "act", 0, 10, "Nhấn Tải xuống", w=UW)
a.node("e2", "end", 1, 11, col=0)
a.edge("s", "u1"); a.edge("u1", "h1", "R", "L"); a.edge("h1", "dU", "B", "R")
bx = 0.25
a.edge("dU", "u2", "B", "T", label="CSV", lpos=(2.15, a.pos("dU")[1] + 0.75, "right"))
a.edge("dU", "u4", "L", "L", label="Excel", lpos=(0.35, a.pos("u4")[1] - 0.45, "left"), via=[(bx, a.pos("dU")[1]), (bx, a.pos("u4")[1])])
a.edge("u2", "d1", "R", "L"); a.edge("d1", "x1", "R", "L", label="không"); a.edge("d1", "h2", "B", "T", label="có")
a.edge("h2", "h3"); a.edge("h3", "u3", "L", "R"); a.edge("u3", "e1", "B", "L", via=[(a.pos("u3")[0], a.pos("e1")[1])])
a.edge("u4", "d2", "R", "L"); a.edge("d2", "x2", "R", "L", label="không"); a.edge("d2", "d3", "B", "T", label="có")
a.edge("d3", "x3", "R", "L", label="không"); a.edge("d3", "h4", "B", "T", label="có")
a.edge("h4", "h5"); a.edge("h5", "u5", "L", "R"); a.edge("u5", "e2", "B", "L", via=[(a.pos("u5")[0], a.pos("e2")[1])])
a.loop_top(["x1"], "u2")
a.draw("hd_uc10_xuat_du_lieu.png")
