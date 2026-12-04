# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC3 (phần 1): tải tệp một lần (CSV/Excel nhỏ). Phần 2: chọn sheet; phần 3: CSV lớn."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Tải lên"),
    ("api", "control", "API datasets"),
    ("db", "entity", "CSDL"),
    ("kho", "entity", "Kho lưu tệp"),
])
q.on("u"); q.on("ui")
q.msg("u", "ui", "1: chọn dự án, chọn tệp," + NL + "nhấn Tải lên")
q.selfmsg("ui", "1.1: kiểm tra dung lượng" + NL + "(CSV ≤ 200 MB, Excel ≤ 50 MB)")
q.frame("alt", "[vượt dung lượng]")
q.msg("ui", "u", "1.1.1: hiển thị lỗi dung lượng", ret=True)
q.other("[trong giới hạn]")
q.msg("ui", "api", "1.2: tải tệp (POST /datasets/upload)")
q.on("api")
q.msg("api", "db", "1.2.1: tìm dự án, kiểm tra quyền")
q.on("db")
q.selfmsg("api", "1.2.2: đọc tệp (≤ 50 MB)," + NL + "dò bảng mã, dấu phân cách," + NL + "kiểm tra loại tệp, số cột, số dòng")
q.frame("alt", "[không hợp lệ: 422 / 413]")
q.msg("api", "ui", "1.2.3: trả lỗi", ret=True)
q.msg("ui", "u", "1.2.3.1: hiển thị lỗi", ret=True)
q.other("[hợp lệ]")
q.on("kho")
q.msg("api", "kho", "1.2.4: lưu tệp gốc và Parquet")
q.msg("api", "db", "1.2.5: tạo dataset, phiên bản 1," + NL + "ghi nhật ký dataset.upload")
q.msg("api", "ui", "1.2.6: trả dataset, 20 dòng đầu", ret=True)
q.msg("ui", "u", "1.2.7: hiển thị thông tin tệp," + NL + "dữ liệu xem trước", ret=True)
q.endframe()
q.endframe()
q.off("kho"); q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc03_tai_dataset.png")
