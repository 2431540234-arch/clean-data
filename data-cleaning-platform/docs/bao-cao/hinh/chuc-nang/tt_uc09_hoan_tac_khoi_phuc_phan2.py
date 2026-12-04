# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC9 (phần 2): làm lại và khôi phục phiên bản."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Lịch sử" + NL + "phiên bản"),
    ("api", "control", "API versions"),
    ("db", "entity", "CSDL"),
])
q.on("u"); q.on("ui"); q.on("api"); q.on("db")
q.frame("alt", "[làm lại]")
q.msg("u", "ui", "3: nhấn Làm lại")
q.msg("ui", "api", "3.1: làm lại (POST /versions/{id}/redo)")
q.msg("api", "db", "3.1.1: kiểm tra quyền, khóa dataset," + NL + "tìm phiên bản con số lớn nhất")
q.frame("alt", "[không có dataset / quyền / phiên bản con]")
q.msg("api", "ui", "3.1.2: trả lỗi 404 / 403 / 422", ret=True)
q.msg("ui", "u", "3.1.2.1: hiển thị lỗi", ret=True)
q.other("[có phiên bản con]")
q.msg("api", "db", "3.1.3: đặt phiên bản con làm hiện tại," + NL + "ghi nhật ký version.redo")
q.msg("api", "ui", "3.1.4: trả phiên bản hiện tại", ret=True)
q.msg("ui", "u", "3.2: thông báo Đã chuyển tới phiên bản n", ret=True)
q.endframe()
q.other("[khôi phục]")
q.msg("u", "ui", "4: nhấn Khôi phục ở một phiên bản")
q.msg("ui", "api", "4.1: khôi phục" + NL + "(POST /versions/{id}/restore/{vid})")
q.msg("api", "db", "4.1.1: kiểm tra quyền, khóa dataset," + NL + "tìm phiên bản đích")
q.frame("alt", "[không có dataset / quyền / phiên bản không thuộc dataset]")
q.msg("api", "ui", "4.1.2: trả lỗi 404 / 403", ret=True)
q.msg("ui", "u", "4.1.2.1: hiển thị lỗi", ret=True)
q.other("[hợp lệ]")
q.msg("api", "db", "4.1.3: đặt phiên bản đích làm hiện tại," + NL + "ghi nhật ký version.restore")
q.msg("api", "ui", "4.1.4: trả phiên bản hiện tại", ret=True)
q.msg("ui", "u", "4.2: thông báo Đã khôi phục phiên bản n", ret=True)
q.endframe()
q.endframe()
q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc09_hoan_tac_khoi_phuc_phan2.png")
