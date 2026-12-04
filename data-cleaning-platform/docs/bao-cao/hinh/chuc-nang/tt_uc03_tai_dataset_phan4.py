# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC3 (phần 4): tải CSV lớn, hoàn tất (ghép, xử lý) và hủy phiên."""
from uml_draw import Sequence

NL = chr(10)
q = Sequence([
    ("u", "actor", "Người dùng"),
    ("ui", "boundary", "trang Tải lên"),
    ("api", "control", "API datasets"),
    ("db", "entity", "CSDL"),
    ("kho", "entity", "Kho lưu tệp"),
])
q.on("u"); q.on("ui"); q.on("api"); q.on("db"); q.on("kho")
q.msg("ui", "api", "3.5: hoàn tất (POST .../complete)")
q.selfmsg("api", "3.5.1: ghép phần, kiểm đủ phần," + NL + "cỡ phần, SHA-256 cả tệp")
q.frame("alt", "[thiếu phần / sai cỡ / sai SHA-256]")
q.msg("api", "ui", "3.5.2: trả lỗi 422", ret=True)
q.frame("opt", "[không phải lỗi thiếu phần]")
q.msg("ui", "api", "3.5.3: hủy phiên" + NL + "(DELETE /datasets/uploads/{id})")
q.msg("api", "kho", "3.5.4: xóa các phần đã gửi")
q.endframe()
q.msg("ui", "u", "3.5.5: hiển thị lỗi" + NL + "(thiếu phần: giữ phiên để gửi bù)", ret=True)
q.other("[ghép hợp lệ]")
q.selfmsg("api", "3.5.6: đọc CSV theo luồng, ghi Parquet" + NL + "(≤ 500 cột, ≤ 1.000.000 dòng)")
q.frame("alt", "[CSV không hợp lệ]")
q.msg("api", "ui", "3.5.7: trả lỗi 422 (xóa phiên)", ret=True)
q.msg("ui", "u", "3.5.7.1: hiển thị lỗi", ret=True)
q.other("[CSV hợp lệ]")
q.msg("api", "kho", "3.5.8: lưu tệp gốc và Parquet")
q.msg("api", "db", "3.5.9: tạo dataset, phiên bản 1," + NL + "ghi nhật ký dataset.upload")
q.msg("api", "kho", "3.5.10: xóa phiên và các phần tạm")
q.msg("api", "ui", "3.5.11: trả dataset, 20 dòng đầu", ret=True)
q.msg("ui", "u", "3.5.12: hiển thị thông tin tệp," + NL + "dữ liệu xem trước", ret=True)
q.endframe()
q.endframe()
q.off("kho"); q.off("db"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc03_tai_dataset_phan4.png")
