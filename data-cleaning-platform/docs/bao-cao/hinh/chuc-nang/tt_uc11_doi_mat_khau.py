# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC11: Đổi mật khẩu (phần 1: kiểm tra dữ liệu, giới hạn số lần sai, mật khẩu cũ)."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Tài khoản"),
    ("api", "control", "API auth" + NL + "(/auth/change-password)"),
    ("db", "entity", "CSDL"),
])
q.on("u")
q.msg("u", "ui", "1: nhập mật khẩu hiện tại, mật khẩu mới," + NL + "nhập lại; nhấn Đổi mật khẩu")
q.on("ui")
q.selfmsg("ui", "1.1: kiểm tra: có mật khẩu cũ, ≥ 8 ký tự," + NL + "khác mật khẩu cũ, nhập lại khớp")
q.frame("alt", "[dữ liệu không hợp lệ]")
q.msg("ui", "u", "1.1.1: hiển thị danh sách lỗi", ret=True)
q.other("[dữ liệu hợp lệ]")
q.msg("ui", "api", "1.2: đổi mật khẩu" + NL + "(POST /auth/change-password)")
q.on("api")
q.msg("api", "db", "1.2.1: đếm lần sai gần đây")
q.on("db")
q.frame("alt", "[sai quá số lần cho phép]")
q.msg("api", "ui", "1.2.2: trả lỗi 429", ret=True)
q.msg("ui", "u", "1.2.2.1: hiển thị lỗi", ret=True)
q.other("[chưa bị chặn]")
q.selfmsg("api", "1.2.3: kiểm tra mật khẩu cũ (bcrypt)")
q.frame("alt", "[mật khẩu cũ sai]")
q.msg("api", "db", "1.2.4: ghi nhật ký auth.login_failed")
q.msg("api", "ui", "1.2.5: trả lỗi 401", ret=True)
q.msg("ui", "u", "1.2.5.1: hiển thị: Mật khẩu cũ không đúng", ret=True)
q.other("[mật khẩu cũ đúng, mới trùng cũ]")
q.msg("api", "ui", "1.2.6: trả lỗi 422", ret=True)
q.msg("ui", "u", "1.2.6.1: hiển thị lỗi", ret=True)
q.other("[hợp lệ: tiếp tục ở phần 2, mục 1.2.7]")
q.gap(0.3)
q.endframe()
q.endframe()
q.endframe()
q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc11_doi_mat_khau.png")
