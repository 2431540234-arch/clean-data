# REPORT_CHECK – Đối chiếu báo cáo với mã nguồn

Báo cáo: `docs/bao-cao/Bao_cao_Data_Cleaning_Platform.docx`. Mẫu dùng: `Mẫu Báo cáo LTPY.docx` ở **gốc repo** (không phải `docs/Mau_Bao_cao_LTPY.docx` như prompt nêu; đường dẫn này không tồn tại). Đường dẫn bên dưới tính từ `data-cleaning-platform/`. Số liệu mã nguồn lấy từ code đã commit (f7073b4); `profiling/values.py` đang sửa dở không được dùng.

## 1. Chức năng / công nghệ nêu trong báo cáo ↔ bằng chứng

### 1.1 Công nghệ (Chương 2)

| Mục báo cáo | Nội dung khẳng định | Bằng chứng |
|---|---|---|
| 2.1 Python | Python 3.11 | `backend/Dockerfile:1` (`FROM python:3.11-slim`) |
| 2.2 FastAPI | 13 router dưới `/api/v1`, `/health`, Swagger `/docs` | `backend/requirements.txt:2`; `backend/app/api/v1/router.py`; `backend/app/main.py:61`; `deps.py:27` (`get_current_user`), `deps.py:61` (`require_admin`) |
| 2.3 Pydantic | 2.10.4; schema `RuleStep`/`RuleSet` chặn op ngoài `ALLOWED_OPS`; cấu hình bằng pydantic-settings | `requirements.txt:4-5`; `backend/app/schemas/rule.py:24,60-83`; `core/config.py` |
| 2.4 PostgreSQL | Bản 16, kiểu JSONB, 16 bảng, Parquet lưu nội dung phiên bản | `docker-compose.yml:2-3`; `models/*.py` (`JSONB`); `alembic/versions/0001_initial_schema.py` (16 `create_table`); `services/storage.py:159` |
| 2.5 SQLAlchemy/Alembic | 2.0.36, 1.14.0, psycopg 3.2.3; migration 0001/0003/0004; CI chạy `alembic check` + downgrade | `requirements.txt:8-10`; `backend/alembic/versions/`; `../.github/workflows/test.yml` (bước Check migrations) |
| 2.6 pandas | 2.2.3; Rule Engine nhận/trả DataFrame; pyarrow lưu Parquet; trần Excel 50 MB | `requirements.txt:20-22`; `services/rules/registry.py` (chữ ký op); `core/config.py:56`; `README.md` mục CSV lớn |
| 2.7 Streamlit | 1.41.1; 14 trang; `st.navigation(position="hidden")` + `st.page_link`; gọi backend qua httpx | `frontend/requirements.txt:2`; `frontend/components/navigation.py` (`PAGES`); `frontend/app.py:4,26`; `frontend/api_client.py` |
| 2.8 Plotly | 5.24.1; plotly.express/graph_objects trong charts, quality_gauge | `frontend/requirements.txt:3`; `frontend/components/charts.py:10-11`; `quality_gauge.py:3` |
| 2.9 JWT | PyJWT, HS256, hết hạn 60 phút; từ chối token cấp trước `password_changed_at`; quyền đọc từ DB | `requirements.txt:13`; `.env.example` (JWT_*); `core/security.py:35`; `core/deps.py:51`; `docs/permissions.md` (Bảo vệ tài khoản) |
| 2.10 bcrypt | passlib 1.7.4 + bcrypt 4.0.1, lý do ghim phiên bản; mật khẩu không ghi log | `requirements.txt:14-17`; `core/security.py:14-19`; `docs/permissions.md` |
| 2.11 LLM/Anthropic | AIClient Anthropic (mặc định)/OpenAI; retry; che dữ liệu; validator; `ai_requests` chỉ số liệu; fallback; kiểm thử bằng client giả/khóa sai, chưa gọi AI thật thành công | `services/ai/client.py:14,113-119`; `ai/masking.py:11-31`; `ai/validator.py:38`; `ai/service.py:1-7,21-24`; `core/config.py:32-33`; `docs/BACKEND_NOTES.md` mục "Kiểm thử AI với khóa thật" |
| 2.12 Docker/Compose | 3 dịch vụ, healthcheck, 2 volume, `alembic upgrade head` khi khởi động | `docker-compose.yml` (toàn bộ) |

### 1.2 Chức năng / thiết kế (Chương 3)

| Mục báo cáo | Khẳng định | Bằng chứng |
|---|---|---|
| Bảng 3.1 CN1 | Đăng ký, đăng nhập, chặn dò mật khẩu 5 lần/15 phút | `api/v1/auth.py:28,56`; `services/login_throttle.py`; `core/config.py:66-68` |
| CN2 | CRUD dự án, `dataset_count`, điểm TB | `api/v1/projects.py:22-117`; `docs/BACKEND_TODO.md` §2 #6 |
| CN3 | Tải CSV/Excel, chọn sheet, tải theo phần SHA-256 | `api/v1/datasets.py:58,99-166,223`; `services/upload_sessions.py`; `ingestion/*` |
| CN4/CN5 | Profiling, 9 detector, loại lỗi | `api/v1/profiling.py:22-44`; `services/detectors/__init__.py:20-29` (`ALL_DETECTORS`); `models/data_issue.py:19-28`; `profiling/type_inference.py:10,13` (ngưỡng 0,8) |
| CN6 | Mapping: từ điển + gần đúng, AI khi có khóa, xác nhận → `rename_column` | `api/v1/mapping.py:21`; `services/mapping/matcher.py:38`; `ai/mapper.py`; `frontend/views/mapping.py:1-8` |
| CN7 | Gợi ý quy tắc luôn chạy + AI tùy chọn; chấp nhận/từ chối; header X-AI-Status | `api/v1/suggestions.py:24-67`; `ai/suggester.py:182,343`; `ai/service.py:21-24` |
| CN8 | Thư viện quy tắc (13 quy tắc hệ thống, quy tắc dự án, nhập/xuất JSON) | `api/v1/rules.py:20-74`; `frontend/views/rule_library.py`; ảnh `final-demo/18-thu-vien-quy-tac.png` ("Quy tắc hệ thống (13)") |
| CN9/CN10 | Preview dry-run, apply/undo/redo/restore, `cleaning_operations` | `api/v1/preview.py:16`; `api/v1/versions.py:17-59`; `services/versioning.py:91-201` |
| CN11 | Điểm chất lượng 4 tiêu chí; xuất CSV UTF-8-BOM và Excel 3 sheet; trần 1.048.575 dòng; vô hiệu công thức | `services/quality.py:14-18`; `api/v1/export.py:95,110`; `services/export.py:3,18,22-27`; `docs/quality_score.md` |
| CN12/CN13 | Nhật ký của mình/toàn hệ thống; đổi mật khẩu | `api/v1/audit.py:14,28`; `api/v1/auth.py:90` |
| CN14/CN15 | Quản trị user (khóa, đổi quyền, đặt lại mật khẩu tạm), thống kê | `api/v1/admin.py:19-71`; `services/user_admin.py:32-42` (không mất admin cuối); `services/system_stats.py:30` |
| 3.1.2 | Giới hạn 200/50 MB, 1.000.000 dòng, 500 cột, phần 8 MB | `core/config.py:56-63`; `README.md` mục "File CSV lớn" |
| 3.1.2 | Số liệu hiệu năng (12,7 s; 80 s; 9,7 s; 142 s; 3,4 GiB; 198 MiB/840.000 dòng/16 GiB RAM) | `docs/BACKEND_NOTES.md` bảng "Đo thực tế" (dòng ~151-159). Báo cáo ghi rõ nguồn là số do nhóm đo, chưa đo lại |
| 3.1.4 | Lớp backend api/core/models/schemas/repositories/services/workers/data | Cây thư mục `backend/app/`; `workers/tasks.py` là khung `NotImplementedError` |
| 3.1.6 | 16 bảng; `jobs`, `column_mappings`, `project_members` chưa dùng | `alembic/versions/0001_initial_schema.py`; `grep -rE "Job|ColumnMapping|ProjectMember" backend/app` chỉ khớp trong `models/` |
| 3.1.7 | 13 op | `@register(...)` trong `services/rules/ops/*.py` (rename_column, drop_column, standardize_phone, standardize_email, standardize_date, fill_missing, flag_outliers, drop_duplicates, drop_rows_where, trim_whitespace, change_case, replace_values, cast_type); tham số: `docs/rule_dsl.md` §2 |
| 3.1.7 | 3 lớp bảo vệ, không eval/exec | `schemas/rule.py:24-71`; `ai/validator.py:38`; `rules/registry.py`; `docs/rule_dsl.md` §4 |
| 3.1.8 Bảng 3.7 | OutliersDetector chỉ dùng IQR (hệ số 1,5/3,0, tối thiểu 8 giá trị) | `detectors/outliers.py:4-9,25-27`. LƯU Ý: `docs/task1...md` và vài tài liệu cũ nói thêm Z-score và "8 detector" – không khớp code, báo cáo theo code |
| 3.1.8 | Che dữ liệu khi gọi AI: email giữ ký tự đầu + tên miền, SĐT giữ 3 số đầu + 2 số cuối, tên rút gọn | `ai/masking.py:11-30` |
| 3.1.8 | Điểm 90,5 → 98,4 trên `khach_hang_ban.csv` | `docs/quality_score.md` §4; `README.md` kịch bản demo; ảnh `final-demo/06`, `15`, `12` |
| 3.1.9 | 403/401, `require_admin`, không mất admin cuối, thu hồi token | `docs/permissions.md`; `core/deps.py:61`; `services/user_admin.py:39-42` |
| 3.1.9 | 327 kiểm thử backend (04/11/2026); CI | `docs/BACKEND_TODO.md` dòng 3-4 (trích đúng nguồn, KHÔNG chạy lại); `../.github/workflows/test.yml` |
| 3.2 | 14 màn hình, thanh sáu bước | `frontend/components/navigation.py` (`PAGES`, `FLOW_KEYS`); `frontend/views/*.py` |
| 3.2.2 Làm sạch | Ba nguồn quy tắc, hàng đợi duy nhất, bắt buộc xem trước trước khi áp dụng, hộp thoại xác nhận | `frontend/views/suggestions.py:1-15` (docstring) và ảnh `final-demo/07`, `09` |
| 3.2.3 Admin | Tìm kiếm tên/email, lọc quyền/trạng thái, mật khẩu tạm hiện một lần, chặn tự khóa | `frontend/views/admin_users.py:185-187`; `docs/BACKEND_TODO.md` §1.10 |

### 1.3 Phần chưa làm (Kết luận, Hướng phát triển)

| Khẳng định | Bằng chứng |
|---|---|
| Chưa deploy online, không có URL demo | `.github/workflows/deploy.yml:3-27` (TODO); `README.md` mục "CI và deploy", "Demo" |
| Tác vụ nền chưa cài | `backend/app/workers/tasks.py` (`NotImplementedError`) |
| Chưa gọi AI thật thành công | `docs/BACKEND_NOTES.md` "Kiểm thử AI với khóa thật"; `.env.example` (khóa rỗng) |
| Mapping chưa lưu DB; chưa có nguồn cột chuẩn | `docs/BACKEND_TODO.md` §2 #4, #5 |
| Mật khẩu tạm chưa có kênh gửi | `docs/BACKEND_TODO.md` §1.10 |
| Truy cập tài nguyên người khác trả 403, chưa đổi sang 404 | `docs/permissions.md`; `BACKEND_NOTES.md` "Cải thiện sau" |
| Excel > 50 MB chưa hỗ trợ | `docs/BACKEND_NOTES.md` "Cải thiện sau" |

### 1.4 Lịch sử công nghệ (Chương 2) – mức độ kiểm chứng

Các mốc lịch sử nằm trong báo cáo; chỉ một phần được xác nhận bằng trang tài liệu chính thức đã trích. **Bạn nên tự kiểm lại các mốc ghi "chưa xác nhận" trước khi nộp.**

| Mốc | Trạng thái |
|---|---|
| Python: đầu thập niên 1990, Guido van Rossum, CWI, kế thừa ABC | Xác nhận: trang `docs.python.org/3.11/license.html` (HTTP 200, đọc phần History) |
| PostgreSQL: POSTGRES 1986 (Stonebraker), Postgres95 1994, đổi tên 1996 | Dựa trang `postgresql.org/docs/16/history.html` (HTTP 200); chưa đọc lại từng dòng trong phiên này |
| pandas: bắt đầu 2008 | Xác nhận một phần: trang overview ghi 2008; "mã nguồn mở 2009" và "panel data" chưa xác nhận |
| Pydantic lõi Rust ở v2 | Xác nhận: trang `why` nhắc Rust; mốc 2017 và 2023 chưa xác nhận |
| SQLAlchemy do Mike Bayer; Alembic cùng nhóm tác giả | Tác giả xác nhận từ trang tài liệu; "giữa thập niên 2000", "2.0 đầu 2023" chưa xác nhận |
| FastAPI 2018; Streamlit 2018/2019/Snowflake; Plotly.js mở mã 2015; Docker 2013 (dotCloud); Anthropic 2021 | Chưa xác nhận bằng trang đã trích (kiến thức chung) |
| JWT RFC 7519 tháng 5/2015; bcrypt Provos–Mazières 1999 | Khớp tiêu đề/tác giả của nguồn đã trích (URL trả HTTP 200) |

## 2. Tài liệu tham khảo (đã kiểm: mọi URL trả HTTP 200 ngày 30/11/2026; mỗi mục được trích ≥ 1 lần)

- [1] `pyhist`
- [2] `py`
- [3] `fastapi`
- [4] `pydantic`
- [5] `pghist`
- [6] `pg`
- [7] `sqla`
- [8] `alembic`
- [9] `pandas`
- [10] `parquet`
- [11] `streamlit`
- [12] `plotly`
- [13] `jwt`
- [14] `bcrypt`
- [15] `passlib`
- [16] `anthropic`
- [17] `docker`
- [18] `compose`
- [19] `gha`

## 3. Nguồn từng hình

| Hình | Tên hình trong báo cáo | Nguồn |
|---|---|---|
| Hình 3.1 | Sơ đồ ca sử dụng của hệ thống | **PLACEHOLDER** (chưa có ảnh/sơ đồ dạng ảnh trong repo) |
| Hình 3.2 | Sơ đồ kiến trúc tổng thể của hệ thống | **PLACEHOLDER** (chưa có ảnh/sơ đồ dạng ảnh trong repo) |
| Hình 3.3 | Lưu đồ luồng xử lý chính | **PLACEHOLDER** (chưa có ảnh/sơ đồ dạng ảnh trong repo) |
| Hình 3.4 | Sơ đồ quan hệ thực thể của cơ sở dữ liệu | **PLACEHOLDER** (chưa có ảnh/sơ đồ dạng ảnh trong repo) |
| Hình 3.5 | Màn hình Đăng nhập | `docs/screenshots/real-backend/01-dang-nhap.png` |
| Hình 3.6 | Màn hình Tài khoản | `docs/screenshots/empty-user/11-tai-khoan.png` |
| Hình 3.7 | Màn hình Trang chủ | `docs/screenshots/final-demo/01-trang-chu.png` |
| Hình 3.8 | Màn hình Dự án | `docs/screenshots/final-demo/03-du-an-sau-khi-tao.png` |
| Hình 3.9 | Màn hình Tải lên sau khi tải xong tệp | `docs/screenshots/final-demo/05-tai-len-ket-qua.png` |
| Hình 3.10 | Màn hình Tải lên khi tải xong một tệp CSV lớn theo từng phần | `docs/screenshots/final-demo/26-tai-30mb-hoan-tat.png` |
| Hình 3.11 | Màn hình Tổng quan dữ liệu | `docs/screenshots/final-demo/06-tong-quan.png` |
| Hình 3.12 | Màn hình Mapping cột | `docs/screenshots/final-demo/17-mapping-goi-y.png` |
| Hình 3.13 | Màn hình Làm sạch dữ liệu: danh sách gợi ý chưa duyệt | `docs/screenshots/final-demo/07-lam-sach-goi-y.png` |
| Hình 3.14 | Màn hình Làm sạch dữ liệu: hàng đợi áp dụng sau khi chấp nhận các gợi ý | `docs/screenshots/final-demo/09-lam-sach-xem-truoc.png` |
| Hình 3.15 | Màn hình Thư viện quy tắc | `docs/screenshots/final-demo/18-thu-vien-quy-tac.png` |
| Hình 3.16 | Màn hình Lịch sử phiên bản | `docs/screenshots/final-demo/12-lich-su-sau-ap-dung.png` |
| Hình 3.17 | Màn hình Xuất dữ liệu | `docs/screenshots/final-demo/15-xuat-du-lieu.png` |
| Hình 3.18 | Màn hình Nhật ký hoạt động | `docs/screenshots/final-demo/22-nhat-ky.png` |
| Hình 3.19 | Màn hình Quản trị người dùng | `docs/screenshots/final-demo/23-admin-quan-tri-nguoi-dung.png` |
| Hình 3.20 | Màn hình Thống kê hệ thống | `docs/screenshots/final-demo/24-admin-thong-ke.png` |

Ghi chú chọn ảnh: `real-backend/` chụp bằng giao diện CŨ (menu bên trái, tên "Gợi ý làm sạch"/"Dashboard") nên không khớp giao diện đã commit (menu ngang, "Làm sạch dữ liệu"/"Dự án"). Vì vậy dùng `final-demo/` (khớp code hiện tại) cho mọi màn hình; chỉ màn hình Đăng nhập lấy từ `real-backend/01-dang-nhap.png` (trang không có menu nên trùng giao diện hiện tại) và Tài khoản từ `empty-user/11-tai-khoan.png`. Màn hình Nhật ký toàn hệ thống (admin) không có ảnh giao diện mới nên chỉ mô tả bằng lời.

## 4. Placeholder còn lại cần bạn hoàn thiện

### [CẦN ĐIỀN] (tô vàng)

| Vị trí | Nội dung cần điền |
|---|---|
| Trang bìa 1 và 2 (dòng Giảng viên hướng dẫn) | `[CẦN ĐIỀN: tên giảng viên hướng dẫn]` |
| Trang bìa (dòng MSSV) và bảng Danh sách nhóm | `[CẦN ĐIỀN: MSSV thành viên 3]` |
| Trang bìa 1 và 2 (dòng Lớp) | `[CẦN ĐIỀN: mã lớp học phần, dạng 0101000864xx]` |
| Trang bìa 1 và 2 (tháng nộp; năm đã ghi 2026) | `[CẦN ĐIỀN: tháng]` |
| Bảng Danh sách nhóm, dòng 2 | `[CẦN ĐIỀN: lớp của Chu Hồ Ánh Nhi]` |
| Bảng Danh sách nhóm, dòng 3 | `[CẦN ĐIỀN: họ tên thành viên 3]` |
| Bảng Danh sách nhóm, dòng 3 | `[CẦN ĐIỀN: lớp thành viên 3]` |

### [CHÈN HÌNH] (tô vàng)

| Hình | Nội dung cần chèn |
|---|---|
| Hình 3.1 | [CHÈN HÌNH: sơ đồ use case của hệ thống với 3 tác nhân Người dùng, Quản trị viên, AI Provider, nội dung theo Bảng 3.3; tham khảo bản vẽ Mermaid ở docs/flow-diagram.md, mục 2] |
| Hình 3.2 | [CHÈN HÌNH: sơ đồ kiến trúc tổng thể: Người dùng → Streamlit (8501) → FastAPI (8000) → PostgreSQL / Kho lưu tệp (Parquet) / AI Provider; tham khảo docs/flow-diagram.md, mục 1 và mục 5.1] |
| Hình 3.3 | [CHÈN HÌNH: lưu đồ luồng xử lý chính từ Upload → Ingestion → Profiling → Detectors → Gợi ý (quy tắc/AI) → Validator → Preview → Áp dụng (Rule Engine) → Phiên bản mới → Xuất; tham khảo docs/flow-diagram.md, mục 4.1] |
| Hình 3.4 | [CHÈN HÌNH: sơ đồ ERD của 16 bảng; tham khảo bản vẽ Mermaid ở docs/flow-diagram.md, mục 3 và docs/database.md] |

## 5. Các thay đổi so với mẫu và điểm cần lưu ý

- Giữ nguyên: 2 trang bìa (bảng), logo, bảng Danh sách nhóm, bảng Cán bộ chấm thi (để trống), chữ cố định BỘ XÂY DỰNG / HỌC VIỆN HÀNG KHÔNG VIỆT NAM / KHOA CÔNG NGHỆ THÔNG TIN / BÁO CÁO ĐỒ ÁN CHUYÊN NGÀNH.
- Bảng Danh sách nhóm: mẫu có 5 dòng thành viên, nhóm có 3 người nên đã xóa 2 dòng "…" thừa.
- Mẫu không có chân trang: đã thêm số trang giữa chân trang, bắt đầu từ trang Danh mục ký hiệu (trang bìa/Danh sách nhóm không đánh số) bằng cách tách section.
- Mục lục giả (gõ tay) của mẫu được thay bằng trường TOC thật (1–3 cấp); Danh mục hình và Danh mục bảng là hai trường TOC theo trường SEQ của chú thích. **Cần bấm Update Field / References > Update Table**; các trường được đánh dấu dirty nên Word có thể tự hỏi cập nhật khi mở.
- Chú thích hình/bảng dùng trường SEQ đặt lại theo Heading 1 ("Hình 3.x", "Bảng 3.x"); số chương gõ tay vì tiêu đề chương không dùng đánh số tự động.
- Style: Heading 1 (chương, MỞ ĐẦU, KẾT LUẬN, TÀI LIỆU THAM KHẢO, PHỤ LỤC), Heading 2 (mục x.y), Heading 3 (mục x.y.z); mỗi Heading 1 ngắt trang mới. Nội dung Times New Roman 13, giãn dòng 1,5, căn đều; lề giữ như mẫu (trên/dưới/phải 2 cm, trái 3 cm); khổ giấy giữ như mẫu (Letter).
- Không thể mở Word/LibreOffice trong môi trường này nên **chưa xem được bố cục thực tế**; đã kiểm bằng python-docx (mở lại được, đếm heading, hình, bảng, trường). Hãy mở trong Word kiểm tra ngắt trang, kích thước ảnh (rộng 13 cm) và cập nhật mục lục.
- Bảng "Danh mục ký hiệu" chỉ gồm từ viết tắt thực sự xuất hiện trong nội dung: AI, API, ASGI, CI, CSV, DSL, ERD, GiB, GIL, IQR, JSON, JWT, LLM, MB, ORM, RAM, REST, RFC, SQL, UC, YAML.
- Không dùng: nội dung từ architecture.md/api.md/deployment.md/user_guide.md (dàn ý TODO); chế độ mock; tác nhân viewer; số "~676 test"; số test frontend; phân công công việc.

## 6. Xác nhận không sửa file ngoài thư mục docs/

Kết quả `git status --short` (gốc repo) sau khi dựng báo cáo:

```
M data-cleaning-platform/backend/app/services/profiling/values.py
?? "M\341\272\253u B\303\241o c\303\241o LTPY.docx"
?? data-cleaning-platform/docs/PROJECT_FACTS.md
?? data-cleaning-platform/docs/bao-cao/Bao_cao_Data_Cleaning_Platform.docx
```

- File tôi tạo/ghi trong phiên làm việc này: `data-cleaning-platform/docs/PROJECT_FACTS.md`, `data-cleaning-platform/docs/bao-cao/Bao_cao_Data_Cleaning_Platform.docx`, `data-cleaning-platform/docs/bao-cao/REPORT_CHECK.md`. Script dựng báo cáo nằm ở thư mục tạm ngoài repo.
- `backend/app/services/profiling/values.py` ở trạng thái đang sửa dở **từ trước** phiên này, tôi không đụng vào.
- File mẫu `Mẫu Báo cáo LTPY.docx` chỉ được đọc, không bị ghi đè. Không chạy pytest hay lệnh nào tạo DB.
