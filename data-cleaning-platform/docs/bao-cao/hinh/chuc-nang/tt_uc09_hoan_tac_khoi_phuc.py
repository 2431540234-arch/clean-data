# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC9 (phần 1): mở trang Lịch sử phiên bản và hoàn tác. Phần 2: làm lại, khôi phục."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Lịch sử" + NL + "phiên bản"),
    ("api", "control", "API versions," + NL + "datasets"),
    ("db", "entity", "CSDL"),
])
q.on("u")
q.msg("u", "ui", "1: mở trang Lịch sử phiên bản")
q.on("ui")
q.msg("ui", "api", "1.1: lấy phiên bản" + NL + "(GET /datasets/{id}/versions)")
q.on("api")
q.msg("api", "db", "1.1.1: kiểm tra quyền," + NL + "đọc các phiên bản")
q.on("db")
q.msg("api", "ui", "1.1.2: trả danh sách phiên bản", ret=True)
q.msg("ui", "u", "1.2: hiển thị dòng thời gian," + NL + "khóa Hoàn tác / Làm lại khi không có cha / con", ret=True)
q.msg("u", "ui", "2: nhấn Hoàn tác")
q.msg("ui", "api", "2.1: hoàn tác (POST /versions/{id}/undo)")
q.msg("api", "db", "2.1.1: kiểm tra quyền, khóa dòng dataset," + NL + "đọc phiên bản hiện tại")
q.frame("alt", "[không có dataset / quyền / phiên bản cha]")
q.msg("api", "ui", "2.1.2: trả lỗi 404 / 403 / 422", ret=True)
q.msg("ui", "u", "2.1.2.1: hiển thị lỗi", ret=True)
q.other("[có phiên bản cha]")
q.msg("api", "db", "2.1.3: đặt phiên bản cha làm hiện tại," + NL + "ghi nhật ký version.undo")
q.msg("api", "ui", "2.1.4: trả phiên bản hiện tại", ret=True)
q.msg("ui", "u", "2.2: thông báo Đã quay lại phiên bản n", ret=True)
q.endframe()
q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc09_hoan_tac_khoi_phuc.png")
