# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC6 (phần 3): chấp nhận, từ chối gợi ý."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Làm sạch" + NL + "dữ liệu"),
    ("api", "control", "API suggestions"),
    ("db", "entity", "CSDL"),
])
q.on("u"); q.on("ui")
q.msg("u", "ui", "3: nhấn Chấp nhận hoặc Từ chối một gợi ý")
q.frame("loop", "[Chấp nhận tất cả chưa duyệt: lặp từng gợi ý]")
q.msg("ui", "api", "3.1: quyết định" + NL + "(POST /suggestions/{id}/decision)")
q.on("api")
q.msg("api", "db", "3.1.1: tìm gợi ý, kiểm tra quyền")
q.on("db")
q.frame("alt", "[không có gợi ý / không có quyền]")
q.msg("api", "ui", "3.1.2: trả lỗi 404 / 403", ret=True)
q.msg("ui", "u", "3.1.2.1: hiển thị lỗi", ret=True)
q.other("[có quyền]")
q.msg("api", "db", "3.1.3: cập nhật trạng thái, ghi nhật ký" + NL + "suggestion.accept / suggestion.reject")
q.msg("api", "ui", "3.1.4: trả gợi ý đã cập nhật", ret=True)
q.endframe()
q.endframe()
q.msg("ui", "u", "3.2: hiển thị trạng thái; gợi ý được chấp nhận" + NL + "tự vào hàng đợi áp dụng", ret=True)
q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc06_goi_y_lam_sach_phan3.png")
