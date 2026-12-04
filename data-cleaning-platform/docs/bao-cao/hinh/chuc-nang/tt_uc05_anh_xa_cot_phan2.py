# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC5 (phần 2): chỉnh ánh xạ, kiểm tra trùng tên, xác nhận (chỉ ở giao diện, chưa lưu CSDL)."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Mapping cột"),
    ("ctx", "entity", "Ngữ cảnh làm việc" + NL + "(session_state)"),
    ("lam", "boundary", "trang Làm sạch" + NL + "dữ liệu"),
])
q.on("u"); q.on("ui")
q.msg("u", "ui", "2: chọn cột chuẩn cho từng cột nguồn")
q.selfmsg("ui", "2.1: kiểm tra tên trùng sau khi đổi," + NL + "đếm số bước cần đổi tên")
q.frame("alt", "[có hai cột cùng tên]")
q.msg("ui", "u", "2.1.1: hiển thị lỗi, khóa nút Xác nhận", ret=True)
q.other("[không có cột nào cần đổi]")
q.msg("ui", "u", "2.1.2: thông báo Không có cột nào" + NL + "cần đổi tên", ret=True)
q.other("[có cột cần đổi, không trùng]")
q.msg("u", "ui", "3: nhấn Xác nhận và sang bước 4")
q.selfmsg("ui", "3.1: tạo các bước rename_column")
q.on("ctx")
q.msg("ui", "ctx", "3.2: lưu bước chờ áp dụng")
q.on("lam")
q.msg("ui", "lam", "3.3: chuyển sang trang Làm sạch dữ liệu")
q.msg("lam", "u", "3.4: thông báo Đã chọn N bước đổi tên", ret=True)
q.endframe()
q.frame("opt", "[nhấn Bỏ qua bước này]")
q.msg("u", "ui", "4: nhấn Bỏ qua bước này")
q.msg("ui", "lam", "4.1: chuyển sang trang Làm sạch dữ liệu")
q.endframe()
q.off("lam"); q.off("ctx"); q.off("ui"); q.off("u")
q.draw("tt_uc05_anh_xa_cot_phan2.png")
