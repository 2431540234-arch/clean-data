# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC7 (phần 1): xem thư viện, soạn và lưu quy tắc."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Thư viện" + NL + "quy tắc"),
    ("api", "control", "API rules"),
    ("db", "entity", "CSDL"),
])
q.on("u")
q.msg("u", "ui", "1: mở trang Thư viện quy tắc")
q.on("ui")
q.msg("ui", "api", "1.1: lấy quy tắc dự án" + NL + "(GET /rules/by-project/{id})")
q.on("api")
q.msg("api", "db", "1.1.1: kiểm tra quyền dự án," + NL + "đọc quy tắc của dự án")
q.on("db")
q.msg("api", "ui", "1.1.2: trả danh sách", ret=True)
q.msg("ui", "u", "1.2: hiển thị 13 quy tắc hệ thống" + NL + "và quy tắc của dự án", ret=True)
q.msg("u", "ui", "2: soạn quy tắc (bước, tên), nhấn Kiểm tra")
q.selfmsg("ui", "2.1: kiểm tra hợp lệ (có bước," + NL + "phép toán hỗ trợ, cột có thật, params)")
q.frame("alt", "[quy tắc không hợp lệ]")
q.msg("ui", "u", "2.1.1: hiển thị danh sách lỗi", ret=True)
q.other("[hợp lệ]")
q.msg("u", "ui", "3: nhấn Lưu quy tắc")
q.msg("ui", "api", "3.1: lưu (POST /rules/by-project/{id})")
q.msg("api", "db", "3.1.1: tìm dự án, kiểm tra quyền")
q.selfmsg("api", "3.1.2: kiểm tra tên không trống," + NL + "có bước, không quá số bước tối đa")
q.frame("alt", "[404 / 403 / 422]")
q.msg("api", "ui", "3.1.3: trả lỗi", ret=True)
q.msg("ui", "u", "3.1.3.1: hiển thị lỗi", ret=True)
q.other("[hợp lệ]")
q.msg("api", "db", "3.1.4: lưu quy tắc, ghi nhật ký" + NL + "rule.create")
q.msg("api", "ui", "3.1.5: trả quy tắc đã lưu", ret=True)
q.msg("ui", "u", "3.1.6: thông báo Đã lưu quy tắc mới", ret=True)
q.endframe()
q.endframe()
q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc07_thu_vien_quy_tac.png")
