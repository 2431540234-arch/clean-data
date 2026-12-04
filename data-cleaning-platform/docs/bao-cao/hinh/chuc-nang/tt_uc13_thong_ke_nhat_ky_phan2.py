# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC13 (phần 2): xem nhật ký toàn hệ thống."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Quản trị viên"),
    ("ui", "boundary", "trang Nhật ký" + NL + "hoạt động"),
    ("api", "control", "API audit"),
    ("db", "entity", "CSDL"),
])
q.on("u")
q.msg("u", "ui", "3: mở trang Nhật ký hoạt động")
q.on("ui")
q.msg("u", "ui", "3.1: bật Xem toàn hệ thống")
q.msg("ui", "api", "3.2: lấy nhật ký (GET /audit/all)")
q.on("api")
q.selfmsg("api", "3.2.1: kiểm tra token và quyền quản trị")
q.frame("alt", "[không phải quản trị viên]")
q.msg("api", "ui", "3.2.2: trả lỗi 403", ret=True)
q.msg("ui", "u", "3.2.2.1: hiển thị lỗi", ret=True)
q.other("[là quản trị viên]")
q.on("db")
q.msg("api", "db", "3.2.3: đọc tối đa 1000 dòng nhật ký" + NL + "của mọi người dùng")
q.msg("api", "ui", "3.2.4: trả danh sách", ret=True)
q.msg("ui", "u", "3.3: hiển thị nhật ký toàn hệ thống", ret=True)
q.endframe()
q.frame("opt", "[lọc theo ngày, hành động; xem chi tiết]")
q.msg("u", "ui", "4: chọn bộ lọc hoặc một dòng")
q.msg("ui", "u", "4.1: hiển thị danh sách đã lọc /" + NL + "giá trị trước và sau (như UC11)", ret=True)
q.endframe()
q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc13_thong_ke_nhat_ky_phan2.png")
