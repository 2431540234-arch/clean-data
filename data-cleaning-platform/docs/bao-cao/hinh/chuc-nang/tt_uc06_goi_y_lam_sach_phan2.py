# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC6 (phần 2): nhánh AI (có khóa / không có khóa / AI lỗi), lưu và hiển thị gợi ý."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Làm sạch" + NL + "dữ liệu"),
    ("api", "control", "API suggestions"),
    ("ai", "entity", "AI Provider" + NL + "(hệ thống ngoài)"),
    ("db", "entity", "CSDL"),
])
q.on("u"); q.on("ui"); q.on("api"); q.on("db")
q.frame("alt", "[có khóa API AI]")
q.selfmsg("api", "2.1.5: che dữ liệu cá nhân," + NL + "tóm tắt cột và lỗi")
q.msg("api", "ai", "2.1.6: hỏi AI (đề xuất quy tắc JSON)")
q.on("ai")
q.msg("ai", "api", "2.1.7: trả lời (hoặc lỗi / hết giờ)", ret=True)
q.msg("api", "db", "2.1.8: ghi ai_requests (chỉ số liệu)")
q.frame("alt", "[AI lỗi hoặc hết giờ]")
q.selfmsg("api", "2.1.9: dùng gợi ý theo quy tắc" + NL + "(X-AI-Status: fallback)")
q.other("[AI trả lời]")
q.selfmsg("api", "2.1.10: Validator loại gợi ý không hợp lệ" + NL + "hoặc không chạy được (X-AI-Status: used)")
q.endframe()
q.other("[không có khóa API AI]")
q.selfmsg("api", "2.1.11: chỉ dùng gợi ý theo quy tắc" + NL + "(X-AI-Status: disabled)")
q.endframe()
q.msg("api", "db", "2.1.12: thay gợi ý cũ, lưu gợi ý mới (chờ duyệt)," + NL + "ghi nhật ký suggestion.generate")
q.msg("api", "ui", "2.1.13: trả danh sách gợi ý + X-AI-Status", ret=True)
q.frame("alt", "[không có gợi ý]")
q.msg("ui", "u", "2.2: thông báo Dữ liệu đã sạch", ret=True)
q.other("[có gợi ý]")
q.msg("ui", "u", "2.3: hiển thị gợi ý, nhãn nguồn và" + NL + "thông báo AI chưa bật / không phản hồi", ret=True)
q.endframe()
q.off("ai"); q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc06_goi_y_lam_sach_phan2.png")
