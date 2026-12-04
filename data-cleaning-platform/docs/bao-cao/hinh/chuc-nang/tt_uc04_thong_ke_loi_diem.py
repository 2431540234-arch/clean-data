# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC4 (phần 1): mở trang và chạy phân tích (profiling + bộ phát hiện lỗi)."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Tổng quan" + NL + "dữ liệu"),
    ("api", "control", "API profiling"),
    ("db", "entity", "CSDL"),
    ("kho", "entity", "Kho lưu tệp"),
])
q.on("u")
q.msg("u", "ui", "1: mở trang Tổng quan dữ liệu")
q.on("ui")
q.msg("ui", "api", "1.1: lấy kết quả phân tích" + NL + "(GET /profiling/{version_id})")
q.on("api")
q.msg("api", "db", "1.1.1: tìm phiên bản, kiểm tra quyền," + NL + "đọc hồ sơ cột")
q.on("db")
q.msg("db", "api", "1.1.2: kết quả", ret=True)
q.frame("alt", "[không có phiên bản / không có quyền]")
q.msg("api", "ui", "1.1.3: trả lỗi 404 / 403", ret=True)
q.msg("ui", "u", "1.1.3.1: hiển thị lỗi", ret=True)
q.other("[có quyền, chưa có kết quả: 404]")
q.msg("ui", "api", "1.2: chạy phân tích" + NL + "(POST /profiling/{id}/run)")
q.msg("api", "db", "1.2.1: khóa dòng phiên bản," + NL + "kiểm tra đã có kết quả chưa")
q.on("kho")
q.msg("api", "kho", "1.2.2: đọc Parquet của phiên bản")
q.msg("kho", "api", "1.2.3: dữ liệu", ret=True)
q.selfmsg("api", "1.2.4: profiling cột và" + NL + "chạy 9 bộ phát hiện lỗi")
q.msg("api", "db", "1.2.5: lưu hồ sơ cột, lỗi," + NL + "điểm chất lượng")
q.msg("api", "ui", "1.2.6: trả hồ sơ cột", ret=True)
q.other("[đã có kết quả]")
q.msg("api", "ui", "1.1.4: trả hồ sơ cột", ret=True)
q.endframe()
q.off("kho"); q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc04_thong_ke_loi_diem.png")
