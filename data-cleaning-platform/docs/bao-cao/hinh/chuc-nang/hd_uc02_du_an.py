# -*- coding: utf-8 -*-
"""Biểu đồ hoạt động - UC2: Tạo và quản lý dự án (xem danh sách, tạo, sửa, xóa)."""
from uml_draw import Activity

NL = chr(10)
a = Activity([("Người dùng", 4.6, 1), ("Hệ thống", 11.4, 2)], pitch=1.33)
UW = 3.6
a.node("s", "start", 0, 0)
a.node("u1", "act", 0, 1, "Mở trang Dự án", w=UW)
a.node("h1", "act", 1, 1, "Tải danh sách dự án (GET /projects):" + NL + "số dataset, điểm chất lượng TB", col=0, w=5.2)
a.node("dU", "dec", 0, 2, "Chọn thao tác", w=3.7)
# --- Tạo ---
a.node("u2", "act", 0, 3, "Nhấn Tạo dự án," + NL + "nhập tên", w=UW)
a.node("dc", "dec", 1, 3, "Tên hợp lệ?", col=0, w=3.4)
a.node("xc", "act", 1, 3, "Báo lỗi: nhập tên dự án," + NL + "tối đa 255 ký tự", col=1, w=4.4)
a.node("hc", "act", 1, 4, "POST /projects: tạo dự án," + NL + "ghi nhật ký project.create", col=0, w=5.0)
a.node("hc2", "act", 1, 5, "Thông báo Đã tạo dự án," + NL + "mở dự án vừa tạo", col=0, w=5.0)
a.node("e1", "end", 1, 5, col=1)
# --- Sửa ---
a.node("u3", "act", 0, 6, "Nhập tên mới," + NL + "nhấn Lưu tên", w=UW)
a.node("de", "dec", 1, 6, "Tên hợp lệ?", col=0, w=3.4)
a.node("xe", "act", 1, 6, "Báo lỗi: nhập tên dự án," + NL + "tối đa 255 ký tự", col=1, w=4.4)
a.node("dpe", "dec", 1, 7, "Dự án tồn tại," + NL + "có quyền?", col=0, w=3.8)
a.node("xpe", "act", 1, 7, "Báo lỗi 404 / 403", col=1, w=4.4)
a.node("he", "act", 1, 8, "PUT /projects/{id}: đổi tên," + NL + "ghi nhật ký project.update", col=0, w=5.0)
a.node("he2", "act", 1, 9, "Thông báo Đã đổi tên project", col=0, w=5.0)
a.node("e2", "end", 1, 9, col=1)
# --- Xóa ---
a.node("u4", "act", 0, 10, "Nhấn Xóa", w=UW)
a.node("hd1", "act", 1, 10, "Hiện hộp thoại" + NL + "Xóa dự án?", col=0, w=4.2)
a.node("dX", "dec", 0, 11, "Xác nhận xóa?", w=3.7)
a.node("e3", "end", 1, 11, col=1)
a.node("dpd", "dec", 1, 12, "Dự án tồn tại," + NL + "có quyền?", col=0, w=3.8)
a.node("xpd", "act", 1, 12, "Báo lỗi 404 / 403", col=1, w=4.4)
a.node("hd2", "act", 1, 13, "DELETE /projects/{id}: ghi project.delete," + NL + "xóa dự án, dataset, phiên bản, quy tắc," + NL + "dọn tệp lưu trữ", col=0, w=5.4)
a.node("hd3", "act", 1, 14, "Thông báo Đã xóa project", col=0, w=5.0)
a.node("e4", "end", 1, 14, col=1)

a.edge("s", "u1"); a.edge("u1", "h1", "R", "L"); a.edge("h1", "dU", "B", "R")
a.edge("dU", "u2", "B", "T", label="Tạo", lpos=(2.15, a.pos("dU")[1] + 0.75, "right"))
bx = 0.25
a.edge("dU", "u3", "L", "L", label="Sửa", lpos=(0.35, a.pos("u3")[1] - 0.45, "left"), via=[(bx, a.pos("dU")[1]), (bx, a.pos("u3")[1])])
a.edge("dU", "u4", "L", "L", label="Xóa", lpos=(0.35, a.pos("u4")[1] - 0.45, "left"), via=[(bx, a.pos("dU")[1]), (bx, a.pos("u4")[1])])
# Tạo
a.edge("u2", "dc", "R", "L")
a.edge("dc", "xc", "R", "L", label="không")
a.edge("dc", "hc", "B", "T", label="có")
a.edge("hc", "hc2"); a.edge("hc2", "e1", "R", "L")
a.loop_top(["xc"], "u2")
# Sửa
a.edge("u3", "de", "R", "L")
a.edge("de", "xe", "R", "L", label="không")
a.edge("de", "dpe", "B", "T", label="có")
a.edge("dpe", "xpe", "R", "L", label="không")
a.edge("dpe", "he", "B", "T", label="có")
a.edge("he", "he2"); a.edge("he2", "e2", "R", "L")
a.loop_top(["xe", "xpe"], "u3")
# Xóa
a.edge("u4", "hd1", "R", "L")
a.edge("hd1", "dX", "B", "T")
a.edge("dX", "e3", "R", "L", label="Hủy")
a.edge("dX", "dpd", "B", "L", label="Xóa", via=[(a.anchor("dX", "B")[0], a.pos("dpd")[1] - 0.0)]) if False else None
a.edge("dX", "dpd", "B", "L", label="Xóa", lpos=(2.45, a.pos("dX")[1] + 0.95, "left"))
a.edge("dpd", "xpd", "R", "L", label="không")
a.edge("dpd", "hd2", "B", "T", label="có")
a.edge("hd2", "hd3"); a.edge("hd3", "e4", "R", "L")
a.draw("hd_uc02_du_an.png")
