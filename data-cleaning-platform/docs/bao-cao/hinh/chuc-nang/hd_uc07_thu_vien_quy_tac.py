# -*- coding: utf-8 -*-
"""Biểu đồ hoạt động - UC7 (phần 1): soạn và lưu quy tắc, nhập JSON, xuất JSON. Phần 2: xóa và dùng quy tắc."""
from uml_draw import Activity

NL = chr(10)
a = Activity([("Người dùng", 4.6, 1), ("Hệ thống", 11.4, 2)], pitch=1.3)
UW = 3.6
a.node("s", "start", 0, 0)
a.node("u1", "act", 0, 1, "Mở trang" + NL + "Thư viện quy tắc", w=UW)
a.node("h1", "act", 1, 1, "Hiển thị 13 quy tắc hệ thống và" + NL + "quy tắc dự án (GET /rules/by-project/{id})", col=0, w=5.5)
a.node("dU", "dec", 0, 2, "Chọn thao tác", w=3.7)
# Soạn và lưu
a.node("u2", "act", 0, 3, "Soạn quy tắc: thêm bước," + NL + "đặt tên, nhấn Kiểm tra", w=UW)
a.node("d1", "dec", 1, 3, "Quy tắc hợp lệ?", col=0, w=3.8)
a.node("x1", "act", 1, 3, "Hiển thị danh sách lỗi:" + NL + "thiếu bước, phép toán lạ," + NL + "cột không có, params sai", col=1, w=4.6)
a.node("u3", "act", 0, 4, "Nhấn Lưu quy tắc", w=UW)
a.node("d2", "dec", 1, 4, "Dự án có quyền, tên" + NL + "và số bước hợp lệ?", col=0, w=4.6)
a.node("x2", "act", 1, 4, "Báo lỗi 404 / 403 / 422", col=1, w=4.4)
a.node("h2", "act", 1, 5, "POST /rules/by-project/{id}: lưu" + NL + "quy tắc, ghi nhật ký rule.create", col=0, w=5.4)
a.node("h3", "act", 1, 6, "Thông báo Đã lưu quy tắc mới", col=0, w=4.8)
a.node("e1", "end", 1, 6, col=1)
# Nhập JSON
a.node("u4", "act", 0, 7, "Chọn tệp JSON", w=UW)
a.node("d3", "dec", 1, 7, "UTF-8 và đúng" + NL + "định dạng RuleSet?", col=0, w=4.4)
a.node("x3", "act", 1, 7, "Hiển thị lỗi", col=1, w=4.4)
a.node("h4", "act", 1, 8, "Nạp các bước vào trình soạn", col=0, w=4.8)
a.node("e2", "end", 1, 8, col=1)
# Xuất JSON
a.node("u5", "act", 0, 9, "Nhấn Tải xuống JSON", w=UW)
a.node("h5", "act", 1, 9, "Tạo tệp ruleset.json" + NL + "từ trình soạn", col=0, w=4.4)
a.node("e3", "end", 1, 9, col=1)
a.edge("s", "u1"); a.edge("u1", "h1", "R", "L"); a.edge("h1", "dU", "B", "R")
bx = 0.25
a.edge("dU", "u2", "B", "T", label="Soạn", lpos=(2.15, a.pos("dU")[1] + 0.75, "right"))
a.edge("dU", "u4", "L", "L", label="Nhập", lpos=(0.35, a.pos("u4")[1] - 0.45, "left"), via=[(bx, a.pos("dU")[1]), (bx, a.pos("u4")[1])])
a.edge("dU", "u5", "L", "L", label="Xuất", lpos=(0.35, a.pos("u5")[1] - 0.45, "left"), via=[(bx, a.pos("dU")[1]), (bx, a.pos("u5")[1])])
a.edge("u2", "d1", "R", "L")
a.edge("d1", "x1", "R", "L", label="không"); a.edge("d1", "u3", "L", "T", label="có")
a.edge("u3", "d2", "R", "L")
a.edge("d2", "x2", "R", "L", label="không"); a.edge("d2", "h2", "B", "T", label="có")
a.edge("h2", "h3"); a.edge("h3", "e1", "R", "L")
a.loop_top(["x1"], "u2")
a.edge("x2", "u3", "R", "T", via=[(a.anchor("x2", "R")[0] + 0.3, a.pos("x2")[1]), (a.anchor("x2", "R")[0] + 0.3, a.anchor("u3", "T")[1] - 0.3), (a.anchor("u3", "T")[0], a.anchor("u3", "T")[1] - 0.3)])
a.edge("u4", "d3", "R", "L")
a.edge("d3", "x3", "R", "L", label="không"); a.edge("d3", "h4", "B", "T", label="có")
a.edge("h4", "e2", "R", "L")
a.edge("u5", "h5", "R", "L"); a.edge("h5", "e3", "R", "L")
a.draw("hd_uc07_thu_vien_quy_tac.png")
