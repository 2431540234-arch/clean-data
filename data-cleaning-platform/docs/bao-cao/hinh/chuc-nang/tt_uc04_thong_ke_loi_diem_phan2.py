# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC4 (phần 2): xem điểm chất lượng, lỗi đã phát hiện, thống kê cột và biểu đồ."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Tổng quan" + NL + "dữ liệu"),
    ("api", "control", "API quality," + NL + "profiling, datasets"),
    ("db", "entity", "CSDL"),
    ("kho", "entity", "Kho lưu tệp"),
])
q.on("u"); q.on("ui"); q.on("api"); q.on("db")
q.msg("ui", "api", "2: lấy điểm chất lượng (GET /quality/{id})")
q.msg("api", "db", "2.1: tìm báo cáo chất lượng" + NL + "(chưa có thì tính và lưu)")
q.msg("api", "ui", "2.2: trả điểm và 4 tiêu chí", ret=True)
q.msg("ui", "api", "3: lấy lỗi (GET /profiling/{id}/issues)")
q.msg("api", "db", "3.1: đọc các nhóm lỗi")
q.msg("api", "ui", "3.2: trả danh sách lỗi", ret=True)
q.msg("ui", "u", "4: hiển thị số dòng, số cột, tỉ lệ thiếu," + NL + "số nhóm lỗi, điểm chất lượng", ret=True)
q.frame("opt", "[chọn thẻ Thống kê cột hoặc Lỗi đã phát hiện]")
q.msg("ui", "u", "5: hiển thị bảng thống kê cột /" + NL + "danh sách lỗi theo mức độ", ret=True)
q.endframe()
q.frame("opt", "[chọn thẻ Biểu đồ]")
q.msg("ui", "api", "6: lấy dòng dữ liệu (GET .../rows," + NL + "tối đa 1000 dòng)")
q.on("kho")
q.msg("api", "kho", "6.1: đọc Parquet")
q.msg("api", "ui", "6.2: trả các dòng", ret=True)
q.msg("ui", "u", "6.3: vẽ biểu đồ tỉ lệ thiếu, kiểu dữ liệu," + NL + "lỗi theo mức độ, phân bố giá trị", ret=True)
q.endframe()
q.off("kho"); q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc04_thong_ke_loi_diem_phan2.png")
