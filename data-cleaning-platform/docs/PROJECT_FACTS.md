# PROJECT_FACTS – Dữ kiện thực tế của dự án (phục vụ viết báo cáo)

> Tài liệu này CHỈ ghi những gì tìm thấy trong repo (đọc ngày 30/11/2026, nhánh `main`, commit `f7073b4`).
> Đường dẫn tính từ thư mục `data-cleaning-platform/`. Mục nào không có bằng chứng được ghi là "chưa rõ".

## 0. Vấn đề cần lưu ý trước khi sang Bước 2

1. **Không tìm thấy file mẫu `docs/Mau_Bao_cao_LTPY.docx`** (đã tìm trong repo và thư mục gốc; chỉ có `docs/bao-cao/bao-cao-task2.docx` là báo cáo Task 2 của nhóm, không phải mẫu). Bước 2 yêu cầu mở file mẫu để giữ trang bìa, logo, bảng nhóm, bảng cán bộ chấm thi nên **cần bạn cung cấp file mẫu**.
2. **Repo không có thư mục `docs/` ở gốc**; thư mục `docs/` thật nằm ở `data-cleaning-platform/docs/`. Tôi đặt các file mới ở đó. Nếu bạn muốn đặt chỗ khác, hãy báo.
3. Working tree đang có 1 file sửa chưa commit từ trước phiên này: `backend/app/services/profiling/values.py` (không phải do tôi sửa; tôi không đụng vào).

## 1. Tên đề tài và mục đích

- **Tên sản phẩm:** Data Cleaning Platform (tên hiển thị "DataClean") – `frontend/components/navigation.py:7-9`.
- **Tên đề tài (theo tài liệu Task 1 của nhóm):** "Nền tảng Data Cleaning Excel/CSV có AI gợi ý chuẩn hóa" – Đề tài nhóm 12, "Đề tài AI 2" (`docs/task1_phan_tich_bai_toan_va_kien_truc.md:3`). Cùng câu này nằm ở `PRODUCT_TAGLINE` (navigation.py:9). **Cần bạn xác nhận đây là tên đề tài chính thức.**
- **Mục đích** (`README.md:1-8`): người dùng tải file Excel/CSV; hệ thống phân tích cấu trúc cột (profiling), phát hiện lỗi (trùng lặp, thiếu dữ liệu, ngoại lai, sai định dạng ngày/số điện thoại/email/số, không nhất quán), gợi ý quy tắc làm sạch dạng JSON, cho xem trước trước/sau rồi mới áp dụng; có quản lý phiên bản (hoàn tác/làm lại), nhật ký hoạt động, điểm chất lượng dữ liệu, xuất CSV/Excel.
- **Nguyên tắc cốt lõi:** AI chỉ sinh rule JSON, không sinh code để `exec()`; chỉ Rule Engine (Pandas) được sửa dữ liệu (`README.md:10-11`, `docs/rule_dsl.md:3-4`).
- **Ràng buộc đề (Task 1, slide 2):** web deploy online, có đăng nhập, phân quyền, giao diện hoàn chỉnh (`docs/task1...md`, slide 2). Lưu ý: **chưa deploy online** (xem mục 9).

## 2. Công nghệ thực tế (kèm bằng chứng)

| Hạng mục | Công nghệ / phiên bản | Bằng chứng |
|---|---|---|
| Ngôn ngữ | Python 3.11 | `backend/Dockerfile:1` (`FROM python:3.11-slim`); README "Python 3.11" |
| Backend web | FastAPI 0.115.6, Uvicorn 0.34.0 | `backend/requirements.txt:2-3` |
| Validate/cấu hình | Pydantic 2.10.4, pydantic-settings 2.7.1 | `requirements.txt:4-5`; `app/core/config.py` |
| ORM / migration | SQLAlchemy 2.0.36, Alembic 1.14.0, psycopg 3.2.3 | `requirements.txt:8-10`; `backend/alembic/` |
| CSDL | PostgreSQL 16 (kiểu JSONB) | `docker-compose.yml:2-3` (`image: postgres:16`); models dùng `JSONB` |
| Xác thực | JWT (PyJWT 2.10.1), băm mật khẩu bcrypt (passlib 1.7.4 + bcrypt 4.0.1) | `requirements.txt:13-17`; `app/core/security.py` |
| Xử lý dữ liệu | pandas 2.2.3, numpy 2.2.1, pyarrow 18.1.0 (lưu Parquet), openpyxl 3.1.5, xlrd 2.0.1 | `requirements.txt:20-24`; `services/storage.py:159` (`save_dataframe_as_parquet`) |
| Phát hiện/chuẩn hóa | charset-normalizer (dò encoding), python-dateutil (ngày), phonenumbers (SĐT), email-validator, rapidfuzz (so khớp gần đúng), Unidecode (bỏ dấu) | `requirements.txt:25-30` |
| Lưu trữ file | Thư mục local (mặc định) hoặc S3-compatible qua boto3 1.35.90 | `requirements.txt:33`; `services/storage.py`; `.env.example` (mục Storage) |
| AI (tùy chọn) | anthropic 0.40.0 (mặc định, model `claude-haiku-5-5`), openai 1.58.1, tenacity 9.0.0 (thử lại) | `requirements.txt:36-38`; `core/config.py:32-33`; `services/ai/client.py` |
| HTTP/upload | httpx 0.28.1, python-multipart 0.0.20 | `requirements.txt:41-42` |
| Frontend | Streamlit 1.41.1, Plotly 5.24.1, httpx 0.28.1, pandas 2.2.3 | `frontend/requirements.txt:2-5` |
| Container | Docker + Docker Compose (3 dịch vụ: postgres, backend, frontend; 2 volume) | `docker-compose.yml` |
| Kiểm thử/lint | pytest 8.3.4, ruff 0.8.4, black 24.10.0 | `backend/requirements-dev.txt` |
| CI | GitHub Actions (job backend, frontend) | `../.github/workflows/test.yml` |

Ghi chú: `openpyxl` ở frontend chỉ dùng cho chế độ mock (`frontend/requirements.txt:6`).

## 3. Tác nhân (actor) có trong code

| Tác nhân | Bằng chứng |
|---|---|
| **Người dùng (`user`)** – đăng ký, quản lý dự án/dataset của chính mình | `models/user.py` (`role` mặc định `"user"`); `docs/permissions.md` |
| **Quản trị viên (`admin`)** – thêm: xem mọi dự án, quản lý người dùng, thống kê, nhật ký toàn hệ thống | `core/deps.py::require_admin`; `api/v1/admin.py`; `api/v1/audit.py:28` |
| **AI Provider (hệ thống ngoài: Anthropic/OpenAI)** – chỉ đề xuất rule JSON | `services/ai/client.py`; Task 1 slide 4 |
| (Không có tác nhân "viewer" thực sự: bảng `project_members` có cột `role` mặc định `viewer` nhưng **không code nào dùng** – xem mục 9) | `models/project_member.py`; grep không thấy import ngoài `models/` |

Ma trận quyền chi tiết: `docs/permissions.md`. Quyền kiểm tra ở backend qua `services/access.py` (`get_owned_project/dataset/version/suggestion`); test `tests/integration/test_data_isolation.py`.

## 4. Chức năng ĐÃ cài đặt (có route/hàm)

Tất cả route có tiền tố `/api/v1` (`api/v1/router.py`). Trạng thái "đã cài" dựa trên code đã đọc + `docs/BACKEND_TODO.md` (bảng trạng thái) + có test tương ứng ở `backend/tests/integration/`. **Tôi chưa chạy lại bộ test trong phiên này**, nên số test chỉ dẫn lại từ README/BACKEND_TODO.

### 4.1 Xác thực và tài khoản (`api/v1/auth.py`)
| Chức năng | Route / hàm |
|---|---|
| Đăng ký | `POST /auth/register` (auth.py:28) |
| Đăng nhập, cấp JWT | `POST /auth/login` (auth.py:56) |
| Thông tin tài khoản | `GET /auth/me` (auth.py:84) |
| Đổi mật khẩu (trả token mới, vô hiệu token cũ qua `users.password_changed_at`) | `POST /auth/change-password` (auth.py:90) |
| Chặn dò mật khẩu: >5 lần sai/15 phút theo (email, IP) → 429; trần theo IP | `services/login_throttle.py` (`ensure_not_locked`, `record_failure`) |

### 4.2 Dự án (`api/v1/projects.py`)
`GET/POST /projects`, `GET/PUT/DELETE /projects/{id}`, `GET /projects/{id}/datasets`. Danh sách kèm `dataset_count` và `average_quality_score` (BACKEND_TODO #6).

### 4.3 Tải dữ liệu và phiên bản dataset (`api/v1/datasets.py`, `services/ingestion/`, `services/dataset_service.py`)
- Tải file nhỏ: `POST /datasets/upload` (datasets.py:58). CSV/Excel (`.xlsx`, `.xls` – `xlrd` có trong requirements); Excel chọn sheet: `POST /datasets/{id}/select-sheet` (datasets.py:223).
- Tải CSV lớn theo từng phần (≤200 MB, mỗi phần 8 MB, kiểm SHA-256): `POST /datasets/uploads`, `PUT /datasets/uploads/{id}/parts/{index}`, `POST .../complete`, `DELETE .../uploads/{id}` (datasets.py:99-166; `services/upload_sessions.py`; `ingestion/csv_stream.py`).
- Tự dò encoding (`ingestion/encoding.py`), dấu phân cách (`delimiter.py`), dòng tiêu đề (`header_detect.py`); kiểm tra chữ ký file (`reader.py::check_file_signature`); giới hạn 1.000.000 dòng/500 cột.
- Xem dataset, danh sách phiên bản, dòng dữ liệu phân trang: `GET /datasets/{id}`, `/versions`, `/versions/{vid}/rows` (datasets.py:175-196).

### 4.4 Profiling và phát hiện lỗi (`api/v1/profiling.py`, `services/profiling/`, `services/detectors/`)
- `POST /profiling/{version_id}/run`, `GET /profiling/{version_id}`, `GET /profiling/{version_id}/issues`.
- Suy luận kiểu cột: `INFERRED_TYPES = integer, float, date, phone, email, boolean, text` (`profiling/type_inference.py:10`).
- 9 detector trong `services/detectors/`: `MissingDetector`, `DuplicatesDetector` (chính xác + gần đúng bằng rapidfuzz), `OutliersDetector` (IQR/Z-score), `DatesDetector`, `PhonesDetector`, `EmailsDetector`, `NumbersDetector`, `InconsistencyDetector`, `WhitespaceCaseDetector`.
- Loại lỗi (ràng buộc CSDL `ck_data_issues_issue_type`): `duplicate, missing, outlier, invalid_format, type_mismatch, inconsistent` (`models/data_issue.py:19-28`); mức độ `low|medium|high`.

### 4.5 Gợi ý làm sạch (`api/v1/suggestions.py`, `services/ai/`)
- `POST /suggestions/generate`, `GET /suggestions/by-version/{id}`, `POST /suggestions/{id}/decision` (chấp nhận/từ chối).
- Gợi ý theo quy tắc luôn chạy (`ai/suggester.py::baseline_suggestions`, nguồn `rule_engine`); thêm gợi ý nguồn `ai` khi có khóa API (`ai_suggestions`, `merge_proposals`).
- An toàn AI: che dữ liệu mẫu trước khi gửi (`ai/masking.py`), validator rule JSON (`ai/validator.py::validate_ai_rule_json`), thử lại tối đa (`tenacity`), hết giờ `AI_TIMEOUT_SECONDS`, ghi `ai_requests` chỉ số liệu không ghi dữ liệu/khóa (`ai/service.py:1-7`), header `X-AI-Status` = `used|disabled|fallback` (`ai/service.py:21-24`).
- Giải thích lỗi: `ai/explainer.py::explain_issue`.

### 4.6 Mapping cột (`api/v1/mapping.py`, `services/mapping/`)
`POST /mapping/{version_id}/suggest` – so khớp tên cột nguồn với danh sách cột chuẩn bằng từ điển đồng nghĩa (`data/column_synonyms.json`), bỏ dấu/chuẩn hóa (`mapping/normalizer.py`), khớp gần đúng (`matcher.py::match_columns`), hỏi AI cho cột còn lại (`ai/mapper.py`). **Không lưu mapping vào CSDL** (xem mục 9).

### 4.7 Rule Engine và DSL (`services/rules/`, `schemas/rule.py`)
13 op đã đăng ký bằng `@register(...)`: `rename_column`, `drop_column`, `standardize_phone`, `standardize_email`, `standardize_date`, `fill_missing`, `flag_outliers`, `drop_duplicates`, `drop_rows_where`, `trim_whitespace`, `change_case`, `replace_values`, `cast_type` (`services/rules/ops/*.py`). Đặc tả: `docs/rule_dsl.md`.

### 4.8 Xem trước, áp dụng, phiên bản (`api/v1/preview.py`, `api/v1/versions.py`, `services/preview.py`, `services/versioning.py`)
`POST /preview` (dry-run, trả `diffs`), `POST /versions/{dataset_id}/apply`, `/undo`, `/redo`, `/restore/{version_id}`. Mỗi lần áp dụng tạo phiên bản mới (Parquet), ghi `cleaning_operations`, khóa dataset khi thao tác (`versioning.py::_lock_dataset`).

### 4.9 Điểm chất lượng và xuất dữ liệu (`api/v1/quality.py`, `api/v1/export.py`, `services/quality.py`, `services/report.py`)
- `GET /quality/{version_id}`: 4 thành phần (đầy đủ 0,3; duy nhất 0,2; hợp lệ 0,3; nhất quán 0,2) → điểm 0–100 (`docs/quality_score.md`).
- `GET /export/{version_id}/csv` (UTF-8-BOM), `GET /export/{version_id}/excel` (3 sheet: Dữ liệu, Báo cáo chất lượng, Lỗi đã phát hiện; trần 1.048.575 dòng).

### 4.10 Thư viện quy tắc (`api/v1/rules.py`)
`GET|POST /rules/by-project/{project_id}`, `DELETE /rules/{rule_id}` – lưu rule mẫu theo dự án; frontend có trang "Thư viện quy tắc" (nhập/xuất JSON).

### 4.11 Nhật ký hoạt động (`api/v1/audit.py`, `services/audit.py`)
`GET /audit/me`, `GET /audit/all` (admin). Ghi các hành động như `dataset.upload`, `version.apply_rule`, `suggestion.accept`, `auth.login_failed`, `user.lock`… (BACKEND_TODO §1.9 và permissions.md).

### 4.12 Quản trị (admin) (`api/v1/admin.py`, `services/user_admin.py`, `services/system_stats.py`)
`GET /admin/users`, `PATCH /admin/users/{id}` (khóa/mở khóa, đổi quyền; không cho mất admin cuối cùng – 409), `POST /admin/users/{id}/reset-password` (mật khẩu tạm hiện một lần), `GET /admin/stats`.

### 4.13 Khác
- `GET /health` (`main.py:61`). Dọn phiên tải dở khi khởi động (`main.py` lifespan).
- Script: `backend/scripts/seed.py` (2 tài khoản demo + dự án mẫu), `create_admin.py`, `scripts/reset-demo.ps1|.sh`.

## 5. Cấu trúc thư mục và kiến trúc

```
PROJECT-LTPY-TRUA-T6/
├─ .github/workflows/test.yml        # CI (gốc repo)
└─ data-cleaning-platform/
   ├─ backend/                       # FastAPI
   │  ├─ app/
   │  │  ├─ api/v1/                  # 13 router (auth, admin, projects, datasets, profiling, suggestions, mapping, preview, versions, rules, quality, export, audit)
   │  │  ├─ core/                    # config, database, deps, security, permissions, exceptions, logging
   │  │  ├─ models/                  # 16 model SQLAlchemy
   │  │  ├─ schemas/                 # Pydantic
   │  │  ├─ repositories/            # truy vấn (user, project, dataset, suggestion, quality, audit)
   │  │  ├─ services/                # ai, detectors, ingestion, mapping, profiling, rules(+ops), storage, versioning, quality, export...
   │  │  ├─ workers/tasks.py         # CHƯA cài (NotImplementedError)
   │  │  └─ data/                    # null_tokens.json, column_synonyms.json, provinces_vn.json
   │  ├─ alembic/versions/           # 0001, 0003, 0004
   │  ├─ tests/ (unit, integration)  # ~676 hàm test cả backend + frontend (đếm bằng grep)
   │  └─ scripts/                    # seed.py, create_admin.py
   ├─ frontend/                      # Streamlit
   │  ├─ app.py, state.py, api_client.py
   │  ├─ views/ (14 trang), components/ (~24 module), assets/ (logo.svg, styles.css)
   │  └─ mock_*.py                   # dữ liệu mẫu (FRONTEND_MOCK=1)
   ├─ docs/                          # tài liệu, ảnh chụp màn hình, báo cáo Task 2
   ├─ sample_data/                   # khach_hang_ban.csv, khach_hang_tieu_de_khac.csv, nhan_su_ban.xlsx
   ├─ docker-compose.yml, Makefile, .env.example
```

**Kiến trúc:** Streamlit (cổng 8501) → gọi REST API qua `httpx` (`frontend/api_client.py`, URL `BACKEND_URL`) → FastAPI (cổng 8000), kiến trúc nhiều lớp `api → services → repositories → models` → PostgreSQL (siêu dữ liệu) + kho file (Parquet/file gốc, local hoặc S3) + AI Provider (tùy chọn). Sơ đồ chi tiết nằm ở `docs/flow-diagram.md` (Mermaid). **Lưu ý:** `docs/architecture.md` còn là dàn ý TODO, không dùng làm nguồn.

Luồng chính: Upload → Ingestion → Profiling → Detectors → Gợi ý (rule/AI) → Validator → Preview (dry-run) → Xác nhận → Rule Engine → Phiên bản mới → Audit/Quality/Export (`docs/task1...md` slide 5; `README.md` kịch bản demo).

## 6. Mô hình dữ liệu (16 bảng – `alembic/versions/0001_initial_schema.py` + model)

| Bảng | Thuộc tính chính | Quan hệ |
|---|---|---|
| `users` | id, email (unique), password_hash, full_name, role (admin/user), is_active, password_changed_at, created_at, updated_at | 1–N `projects` |
| `projects` | id, name, description, owner_id, created_at, updated_at | N–1 `users`; 1–N `datasets`, `rules`, `project_members`, `column_mappings` |
| `project_members` | id, project_id, user_id, role (viewer…), created_at; unique(project_id, user_id) | N–1 projects, users |
| `datasets` | id, project_id, name, original_filename, file_type, file_size, encoding, sheet_name, current_version_id, uploaded_by, created_at, updated_at | N–1 projects; 1–N `dataset_versions` |
| `dataset_versions` | id, dataset_id, version_number, parent_version_id (cây phiên bản), storage_path, row_count, column_count, change_summary, created_by, created_at | N–1 datasets; tự tham chiếu; 1–N `schema_profiles`, `data_issues`, `suggestions`; 1–1 `quality_reports`; 1–N `exports` |
| `schema_profiles` | id, version_id, column_name, column_index, inferred_type, null_count, unique_count, null_ratio, unique_ratio, min_value, max_value, mean_value, sample_values (JSONB), detected_format | N–1 dataset_versions |
| `data_issues` | id, version_id, row_index, column_name, issue_type, severity, current_value, message, status (open/fixed/ignored), affected_count, details (JSONB) | N–1 dataset_versions |
| `suggestions` | id, version_id, issue_id, suggestion_type (fix/rule/column_mapping), source (ai/rule_engine), target_column, proposed_rule (JSONB), explanation, confidence, status (pending/accepted/rejected), reviewed_by, reviewed_at | N–1 dataset_versions; N–1 data_issues |
| `rules` | id, project_id (null = quy tắc hệ thống), name, rule_type, target_column, params (JSONB), description, is_active, created_by | N–1 projects |
| `cleaning_operations` | id, from_version_id, to_version_id, rule_id, suggestion_id, operation_type, params (JSONB), rows_affected, applied_by, applied_at | N–1 dataset_versions (×2), rules, suggestions |
| `quality_reports` | id, version_id (unique), overall_score, completeness, uniqueness, validity, consistency, issue_summary (JSONB) | 1–1 dataset_versions |
| `exports` | id, version_id, format, storage_path, file_size, include_quality_report, exported_by | N–1 dataset_versions |
| `ai_requests` | id, user_id, job_id, provider, model, purpose, input_tokens, output_tokens, latency_ms, status, error_message | N–1 users, jobs |
| `audit_logs` | id, user_id, project_id, entity_type, entity_id, action, old_value, new_value (JSONB), ip_address, created_at | N–1 users, projects |
| `jobs` | id, job_type, dataset_id, version_id, status, progress, result, error_message, created_by, started_at, finished_at | **không có code dùng** |
| `column_mappings` | id, project_id, source_name, standard_name, data_type, confirmed; unique(project_id, source_name) | **không có code dùng** |

Migration: `0001_initial_schema`, `0003_data_issue_details`, `0004_user_password_changed_at` (số 0002 đã gộp vào 0001 – README, mục xử lý sự cố). Bằng chứng "dùng/không dùng": `grep` trên `backend/app` – `Job`, `ColumnMapping`, `ProjectMember` chỉ xuất hiện trong `models/`.

## 7. Màn hình / giao diện có thật

Khai báo tại `frontend/components/navigation.py` (`PAGES`); mỗi trang là một file trong `frontend/views/`. Giao diện chỉ gồm một ứng dụng Streamlit nhiều trang, tiếng Việt, chế độ sáng.

| Màn hình (tên hiển thị) | File | Dành cho |
|---|---|---|
| Đăng nhập / Đăng ký | `views/login.py` | Mọi người |
| Trang chủ | `views/home.py` | User, Admin |
| Dự án | `views/dashboard.py` | User, Admin |
| Tải lên | `views/upload.py` | User, Admin |
| Tổng quan dữ liệu | `views/overview.py` | User, Admin |
| Mapping cột | `views/mapping.py` | User, Admin |
| Làm sạch dữ liệu | `views/suggestions.py` | User, Admin |
| Thư viện quy tắc | `views/rule_library.py` | User, Admin |
| Lịch sử phiên bản | `views/history.py` | User, Admin |
| Xuất dữ liệu | `views/export.py` | User, Admin |
| Nhật ký hoạt động | `views/audit.py` | User (của mình), Admin (toàn hệ thống) |
| Tài khoản | `views/account.py` | User, Admin |
| Quản trị người dùng | `views/admin_users.py` | Chỉ Admin |
| Thống kê hệ thống | `views/admin_stats.py` | Chỉ Admin |

**Ảnh chụp thật có sẵn** trong `docs/screenshots/` (đã có thể dùng thay placeholder `[CHÈN HÌNH]`, nếu bạn đồng ý). Bộ đầy đủ nhất, chạy với backend thật: `docs/screenshots/real-backend/` (44 ảnh, có `README.md`) và `docs/screenshots/final-demo/` (26 ảnh, gồm cả Thư viện quy tắc và tải 30 MB). Quy tắc của yêu cầu là "không tự tạo ảnh giả": các ảnh này là ảnh chụp phiên chạy thật của dự án, **cần bạn quyết định có dùng chúng không**.

## 8. Kiểm thử và CI (số liệu dẫn lại từ tài liệu, chưa chạy lại)

- Test: `backend/tests/unit`, `backend/tests/integration`, `frontend/tests`. Đếm bằng grep: ~676 hàm `test_*` cả hai phần. README/BACKEND_TODO ghi "backend 327 test" (ngày 04/11/2026); memory ghi frontend 302 test. **Không dùng các số này trong báo cáo nếu chưa chạy lại `pytest`** (tôi có thể chạy, nhưng yêu cầu của bạn là không chạy lệnh làm thay đổi gì – chạy pytest cần Postgres và tạo DB test).
- Số liệu hiệu năng có trong repo (README, mục CSV lớn): file 198 MiB, 840.000 dòng: tải ~13 s, phân tích ~80 s, xuất Excel ~140 s, RAM đỉnh ~3,4 GiB. Đây là số của nhóm ghi trong README/BACKEND_NOTES, nếu dùng phải nêu đúng nguồn.
- Điểm chất lượng ví dụ: `khach_hang_ban.csv` ≈ 90,5 → ≈ 98,4 sau làm sạch (README, `docs/quality_score.md`).
- Báo cáo Task 2 có sẵn (`docs/bao-cao/bao-cao-task2.md/.docx`) – có thể chứa số liệu phát hiện lỗi; chưa đưa vào báo cáo này.

## 9. Phần dang dở / chưa hoàn thiện (có bằng chứng)

| Việc | Bằng chứng |
|---|---|
| **Chưa deploy online** – workflow deploy chỉ là khung TODO và đặt sai thư mục nên GitHub không chạy; "URL demo: TODO" | `.github/workflows/deploy.yml:3-27`; `README.md` mục "CI và deploy" và "Demo" |
| **Tác vụ nền cho file lớn chưa cài** | `backend/app/workers/tasks.py` (`raise NotImplementedError`) |
| **Chưa chạy AI thật**: khóa `ANTHROPIC_API_KEY` để trống; hệ thống chạy bằng gợi ý theo quy tắc; code AI có test với client giả (`tests/unit/test_ai_components.py`) nhưng chưa kiểm chứng với dịch vụ thật | `.env.example`; README "Bật AI"; ghi chú bàn giao trước đó |
| Mapping cột **không lưu vào CSDL**; bảng `column_mappings` có nhưng chưa dùng; xác nhận mapping = tạo bước `rename_column` | `docs/BACKEND_TODO.md` §2 #4; `views/mapping.py:1-8` |
| Chưa có nguồn **schema chuẩn của dự án** (người dùng tự nhập danh sách cột đích) | `docs/BACKEND_TODO.md` §2 #5 |
| Bảng `jobs`, `project_members` có model nhưng chưa có chức năng (chia sẻ dự án / hàng đợi tác vụ) | grep mục 6 |
| Tài liệu còn là dàn ý TODO: `architecture.md`, `api.md`, `deployment.md`, `user_guide.md`; `rule_dsl.md` thiếu ví dụ từng op | `docs/*.md` (các dòng TODO) |
| `sample_data/nhan_su_ban.xlsx` đang dùng tạm cùng cấu trúc với file khách hàng | `sample_data/README.md` cuối file |
| Tài nguyên người khác trả 403 (chưa đổi sang 404) | `docs/permissions.md`, `BACKEND_TODO.md` |
| Có chế độ mock song song (`FRONTEND_MOCK=1`, ~1.400 dòng `mock_api.py`) chỉ để xem giao diện, **không phải tính năng sản phẩm** | `frontend/api_client.py:16` |
| Quản trị chỉ trả mật khẩu tạm, chưa có kênh gửi (email) | `BACKEND_TODO.md` §1.10 |

## 10. Thông tin nhóm tìm được và còn thiếu

**Tìm được (trong `docs/task1_phan_tich_bai_toan_va_kien_truc.md`, dòng 3-5):** Nhóm 12, 3 thành viên; nhóm trưởng Châu Nhựt Tân – MSSV 2431540234 – lớp 24DHTT04. Git chỉ có một tác giả (`2431540234-arch`), 106 commit.

**Cần bạn cung cấp:**
1. **File mẫu `Mau_Bao_cao_LTPY.docx`** (bắt buộc cho Bước 2).
2. Xác nhận tên đề tài chính thức (đang lấy "Nền tảng Data Cleaning Excel/CSV có AI gợi ý chuẩn hóa").
3. Giảng viên hướng dẫn, tên trường/khoa/môn học, tháng/năm nộp.
4. Họ tên, MSSV, lớp của 2 thành viên còn lại và phân công; danh sách cán bộ chấm thi.
5. Có dùng ảnh chụp màn hình có sẵn trong `docs/screenshots/` thay cho placeholder không.
6. Có dùng số liệu hiệu năng/số test trong README không (nếu có, tôi chạy lại hoặc ghi rõ "theo README của nhóm").
7. Báo cáo viết theo hướng nào về AI: hiện chưa thử với khóa thật, nên mục kết luận sẽ ghi "đã cài đặt, chưa kiểm chứng với dịch vụ AI thật".
8. Nơi đặt kết quả: `data-cleaning-platform/docs/` (đang dùng) hay thư mục `docs/` mới ở gốc repo.
