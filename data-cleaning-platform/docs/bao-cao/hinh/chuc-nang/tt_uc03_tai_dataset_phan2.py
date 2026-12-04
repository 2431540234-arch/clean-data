# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC3 (phần 2): chọn sheet Excel."""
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
q.frame("opt", "[Excel có nhiều sheet]")
q.msg("u", "ui", "2: chọn sheet, nhấn Dùng sheet này")
q.msg("ui", "api", "2.1: chọn sheet" + NL + "(POST /datasets/{id}/select-sheet)")
q.on("api")
q.msg("api", "db", "2.1.1: tìm dataset, kiểm tra quyền")
q.on("db")
q.on("kho")
q.msg("api", "kho", "2.1.2: đọc tệp gốc")
q.msg("kho", "api", "2.1.3: nội dung tệp", ret=True)
q.selfmsg("api", "2.1.4: đọc sheet đã chọn")
q.frame("alt", "[không phải Excel / sheet không có / lỗi đọc]")
q.msg("api", "ui", "2.1.5: trả lỗi 422", ret=True)
q.msg("ui", "u", "2.1.5.1: hiển thị lỗi", ret=True)
q.other("[đọc được]")
q.msg("api", "kho", "2.1.6: lưu Parquet mới")
q.msg("api", "db", "2.1.7: tạo lại phiên bản 1, xóa lỗi và gợi ý cũ," + NL + "ghi nhật ký dataset.select_sheet")
q.msg("api", "ui", "2.1.8: trả dataset, 20 dòng đầu", ret=True)
q.msg("ui", "u", "2.1.9: thông báo Đã chuyển sang sheet", ret=True)
q.endframe()
q.endframe()
q.off("kho"); q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc03_tai_dataset_phan2.png")
