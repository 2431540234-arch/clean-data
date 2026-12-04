# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC5 (phần 1): gợi ý ánh xạ cột. Phần 2: chỉnh, kiểm tra trùng tên và xác nhận."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Mapping cột"),
    ("api", "control", "API mapping"),
    ("ai", "entity", "AI Provider" + NL + "(hệ thống ngoài)"),
    ("db", "entity", "CSDL"),
])
q.on("u")
q.msg("u", "ui", "1: nhập bộ cột chuẩn, nhấn Gợi ý mapping")
q.on("ui")
q.msg("ui", "api", "1.1: gợi ý (POST /mapping/{id}/suggest)")
q.on("api")
q.msg("api", "db", "1.1.1: tìm phiên bản, kiểm tra quyền")
q.on("db")
q.frame("alt", "[không có phiên bản / không có quyền]")
q.msg("api", "ui", "1.1.2: trả lỗi 404 / 403", ret=True)
q.msg("ui", "u", "1.1.2.1: hiển thị lỗi", ret=True)
q.other("[có quyền]")
q.selfmsg("api", "1.1.3: kiểm tra danh sách cột chuẩn")
q.frame("alt", "[tên trống / quá 500 tên / quá 255 ký tự]")
q.msg("api", "ui", "1.1.4: trả lỗi 422", ret=True)
q.msg("ui", "u", "1.1.4.1: hiển thị lỗi", ret=True)
q.other("[hợp lệ]")
q.selfmsg("api", "1.1.5: khớp từ điển đồng nghĩa" + NL + "và so khớp gần đúng")
q.frame("opt", "[còn cột chưa khớp và còn cột chuẩn trống]")
q.frame("alt", "[có khóa API AI]")
q.msg("api", "ai", "1.1.6: hỏi AI (chỉ gửi tên cột)")
q.on("ai")
q.msg("ai", "api", "1.1.7: ánh xạ đề xuất (hoặc lỗi)", ret=True)
q.msg("api", "db", "1.1.8: ghi ai_requests")
q.selfmsg("api", "1.1.9: lọc kết quả AI (AI lỗi: giữ quy tắc)")
q.other("[không có khóa]")
q.selfmsg("api", "1.1.10: dùng kết quả quy tắc")
q.endframe()
q.endframe()
q.msg("api", "ui", "1.1.11: trả ánh xạ cột nguồn - cột chuẩn", ret=True)
q.msg("ui", "u", "1.1.12: hiển thị bảng gợi ý (N khớp, M cần xem lại)", ret=True)
q.endframe()
q.endframe()
q.off("ai"); q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc05_anh_xa_cot.png")
