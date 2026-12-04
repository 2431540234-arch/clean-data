# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC1: Đăng xuất (phần 3). Không gọi backend."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "thanh menu" + NL + "trên cùng"),
    ("pg", "boundary", "trang Đăng nhập"),
])
q.on("u")
q.msg("u", "ui", "1: nhấn Đăng xuất")
q.on("ui")
q.selfmsg("ui", "1.1: xóa token, thông tin người dùng" + NL + "và ngữ cảnh làm việc")
q.msg("ui", "u", "1.2: thông báo Bạn đã đăng xuất" + NL + "thành công", ret=True)
q.msg("ui", "pg", "1.3: nạp lại, hiển thị trang Đăng nhập")
q.on("pg")
q.off("pg"); q.off("ui"); q.off("u")
q.draw("tt_uc01_dang_nhap_dang_xuat_phan3.png")
