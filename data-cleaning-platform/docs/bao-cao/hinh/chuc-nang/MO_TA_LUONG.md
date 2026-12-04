# MO_TA_LUONG – Luồng thật trong mã nguồn (nguồn để vẽ biểu đồ hoạt động và mô hình tuần tự)

Đường dẫn tính từ `data-cleaning-platform/`. Mã lỗi nghiệp vụ trong `backend/app/core/exceptions.py`: `AppError` 400, `UnauthorizedError` 401, `ForbiddenError` 403, `NotFoundError` 404, `ConflictError` 409, `ValidationAppError` 422, `PayloadTooLargeError` 413, `RateLimitError` 429.

## Quy ước chung (áp dụng cho mọi hình, không nhắc lại ở từng chức năng)
1. **Lỗi được vẽ:** kiểm tra dữ liệu ở giao diện và các mã lỗi mà backend chủ động trả (401/403/404/409/413/422 do `ValidationAppError`/429). **Không vẽ:** lỗi 5xx/mất kết nối (`error_state` ở giao diện) và lỗi 422 tự động của Pydantic.
2. **Chức năng cần đăng nhập:** không vẽ lại bước đăng nhập. Mọi route đều qua `get_current_user` (`backend/app/core/deps.py:27-58`: thiếu token → 401 "Thiếu token xác thực."; token sai/hết hạn → 401; user không tồn tại hoặc bị khóa → 401; token cấp trước `password_changed_at` → 401). Quyền sở hữu qua `services/access.py:17-50` (`get_owned_project/dataset/version/suggestion`: không thấy → 404; không phải chủ dự án và không phải admin → 403, `core/permissions.py`). Hình chỉ vẽ các kiểm tra này thành MỘT bước "kiểm tra token và quyền" kèm nhánh 401/403/404 khi code trả về chúng.
3. **Ghi nhật ký:** vẽ đúng theo code; nhiều lần ghi riêng được gộp thành một thông điệp và ghi chú ở mục tương ứng. `log_action(..., commit=False)` nghĩa là ghi cùng giao dịch với thao tác chính (`services/audit.py:10-35`).
4. **Tên trang** lấy từ `frontend/components/navigation.py` (`PAGES`): Đăng nhập, Trang chủ, Dự án, Tải lên, Tổng quan dữ liệu, Mapping cột, Làm sạch dữ liệu, Thư viện quy tắc, Lịch sử phiên bản, Xuất dữ liệu, Nhật ký hoạt động, Tài khoản, Quản trị người dùng, Thống kê hệ thống.

---
## UC1a – Đăng ký
| # | Làn | Bước | Bằng chứng |
|---|---|---|---|
| 1 | Người dùng | Mở thẻ "Đăng ký" trên trang Đăng nhập | `frontend/views/login.py:176-184` |
| 2 | Hệ thống | Hiển thị biểu mẫu (Họ và tên, Email, Mật khẩu, Nhập lại mật khẩu) | `login.py:112-130` |
| 3 | Người dùng | Nhập và nhấn "Tạo tài khoản" | `login.py:128-132` |
| 4 | Hệ thống | Kiểm tra ở giao diện: họ tên trống; email trống/sai dạng; mật khẩu < 8 ký tự; nhập lại không khớp; lỗi → danh sách lỗi, nhập lại | `login.py:134-148`, `_MIN_PASSWORD_LENGTH` (dòng 15) |
| 5 | Hệ thống | `POST /api/v1/auth/register` | `login.py:149-154`, `api_client.py:168-174` |
| 6 | Hệ thống | `email.strip().lower()`; email đã có → 409 "Email đã được sử dụng." | `backend/app/api/v1/auth.py:33-35` |
| 7 | Hệ thống | Băm bcrypt, tạo user `role="user"` (commit) | `auth.py:37-43`, `repositories/user_repo.py:20-28`, `core/security.py:14` |
| 8 | Hệ thống | Ghi nhật ký `auth.register` (commit riêng) → hai lần ghi riêng, gộp thành 1 thông điệp | `auth.py:44-52` |
| 9 | Hệ thống | Cấp JWT; giao diện gọi `GET /auth/me`, lưu phiên, thông báo thành công, vào Trang chủ | `auth.py:24-25,53`, `login.py:31-35,76-79`, `state.py:20-24` |

## UC1b – Đăng nhập – đăng xuất
Đăng nhập: `login.py:82-109` → `POST /auth/login` (`auth.py:56-81`).
| # | Bước / điều kiện | Bằng chứng |
|---|---|---|
| 1 | Giao diện kiểm tra: email trống; email sai dạng; mật khẩu trống → danh sách lỗi | `login.py:92-102` |
| 2 | Backend: đã sai quá `LOGIN_MAX_ATTEMPTS`=5 lần trong `LOGIN_WINDOW_MINUTES`=15 phút theo (email, IP), hoặc ≥ 50 lần theo IP → **429** "Bạn đã thử đăng nhập sai quá nhiều lần. Vui lòng thử lại sau 15 phút." (đếm các dòng `auth.login_failed` trong `audit_logs`) | `login_throttle.py:24,35-83`, `auth.py:64`, `core/config.py:66-68` |
| 3 | Không có email hoặc sai mật khẩu → ghi `auth.login_failed` (lý do `unknown_email`/`wrong_password`) và **401** "Email hoặc mật khẩu không đúng." | `auth.py:66-75`, `login_throttle.py:86-98` |
| 4 | Tài khoản `is_active=False` → ghi `auth.login_failed` (lý do `locked`) và **401** "Tài khoản đã bị khóa." | `auth.py:76-78` |
| 5 | Giao diện: với 400/401/403/404 luôn hiện MỘT câu chung "Email hoặc mật khẩu không đúng." (không lộ email có tồn tại hay bị khóa); 429 hiện nguyên văn thông báo của backend | `login.py:15-21,65-75` |
| 6 | Thành công: ghi `auth.login`, cấp JWT; giao diện gọi `GET /auth/me`, lưu phiên, thông báo "Đăng nhập thành công. Chào mừng bạn quay lại!", vào Trang chủ | `auth.py:80-81`, `login_throttle.py:101-111`, `login.py:103-109` |

Đăng xuất: nút "Đăng xuất" ở thanh trên cùng → `logout()` xóa token, user, ngữ cảnh làm việc khỏi `session_state` (không gọi backend), thông báo "Bạn đã đăng xuất thành công." rồi `st.rerun()` (về trang Đăng nhập) — `frontend/components/header.py:131-139`, `state.py:27-31`.

## UC2 – Tạo và quản lý dự án (trang Dự án, `frontend/views/dashboard.py`; `backend/app/api/v1/projects.py`)
- **Xem danh sách:** `GET /projects` → `project_repo.list_for_user` (admin thấy tất cả, user chỉ thấy của mình), kèm số dataset và điểm chất lượng TB (`projects.py:22-37`, `project_repo.py:16-33`).
- **Tạo:** nút "Tạo dự án" mở hộp thoại; giao diện kiểm tên (`dashboard.py:29-35`): trống → "Vui lòng nhập tên dự án."; > 255 ký tự → "Tên dự án tối đa 255 ký tự." → `POST /projects` tạo dự án và ghi `project.create` cùng giao dịch (`projects.py:40-62`) → thông báo "Đã tạo dự án …" và mở dự án (`dashboard.py:44-56`).
- **Sửa:** popover "Sửa" → cùng kiểm tên → `PUT /projects/{id}`: `get_owned_project` (404/403), đổi tên, ghi `project.update` (cũ/mới) (`projects.py:88-114`, `dashboard.py:119-131`) → "Đã đổi tên project."
- **Xóa:** `confirm_button` hộp thoại "Xóa dự án?" (Hủy/Xóa) → `DELETE /projects/{id}`: kiểm quyền, ghi `project.delete`, xóa dự án kéo theo dataset, phiên bản, quy tắc và tệp lưu trữ (`projects.py:117-140`, `dashboard.py:132-153`) → "Đã xóa project."

## UC3 – Tải dataset CSV/Excel (trang Tải lên, `frontend/views/upload.py`; `backend/app/api/v1/datasets.py`)
- Giao diện: chọn dự án (chưa có dự án → trạng thái rỗng, `upload.py:160-168`), chọn tệp (csv, xlsx), "Tải lên" → `size_problem` (CSV > 200 MB: "File vượt quá 200 MB."; Excel > 50 MB: thông báo lưu thành CSV) (`components/upload_rules.py:20-34`); CSV > 20 MB → tải theo phần (`use_parts`), ngược lại tải một lần (`upload.py:34-60`).
- **Tải một lần** `POST /datasets/upload`: `get_owned_project`; không có tên tệp → 422 "Chưa chọn file."; đọc giới hạn `MAX_UPLOAD_MB`=50 → 413 "File vượt quá 50 MB." (`datasets.py:58-80,31-46`); `create_dataset_from_file` → `read_dataset_file`: đuôi không hỗ trợ → 422; kiểm chữ ký tệp, dò bảng mã, dấu phân cách, dòng tiêu đề; > 500 cột / > 1.000.000 dòng → 422 (`ingestion/reader.py:37-70,101-105,188-203`); lưu tệp gốc + Parquet, tạo `datasets` + `dataset_versions` (số 1) và ghi `dataset.upload` cùng giao dịch (`dataset_service.py:100-125`).
- **Chọn sheet:** Excel nhiều sheet (`len(sheet_names) > 1`) hiện lựa chọn; "Dùng sheet này" → `POST /datasets/{id}/select-sheet`: dataset không phải Excel → 422; sheet không tồn tại → 422; đọc lại tệp gốc, tạo lại phiên bản 1 (xóa hồ sơ/lỗi/gợi ý cũ), ghi `dataset.select_sheet` (`upload.py:110-134`, `dataset_service.py:240-275`, `datasets.py:223-236`).
- **Tải CSV lớn theo phần:** `upload_dataset_in_parts` (`api_client.py:271-306`): `POST /datasets/uploads` (project_id, filename, size, sha256) → chỉ CSV (422 "Tải theo từng phần chỉ hỗ trợ file CSV."), size ≤ 0 → 422, > 200 MB → 413, sha256 sai dạng → 422 (`datasets.py:99-117`, `upload_sessions.py:107-135`); **lặp** từng phần 8 MB: `PUT /datasets/uploads/{id}/parts/{index}` (phần > 8 MB → 413; số thứ tự/ phần rỗng → 422; SHA-256 phần không khớp → 422; tổng vượt khai báo → 422; phiên của người khác hoặc hết hạn → 404; giao diện thử lại khi mất kết nối `_PART_RETRIES`) (`datasets.py:120-132`, `upload_sessions.py:170-195`); `POST .../complete` (ghép: thiếu phần → 422 "Còn thiếu N phần…" và **giữ phiên** để gửi bù; sai cỡ phần/ dung lượng/ SHA-256 cả tệp → 422) rồi đọc CSV theo luồng (`stream_csv_to_parquet`), lưu tệp gốc + Parquet, tạo phiên bản 1, ghi `dataset.upload`; xong hoặc CSV lỗi thì xóa phiên (`datasets.py:135-163`, `upload_sessions.py:198-240`, `dataset_service.py:169-215`). Lỗi khác ngoài "thiếu phần" → giao diện gọi `DELETE /datasets/uploads/{id}` hủy phiên (`api_client.py:302-306`, `datasets.py:166-172`).

## UC4 – Xem thống kê cột, lỗi đã phát hiện và điểm chất lượng (trang Tổng quan dữ liệu, `frontend/views/overview.py`)
- Giao diện `load_profile` (`components/dataset_context.py:154-167`): `GET /profiling/{version_id}`; 404 (chưa chạy) hoặc bấm "Phân tích lại" → `POST /profiling/{version_id}/run` (`api/v1/profiling.py:22-52`).
- `run_profiling` (`services/profiling_service.py:41-80`): khóa dòng phiên bản (`FOR UPDATE`); đã có kết quả thì trả lại; không thì đọc Parquet, `profile_dataframe`, chạy 9 detector (`run_all_detectors`), lưu `schema_profiles` + `data_issues`, tính và lưu điểm chất lượng nếu chưa có.
- Sau đó giao diện: `GET /quality/{version_id}` (`quality_service.get_or_compute`), `GET /profiling/{version_id}/issues`; hiển thị KPI (số dòng, số cột, tỉ lệ thiếu, số nhóm lỗi, điểm), điểm theo 4 tiêu chí, 3 thẻ: Thống kê cột (+ chọn cột xem chi tiết), Lỗi đã phát hiện, Biểu đồ (có `GET .../versions/{vid}/rows` lấy tối đa 1000 dòng vẽ phân bố) (`overview.py:164-267`, `datasets.py:196-220`). Không có cột nào → trạng thái rỗng (`overview.py:182-190`). Quyền: `get_owned_version` (404/403).

## UC5 – Ánh xạ tên cột về bộ cột chuẩn (trang Mapping cột, `frontend/views/mapping.py`; `backend/app/api/v1/mapping.py`)
- Người dùng nhập bộ cột chuẩn (mỗi dòng một tên) hoặc "Điền ví dụ", bấm "Gợi ý mapping" → `POST /mapping/{version_id}/suggest` (`mapping.py:21-53`): tên trống → 422 "Tên cột chuẩn không được để trống."; quá 500 tên hoặc tên > 255 ký tự → 422 "Danh sách cột chuẩn quá dài."; `match_columns` (từ điển đồng nghĩa + gần đúng, mỗi cột đích dùng một lần) (`services/mapping/matcher.py:38-64`); còn cột chưa khớp và còn cột đích trống → `suggest_column_mapping_with_ai`: không có khóa → `disabled`; AI lỗi → `fallback`; AI chỉ nhận tên cột, kết quả được lọc (`services/ai/mapper.py`); header `X-AI-Status` chỉ có khi phải hỏi AI.
- Giao diện: bảng chọn cột chuẩn cho từng cột nguồn, đếm "N khớp / M cần xem lại"; hai cột nguồn đổi sang cùng tên → lỗi "Không thể có hai cột cùng tên sau khi đổi" và khóa nút xác nhận; không có cột cần đổi → "Không có cột nào cần đổi tên"; "Xác nhận và sang bước 4" tạo các bước `rename_column` lưu vào ngữ cảnh (`pending_steps`), không gọi backend lưu (`views/mapping.py:111-113,156-195`, `components/mapping_logic.py:54-58`); "Bỏ qua bước này" sang Làm sạch dữ liệu.

## UC6 – Nhận và duyệt gợi ý làm sạch (trang Làm sạch dữ liệu, `frontend/views/suggestions.py`; `backend/app/api/v1/suggestions.py`)
- Mở trang: `GET /suggestions/by-version/{version_id}`; chưa có gợi ý → trạng thái rỗng, nút "Sinh gợi ý" (`suggestions.py:422-478`).
- "Sinh gợi ý" → `POST /suggestions/generate` (`suggestions.py:24-43`, `ai/suggester.py:343-386`): `get_owned_version`; `run_profiling` (tự chạy nếu chưa có); đọc danh sách lỗi; `baseline_suggestions` (luôn chạy, nguồn `rule_engine`); `ai_suggestions`: **không có khóa API → `disabled`** (chỉ gợi ý quy tắc); có khóa → `call_ai` (che dữ liệu cá nhân, ghi `ai_requests`); **AI lỗi/hết giờ → `fallback`**; có trả lời → `validate_ai_suggestions` (loại từng gợi ý không hợp lệ; chỉ giữ gợi ý chạy được `_only_runnable`) → `used`; `merge_proposals`; xóa gợi ý cũ của phiên bản, lưu gợi ý mới (`pending`), ghi `suggestion.generate` (cùng giao dịch); trả header `X-AI-Status`. Giao diện: không có gợi ý → "Không phát hiện vấn đề cần làm sạch." / "Dữ liệu đã sạch"; hiện dòng "Gợi ý đang dùng bộ quy tắc (AI chưa bật)." (`disabled`) hoặc "AI tạm thời không phản hồi, đã dùng bộ quy tắc." (`fallback`) (`suggestions.py:79-103`).
- Duyệt: "Chấp nhận"/"Từ chối" → `POST /suggestions/{id}/decision` (`get_owned_suggestion` 404/403; đổi ý nhiều lần được; ghi `suggestion.accept`/`suggestion.reject` cùng giao dịch) (`suggestions.py:67-95`, `suggestions.py` view dòng 106-114); "Chấp nhận tất cả chưa duyệt" gọi lần lượt (dòng 117-125). Gợi ý được chấp nhận tự vào hàng đợi (`sync_accepted_suggestions`).

## UC7 – Thư viện quy tắc (trang Thư viện quy tắc, `frontend/views/rule_library.py`; `backend/app/api/v1/rules.py`)
- Xem: 13 quy tắc hệ thống (`SYSTEM_RULES`); "Dùng" đưa vào hàng đợi (`_enqueue_and_open_cleaning`, dòng 135-141). Quy tắc của dự án: `GET /rules/by-project/{id}` (`rules.py:20-29`; chưa chọn dự án → thông báo).
- **Soạn:** thêm bước (phép toán, cột, tham số JSON); "Kiểm tra hợp lệ" (`components/rule_validation.py:11-39`: ít nhất 1 bước; phép toán không hỗ trợ; thiếu cột; cột không có trong dataset; params không phải JSON object).
- **Lưu:** "Lưu quy tắc" (cần dự án, tên, hợp lệ) → `POST /rules/by-project/{id}`: quyền dự án; tên trống → 422; không có bước → 422; > `MAX_STEPS` bước → 422; lưu, ghi `rule.create` (`rules.py:32-71`) → "Đã lưu quy tắc mới. Bản cũ vẫn được giữ nguyên."
- **Xóa:** `confirm_button` "Xóa quy tắc …?" → `DELETE /rules/{id}`: không có → 404; quy tắc hệ thống chỉ admin (403 "Chỉ quản trị viên mới được xóa rule hệ thống."); quy tắc dự án qua quyền dự án; ghi `rule.delete` (`rules.py:74-110`).
- **Nhập JSON:** popover "Nhập JSON" + chọn tệp .json: không phải UTF-8 → "File JSON phải được mã hóa UTF-8."; `_parse_rule_document` lỗi → hiện lỗi; hợp lệ → nạp vào trình soạn (`rule_library.py:111-132`).
- **Xuất JSON:** nút tải xuống `ruleset.json` (`download_button`, dòng ~434-443).

## UC8 – Xem trước và áp dụng thay đổi (trang Làm sạch dữ liệu)
- "Xem trước" → `POST /preview` (`preview.py:16-27`, `services/preview.py:24-`): `get_owned_version` (404/403); dry-run trên mẫu `sample_rows` dòng đầu (1–500); nếu ≤ 200.000 dòng thì chạy thử trên toàn bộ để đếm dòng bị ảnh hưởng; `RuleError` → 422 với thông báo (cột không tồn tại, phép toán lỗi); không ghi gì. Giao diện: dòng bị ảnh hưởng, ô thay đổi, bảng khác biệt (3 tab) (`suggestions.py:612-660`). Hàng đợi đổi sau khi xem trước → "Lựa chọn đã thay đổi… Hãy bấm Xem trước lại" và khóa "Áp dụng thay đổi" (`preview_is_current`).
- "Áp dụng thay đổi" (hộp thoại "Áp dụng thay đổi?") → `POST /versions/{dataset_id}/apply` (`versions.py:17-30`, `versioning.py:91-168`): `get_owned_dataset`; **khóa dòng dataset** `SELECT … FOR UPDATE` (`_lock_dataset`: hai thao tác đồng thời được xếp tuần tự, không có nhánh lỗi riêng); lấy phiên bản hiện tại (chưa có → 422); đọc Parquet, `apply_rules`; `RuleError` → 422; kết quả 0 dòng → 422 "Kết quả không còn dòng dữ liệu nào nên không được áp dụng."; lưu Parquet phiên bản mới (n+1), tạo `dataset_versions` (cha = phiên bản cũ), mỗi bước một dòng `cleaning_operations`, ghi `version.apply_rule` cùng giao dịch; lỗi ghi DB → xóa tệp vừa lưu. Giao diện: "Đã áp dụng N bước, tạo phiên bản n." (`suggestions.py:680-715`).

## UC9 – Hoàn tác, làm lại, khôi phục phiên bản (trang Lịch sử phiên bản, `frontend/views/history.py`)
- Mở trang: `GET /datasets/{id}/versions`; nút Hoàn tác/Làm lại bị khóa theo `can_undo`/`can_redo` (`history.py:96-123`, `components/version_timeline.py`).
- **Hoàn tác** `POST /versions/{id}/undo`: khóa dataset; phiên bản hiện tại không có phiên bản cha → 422 "Không còn phiên bản trước để hoàn tác."; chuyển `current_version_id` về cha, ghi `version.undo` (`versioning.py:170-181`).
- **Làm lại** `POST /versions/{id}/redo`: không có phiên bản con → 422 "Không có phiên bản nào để làm lại."; chọn con có `version_number` lớn nhất; ghi `version.redo` (`versioning.py:183-199`).
- **Khôi phục** `POST /versions/{id}/restore/{version_id}`: phiên bản không thuộc dataset → 404 "Không tìm thấy phiên bản này trong dataset."; đặt làm hiện tại, ghi `version.restore` (`versioning.py:201-216`, `versions.py:59-`). Giao diện không hỏi xác nhận ở bước này; thông báo "Đã quay lại phiên bản n."/"Đã chuyển tới phiên bản n."/"Đã khôi phục phiên bản n." (`history.py:113,123,166`). Mọi thao tác không xóa phiên bản nào.

## UC10 – Xuất dữ liệu CSV/Excel (trang Xuất dữ liệu, `frontend/views/export.py`; `backend/app/api/v1/export.py`)
- Chọn phiên bản xuất; mỗi định dạng có bước "Tạo tệp …" rồi "Tải xuống" (`export.py:125-175`).
- **CSV** `GET /export/{version_id}/csv`: `get_owned_version`; đọc Parquet, vô hiệu công thức (ô bắt đầu bằng `= + - @` thêm dấu `'`), CSV UTF-8-BOM; `_record` lưu `exports` (chỉ metadata) và ghi `dataset.export` (`export.py:95-107,40-72`, `services/export.py`).
- **Excel** `GET /export/{version_id}/excel`: `ensure_fits_excel` — vượt 1.048.575 dòng → 422 (giao diện báo trước bằng `excel_row_problem`, khóa nút "Tạo tệp Excel" và gợi ý xuất CSV); lấy điểm chất lượng (`get_or_compute`) và danh sách lỗi; tạo 3 sheet "Dữ liệu", "Báo cáo chất lượng", "Lỗi đã phát hiện"; lưu `exports` + ghi `dataset.export` (`export.py:75-92,110-123`, `upload_rules.py:46-58`).

## UC11a – Xem nhật ký hoạt động (trang Nhật ký hoạt động, `frontend/views/audit.py`; `backend/app/api/v1/audit.py`)
`GET /audit/me` (mặc định 1000 dòng mới nhất trước) → giao diện lọc theo Từ ngày, Đến ngày, loại hành động ("Xóa bộ lọc"); không có bản ghi → trạng thái rỗng; không khớp bộ lọc → "Không có bản ghi nào khớp bộ lọc."; chọn một dòng xem giá trị trước/sau (không có chi tiết → "Bản ghi này không có dữ liệu chi tiết.") (`audit.py:44-100`, `audit_repo.py:12-24`).

## UC11b – Đổi mật khẩu (trang Tài khoản, `frontend/views/account.py:77-123`; `auth.py:90-125`)
Giao diện kiểm tra: mật khẩu hiện tại trống; mật khẩu mới < 8 ký tự; mới trùng cũ; nhập lại không khớp. `POST /auth/change-password`: `ensure_not_locked(change:{id}, IP)` → 429; sai mật khẩu cũ → ghi `auth.login_failed` (lý do `wrong_old_password`) và 401 "Mật khẩu cũ không đúng."; mới trùng cũ → 422 "Mật khẩu mới phải khác mật khẩu hiện tại."; hợp lệ → băm mật khẩu mới, đặt `password_changed_at`, ghi `auth.change_password` cùng giao dịch, trả `access_token` mới; mọi token cũ bị `get_current_user` từ chối (iat < password_changed_at). Giao diện nhận token mới, vẫn ở trang, thông báo "Đã đổi mật khẩu."

## UC12 – Quản lý người dùng (Quản trị viên; trang Quản trị người dùng, `frontend/views/admin_users.py`; `backend/app/api/v1/admin.py`, `services/user_admin.py`)
- Router yêu cầu `require_admin` (không phải admin → 403 "Chỉ quản trị viên mới có quyền thực hiện hành động này.").
- **Xem danh sách** `GET /admin/users`; tìm theo tên/email, lọc quyền/trạng thái; chọn một người để quản lý.
- Tài khoản của chính mình: giao diện chặn tự khóa/hạ quyền ("Đây là tài khoản của bạn…").
- **Khóa/mở khóa** (hộp thoại xác nhận) và **đổi quyền** (hộp thoại xác nhận) → `PATCH /admin/users/{id}`: không có trường nào → 422; quyền sai → 422; khóa hoặc hạ quyền admin đang hoạt động cuối cùng → **409** "Không thể … quản trị viên đang hoạt động cuối cùng."; hai thay đổi cùng một giao dịch; ghi `user.lock`/`user.unlock`/`user.change_role` (`admin.py:25-53`, `user_admin.py:11-79`).
- **Đặt lại mật khẩu** (hộp thoại xác nhận) → `POST /admin/users/{id}/reset-password`: sinh mật khẩu tạm ngẫu nhiên (`secrets`), băm, đặt `password_changed_at`, ghi `user.reset_password`; trả `new_password` hiện **một lần** (có nút "Ẩn mật khẩu") (`admin.py:56-68`, `user_admin.py:82-103`, `admin_users.py:55-70`).

## UC13 – Xem thống kê và nhật ký toàn hệ thống (Quản trị viên)
- **Thống kê** (trang Thống kê hệ thống, `frontend/views/admin_stats.py`): `GET /admin/stats` (`require_admin`) → tổng người dùng, hoạt động/khóa, quản trị viên, dự án, dataset, lượt gọi AI, điểm chất lượng TB; biểu đồ tròn và đồng hồ; "Làm mới" (`admin.py:71-76`, `services/system_stats.py`). Chưa có điểm → "Chưa có dataset nào được tính điểm chất lượng."
- **Nhật ký toàn hệ thống** (trang Nhật ký hoạt động): admin có công tắc "Xem toàn hệ thống" → `GET /audit/all` (`require_admin`) thay cho `/audit/me`; lọc như UC11a (`audit.py:44-51`, `audit.py` router dòng 28-35).


---
## Ghi chú bổ sung khi vẽ (điểm khác nhau / giới hạn, đã đối chiếu code)
- **UC13 – điểm chất lượng trung bình:** `frontend/views/admin_stats.py` có nhánh `score is None` ("Chưa có dataset nào được tính điểm chất lượng."), nhưng `compute_system_stats` luôn trả số (`average_quality_score = quality_repo.average_score_all(db) or 0.0`, `services/system_stats.py:31`), nên nhánh này không xảy ra qua backend; hình **không vẽ** nhánh đó (câu về nhánh "chưa có điểm" ở mục UC13 phía trên cần hiểu theo ghi chú này).
- **UC7 – Xóa quy tắc:** giao diện chỉ có nút Xóa cho quy tắc của dự án; backend vẫn cho admin xóa quy tắc hệ thống (403 nếu không phải admin), hình vẽ theo backend.
- **UC7 – "Mở để sửa":** có trong `rule_library.py` (nạp quy tắc vào trình soạn, lưu sẽ tạo quy tắc mới), không có trong danh sách yêu cầu nhưng đã vẽ.
- **UC9 – Khôi phục:** giao diện không hiện hộp thoại xác nhận (khác với Xóa dự án / Xóa quy tắc).
- **UC3 – Hủy phiên tải lên:** giao diện chỉ gọi `DELETE /datasets/uploads/{id}` khi lỗi khác "thiếu phần"; chưa có nút Hủy do người dùng bấm (`api_client.py:302-306`).
- **UC8 – "dataset đang bị khóa":** code chỉ khóa dòng dataset bằng `SELECT … FOR UPDATE` để tuần tự hóa thao tác (`versioning.py:48-52`), không có thông báo hay mã lỗi riêng nên không có nhánh lỗi tương ứng.
- **Mã 422:** `ValidationAppError` là lỗi nghiệp vụ chủ động (HTTP 422 theo `core/exceptions.py:48-52`), khác với lỗi 422 tự động của Pydantic; hình vẽ loại thứ nhất.
