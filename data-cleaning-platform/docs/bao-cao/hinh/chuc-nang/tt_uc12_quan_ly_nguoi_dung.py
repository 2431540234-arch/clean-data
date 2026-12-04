# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC12 (phần 1): xem danh sách và lọc. Phần 2: khóa / mở khóa; phần 3: đổi quyền; phần 4: đặt lại mật khẩu."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Quản trị viên"),
    ("ui", "boundary", "trang Quản trị" + NL + "người dùng"),
    ("api", "control", "API admin"),
    ("db", "entity", "CSDL"),
])
q.on("u")
q.msg("u", "ui", "1: mở trang Quản trị người dùng")
q.on("ui")
q.msg("ui", "api", "1.1: lấy danh sách (GET /admin/users)")
q.on("api")
q.selfmsg("api", "1.1.1: kiểm tra token và quyền quản trị")
q.frame("alt", "[không phải quản trị viên]")
q.msg("api", "ui", "1.1.2: trả lỗi 403", ret=True)
q.msg("ui", "u", "1.1.2.1: hiển thị lỗi", ret=True)
q.other("[là quản trị viên]")
q.on("db")
q.msg("api", "db", "1.1.3: đọc tất cả người dùng")
q.msg("api", "ui", "1.1.4: trả danh sách", ret=True)
q.msg("ui", "u", "1.2: hiển thị danh sách, thống kê", ret=True)
q.endframe()
q.msg("u", "ui", "2: tìm theo tên / email, lọc quyền, trạng thái")
q.selfmsg("ui", "2.1: lọc danh sách ở giao diện")
q.msg("ui", "u", "2.2: hiển thị danh sách đã lọc", ret=True)
q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc12_quan_ly_nguoi_dung.png")
