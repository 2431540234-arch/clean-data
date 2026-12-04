# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC8 (phần 1): xem trước thay đổi (dry-run). Phần 2: áp dụng thay đổi."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Làm sạch" + NL + "dữ liệu"),
    ("api", "control", "API preview"),
    ("db", "entity", "CSDL"),
    ("kho", "entity", "Kho lưu tệp"),
])
q.on("u"); q.on("ui")
q.msg("u", "ui", "1: nhấn Xem trước")
q.msg("ui", "api", "1.1: xem trước (POST /preview)" + NL + "rule_set, sample_rows")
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
q.selfmsg("api", "1.1.5: Rule Engine chạy thử trên mẫu" + NL + "(và toàn bộ nếu ≤ 200.000 dòng)")
q.frame("alt", "[quy tắc không chạy được]")
q.msg("api", "ui", "1.1.6: trả lỗi 422", ret=True)
q.msg("ui", "u", "1.1.6.1: hiển thị lỗi", ret=True)
q.other("[chạy được]")
q.msg("api", "ui", "1.1.7: trả dòng trước/sau," + NL + "khác biệt, số dòng ảnh hưởng", ret=True)
q.msg("ui", "u", "1.2: hiển thị kết quả xem trước," + NL + "mở khóa nút Áp dụng", ret=True)
q.endframe()
q.endframe()
q.frame("opt", "[hàng đợi đổi sau khi xem trước]")
q.msg("ui", "u", "1.3: thông báo bấm Xem trước lại," + NL + "khóa nút Áp dụng", ret=True)
q.endframe()
q.off("kho"); q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc08_xem_truoc_ap_dung.png")
