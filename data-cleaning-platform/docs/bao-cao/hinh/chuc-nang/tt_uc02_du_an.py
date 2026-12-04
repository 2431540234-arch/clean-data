# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC2 (phần 1): xem danh sách và tạo dự án. Phần 2: sửa; phần 3: xóa."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Dự án"),
    ("api", "control", "API projects"),
    ("db", "entity", "CSDL"),
])
q.on("u")
q.msg("u", "ui", "1: mở trang Dự án")
q.on("ui")
q.msg("ui", "api", "1.1: lấy danh sách (GET /projects)")
q.on("api")
q.msg("api", "db", "1.2: truy vấn dự án, số dataset," + NL + "điểm chất lượng TB")
q.on("db")
q.msg("db", "api", "1.3: danh sách", ret=True)
q.msg("api", "ui", "1.4: trả danh sách", ret=True)
q.msg("ui", "u", "1.5: hiển thị lưới dự án", ret=True)
q.msg("u", "ui", "2: nhấn Tạo dự án, nhập tên")
q.selfmsg("ui", "2.1: kiểm tra tên (không trống," + NL + "tối đa 255 ký tự)")
q.frame("alt", "[tên không hợp lệ]")
q.msg("ui", "u", "2.1.1: hiển thị lỗi", ret=True)
q.other("[tên hợp lệ]")
q.msg("ui", "api", "2.2: tạo dự án (POST /projects)")
q.msg("api", "db", "2.2.1: lưu dự án và ghi nhật ký" + NL + "project.create")
q.msg("api", "ui", "2.2.2: trả dự án mới", ret=True)
q.msg("ui", "u", "2.2.3: thông báo Đã tạo dự án," + NL + "mở dự án vừa tạo", ret=True)
q.endframe()
q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc02_du_an.png")
