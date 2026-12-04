# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC13 (phần 1): xem thống kê hệ thống. Phần 2: xem nhật ký toàn hệ thống."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Quản trị viên"),
    ("ui", "boundary", "trang Thống kê" + NL + "hệ thống"),
    ("api", "control", "API admin"),
    ("db", "entity", "CSDL"),
])
q.on("u")
q.msg("u", "ui", "1: mở trang Thống kê hệ thống")
q.on("ui")
q.msg("ui", "api", "1.1: lấy thống kê (GET /admin/stats)")
q.on("api")
q.selfmsg("api", "1.1.1: kiểm tra token và quyền quản trị")
q.frame("alt", "[không phải quản trị viên]")
q.msg("api", "ui", "1.1.2: trả lỗi 403", ret=True)
q.msg("ui", "u", "1.1.2.1: hiển thị lỗi", ret=True)
q.other("[là quản trị viên]")
q.on("db")
q.msg("api", "db", "1.1.3: đếm người dùng, quản trị viên," + NL + "tài khoản hoạt động, dự án, dataset," + NL + "lượt gọi AI; điểm chất lượng TB")
q.msg("db", "api", "1.1.4: các số liệu", ret=True)
q.msg("api", "ui", "1.1.5: trả thống kê", ret=True)
q.msg("ui", "u", "1.2: hiển thị thẻ số liệu, biểu đồ tròn," + NL + "đồng hồ điểm chất lượng", ret=True)
q.endframe()
q.msg("u", "ui", "2: nhấn Làm mới")
q.msg("ui", "api", "2.1: tải lại (GET /admin/stats)")
q.msg("api", "ui", "2.2: trả thống kê mới", ret=True)
q.msg("ui", "u", "2.3: hiển thị số liệu mới", ret=True)
q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc13_thong_ke_nhat_ky.png")
