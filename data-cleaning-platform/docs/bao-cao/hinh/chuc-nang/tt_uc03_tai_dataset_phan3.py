# -*- coding: utf-8 -*-
"""Mô hình tuần tự - UC3 (phần 3): tải CSV lớn, mở phiên và gửi từng phần 8 MB."""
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
q.msg("u", "ui", "3: chọn CSV > 20 MB, nhấn Tải lên")
q.msg("ui", "api", "3.1: mở phiên (POST /datasets/uploads)" + NL + "tên, dung lượng, SHA-256")
q.on("api")
q.frame("alt", "[không phải CSV / rỗng / > 200 MB]")
q.msg("api", "ui", "3.1.1: trả lỗi 422 / 413", ret=True)
q.msg("ui", "u", "3.1.1.1: hiển thị lỗi", ret=True)
q.other("[phiên hợp lệ]")
q.msg("api", "ui", "3.2: upload_id, kích thước phần 8 MB", ret=True)
q.frame("loop", "[mỗi phần 8 MB]")
q.selfmsg("ui", "3.3: cắt phần, tính SHA-256 phần")
q.msg("ui", "api", "3.4: gửi phần i" + NL + "(PUT .../parts/{i})")
q.frame("alt", "[quá 8 MB / rỗng / sai SHA-256 / vượt dung lượng]")
q.msg("api", "ui", "3.4.1: trả lỗi 413 / 422", ret=True)
q.other("[phần hợp lệ]")
q.on("kho")
q.msg("api", "kho", "3.4.2: lưu phần tạm")
q.msg("api", "ui", "3.4.3: đã nhận", ret=True)
q.endframe()
q.endframe()
q.endframe()
q.off("kho"); q.off("api"); q.off("ui"); q.off("u")
q.draw("tt_uc03_tai_dataset_phan3.png")
