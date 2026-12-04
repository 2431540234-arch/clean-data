# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC2 (phần 3): xóa dự án (có hộp thoại xác nhận)."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Dự án"),
    ("api", "control", "API projects"),
    ("db", "entity", "CSDL"),
    ("kho", "entity", "Kho lưu tệp"),
])
q.on("u"); q.on("ui")
q.msg("u", "ui", "4: nhấn Xóa")
q.msg("ui", "u", "4.1: hộp thoại Xóa dự án?", ret=True)
q.frame("alt", "[chọn Hủy]")
q.msg("u", "ui", "4.2: nhấn Hủy")
q.other("[chọn Xóa]")
q.msg("u", "ui", "4.3: nhấn Xóa xác nhận")
q.msg("ui", "api", "4.4: xóa (DELETE /projects/{id})")
q.on("api")
q.msg("api", "db", "4.4.1: tìm dự án," + NL + "kiểm tra quyền")
q.on("db")
q.frame("alt", "[không có dự án / không có quyền]")
q.msg("api", "ui", "4.4.2: trả lỗi 404 / 403", ret=True)
q.msg("ui", "u", "4.4.2.1: hiển thị lỗi", ret=True)
q.other("[có quyền]")
q.msg("api", "db", "4.4.3: ghi nhật ký project.delete," + NL + "xóa dự án và dữ liệu liên quan")
q.on("kho")
q.msg("api", "kho", "4.4.4: dọn tệp của các dataset")
q.msg("api", "ui", "4.4.5: trả kết quả", ret=True)
q.msg("ui", "u", "4.4.6: thông báo Đã xóa project", ret=True)
q.endframe()
q.endframe()
q.off("kho"); q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc02_du_an_phan3.png")
