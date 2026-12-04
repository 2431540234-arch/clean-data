# -*- coding: utf-8 -*-
"""Biểu đồ hoạt động - UC6: Nhận và duyệt gợi ý làm sạch (quy tắc, AI)."""
from uml_draw import Activity

NL = chr(10)
a = Activity([("Người dùng", 4.6, 1), ("Hệ thống", 11.4, 2)], pitch=1.3)
UW = 3.6
a.node("s", "start", 0, 0)
a.node("u1", "act", 0, 1, "Mở trang" + NL + "Làm sạch dữ liệu", w=UW)
a.node("h1", "act", 1, 1, "Tải gợi ý: GET" + NL + "/suggestions/by-version/{id}", col=0, w=4.6)
a.node("d1", "dec", 1, 2, "Đã có gợi ý?", col=0, w=3.6)
a.node("u2", "act", 0, 3, "Nhấn Sinh gợi ý", w=UW)
a.node("h2", "act", 1, 3, "POST /suggestions/generate: kiểm tra" + NL + "quyền, chạy phân tích nếu chưa có", col=0, w=5.4)
a.node("h3", "act", 1, 4, "Sinh gợi ý theo quy tắc" + NL + "(luôn chạy)", col=0, w=4.4)
a.node("d2", "dec", 1, 5, "Có khóa API AI?", col=0, w=3.8)
a.node("ai", "act", 1, 5, "Gọi AI (đã che dữ liệu cá nhân)," + NL + "ghi ai_requests", col=1, w=4.6)
a.node("d3", "dec", 1, 6, "AI trả lời?", col=1, w=3.2)
a.node("va", "act", 1, 7, "Validator: loại gợi ý" + NL + "không hợp lệ / không chạy được", col=1, w=4.6)
a.node("h4", "act", 1, 8, "Gộp gợi ý, thay gợi ý cũ, lưu" + NL + "(chờ duyệt), ghi suggestion.generate", col=0, w=5.4)
a.node("d4", "dec", 1, 9, "Có gợi ý?", col=0, w=3.4)
a.node("x4", "act", 1, 9, "Hiển thị: Dữ liệu" + NL + "đã sạch", col=1, w=4.4)
a.node("h5", "act", 1, 10, "Hiển thị gợi ý và thông báo AI" + NL + "(AI chưa bật / AI không phản hồi)", col=0, w=5.4)
a.node("u3", "act", 0, 11, "Chấp nhận hoặc" + NL + "Từ chối gợi ý", w=UW)
a.node("d5", "dec", 1, 11, "Gợi ý tồn tại," + NL + "có quyền?", col=0, w=3.9)
a.node("x5", "act", 1, 11, "Báo lỗi 404 / 403", col=1, w=4.4)
a.node("h6", "act", 1, 12, "Cập nhật trạng thái, ghi nhật ký" + NL + "suggestion.accept / suggestion.reject", col=0, w=5.4)
a.node("h7", "act", 1, 13, "Gợi ý được chấp nhận vào" + NL + "hàng đợi áp dụng", col=0, w=4.6)
a.node("e", "end", 0, 14)
a.edge("s", "u1"); a.edge("u1", "h1", "R", "L"); a.edge("h1", "d1")
tc = 10.45
a.edge("d1", "h5", "R", "R", label="có", lpos=(a.anchor("d1", "R")[0] + 0.1, a.pos("d1")[1] - 0.2, "left"),
       via=[(tc, a.pos("d1")[1]), (tc, a.pos("h5")[1])])
a.edge("d1", "u2", "L", "T", label="không")
a.edge("u2", "h2", "R", "L"); a.edge("h2", "h3"); a.edge("h3", "d2")
a.edge("d2", "ai", "R", "L", label="có")
a.edge("ai", "d3"); a.edge("d3", "va", "B", "T", label="có")
a.edge("d2", "h4", "B", "T", label="không")
tx = a.anchor("va", "R")[0] + 0.3
a.edge("d3", "h4", "R", "R", label="không", lpos=(a.anchor("d3", "R")[0] + 0.1, a.pos("d3")[1] - 0.2, "left"),
       via=[(tx, a.pos("d3")[1]), (tx, a.pos("h4")[1])])
a.edge("va", "h4", "B", "R", via=[(a.anchor("va", "B")[0], a.pos("h4")[1])])
a.edge("h4", "d4"); a.edge("d4", "x4", "R", "L", label="không"); a.edge("d4", "h5", "B", "T", label="có")
a.edge("h5", "u3", "L", "T")
a.edge("u3", "d5", "R", "L")
a.edge("d5", "x5", "R", "L", label="không"); a.edge("d5", "h6", "B", "T", label="có")
a.edge("h6", "h7"); a.edge("h7", "e", "L", "R")
a.draw("hd_uc06_goi_y_lam_sach.png")
