# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC2 (phần 2): sửa tên dự án."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Dự án"),
    ("api", "control", "API projects"),
    ("db", "entity", "CSDL"),
])
q.on("u"); q.on("ui")
q.msg("u", "ui", "3: nhập tên mới, nhấn Lưu tên")
q.selfmsg("ui", "3.1: kiểm tra tên (không trống," + NL + "tối đa 255 ký tự)")
q.frame("alt", "[tên không hợp lệ]")
q.msg("ui", "u", "3.1.1: hiển thị lỗi", ret=True)
q.other("[tên hợp lệ]")
q.msg("ui", "api", "3.2: đổi tên (PUT /projects/{id})")
q.on("api")
q.msg("api", "db", "3.2.1: tìm dự án, kiểm tra quyền")
q.on("db")
q.frame("alt", "[không có dự án / không có quyền]")
q.msg("api", "ui", "3.2.2: trả lỗi 404 / 403", ret=True)
q.msg("ui", "u", "3.2.2.1: hiển thị lỗi", ret=True)
q.other("[có quyền]")
q.msg("api", "db", "3.2.3: đổi tên, ghi nhật ký" + NL + "project.update")
q.msg("api", "ui", "3.2.4: trả dự án", ret=True)
q.msg("ui", "u", "3.2.5: thông báo Đã đổi tên project", ret=True)
q.endframe()
q.endframe()
q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc02_du_an_phan2.png")
