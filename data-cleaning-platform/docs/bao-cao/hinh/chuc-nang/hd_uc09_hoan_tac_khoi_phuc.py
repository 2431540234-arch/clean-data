# -*- coding: utf-8 -*-
"""Biểu đồ hoạt động - UC9: Hoàn tác, làm lại, khôi phục phiên bản."""
from uml_draw import Activity

NL = chr(10)
a = Activity([("Người dùng", 4.6, 1), ("Hệ thống", 11.4, 2)], pitch=1.3)
UW = 3.6
a.node("s", "start", 0, 0)
a.node("u1", "act", 0, 1, "Mở trang" + NL + "Lịch sử phiên bản", w=UW)
a.node("h1", "act", 1, 1, "GET /datasets/{id}/versions: hiển thị" + NL + "dòng thời gian; khóa Hoàn tác / Làm lại" + NL + "khi không có phiên bản cha / con", col=0, w=5.5)
a.node("dU", "dec", 0, 2, "Chọn thao tác", w=3.7)
# Hoàn tác
a.node("u2", "act", 0, 3, "Nhấn Hoàn tác", w=UW)
a.node("d1", "dec", 1, 3, "Có quyền và có" + NL + "phiên bản cha?", col=0, w=4.2)
a.node("x1", "act", 1, 3, "Báo lỗi 404 / 403 / 422:" + NL + "Không còn phiên bản" + NL + "trước để hoàn tác", col=1, w=4.6)
a.node("h2", "act", 1, 4, "POST /versions/{id}/undo: khóa dataset," + NL + "đặt phiên bản cha làm hiện tại," + NL + "ghi version.undo", col=0, w=5.5)
a.node("h3", "act", 1, 5, "Thông báo Đã quay lại phiên bản n", col=0, w=5.0)
a.node("e1", "end", 1, 5, col=1)
# Làm lại
a.node("u3", "act", 0, 6, "Nhấn Làm lại", w=UW)
a.node("d2", "dec", 1, 6, "Có quyền và có" + NL + "phiên bản con?", col=0, w=4.2)
a.node("x2", "act", 1, 6, "Báo lỗi 404 / 403 / 422:" + NL + "Không có phiên bản nào" + NL + "để làm lại", col=1, w=4.6)
a.node("h4", "act", 1, 7, "POST /versions/{id}/redo: chọn phiên bản con" + NL + "có số lớn nhất, đặt làm hiện tại," + NL + "ghi version.redo", col=0, w=5.6)
a.node("h5", "act", 1, 8, "Thông báo Đã chuyển tới phiên bản n", col=0, w=5.0)
a.node("e2", "end", 1, 8, col=1)
# Khôi phục
a.node("u4", "act", 0, 9, "Nhấn Khôi phục ở" + NL + "một phiên bản", w=UW)
a.node("d3", "dec", 1, 9, "Có quyền và phiên bản" + NL + "thuộc dataset?", col=0, w=4.6)
a.node("x3", "act", 1, 9, "Báo lỗi 404 / 403", col=1, w=4.4)
a.node("h6", "act", 1, 10, "POST /versions/{id}/restore/{vid}: đặt" + NL + "phiên bản đó làm hiện tại," + NL + "ghi version.restore", col=0, w=5.6)
a.node("h7", "act", 1, 11, "Thông báo Đã khôi phục phiên bản n", col=0, w=5.0)
a.node("e3", "end", 1, 11, col=1)
a.edge("s", "u1"); a.edge("u1", "h1", "R", "L"); a.edge("h1", "dU", "B", "R")
bx = 0.25
a.edge("dU", "u2", "B", "T", label="Hoàn tác", lpos=(2.15, a.pos("dU")[1] + 0.75, "right"))
a.edge("dU", "u3", "L", "L", label="Làm lại", lpos=(0.35, a.pos("u3")[1] - 0.45, "left"), via=[(bx, a.pos("dU")[1]), (bx, a.pos("u3")[1])])
a.edge("dU", "u4", "L", "L", label="Khôi phục", lpos=(0.35, a.pos("u4")[1] - 0.45, "left"), via=[(bx, a.pos("dU")[1]), (bx, a.pos("u4")[1])])
for u, d, x, h, h2, e in (("u2", "d1", "x1", "h2", "h3", "e1"), ("u3", "d2", "x2", "h4", "h5", "e2"), ("u4", "d3", "x3", "h6", "h7", "e3")):
    a.edge(u, d, "R", "L")
    a.edge(d, x, "R", "L", label="không"); a.edge(d, h, "B", "T", label="có")
    a.edge(h, h2); a.edge(h2, e, "R", "L")
a.draw("hd_uc09_hoan_tac_khoi_phuc.png")
