# DANH_SACH_HINH – Biểu đồ hoạt động và mô hình tuần tự theo chức năng

Tổng cộng **54 hình** (18 biểu đồ hoạt động, 36 mô hình tuần tự); mỗi hình có file nguồn `.py` cùng tên (dùng chung `uml_draw.py` và `../hinh_style.py`). PNG 300 dpi; kích thước ghi là cm ở 300 dpi. Khi chèn rộng 16 cm, chiều cao = cao × 16 / rộng, tất cả đều ≤ 22 cm. Xem nhanh toàn bộ: `_tong_hop.png`. Luồng chi tiết và bằng chứng file:dòng: `MO_TA_LUONG.md`.

| Tên file | UC | Chú thích đề xuất | Kích thước (cm) | Ghi chú |
|---|---|---|---|---|
| `hd_uc01_dang_ky.png` | UC1 | Biểu đồ hoạt động chức năng đăng ký | 16.3 × 17.8 |  |
| `hd_uc01_dang_nhap_dang_xuat.png` | UC1 | Biểu đồ hoạt động chức năng đăng nhập, đăng xuất | 16.3 × 19.7 |  |
| `hd_uc02_du_an.png` | UC2 | Biểu đồ hoạt động chức năng tạo và quản lý dự án | 16.3 × 21.0 |  |
| `hd_uc03_tai_dataset.png` | UC3 | Biểu đồ hoạt động chức năng tải dataset CSV/Excel (phần 1: tải một lần, chọn sheet) | 16.3 × 18.4 | Tách 2 hình (tải một lần + chọn sheet; CSV lớn). |
| `hd_uc03_tai_dataset_phan2.png` | UC3 | Biểu đồ hoạt động chức năng tải dataset CSV/Excel (phần 2: CSV lớn theo phần) | 16.3 × 20.6 | Xem ghi chú ở hình phần 1. |
| `hd_uc04_thong_ke_loi_diem.png` | UC4 | Biểu đồ hoạt động chức năng xem thống kê cột, lỗi đã phát hiện và điểm chất lượng | 16.3 × 15.7 |  |
| `hd_uc05_anh_xa_cot.png` | UC5 | Biểu đồ hoạt động chức năng ánh xạ tên cột về bộ cột chuẩn | 16.3 × 18.0 |  |
| `hd_uc06_goi_y_lam_sach.png` | UC6 | Biểu đồ hoạt động chức năng nhận và duyệt gợi ý làm sạch | 16.3 × 20.6 |  |
| `hd_uc07_thu_vien_quy_tac.png` | UC7 | Biểu đồ hoạt động chức năng Thư viện quy tắc (phần 1: soạn, lưu, nhập/xuất JSON) | 16.3 × 14.1 | Tách 2 hình theo nhóm thao tác. |
| `hd_uc07_thu_vien_quy_tac_phan2.png` | UC7 | Biểu đồ hoạt động chức năng Thư viện quy tắc (phần 2: xóa, dùng, mở để sửa) | 16.3 × 14.1 | Xem ghi chú ở hình phần 1. |
| `hd_uc08_xem_truoc_ap_dung.png` | UC8 | Biểu đồ hoạt động chức năng xem trước và áp dụng thay đổi | 16.3 × 20.6 |  |
| `hd_uc09_hoan_tac_khoi_phuc.png` | UC9 | Biểu đồ hoạt động chức năng hoàn tác, làm lại, khôi phục phiên bản | 16.3 × 16.7 |  |
| `hd_uc10_xuat_du_lieu.png` | UC10 | Biểu đồ hoạt động chức năng xuất dữ liệu CSV/Excel | 16.3 × 16.7 |  |
| `hd_uc11_doi_mat_khau.png` | UC11 | Biểu đồ hoạt động chức năng đổi mật khẩu | 16.3 × 16.7 |  |
| `hd_uc11_xem_nhat_ky.png` | UC11 | Biểu đồ hoạt động chức năng xem nhật ký hoạt động | 16.3 × 12.8 |  |
| `hd_uc12_quan_ly_nguoi_dung.png` | UC12 | Biểu đồ hoạt động chức năng quản lý người dùng (phần 1: xem danh sách, khóa / mở khóa) | 16.3 × 16.7 | Tách 2 hình (khóa/mở khóa; đổi quyền/đặt lại mật khẩu). |
| `hd_uc12_quan_ly_nguoi_dung_phan2.png` | UC12 | Biểu đồ hoạt động chức năng quản lý người dùng (phần 2: đổi quyền, đặt lại mật khẩu) | 16.3 × 18.0 | Xem ghi chú ở hình phần 1. |
| `hd_uc13_thong_ke_nhat_ky.png` | UC13 | Biểu đồ hoạt động chức năng xem thống kê và nhật ký toàn hệ thống | 16.3 × 14.1 |  |
| `tt_uc01_dang_ky.png` | UC1 | Mô hình tuần tự chức năng đăng ký | 16.3 × 20.9 | Lưu người dùng và ghi nhật ký là hai lần ghi riêng (hai commit), gộp thành thông điệp 2.2.5. |
| `tt_uc01_dang_nhap_dang_xuat.png` | UC1 | Mô hình tuần tự chức năng đăng nhập, đăng xuất (phần 1: nhập liệu, giới hạn số lần sai) | 16.3 × 14.7 | Tách 3 hình vì gộp sẽ vượt 22 cm; đăng xuất không gọi backend (chỉ xóa session_state). |
| `tt_uc01_dang_nhap_dang_xuat_phan2.png` | UC1 | Mô hình tuần tự chức năng đăng nhập, đăng xuất (phần 2: xác thực và kết quả) | 16.3 × 14.4 | Xem ghi chú ở hình phần 1. |
| `tt_uc01_dang_nhap_dang_xuat_phan3.png` | UC1 | Mô hình tuần tự chức năng đăng nhập, đăng xuất (phần 3: đăng xuất) | 16.3 × 7.1 | Xem ghi chú ở hình phần 1. |
| `tt_uc02_du_an.png` | UC2 | Mô hình tuần tự chức năng tạo và quản lý dự án (phần 1: xem danh sách, tạo) | 16.3 × 15.0 | Tách 3 hình theo thao tác (tạo, sửa, xóa). |
| `tt_uc02_du_an_phan2.png` | UC2 | Mô hình tuần tự chức năng tạo và quản lý dự án (phần 2: sửa tên) | 16.3 × 14.4 | Xem ghi chú ở hình phần 1. |
| `tt_uc02_du_an_phan3.png` | UC2 | Mô hình tuần tự chức năng tạo và quản lý dự án (phần 3: xóa) | 16.3 × 15.3 | Xem ghi chú ở hình phần 1. |
| `tt_uc03_tai_dataset.png` | UC3 | Mô hình tuần tự chức năng tải dataset CSV/Excel (phần 1: tải tệp một lần) | 16.3 × 17.1 | Tách 4 hình: tải một lần, chọn sheet, CSV lớn (gửi phần), CSV lớn (hoàn tất, hủy phiên). Giao diện chưa có nút người dùng tự hủy phiên. |
| `tt_uc03_tai_dataset_phan2.png` | UC3 | Mô hình tuần tự chức năng tải dataset CSV/Excel (phần 2: chọn sheet Excel) | 16.3 × 15.0 | Xem ghi chú ở hình phần 1. |
| `tt_uc03_tai_dataset_phan3.png` | UC3 | Mô hình tuần tự chức năng tải dataset CSV/Excel (phần 3: CSV lớn, mở phiên và gửi từng phần) | 16.3 × 15.6 | Xem ghi chú ở hình phần 1. |
| `tt_uc03_tai_dataset_phan4.png` | UC3 | Mô hình tuần tự chức năng tải dataset CSV/Excel (phần 4: CSV lớn, hoàn tất và hủy phiên) | 16.3 × 19.6 | Xem ghi chú ở hình phần 1. |
| `tt_uc04_thong_ke_loi_diem.png` | UC4 | Mô hình tuần tự chức năng xem thống kê cột, lỗi đã phát hiện và điểm chất lượng (phần 1: chạy phân tích) | 16.3 × 16.8 | Tách 2 hình (phân tích; xem kết quả). |
| `tt_uc04_thong_ke_loi_diem_phan2.png` | UC4 | Mô hình tuần tự chức năng xem thống kê cột, lỗi đã phát hiện và điểm chất lượng (phần 2: xem điểm, lỗi, thống kê, biểu đồ) | 16.3 × 15.0 | Xem ghi chú ở hình phần 1. |
| `tt_uc05_anh_xa_cot.png` | UC5 | Mô hình tuần tự chức năng ánh xạ tên cột về bộ cột chuẩn (phần 1: gợi ý ánh xạ) | 16.6 × 21.8 | Xác nhận ánh xạ chỉ tạo bước rename_column ở giao diện, KHÔNG ghi CSDL (bảng column_mappings chưa dùng); hình phần 2 phản ánh đúng. |
| `tt_uc05_anh_xa_cot_phan2.png` | UC5 | Mô hình tuần tự chức năng ánh xạ tên cột về bộ cột chuẩn (phần 2: chỉnh và xác nhận) | 16.3 × 15.3 | Xem ghi chú ở hình phần 1. |
| `tt_uc06_goi_y_lam_sach.png` | UC6 | Mô hình tuần tự chức năng nhận và duyệt gợi ý làm sạch (phần 1: mở trang, bắt đầu sinh gợi ý) | 16.3 × 17.4 | Tách 3 hình (nhánh AI dài). Giao diện nhận X-AI-Status disabled / fallback / used. |
| `tt_uc06_goi_y_lam_sach_phan2.png` | UC6 | Mô hình tuần tự chức năng nhận và duyệt gợi ý làm sạch (phần 2: nhánh AI, lưu gợi ý) | 16.3 × 19.0 | Xem ghi chú ở hình phần 1. |
| `tt_uc06_goi_y_lam_sach_phan3.png` | UC6 | Mô hình tuần tự chức năng nhận và duyệt gợi ý làm sạch (phần 3: chấp nhận, từ chối) | 16.3 × 12.5 | Xem ghi chú ở hình phần 1. |
| `tt_uc07_thu_vien_quy_tac.png` | UC7 | Mô hình tuần tự chức năng Thư viện quy tắc (phần 1: xem, soạn, lưu) | 16.3 × 20.2 | Tách 3 hình. Nhập/xuất JSON và Dùng chỉ ở giao diện. Giao diện chỉ có Xóa cho quy tắc dự án. Có thêm Mở để sửa (không có trong danh sách yêu cầu). |
| `tt_uc07_thu_vien_quy_tac_phan2.png` | UC7 | Mô hình tuần tự chức năng Thư viện quy tắc (phần 2: nhập/xuất JSON, dùng, mở để sửa) | 16.3 × 20.5 | Xem ghi chú ở hình phần 1. |
| `tt_uc07_thu_vien_quy_tac_phan3.png` | UC7 | Mô hình tuần tự chức năng Thư viện quy tắc (phần 3: xóa) | 16.3 × 17.4 | Xem ghi chú ở hình phần 1. |
| `tt_uc08_xem_truoc_ap_dung.png` | UC8 | Mô hình tuần tự chức năng xem trước và áp dụng thay đổi (phần 1: xem trước) | 16.3 × 18.6 | Tách 2 hình. Khóa dòng dataset (FOR UPDATE) chỉ tuần tự hóa, không có nhánh lỗi riêng. Bắt buộc xem trước chỉ ở giao diện. |
| `tt_uc08_xem_truoc_ap_dung_phan2.png` | UC8 | Mô hình tuần tự chức năng xem trước và áp dụng thay đổi (phần 2: áp dụng) | 16.3 × 19.5 | Xem ghi chú ở hình phần 1. |
| `tt_uc09_hoan_tac_khoi_phuc.png` | UC9 | Mô hình tuần tự chức năng hoàn tác, làm lại, khôi phục phiên bản (phần 1: mở trang, hoàn tác) | 16.3 × 15.0 | Tách 2 hình. Khôi phục không có hộp thoại xác nhận. |
| `tt_uc09_hoan_tac_khoi_phuc_phan2.png` | UC9 | Mô hình tuần tự chức năng hoàn tác, làm lại, khôi phục phiên bản (phần 2: làm lại, khôi phục) | 16.3 × 20.4 | Xem ghi chú ở hình phần 1. |
| `tt_uc10_xuat_du_lieu.png` | UC10 | Mô hình tuần tự chức năng xuất dữ liệu CSV/Excel (phần 1: xuất CSV) | 16.3 × 14.7 | Tách 2 hình (CSV; Excel). Giao diện báo trước khi vượt 1.048.575 dòng; backend cũng trả 422. |
| `tt_uc10_xuat_du_lieu_phan2.png` | UC10 | Mô hình tuần tự chức năng xuất dữ liệu CSV/Excel (phần 2: xuất Excel) | 16.3 × 19.9 | Xem ghi chú ở hình phần 1. |
| `tt_uc11_doi_mat_khau.png` | UC11 | Mô hình tuần tự chức năng đổi mật khẩu (phần 1: kiểm tra dữ liệu, giới hạn, mật khẩu cũ) | 16.3 × 19.5 | Tách 2 hình (nhánh lỗi; thành công). |
| `tt_uc11_doi_mat_khau_phan2.png` | UC11 | Mô hình tuần tự chức năng đổi mật khẩu (phần 2: đổi thành công) | 16.3 × 8.3 | Xem ghi chú ở hình phần 1. |
| `tt_uc11_xem_nhat_ky.png` | UC11 | Mô hình tuần tự chức năng xem nhật ký hoạt động | 16.3 × 18.0 | Giao diện lọc ở phía client; backend chỉ giới hạn 1000 dòng. |
| `tt_uc12_quan_ly_nguoi_dung.png` | UC12 | Mô hình tuần tự chức năng quản lý người dùng (phần 1: xem danh sách, lọc) | 16.3 × 12.9 | Tách 4 hình (xem/lọc; khóa; đổi quyền; đặt lại mật khẩu). |
| `tt_uc12_quan_ly_nguoi_dung_phan2.png` | UC12 | Mô hình tuần tự chức năng quản lý người dùng (phần 2: khóa / mở khóa) | 16.3 × 15.8 | Xem ghi chú ở hình phần 1. |
| `tt_uc12_quan_ly_nguoi_dung_phan3.png` | UC12 | Mô hình tuần tự chức năng quản lý người dùng (phần 3: đổi quyền) | 16.3 × 12.2 | Xem ghi chú ở hình phần 1. |
| `tt_uc12_quan_ly_nguoi_dung_phan4.png` | UC12 | Mô hình tuần tự chức năng quản lý người dùng (phần 4: đặt lại mật khẩu) | 16.5 × 13.5 | Xem ghi chú ở hình phần 1. |
| `tt_uc13_thong_ke_nhat_ky.png` | UC13 | Mô hình tuần tự chức năng xem thống kê và nhật ký toàn hệ thống (phần 1: thống kê hệ thống) | 16.3 × 14.7 | Nhánh giao diện chưa có điểm chất lượng không vẽ vì backend luôn trả số (0,0 nếu chưa có). |
| `tt_uc13_thong_ke_nhat_ky_phan2.png` | UC13 | Mô hình tuần tự chức năng xem thống kê và nhật ký toàn hệ thống (phần 2: nhật ký toàn hệ thống) | 16.3 × 14.4 | Xem ghi chú ở hình phần 1. |

## Hình bị tách (lý do)
Mô hình tuần tự có nhiều nhánh lồng nhau nên khi gộp vượt 22 cm; biểu đồ hoạt động UC3, UC7, UC12 tách vì có quá nhiều thao tác. Không bỏ bước hay thông điệp nào có trong code để cho vừa.

## Thao tác trong danh sách yêu cầu mà code KHÔNG có hoặc khác
- **UC3 – hủy phiên tải do người dùng:** giao diện không có nút Hủy; `DELETE /datasets/uploads/{id}` chỉ được gọi tự động khi lỗi khác "thiếu phần" (đã vẽ đúng như vậy).
- **UC5 – lưu ánh xạ vào CSDL:** không có (chỉ tạo bước `rename_column` ở giao diện).
- **UC8 – "dataset đang bị khóa":** chỉ có khóa dòng `FOR UPDATE` tuần tự hóa, không có thông báo hay mã lỗi riêng.
- **UC9 – hộp thoại xác nhận khôi phục:** không có.
- **UC7 – xóa quy tắc hệ thống từ giao diện:** giao diện không có; chỉ backend cho admin xóa.
- **UC13 – nhánh "chưa có điểm chất lượng":** giao diện có nhưng backend luôn trả số nên không xảy ra; không vẽ.

## Thao tác có trong code nhưng danh sách yêu cầu thiếu (đã vẽ thêm)
- UC7: **Mở để sửa** quy tắc của dự án (nạp vào trình soạn; lưu sẽ tạo quy tắc mới).
- UC4: nút **Phân tích lại**; UC6: **Chấp nhận tất cả chưa duyệt** (vòng lặp ở hình tuần tự phần 3).
- UC1: đăng nhập có nhánh **429** (giới hạn số lần sai) và hai nhánh **401** (sai thông tin / tài khoản bị khóa; giao diện hiển thị một câu chung).

## Điểm khác với chữ trong báo cáo (không sửa báo cáo)
- Mục 3.1.5 viết "Các thao tác ghi dữ liệu đều được ghi vào nhật ký": thực tế profiling và gợi ý ánh xạ không ghi nhật ký; ánh xạ cũng không ghi CSDL.
- Bảng 3.3 gộp "Xem nhật ký hoạt động; đổi mật khẩu" thành UC11: đã tách thành hai chức năng theo yêu cầu.
- Hình vẽ theo backend: xóa dự án có dọn tệp lưu trữ sau khi commit; lỗi dọn tệp chỉ ghi cảnh báo, không làm hỏng thao tác.
