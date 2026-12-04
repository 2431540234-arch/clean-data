# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC11: Xem nhật ký hoạt động."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Nhật ký" + NL + "hoạt động"),
    ("api", "control", "API audit"),
    ("db", "entity", "CSDL"),
])
q.on("u")
q.msg("u", "ui", "1: mở trang Nhật ký hoạt động")
q.on("ui")
q.msg("ui", "api", "1.1: lấy nhật ký (GET /audit/me)")
q.on("api")
q.msg("api", "db", "1.1.1: đọc tối đa 1000 dòng nhật ký" + NL + "của người dùng, mới nhất trước")
q.on("db")
q.msg("api", "ui", "1.1.2: trả danh sách", ret=True)
q.frame("alt", "[không có bản ghi]")
q.msg("ui", "u", "1.2: hiển thị chưa có hoạt động nào", ret=True)
q.other("[có bản ghi]")
q.msg("ui", "u", "1.3: hiển thị danh sách nhật ký", ret=True)
q.msg("u", "ui", "2: chọn Từ ngày, Đến ngày, loại hành động")
q.selfmsg("ui", "2.1: lọc danh sách ở giao diện")
q.frame("alt", "[không có bản ghi khớp]")
q.msg("ui", "u", "2.2: hiển thị Không có bản ghi nào khớp", ret=True)
q.other("[có bản ghi khớp]")
q.msg("ui", "u", "2.3: hiển thị danh sách đã lọc", ret=True)
q.msg("u", "ui", "3: chọn một dòng xem chi tiết")
q.frame("alt", "[không có dữ liệu chi tiết]")
q.msg("ui", "u", "3.1: hiển thị Bản ghi này không có" + NL + "dữ liệu chi tiết", ret=True)
q.other("[có dữ liệu chi tiết]")
q.msg("ui", "u", "3.2: hiển thị giá trị trước và sau", ret=True)
q.endframe()
q.endframe()
q.endframe()
q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc11_xem_nhat_ky.png")
