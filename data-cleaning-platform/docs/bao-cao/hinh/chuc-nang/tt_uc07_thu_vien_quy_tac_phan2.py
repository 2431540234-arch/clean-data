# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC7 (phần 2): nhập JSON, xuất JSON, dùng quy tắc (chỉ ở giao diện)."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Thư viện" + NL + "quy tắc"),
    ("ctx", "entity", "Ngữ cảnh làm việc" + NL + "(session_state)"),
    ("lam", "boundary", "trang Làm sạch" + NL + "dữ liệu"),
])
q.on("u"); q.on("ui")
q.frame("opt", "[nhập từ tệp JSON]")
q.msg("u", "ui", "4: chọn tệp JSON")
q.selfmsg("ui", "4.1: kiểm tra mã hóa UTF-8" + NL + "và định dạng RuleSet")
q.frame("alt", "[không hợp lệ]")
q.msg("ui", "u", "4.1.1: hiển thị lỗi", ret=True)
q.other("[hợp lệ]")
q.selfmsg("ui", "4.2: nạp các bước vào trình soạn")
q.msg("ui", "u", "4.3: thông báo Đã nạp quy tắc JSON", ret=True)
q.endframe()
q.endframe()
q.frame("opt", "[xuất ra JSON]")
q.msg("u", "ui", "5: nhấn Tải xuống JSON")
q.msg("ui", "u", "5.1: tệp ruleset.json", ret=True)
q.endframe()
q.frame("opt", "[dùng quy tắc]")
q.msg("u", "ui", "6: nhấn Dùng ở một quy tắc")
q.on("ctx")
q.msg("ui", "ctx", "6.1: thêm các bước vào hàng đợi")
q.on("lam")
q.msg("ui", "lam", "6.2: chuyển sang trang Làm sạch dữ liệu")
q.msg("lam", "u", "6.3: thông báo Đã nạp N bước vào hàng đợi", ret=True)
q.endframe()
q.frame("opt", "[mở quy tắc của dự án để sửa]")
q.msg("u", "ui", "8: nhấn Mở để sửa")
q.selfmsg("ui", "8.1: nạp tên, mô tả, các bước vào trình soạn")
q.msg("ui", "u", "8.2: thông báo Đã nạp vào trình soạn;" + NL + "lưu sẽ tạo một quy tắc mới", ret=True)
q.endframe()
q.off("lam"); q.off("ctx"); q.off("ui"); q.off("u")
q.draw("tt_uc07_thu_vien_quy_tac_phan2.png")
