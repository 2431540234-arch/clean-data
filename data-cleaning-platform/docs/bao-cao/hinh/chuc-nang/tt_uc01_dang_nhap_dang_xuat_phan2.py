# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC1: Đăng nhập (phần 2: xác thực và kết quả), tiếp theo mục 2.2.3."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Đăng nhập" + NL + "(thẻ Đăng nhập)"),
    ("api", "control", "API auth" + NL + "(/auth/login)"),
    ("db", "entity", "CSDL" + NL + "(PostgreSQL)"),
])
q.on("u"); q.on("ui"); q.on("api"); q.on("db")
q.msg("api", "db", "2.2.4: tìm người dùng theo email")
q.msg("db", "api", "2.2.5: kết quả", ret=True)
q.selfmsg("api", "2.2.6: kiểm tra mật khẩu (bcrypt)," + NL + "kiểm tra tài khoản hoạt động")
q.frame("alt", "[sai thông tin hoặc tài khoản bị khóa]")
q.msg("api", "db", "2.2.7: ghi nhật ký auth.login_failed")
q.msg("api", "ui", "2.2.8: trả lỗi 401", ret=True)
q.msg("ui", "u", "2.2.8.1: hiển thị: Email hoặc" + NL + "mật khẩu không đúng", ret=True)
q.other("[đúng thông tin, tài khoản hoạt động]")
q.msg("api", "db", "2.2.9: ghi nhật ký auth.login")
q.msg("api", "ui", "2.2.10: trả JWT", ret=True)
q.msg("ui", "api", "2.2.11: lấy thông tin (GET /auth/me)")
q.msg("api", "ui", "2.2.12: trả thông tin tài khoản", ret=True)
q.selfmsg("ui", "2.2.13: lưu phiên")
q.msg("ui", "u", "2.2.14: thông báo thành công," + NL + "vào Trang chủ", ret=True)
q.endframe()
q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc01_dang_nhap_dang_xuat_phan2.png")
