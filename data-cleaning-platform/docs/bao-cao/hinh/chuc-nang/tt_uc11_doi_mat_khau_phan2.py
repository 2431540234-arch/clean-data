# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC11: Đổi mật khẩu (phần 2: đổi thành công, cấp token mới)."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Tài khoản"),
    ("api", "control", "API auth" + NL + "(/auth/change-password)"),
    ("db", "entity", "CSDL"),
])
q.on("u"); q.on("ui"); q.on("api"); q.on("db")
q.selfmsg("api", "1.2.7: băm mật khẩu mới," + NL + "đặt password_changed_at")
q.msg("api", "db", "1.2.8: lưu mật khẩu, ghi nhật ký" + NL + "auth.change_password")
q.msg("api", "ui", "1.2.9: trả token mới (token cũ hết hiệu lực)", ret=True)
q.selfmsg("ui", "1.2.10: lưu token mới")
q.msg("ui", "u", "1.2.11: thông báo Đã đổi mật khẩu," + NL + "ở lại trang", ret=True)
q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc11_doi_mat_khau_phan2.png")
