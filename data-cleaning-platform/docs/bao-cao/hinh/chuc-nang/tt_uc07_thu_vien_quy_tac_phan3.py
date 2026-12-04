# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC7 (phần 3): xóa quy tắc."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Thư viện" + NL + "quy tắc"),
    ("api", "control", "API rules"),
    ("db", "entity", "CSDL"),
])
q.on("u"); q.on("ui")
q.msg("u", "ui", "7: nhấn Xóa quy tắc")
q.msg("ui", "u", "7.1: hộp thoại Xóa quy tắc?", ret=True)
q.frame("alt", "[chọn Hủy]")
q.msg("u", "ui", "7.2: nhấn Hủy")
q.other("[chọn Xóa]")
q.msg("u", "ui", "7.3: xác nhận Xóa")
q.msg("ui", "api", "7.4: xóa (DELETE /rules/{id})")
q.on("api")
q.msg("api", "db", "7.4.1: tìm quy tắc")
q.on("db")
q.frame("alt", "[không có quy tắc]")
q.msg("api", "ui", "7.4.2: trả lỗi 404", ret=True)
q.other("[có quy tắc]")
q.selfmsg("api", "7.4.3: kiểm tra quyền (quy tắc hệ thống" + NL + "chỉ admin; quy tắc dự án: quyền dự án)")
q.frame("alt", "[không có quyền]")
q.msg("api", "ui", "7.4.4: trả lỗi 403", ret=True)
q.other("[có quyền]")
q.msg("api", "db", "7.4.5: ghi nhật ký rule.delete," + NL + "xóa quy tắc")
q.msg("api", "ui", "7.4.6: trả kết quả", ret=True)
q.msg("ui", "u", "7.4.7: cập nhật danh sách quy tắc", ret=True)
q.endframe()
q.endframe()
q.endframe()
q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc07_thu_vien_quy_tac_phan3.png")
