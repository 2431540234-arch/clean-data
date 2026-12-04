# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC10 (phần 2): xuất Excel (3 sheet)."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Xuất dữ liệu"),
    ("api", "control", "API export"),
    ("db", "entity", "CSDL"),
    ("kho", "entity", "Kho lưu tệp"),
])
q.on("u"); q.on("ui")
q.selfmsg("ui", "3: kiểm tra số dòng phiên bản" + NL + "(tối đa 1.048.575 dòng dữ liệu)")
q.frame("alt", "[vượt giới hạn một sheet Excel]")
q.msg("ui", "u", "3.1: cảnh báo, khóa nút Tạo tệp Excel," + NL + "gợi ý xuất CSV", ret=True)
q.other("[trong giới hạn]")
q.msg("u", "ui", "4: nhấn Tạo tệp Excel")
q.msg("ui", "api", "4.1: xuất Excel (GET /export/{id}/excel)")
q.on("api")
q.msg("api", "db", "4.1.1: tìm phiên bản," + NL + "kiểm tra quyền")
q.on("db")
q.frame("alt", "[không có phiên bản / không có quyền]")
q.msg("api", "ui", "4.1.2: trả lỗi 404 / 403", ret=True)
q.msg("ui", "u", "4.1.2.1: hiển thị lỗi", ret=True)
q.other("[có quyền]")
q.selfmsg("api", "4.1.3: kiểm tra số dòng (422 nếu vượt)")
q.msg("api", "db", "4.1.4: lấy điểm chất lượng (tính nếu chưa có)," + NL + "đọc danh sách lỗi")
q.on("kho")
q.msg("api", "kho", "4.1.5: đọc Parquet của phiên bản")
q.selfmsg("api", "4.1.6: tạo 3 sheet: Dữ liệu, Báo cáo" + NL + "chất lượng, Lỗi đã phát hiện")
q.msg("api", "db", "4.1.7: lưu exports (metadata)," + NL + "ghi nhật ký dataset.export")
q.msg("api", "ui", "4.1.8: trả tệp Excel", ret=True)
q.msg("ui", "u", "4.2: hiển thị nút Tải xuống", ret=True)
q.msg("u", "ui", "5: nhấn Tải xuống")
q.msg("ui", "u", "5.1: tải tệp Excel về máy", ret=True)
q.endframe()
q.endframe()
q.off("kho"); q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc10_xuat_du_lieu_phan2.png")
