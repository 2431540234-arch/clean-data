# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC1: Đăng nhập (phần 1: nhập liệu, kiểm tra giới hạn số lần sai).
Phần 2: xác thực và kết quả; phần 3: đăng xuất."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Đăng nhập" + NL + "(thẻ Đăng nhập)"),
    ("api", "control", "API auth" + NL + "(/auth/login)"),
    ("db", "entity", "CSDL" + NL + "(PostgreSQL)"),
])
q.on("u")
q.msg("u", "ui", "1: mở thẻ Đăng nhập")
q.on("ui")
q.msg("ui", "u", "1.1: hiển thị biểu mẫu", ret=True)
q.msg("u", "ui", "2: nhập email, mật khẩu," + NL + "nhấn Đăng nhập")
q.selfmsg("ui", "2.1: kiểm tra dữ liệu nhập" + NL + "(email, mật khẩu)")
q.frame("alt", "[email hoặc mật khẩu trống / sai dạng]")
q.msg("ui", "u", "2.1.1: hiển thị danh sách lỗi", ret=True)
q.other("[dữ liệu hợp lệ]")
q.msg("ui", "api", "2.2: gửi yêu cầu (POST /auth/login)")
q.on("api")
q.msg("api", "db", "2.2.1: đếm lần đăng nhập sai (email, IP)")
q.on("db")
q.msg("db", "api", "2.2.2: kết quả", ret=True)
q.frame("alt", "[sai quá 5 lần trong 15 phút]")
q.msg("api", "ui", "2.2.3: trả lỗi 429", ret=True)
q.msg("ui", "u", "2.2.3.1: hiển thị: thử lại sau 15 phút", ret=True)
q.other("[chưa bị chặn: tiếp tục ở phần 2, mục 2.2.4]")
q.gap(0.3)
q.endframe()
q.endframe()
q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc01_dang_nhap_dang_xuat.png")
