# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC1: Đăng ký. Chạy: python tt_uc01_dang_ky.py -> tt_uc01_dang_ky.png"""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Đăng nhập" + NL + "(thẻ Đăng ký)"),
    ("api", "control", "API auth" + NL + "(/auth/register)"),
    ("db", "entity", "CSDL" + NL + "(PostgreSQL)"),
])
q.on("u")
q.msg("u", "ui", "1: mở thẻ Đăng ký")
q.on("ui")
q.msg("ui", "u", "1.1: hiển thị biểu mẫu đăng ký", ret=True)
q.msg("u", "ui", "2: nhập thông tin," + NL + "nhấn Tạo tài khoản")
q.selfmsg("ui", "2.1: kiểm tra dữ liệu nhập" + NL + "(họ tên, email, mật khẩu ≥ 8 ký tự, khớp)")
q.frame("alt", "[thiếu hoặc sai dữ liệu]")
q.msg("ui", "u", "2.1.1: hiển thị danh sách lỗi", ret=True)
q.other("[dữ liệu hợp lệ]")
q.msg("ui", "api", "2.2: gửi yêu cầu đăng ký" + NL + "(POST /auth/register)")
q.on("api")
q.msg("api", "db", "2.2.1: tìm người dùng theo email")
q.on("db")
q.msg("db", "api", "2.2.2: kết quả", ret=True)
q.frame("alt", "[email đã tồn tại]")
q.msg("api", "ui", "2.2.3: trả lỗi 409" + NL + "\"Email đã được sử dụng\"", ret=True)
q.msg("ui", "u", "2.2.3.1: hiển thị lỗi", ret=True)
q.other("[email chưa dùng]")
q.selfmsg("api", "2.2.4: chuẩn hóa email," + NL + "băm mật khẩu (bcrypt)")
q.msg("api", "db", "2.2.5: lưu người dùng (role user)" + NL + "và ghi nhật ký auth.register")
q.msg("api", "ui", "2.2.6: trả JWT", ret=True)
q.msg("ui", "api", "2.2.7: lấy thông tin (GET /auth/me)")
q.msg("api", "ui", "2.2.8: trả thông tin tài khoản", ret=True)
q.selfmsg("ui", "2.2.9: lưu phiên")
q.msg("ui", "u", "2.2.10: thông báo thành công," + NL + "vào Trang chủ", ret=True)
q.endframe()
q.endframe()
q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc01_dang_ky.png")
