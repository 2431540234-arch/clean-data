# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC12 (phần 2): khóa / mở khóa tài khoản."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Quản trị viên"),
    ("ui", "boundary", "trang Quản trị" + NL + "người dùng"),
    ("api", "control", "API admin"),
    ("db", "entity", "CSDL"),
])
q.on("u"); q.on("ui"); q.on("api"); q.on("db")
q.msg("u", "ui", "3: chọn một người dùng, nhấn Khóa / Mở khóa")
q.frame("alt", "[tài khoản của chính mình]")
q.msg("ui", "u", "3.1: chặn: không thể tự khóa hay hạ quyền", ret=True)
q.other("[tài khoản khác]")
q.msg("ui", "u", "3.2: hộp thoại xác nhận", ret=True)
q.frame("opt", "[chọn Xác nhận]")
q.msg("u", "ui", "3.3: nhấn Xác nhận")
q.msg("ui", "api", "3.4: khóa / mở khóa" + NL + "(PATCH /admin/users/{id})")
q.msg("api", "db", "3.4.1: tìm người dùng (khóa dòng)")
q.frame("alt", "[không có người dùng / là admin cuối khi khóa]")
q.msg("api", "ui", "3.4.2: trả lỗi 404 / 409", ret=True)
q.msg("ui", "u", "3.4.2.1: hiển thị lỗi", ret=True)
q.other("[hợp lệ]")
q.msg("api", "db", "3.4.3: đặt is_active, ghi nhật ký" + NL + "user.lock / user.unlock")
q.msg("api", "ui", "3.4.4: trả người dùng đã cập nhật", ret=True)
q.msg("ui", "u", "3.5: thông báo Đã khóa / mở khóa", ret=True)
q.endframe()
q.endframe()
q.endframe()
q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc12_quan_ly_nguoi_dung_phan2.png")
