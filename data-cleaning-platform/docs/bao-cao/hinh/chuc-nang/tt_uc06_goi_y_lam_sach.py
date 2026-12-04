# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC6 (phần 1): mở trang và bắt đầu sinh gợi ý. Phần 2: nhánh AI, lưu gợi ý; phần 3: duyệt gợi ý."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Làm sạch" + NL + "dữ liệu"),
    ("api", "control", "API suggestions"),
    ("db", "entity", "CSDL"),
])
q.on("u")
q.msg("u", "ui", "1: mở trang Làm sạch dữ liệu")
q.on("ui")
q.msg("ui", "api", "1.1: lấy gợi ý" + NL + "(GET /suggestions/by-version/{id})")
q.on("api")
q.msg("api", "db", "1.1.1: kiểm tra quyền, đọc gợi ý")
q.on("db")
q.msg("api", "ui", "1.1.2: trả gợi ý (và trạng thái AI)", ret=True)
q.frame("alt", "[chưa có gợi ý]")
q.msg("ui", "u", "1.2: hiển thị trạng thái rỗng, nút Sinh gợi ý", ret=True)
q.other("[đã có gợi ý]")
q.msg("ui", "u", "1.3: hiển thị danh sách gợi ý", ret=True)
q.endframe()
q.msg("u", "ui", "2: nhấn Sinh gợi ý")
q.msg("ui", "api", "2.1: sinh gợi ý" + NL + "(POST /suggestions/generate)")
q.msg("api", "db", "2.1.1: tìm phiên bản, kiểm tra quyền")
q.frame("alt", "[không có phiên bản / không có quyền]")
q.msg("api", "ui", "2.1.2: trả lỗi 404 / 403", ret=True)
q.msg("ui", "u", "2.1.2.1: hiển thị lỗi", ret=True)
q.other("[có quyền]")
q.selfmsg("api", "2.1.3: chạy phân tích nếu chưa có" + NL + "(xem UC4), đọc danh sách lỗi")
q.selfmsg("api", "2.1.4: sinh gợi ý theo quy tắc" + NL + "(luôn chạy, nguồn rule_engine)")
q.gap(0.3)
q.endframe()
q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc06_goi_y_lam_sach.png")
