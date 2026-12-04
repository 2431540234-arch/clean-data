# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC12 (phần 3): đổi quyền người dùng."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Quản trị viên"),
    ("ui", "boundary", "trang Quản trị" + NL + "người dùng"),
    ("api", "control", "API admin"),
    ("db", "entity", "CSDL"),
])
q.on("u"); q.on("ui")
q.msg("u", "ui", "4: chọn quyền admin / user, nhấn Đổi quyền")
q.msg("ui", "u", "4.1: hộp thoại xác nhận", ret=True)
q.msg("u", "ui", "4.2: nhấn Xác nhận")
q.msg("ui", "api", "4.3: đổi quyền (PATCH /admin/users/{id})")
q.on("api")
q.msg("api", "db", "4.3.1: kiểm tra quyền quản trị," + NL + "tìm người dùng (khóa dòng)")
q.on("db")
q.frame("alt", "[403 / 404 / quyền sai / hạ admin cuối cùng]")
q.msg("api", "ui", "4.3.2: trả lỗi 403 / 404 / 422 / 409", ret=True)
q.msg("ui", "u", "4.3.2.1: hiển thị lỗi", ret=True)
q.other("[hợp lệ]")
q.msg("api", "db", "4.3.3: đổi quyền, ghi nhật ký" + NL + "user.change_role")
q.msg("api", "ui", "4.3.4: trả người dùng đã cập nhật", ret=True)
q.msg("ui", "u", "4.4: thông báo Đã đổi quyền", ret=True)
q.endframe()
q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc12_quan_ly_nguoi_dung_phan3.png")
