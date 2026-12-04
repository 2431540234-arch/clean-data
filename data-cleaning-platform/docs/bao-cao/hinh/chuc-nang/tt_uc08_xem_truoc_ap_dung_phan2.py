# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC8 (phần 2): áp dụng thay đổi, tạo phiên bản mới."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Làm sạch" + NL + "dữ liệu"),
    ("api", "control", "API versions"),
    ("db", "entity", "CSDL"),
    ("kho", "entity", "Kho lưu tệp"),
])
q.on("u"); q.on("ui")
q.msg("u", "ui", "2: nhấn Áp dụng thay đổi")
q.msg("ui", "u", "2.1: hộp thoại Áp dụng thay đổi?", ret=True)
q.frame("alt", "[chọn Hủy]")
q.msg("u", "ui", "2.2: nhấn Hủy")
q.other("[chọn Áp dụng]")
q.msg("u", "ui", "2.3: xác nhận Áp dụng")
q.msg("ui", "api", "2.4: áp dụng (POST /versions/{id}/apply)")
q.on("api")
q.msg("api", "db", "2.4.1: tìm dataset, kiểm tra quyền," + NL + "khóa dòng dataset")
q.on("db")
q.frame("alt", "[không có dataset / quyền / phiên bản hiện tại]")
q.msg("api", "ui", "2.4.2: trả lỗi 404 / 403 / 422", ret=True)
q.other("[hợp lệ]")
q.on("kho")
q.msg("api", "kho", "2.4.3: đọc Parquet phiên bản hiện tại")
q.selfmsg("api", "2.4.4: Rule Engine áp dụng từng bước")
q.frame("alt", "[quy tắc lỗi hoặc kết quả 0 dòng]")
q.msg("api", "ui", "2.4.5: trả lỗi 422 (hủy thao tác)", ret=True)
q.msg("ui", "u", "2.4.5.1: hiển thị lỗi", ret=True)
q.other("[áp dụng được]")
q.msg("api", "kho", "2.4.6: lưu Parquet phiên bản n+1")
q.msg("api", "db", "2.4.7: tạo phiên bản, ghi cleaning_operations" + NL + "và nhật ký version.apply_rule")
q.msg("api", "ui", "2.4.8: trả phiên bản mới", ret=True)
q.msg("ui", "u", "2.5: thông báo Đã áp dụng N bước," + NL + "tạo phiên bản n", ret=True)
q.endframe()
q.endframe()
q.endframe()
q.off("kho"); q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc08_xem_truoc_ap_dung_phan2.png")
