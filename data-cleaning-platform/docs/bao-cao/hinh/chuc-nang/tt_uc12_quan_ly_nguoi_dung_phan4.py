# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC12 (phần 4): đặt lại mật khẩu (mật khẩu tạm hiện một lần)."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Quản trị viên"),
    ("ui", "boundary", "trang Quản trị" + NL + "người dùng"),
    ("api", "control", "API admin"),
    ("db", "entity", "CSDL"),
])
q.on("u"); q.on("ui")
q.msg("u", "ui", "5: nhấn Đặt lại mật khẩu")
q.msg("ui", "u", "5.1: hộp thoại xác nhận", ret=True)
q.msg("u", "ui", "5.2: nhấn Xác nhận")
q.msg("ui", "api", "5.3: đặt lại" + NL + "(POST /admin/users/{id}/reset-password)")
q.msg("api", "db", "5.3.1: kiểm tra quyền quản trị," + NL + "tìm người dùng (khóa dòng)")
q.frame("alt", "[403 / 404]")
q.msg("api", "ui", "5.3.2: trả lỗi 403 / 404", ret=True)
q.msg("ui", "u", "5.3.2.1: hiển thị lỗi", ret=True)
q.other("[hợp lệ]")
q.selfmsg("api", "5.3.3: sinh mật khẩu tạm ngẫu nhiên, băm")
q.msg("api", "db", "5.3.4: lưu mật khẩu, password_changed_at," + NL + "ghi nhật ký user.reset_password")
q.msg("api", "ui", "5.3.5: trả mật khẩu tạm", ret=True)
q.msg("ui", "u", "5.4: hiển thị mật khẩu tạm một lần", ret=True)
q.endframe()
q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc12_quan_ly_nguoi_dung_phan4.png")
