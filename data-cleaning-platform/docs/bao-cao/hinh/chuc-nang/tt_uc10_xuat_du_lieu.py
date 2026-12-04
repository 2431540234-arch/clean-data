# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC10 (phần 1): xuất CSV. Phần 2: xuất Excel."""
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
q.msg("u", "ui", "1: nhấn Tạo tệp CSV")
q.msg("ui", "api", "1.1: xuất CSV (GET /export/{id}/csv)")
q.on("api")
q.msg("api", "db", "1.1.1: tìm phiên bản," + NL + "kiểm tra quyền")
q.on("db")
q.frame("alt", "[không có phiên bản / không có quyền]")
q.msg("api", "ui", "1.1.2: trả lỗi 404 / 403", ret=True)
q.msg("ui", "u", "1.1.2.1: hiển thị lỗi", ret=True)
q.other("[có quyền]")
q.on("kho")
q.msg("api", "kho", "1.1.3: đọc Parquet của phiên bản")
q.msg("kho", "api", "1.1.4: dữ liệu", ret=True)
q.selfmsg("api", "1.1.5: vô hiệu ô công thức," + NL + "tạo CSV UTF-8-BOM")
q.msg("api", "db", "1.1.6: lưu exports (metadata)," + NL + "ghi nhật ký dataset.export")
q.msg("api", "ui", "1.1.7: trả tệp CSV", ret=True)
q.msg("ui", "u", "1.2: hiển thị nút Tải xuống", ret=True)
q.msg("u", "ui", "2: nhấn Tải xuống")
q.msg("ui", "u", "2.1: tải tệp CSV về máy", ret=True)
q.endframe()
q.off("kho"); q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc10_xuat_du_lieu.png")
