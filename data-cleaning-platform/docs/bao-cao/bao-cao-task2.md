
# TRANG BÌA

**Trường:** [CẦN BỔ SUNG: tên trường]

**Khoa:** [CẦN BỔ SUNG: tên khoa]

**Môn học:** [CẦN BỔ SUNG: tên môn học]

## BÁO CÁO BÀI TẬP CÁ NHÂN

**Đề tài:** Data Cleaning Platform – Nền tảng làm sạch dữ liệu Excel/CSV có AI gợi ý chuẩn hóa

**Phần thực hiện:** Task 2 – Phát hiện lỗi dữ liệu (phân tích schema, phát hiện duplicate, missing, outlier, sai định dạng ngày/số/điện thoại/email)

**Sinh viên thực hiện:** [CẦN BỔ SUNG: họ và tên]

**MSSV:** [CẦN BỔ SUNG: mã số sinh viên]

**Lớp:** [CẦN BỔ SUNG: lớp]

**Giảng viên hướng dẫn:** [CẦN BỔ SUNG: họ tên giảng viên]

**Thời gian:** [CẦN BỔ SUNG: tháng/năm nộp báo cáo]

# MỤC LỤC

[MỤC LỤC TỰ ĐỘNG]

# DANH MỤC HÌNH

| Hình | Nội dung |
|---|---|
| Hình 3.1 | Kiến trúc tổng thể của hệ thống |
| Hình 3.2 | Sơ đồ lớp của module phát hiện lỗi |
| Hình 3.3 | Sơ đồ tuần tự từ yêu cầu profiling đến khi trả danh sách lỗi |
| Hình 3.4 | Sơ đồ quan hệ các bảng liên quan |
| Hình 4.1 | Màn hình Tổng quan dữ liệu – tab Thống kê cột |
| Hình 4.2 | Màn hình Tổng quan dữ liệu – tab Lỗi đã phát hiện |
| Hình 4.3 | Màn hình Tổng quan dữ liệu – tab Biểu đồ |

# DANH MỤC BẢNG

| Bảng | Nội dung |
|---|---|
| Bảng 1.1 | Các chức năng chính của hệ thống |
| Bảng 3.1 | Đặc tả API của Task 2 |
| Bảng 4.1 | Danh sách detector và loại lỗi (mã `kind`) |
| Bảng 4.2 | Kết quả phân loại chuỗi số của `classify_number` |
| Bảng 4.3 | Giá trị số: trước và sau khi thêm NumbersDetector |
| Bảng 4.4 | Bốn cải tiến: trước và sau |
| Bảng 5.1 | Kết quả chạy test |
| Bảng 5.2 | Độ phủ (coverage) các module Task 2 |
| Bảng 5.3 | Ca kiểm thử: kết quả mong đợi và kết quả thực tế |
| Bảng 5.4 | Kết quả phát hiện lỗi trên dữ liệu mẫu |
| Bảng 5.5 | Các ca khó và điểm bỏ sót |
| Bảng 5.6 | Thời gian chạy theo kích thước dữ liệu |

# CHƯƠNG 1. GIỚI THIỆU TỔNG QUAN DỰ ÁN

## 1.1. Bối cảnh và lý do chọn đề tài

Dữ liệu thực tế thu thập từ nhiều nguồn (biểu mẫu nhập tay, xuất từ phần mềm, file Excel gửi qua lại) hầu như luôn chứa lỗi: dòng bị nhập hai lần, ô bỏ trống, ngày tháng viết nhiều kiểu, số điện thoại hoặc email sai cú pháp, giá trị tuổi bằng 150 hoặc âm. Những lỗi này làm sai kết quả thống kê và làm hỏng các bước xử lý phía sau. Việc phát hiện và sửa thủ công trên bảng tính tốn thời gian và dễ bỏ sót, nhất là khi bảng có hàng chục nghìn dòng.

Đề tài xây dựng một sản phẩm web hoàn chỉnh để người dùng tải file CSV/Excel lên, hệ thống tự phân tích cấu trúc, phát hiện lỗi, gợi ý cách sửa dưới dạng rule, cho xem trước/sau rồi mới áp dụng. Báo cáo này tập trung vào phần **Task 2 – Phát hiện lỗi dữ liệu**, là bước đầu của quy trình làm sạch: nếu bước này không đúng thì các bước gợi ý và áp dụng rule phía sau đều không có cơ sở.

## 1.2. Mục tiêu hệ thống

Theo mô tả của dự án (`README.md`), hệ thống nhằm:

- Cho phép tải lên file Excel/CSV và phân tích cấu trúc (schema) của dữ liệu.
- Phát hiện lỗi: trùng lặp, thiếu dữ liệu, outlier, sai định dạng ngày, số, số điện thoại và email.
- Gợi ý rule làm sạch ở dạng JSON; người dùng xem trước/sau rồi mới xác nhận áp dụng.
- Lưu lịch sử phiên bản (undo/redo), nhật ký hoạt động (audit log), tính điểm chất lượng dữ liệu và xuất kết quả CSV/Excel.

Nguyên tắc thiết kế cốt lõi của dự án là AI (nếu được bật) chỉ sinh rule JSON, không sinh mã để thực thi; chỉ Rule Engine dựa trên pandas mới được phép thay đổi dữ liệu. Phần phát hiện lỗi của Task 2 hoàn toàn chạy theo quy tắc, không phụ thuộc AI.

## 1.3. Phạm vi và các chức năng chính

Bảng 1.1 liệt kê các chức năng chính của hệ thống. Cột cuối cho biết vị trí của Task 2.

| STT | Chức năng | Thuộc Task 2? |
|---|---|---|
| 1 | Xác thực người dùng (JWT), phân quyền admin/user | Không |
| 2 | Upload CSV/Excel, đọc và chuẩn hóa tệp | Không (cung cấp dữ liệu đầu vào) |
| 3 | **Profiling schema: suy luận kiểu và thống kê từng cột** | **Có** |
| 4 | **Phát hiện lỗi dữ liệu (các detector)** | **Có** |
| 5 | Ánh xạ cột (mapping) về schema chuẩn | Không |
| 6 | Gợi ý làm sạch (theo quy tắc, AI tùy chọn) | Không (dùng kết quả Task 2) |
| 7 | Rule Engine: preview, áp dụng, versioning | Không |
| 8 | Điểm chất lượng dữ liệu | Không (module của thành viên khác, dùng kết quả Task 2) |
| 9 | Xuất CSV/Excel, nhật ký hoạt động (audit) | Không |

*Bảng 1.1. Các chức năng chính của hệ thống.*

Về điểm chất lượng: module này do một thành viên khác phụ trách, nhận danh sách lỗi mà các detector của Task 2 sinh ra rồi tính điểm. Báo cáo chỉ nhắc đến ở mức đó và không mô tả chi tiết.

## 1.4. Phân công nhiệm vụ và vị trí của Task 2

Dự án được thực hiện theo phân công của nhóm. Phần của em là **Task 2 – Phát hiện lỗi dữ liệu**, gồm: phân tích schema, phát hiện duplicate, missing, outlier, sai định dạng ngày/số/điện thoại/email. Ngoài yêu cầu của đề, phần này còn có ba mở rộng (trùng lặp gần đúng, khoảng trắng và hoa/thường, giá trị viết không nhất quán) được trình bày ở mục 4.9.

Vị trí của Task 2 trong luồng xử lý: dữ liệu sau khi upload được lưu thành file Parquet; Task 2 đọc file đó, suy luận kiểu cột, chạy các detector và lưu kết quả vào cơ sở dữ liệu; các bước gợi ý làm sạch, tính điểm và giao diện sau đó đọc kết quả này.

# CHƯƠNG 2. CƠ SỞ LÝ THUYẾT

## 2.1. Chất lượng dữ liệu và các chiều đo

Chất lượng dữ liệu thường được mô tả theo nhiều chiều (Wang & Strong, 1996; Batini và cộng sự, 2009). Bốn chiều liên quan trực tiếp đến Task 2:

- **Completeness (đầy đủ):** tỉ lệ ô có giá trị. Lỗi tương ứng: giá trị thiếu.
- **Uniqueness (không trùng lặp):** mỗi thực thể chỉ xuất hiện một lần. Lỗi tương ứng: dòng trùng.
- **Validity (hợp lệ):** giá trị đúng định dạng và miền cho phép. Lỗi tương ứng: ngày không tồn tại, email sai cú pháp, số điện thoại sai, giá trị số bất thường.
- **Consistency (nhất quán):** cùng một thông tin được biểu diễn theo cùng một cách. Lỗi tương ứng: cột ngày lẫn nhiều định dạng, số điện thoại viết nhiều kiểu, "HCM" và "TP. Hồ Chí Minh" cùng tồn tại.

## 2.2. Phương pháp phát hiện duplicate

Có hai mức. *Trùng tuyệt đối* là hai dòng giống nhau ở mọi ô, tìm được bằng so sánh băm hoặc so sánh trực tiếp, độ phức tạp tuyến tính. *Trùng gần đúng* (near-duplicate) là hai dòng khác nhau do lỗi gõ, khoảng trắng, hoa/thường hoặc dấu; cần chuẩn hóa chuỗi rồi đo độ giống, ví dụ bằng khoảng cách Levenshtein chuẩn hóa. So sánh mọi cặp có độ phức tạp O(n²) nên thường chỉ áp dụng cho bảng nhỏ hoặc kết hợp với kỹ thuật chia nhóm (blocking).

## 2.3. Xử lý giá trị thiếu

Giá trị thiếu không chỉ là ô rỗng. Dữ liệu nhập tay thường dùng các "token" như `N/A`, `-`, `null`, `không có`. Muốn thống kê đúng, bước đầu tiên là quy các token này về cùng một khái niệm "thiếu". Mức độ nghiêm trọng thường được đánh giá theo tỉ lệ ô thiếu của cột.

## 2.4. Phát hiện outlier

Outlier là giá trị nằm xa phần lớn dữ liệu. Hai phương pháp phổ biến cho dữ liệu một chiều:

**Phương pháp IQR (Tukey, 1977).** Gọi Q1, Q3 là tứ phân vị thứ nhất và thứ ba, IQR = Q3 − Q1. Giá trị x là outlier nếu

x < Q1 − k·IQR hoặc x > Q3 + k·IQR, với k = 1,5 (và k = 3 cho outlier "rất xa").

Ưu điểm: dựa trên tứ phân vị nên ít bị ảnh hưởng bởi chính các outlier, không cần giả định phân phối chuẩn. Nhược điểm: không hoạt động khi IQR = 0 (hơn nửa dữ liệu bằng nhau) và kém tin cậy khi có ít giá trị.

**Phương pháp Z-score.** z = (x − μ)/σ; giá trị có |z| vượt một ngưỡng (thường 3) bị coi là bất thường. Ưu điểm: đơn giản, dễ diễn giải. Nhược điểm: μ và σ bị chính outlier kéo lệch nên có thể "che" outlier (masking), và phương pháp giả định phân phối gần chuẩn.

Dự án cài đặt IQR, kèm một phương án dự phòng dựa trên trung vị khi IQR = 0 (mục 4.5). Z-score được nêu ở đây để so sánh và **không có** trong mã nguồn.

## 2.5. Kiểm tra định dạng bằng biểu thức chính quy

Biểu thức chính quy (regular expression) mô tả "hình dạng" hợp lệ của chuỗi, phù hợp để kiểm tra cú pháp email, ngày tháng, số. Hạn chế: regex chỉ kiểm tra hình dạng, không kiểm tra ý nghĩa (ngày 31/02 khớp hình dạng dd/MM/yyyy nhưng không tồn tại; số điện thoại đủ chữ số chưa chắc là số có thật). Vì vậy dự án kết hợp regex với bước kiểm tra ý nghĩa: `strptime` cho ngày và thư viện `phonenumbers` cho số điện thoại.

## 2.6. Công nghệ sử dụng

Chỉ liệt kê những gì dự án thực sự dùng (phiên bản đọc từ môi trường `.venv` bằng `pip list`):

| Thành phần | Công nghệ | Vai trò trong Task 2 |
|---|---|---|
| Backend | FastAPI 0.115.6 | API `/api/v1/profiling/*` |
| ORM / Migration | SQLAlchemy 2.0.36, Alembic | Lưu kết quả profiling và lỗi |
| Cơ sở dữ liệu | PostgreSQL 16 (kiểu JSONB) | Bảng `schema_profiles`, `data_issues` |
| Xử lý dữ liệu | pandas 2.2.3 | DataFrame, tứ phân vị, `duplicated` |
| Số điện thoại | phonenumbers 8.13.50 | Kiểm tra số điện thoại Việt Nam |
| So khớp chuỗi | RapidFuzz 3.10.1 | Trùng gần đúng, giá trị không nhất quán |
| Giao diện | Streamlit 1.41.1, Plotly | Hiển thị thống kê cột, lỗi, biểu đồ |
| Kiểm thử | pytest 8.3.4, pytest-cov 7.1.0 | Unit test và integration test |

# CHƯƠNG 3. PHÂN TÍCH VÀ THIẾT KẾ

## 3.1. Kiến trúc tổng thể

Hệ thống gồm frontend Streamlit gọi backend FastAPI qua HTTP; backend ghi metadata vào PostgreSQL và lưu dữ liệu từng phiên bản dưới dạng Parquet trong thư mục lưu trữ cục bộ (hoặc S3 tương thích khi cấu hình).

```mermaid
flowchart LR
    U[Người dùng] --> FE[Frontend Streamlit]
    FE -->|HTTP + JWT| API[Backend FastAPI]
    API --> SVC[Services: profiling, detectors, ...]
    SVC --> DB[(PostgreSQL)]
    SVC --> ST[(Storage: Parquet, file gốc)]
```

*Hình 3.1. Kiến trúc tổng thể của hệ thống.*

Tách lớp trong backend: router (`api/v1/`) chỉ nhận request và kiểm tra quyền; logic nằm ở `services/`; truy cập dữ liệu ở `models/` và `repositories/`.

## 3.2. Thiết kế module phát hiện lỗi

### 3.2.1. Sơ đồ lớp

Mọi detector kế thừa lớp trừu tượng `BaseDetector` và trả về danh sách `DetectionIssue`.

```mermaid
classDiagram
    class BaseDetector {
        <<abstract>>
        +name: str
        +detect(df, column_types) list~DetectionIssue~
        +types_of(df, column_types) dict
    }
    class DetectionIssue {
        +issue_type: str
        +column: str
        +severity: str
        +message: str
        +affected_row_indices: list~int~
        +extra: dict
    }
    BaseDetector <|-- MissingDetector
    BaseDetector <|-- DuplicatesDetector
    BaseDetector <|-- OutliersDetector
    BaseDetector <|-- NumbersDetector
    BaseDetector <|-- DatesDetector
    BaseDetector <|-- PhonesDetector
    BaseDetector <|-- EmailsDetector
    BaseDetector <|-- WhitespaceCaseDetector
    BaseDetector <|-- InconsistencyDetector
    BaseDetector ..> DetectionIssue : tạo ra
```

*Hình 3.2. Sơ đồ lớp của module phát hiện lỗi.*

Lớp trừu tượng và cấu trúc dữ liệu một "issue" được định nghĩa tại `detectors/base.py:15-58`. Cách đăng ký một detector mới: tạo lớp kế thừa `BaseDetector`, cài `detect()` rồi thêm lớp đó vào danh sách `ALL_DETECTORS` (`detectors/__init__.py:20`); hàm `run_all_detectors` (`detectors/__init__.py:35-48`) sẽ tự chạy nó.

```python
# detectors/base.py:14-28
@dataclass
class DetectionIssue:
    """Một vấn đề dữ liệu được phát hiện trên một hoặc nhiều dòng của một cột.

    issue_type thuộc: duplicate | missing | outlier | invalid_format | type_mismatch | inconsistent.
    extra["kind"] là mã chi tiết (vd. "mixed_date_format") để bước sinh gợi ý biết cách sửa;
    extra["examples"] là vài giá trị mẫu hiển thị cho người dùng.
    """

    issue_type: str
    column: str | None
    severity: str
    message: str
    affected_row_indices: list[int] = field(default_factory=list)
    extra: dict[str, Any] = field(default_factory=dict)
```

*Đoạn mã 3.1. Cấu trúc dữ liệu của một issue (`detectors/base.py:14-28`).*

Ý nghĩa các trường: `issue_type` thuộc tập cố định {duplicate, missing, outlier, invalid_format, type_mismatch, inconsistent} (cũng được ràng buộc bằng `CheckConstraint` ở cơ sở dữ liệu, `models/data_issue.py:25-31`); `extra["kind"]` là mã chi tiết để các bước sau biết cách xử lý; `affected_row_indices` là nhãn dòng bị ảnh hưởng.

### 3.2.2. Sơ đồ tuần tự

```mermaid
sequenceDiagram
    participant FE as Frontend
    participant R as Router profiling
    participant S as profiling_service
    participant F as frames
    participant P as profiler
    participant D as run_all_detectors
    participant DB as PostgreSQL
    FE->>R: POST /profiling/{version_id}/run
    R->>S: run_profiling(db, version)
    S->>DB: kiểm tra đã có profile chưa
    S->>F: load_version_frame(version)
    F-->>S: DataFrame (đọc từ Parquet)
    S->>P: profile_dataframe(frame)
    P-->>S: danh sách ColumnProfile
    S->>D: run_all_detectors(frame, types)
    D-->>S: danh sách DetectionIssue (đã sắp xếp)
    S->>DB: lưu SchemaProfile và DataIssue
    S-->>R: danh sách cột
    R-->>FE: ProfilingResult
    FE->>R: GET /profiling/{version_id}/issues
    R-->>FE: danh sách DataIssueOut
```

*Hình 3.3. Sơ đồ tuần tự từ yêu cầu profiling đến khi trả danh sách lỗi.*

Luồng thực tế trong mã: router gọi `profiling_service.run_profiling` (`api/v1/profiling.py:22-30`). Hàm này khóa dòng phiên bản để hai request không ghi trùng (`profiling_service.py:48`), trả lại kết quả cũ nếu đã chạy (`profiling_service.py:49-52`), nếu chưa thì nạp DataFrame (`profiling_service.py:54`), profiling (`profiling_service.py:55`), chạy detector (`profiling_service.py:57`), lưu cột và lỗi (`profiling_service.py:59-78`). Vì mỗi phiên bản dữ liệu là bất biến nên kết quả chỉ cần tính một lần.

Dữ liệu đọc từ file luôn ở dạng chuỗi (`dtype=str`); do đó mọi detector làm việc trên chuỗi và tự suy luận kiểu. Khi frontend mở trang Tổng quan, hàm `load_profile` thử lấy kết quả đã lưu, nếu chưa có (404) hoặc người dùng bấm "Phân tích lại" thì mới chạy mới (`frontend/components/dataset_context.py:154-167`).

## 3.3. Thiết kế cơ sở dữ liệu liên quan

```mermaid
erDiagram
    DATASET_VERSIONS ||--o{ SCHEMA_PROFILES : "có"
    DATASET_VERSIONS ||--o{ DATA_ISSUES : "có"
    SCHEMA_PROFILES {
        int id PK
        int version_id FK
        string column_name
        int column_index
        string inferred_type
        int null_count
        int unique_count
        float null_ratio
        float unique_ratio
        text min_value
        text max_value
        float mean_value
        jsonb sample_values
        string detected_format
    }
    DATA_ISSUES {
        int id PK
        int version_id FK
        int row_index
        string column_name
        string issue_type
        string severity
        text current_value
        text message
        string status
        int affected_count
        jsonb details
    }
```

*Hình 3.4. Sơ đồ quan hệ các bảng liên quan.*

- Bảng `schema_profiles` (`models/schema_profile.py:16-48`) lưu thống kê từng cột; ràng buộc duy nhất theo (`version_id`, `column_name`) tại `models/schema_profile.py:25`.
- Bảng `data_issues` (`models/data_issue.py:16-59`): **một dòng mô tả cả nhóm lỗi của một cột** (ví dụ "12 ngày sai định dạng"), không phải một dòng dữ liệu. Vì vậy có thêm `affected_count` và `details` (JSONB) để chứa mã `kind`, giá trị mẫu và các chỉ số dòng đầu tiên. Hai cột này được thêm bằng migration 0003 (`alembic/versions/0003_data_issue_details.py:24-37`).
- Chỉ **100 chỉ số dòng đầu** được lưu trong `details` để tránh lưu hàng triệu số (`profiling_service.py:18-20`, `profiling_service.py:92`).

## 3.4. Đặc tả API của Task 2

| Method | Path | Mô tả | Mã lỗi chính |
|---|---|---|---|
| POST | `/api/v1/profiling/{version_id}/run` | Chạy profiling và phát hiện lỗi, lưu kết quả; đã chạy rồi thì trả lại kết quả cũ | 401 (thiếu token), 403 (không phải chủ dự án), 404 (phiên bản không tồn tại) |
| GET | `/api/v1/profiling/{version_id}` | Lấy kết quả profiling đã lưu | 404 nếu chưa chạy |
| GET | `/api/v1/profiling/{version_id}/issues` | Danh sách lỗi, nghiêm trọng nhất trước | 404 nếu chưa chạy profiling |

*Bảng 3.1. Đặc tả API của Task 2 (`api/v1/profiling.py:22`, `api/v1/profiling.py:33`, `api/v1/profiling.py:44`).*

Cả ba endpoint yêu cầu JWT và kiểm tra quyền sở hữu phiên bản bằng `access.get_owned_version`. Response mẫu bên dưới lấy từ lần gọi thật vào backend đang chạy (dataset `khach_hang_ban.csv`, đã bỏ trường `created_at`):

```json
// GET /api/v1/profiling/1  (rút gọn một cột)
{ "version_id": 1,
  "columns": [ { "id": 5, "version_id": 1, "column_name": "tuoi", "column_index": 4,
                 "inferred_type": "integer", "null_count": 4, "unique_count": 17,
                 "null_ratio": 0.1333, "unique_ratio": 0.5667,
                 "min_value": "-5", "max_value": "150", "mean_value": 35.23,
                 "sample_values": ["29","34","37","26","40"], "detected_format": null } ] }

// GET /api/v1/profiling/1/issues  (một phần tử)
{ "id": 2, "version_id": 1, "column_name": "tuoi", "issue_type": "outlier",
  "severity": "high", "message": "Cột 'tuoi' có 2 giá trị bất thường (7,7%), ngoài khoảng [20; 44].",
  "affected_count": 2, "examples": ["150","-5"], "kind": "iqr_outlier",
  "row_index": 15, "status": "open" }
```

Kiểu dữ liệu response được định nghĩa tại `schemas/profile.py:9-35` và `schemas/issue.py:9-25`.

# CHƯƠNG 4. CÀI ĐẶT

Chương này trình bày từng thành phần của Task 2. Mỗi mục gồm ý tưởng, đoạn mã trích từ mã nguồn (kèm đường dẫn và số dòng), giải thích và ví dụ. Số dòng là số dòng của phiên bản mã sau commit `32bae7c`.

## 4.1. Thành phần dùng chung: nhận diện ô trống và hàm hỗ trợ

Mọi detector dùng chung các hàm trong `profiling/values.py`. Dữ liệu luôn là chuỗi, nên các hàm này nhận chuỗi và trả về kết quả kiểm tra.

**Ô trống.** Danh sách token được coi là thiếu nằm trong file `data/null_tokens.json`; các token được nạp một lần, chuyển về chữ thường rồi hợp với chuỗi rỗng (`profiling/values.py:22-23`). Hàm `null_mask` tạo mặt nạ cho cả cột:

```python
# profiling/values.py:67-69
def null_mask(series: pd.Series) -> pd.Series:
    """Mặt nạ boolean: True ở ô trống (gồm cả null-token)."""
    return series.fillna("").astype(str).str.strip().str.lower().isin(NULL_TOKENS)
```

*Đoạn mã 4.1. Mặt nạ ô trống (`profiling/values.py:67-69`).*

Các token là: chuỗi rỗng, khoảng trắng, `N/A`, `NA`, `-`, `--`, `null`, `None`, `#N/A`, `#VALUE!`, `chưa có`, `không có`, `trống`, `unknown`, `?` (không phân biệt hoa thường).

**Tối ưu cho cột lớn.** Các hàm tốn kém (`phonenumbers`, `strptime`) được lưu cache (`@lru_cache`) và chỉ gọi trên *giá trị duy nhất* của cột rồi phân phối lại, nhờ `map_unique`:

```python
# profiling/values.py:77-80
def map_unique(series: pd.Series, func: Callable[[str], Any]) -> pd.Series:
    """Áp `func` lên từng giá trị DUY NHẤT rồi phân phối lại về cả cột (nhanh cho cột lặp nhiều)."""
    mapping = {value: func(value) for value in series.unique()}
    return series.map(mapping)
```

*Đoạn mã 4.2. Áp hàm lên giá trị duy nhất (`profiling/values.py:77-80`).*

## 4.2. Phân tích schema (profiling)

**Ý tưởng.** Với mỗi cột cần biết kiểu dữ liệu thật sự và các thống kê cơ bản. Vì dữ liệu đọc vào là chuỗi, kiểu phải được *suy luận* từ giá trị.

**Suy luận kiểu.** Hàm `infer_column_type` duyệt danh sách kiểm tra theo thứ tự ưu tiên email → phone → date → integer → float → boolean → text (`profiling/type_inference.py:16-23`). Một kiểu được chọn khi **từ 80% giá trị không rỗng trở lên** khớp kiểu đó (`profiling/type_inference.py:12`), nhờ vậy vài giá trị bẩn như `N/A` hay `abc` không làm cột số bị coi là văn bản. Cột dài hơn 5000 giá trị chỉ xét một mẫu cố định (`random_state=0`) để nhanh và lặp lại được (`profiling/type_inference.py:13`, `profiling/type_inference.py:35-36`).

```python
# profiling/type_inference.py:26-43
def infer_column_type(series: pd.Series) -> str:
    """Suy luận kiểu dữ liệu của một cột dựa trên các giá trị không rỗng.

    Trả về một trong INFERRED_TYPES. Một kiểu được chọn khi >= 80% giá trị không rỗng khớp nó
    (nhờ vậy vài giá trị bẩn như "N/A" hay "abc" không làm cột số bị coi là text).
    """
    values = v.non_null_values(series)
    if values.empty:
        return "text"
    if len(values) > SAMPLE_LIMIT:
        values = values.sample(SAMPLE_LIMIT, random_state=0)
    counts = values.value_counts()
    total = int(counts.sum())
    for name, predicate in _CHECKS:
        matched = sum(int(count) for value, count in counts.items() if predicate(value))
        if matched / total >= MATCH_THRESHOLD:
            return name
    return "text"
```

*Đoạn mã 4.3. Suy luận kiểu cột (`profiling/type_inference.py:26-43`).*

Bảy kiểu được hỗ trợ: `integer`, `float`, `date`, `phone`, `email`, `boolean`, `text` (`profiling/type_inference.py:10`).

**Thống kê cột.** Hàm `profile_column` tính cho mỗi cột: số ô trống (`null_count`) và tỉ lệ, số giá trị khác nhau (`unique_count`) và tỉ lệ, năm giá trị mẫu; với cột số thì thêm min, max, trung bình; với cột ngày thì thêm định dạng phát hiện được cùng ngày nhỏ nhất/lớn nhất (`profiling/profiler.py:50-80`).

```python
# profiling/profiler.py:70-79
    if inferred in ("integer", "float"):
        numbers = [n for n in (v.to_number(x) for x in stripped.unique()) if n is not None]
        if numbers:
            profile.min_value = v.format_number(min(numbers))
            profile.max_value = v.format_number(max(numbers))
            # trung bình theo từng dòng (không theo giá trị duy nhất)
            all_numbers = stripped.map(v.to_number).dropna()
            profile.mean_value = round(float(all_numbers.mean()), 2)
    elif inferred == "date":
        profile.detected_format, profile.min_value, profile.max_value = _date_summary(stripped)
```

*Đoạn mã 4.4. Thống kê riêng cho cột số và cột ngày (`profiling/profiler.py:70-79`).*

**Ví dụ.** Chạy trên `sample_data/khach_hang_ban.csv` (30 dòng, 6 cột), cột `tuoi` được suy luận là `integer`, có 4 ô trống, `min = -5`, `max = 150`, trung bình 35,23 (response ở mục 3.4).

## 4.3. Phát hiện giá trị thiếu (missing)

**Ý tưởng.** Mỗi cột có ô thiếu sinh một `DetectionIssue` loại `missing`; mức độ nghiêm trọng tăng theo tỉ lệ thiếu: từ 50% trở lên là *high*, từ 20% là *medium*, còn lại *low* (`detectors/missing.py:32`).

```python
# detectors/missing.py:21-32
            mask = null_mask(df[column])
            count = int(mask.sum())
            if count == 0:
                continue
            ratio = count / total
            tokens = df[column][mask].astype(str).str.strip().replace("", "(ô trống)")
            token_counts = tokens.value_counts().head(5)
            issues.append(
                DetectionIssue(
                    issue_type="missing",
                    column=str(column),
                    severity=severity_by_ratio(ratio, high=0.5, medium=0.2),
```

*Đoạn mã 4.5. MissingDetector (`detectors/missing.py:21-32`).*

**Giải thích.** `null_mask` gom cả ô rỗng lẫn token thiếu; `extra["tokens"]` cho biết thống kê từng loại token (tối đa 5) để người dùng thấy cột dùng `N/A` hay `-`.

**Ví dụ.** Trên `loi_du_lieu_mau.csv`, cột `ghi_chu` thiếu 24/26 giá trị (ô rỗng, `N/A`, `-`, `null`, `không có`), mức *high*.

## 4.4. Phát hiện trùng lặp (duplicate)

**Ý tưởng.** Hai mức: trùng hoàn toàn và trùng gần đúng (mục 4.9.1). Với trùng hoàn toàn, dòng "bị ảnh hưởng" là các bản sao *đứng sau* bản đầu tiên, nghĩa là xóa chúng là xong.

```python
# detectors/duplicates.py:48-50
        exact = df.duplicated(keep="first")
        count = int(exact.sum())
        if count:
```

*Đoạn mã 4.6. Trùng hoàn toàn bằng `df.duplicated` (`detectors/duplicates.py:48-50`).*

**Phạm vi so sánh.** Trùng *toàn dòng*: tất cả các cột phải giống nhau, so sánh trên giá trị chuỗi gốc (không cắt khoảng trắng, không đổi hoa/thường). Phần mềm **không** có chế độ trùng *theo khóa* do người dùng chọn (ví dụ trùng `ma_kh` nhưng khác nội dung); đây là một hạn chế (mục 5.5). Việc chuẩn hóa chỉ có ở nhánh trùng gần đúng.

**Ví dụ.** Trên `khach_hang_ban.csv`: một dòng "Tran Thi Binh" lặp hệt, `affected_row_indices = [2]`, mức *medium*.

## 4.5. Phát hiện outlier (IQR và phương án dự phòng)

**Ý tưởng.** Với mỗi cột số (kiểu `integer` hoặc `float`), tính Q1, Q3, IQR rồi coi giá trị ngoài [Q1 − 1,5·IQR, Q3 + 1,5·IQR] là outlier; ngoài hệ số 3,0 là outlier "rất xa" và issue có mức *high* (`detectors/outliers.py:25-26`).

```python
# detectors/outliers.py:72-89
    @staticmethod
    def _outliers(column: str, valid: pd.Series, present: pd.Series) -> DetectionIssue | None:
        if len(valid) < MIN_VALUES:
            return None
        q1, q3 = valid.quantile(0.25), valid.quantile(0.75)
        iqr = q3 - q1
        if iqr == 0:
            return OutliersDetector._median_outliers(column, valid, present)
        low, high = q1 - IQR_FACTOR * iqr, q3 + IQR_FACTOR * iqr
        mask = (valid < low) | (valid > high)
        count = int(mask.sum())
        if count == 0:
            return None
        extreme = bool(
            (
                (valid < q1 - IQR_FACTOR_EXTREME * iqr) | (valid > q3 + IQR_FACTOR_EXTREME * iqr)
            ).any()
        )
```

*Đoạn mã 4.7. Tính ngưỡng IQR (`detectors/outliers.py:72-89`).*

**Phương án dự phòng khi IQR = 0.** Nếu hơn nửa giá trị bằng nhau thì Q1 = Q3 và khoảng IQR suy biến; trước đây cột bị bỏ qua nên một giá trị như 500 giữa 20 giá trị 5 không bị phát hiện. Nay, khi IQR = 0, detector gọi `_median_outliers` (`detectors/outliers.py:78-79`):

- Nếu **từ 80%** giá trị bằng đúng trung vị (cột "gần như hằng số", `CONSTANT_SHARE`, `detectors/outliers.py:27`) thì giá trị nào lệch khỏi trung vị **quá 50% |trung vị|** là outlier (`CONSTANT_REL_DEVIATION`, `detectors/outliers.py:28`). Trung vị bằng 0 thì dùng độ lệch tuyệt đối 1 (`detectors/outliers.py:29`).
- Mức *high* khi có giá trị lệch hơn 3 lần ngưỡng đó (`detectors/outliers.py:125`).
- Nếu dưới 80% bằng trung vị thì không đánh giá cột.

```python
# detectors/outliers.py:114-125
        median = float(valid.median())
        if (valid == median).mean() < CONSTANT_SHARE:
            return None
        tolerance = (
            CONSTANT_REL_DEVIATION * abs(median) if median != 0 else CONSTANT_ZERO_MEDIAN_DEVIATION
        )
        deviation = (valid - median).abs()
        mask = deviation > tolerance
        count = int(mask.sum())
        if count == 0:
            return None
        extreme = bool((deviation > IQR_FACTOR_EXTREME * tolerance).any())
```

*Đoạn mã 4.8. Phương án dự phòng dựa trên trung vị (`detectors/outliers.py:114-125`).*

Các ngưỡng 80% và 50% là **quy ước kinh nghiệm** do em chọn, không phải kết quả của một phương pháp thống kê chuẩn. Phương pháp dùng được ghi trong `extra["method"]` (`"iqr"` hoặc `"median_fallback"`) và trong docstring đầu file (`detectors/outliers.py:1-11`); cả hai nhánh dùng chung mã `kind = "iqr_outlier"` để các module khác xử lý như nhau.

**Điều kiện áp dụng và giới hạn.**

- Chỉ áp dụng cho cột có kiểu `integer` hoặc `float` (`detectors/outliers.py:44`).
- Cần tối thiểu 8 giá trị số hợp lệ (`MIN_VALUES`, `detectors/outliers.py:24`, `detectors/outliers.py:74`); ít hơn thì bỏ qua.
- Các số có dấu phân cách hàng nghìn hoặc nhập nhằng (như `1,000`) bị loại khỏi tập tính, để không bị đọc nhầm thành 1 (`detectors/outliers.py:65-66`).
- Không có Z-score.

**Giá trị không phải số trong cột số.** Cùng detector này báo các ô không đọc được thành số (ví dụ `12abc`, `abc`) thành issue loại `type_mismatch`, mã `non_numeric_in_numeric` (`detectors/outliers.py:47-64`).

**Ví dụ.** Cột `tuoi` của `khach_hang_ban.csv` có `150` và `-5`: khoảng chấp nhận [20; 44], hai giá trị nằm ngoài, mức *high*. Cột `so_lan` của `loi_du_lieu_mau.csv` (25 giá trị 5 và một giá trị 500, IQR = 0): giá trị 500 được báo bằng phương án dự phòng, mức *high*.

## 4.6. Phát hiện sai định dạng ngày

**Ý tưởng.** Một ô ngày phải (1) có hình dạng khớp một trong các mẫu cho phép và (2) là ngày có thật. Cột ngày có hai loại lỗi: giá trị không phải ngày hợp lệ, và cột lẫn nhiều định dạng.

**Các định dạng chấp nhận.** Sáu mẫu trong `_DATE_PATTERNS` (`profiling/values.py:39`): `yyyy-MM-dd`, `yyyy/MM/dd`, `dd/MM/yyyy` (thử thêm `MM/dd/yyyy`), `dd-MM-yyyy`, `dd.MM.yyyy`, và `yyyy-MM-dd HH:mm[:ss]` (cho phép dấu `T`).

```python
# profiling/values.py:135-149
@lru_cache(maxsize=100_000)
def parse_date(value: str) -> tuple[str, datetime] | None:
    """(nhãn định dạng, thời điểm) nếu là ngày hợp lệ; ngày không có thật (31/02) -> None."""
    text = value.strip()
    for _label, pattern, formats in _DATE_PATTERNS:
        if not pattern.match(text):
            continue
        candidate = text.replace("T", " ") if "T" in text else text
        for name, fmt in formats:
            try:
                return name, datetime.strptime(candidate, fmt)
            except ValueError:
                continue
        return None
    return None
```

*Đoạn mã 4.9. Phân tích ngày (`profiling/values.py:135-149`).*

**Cách xử lý dd/MM và MM/dd.** Với mẫu có dấu `/`, hàm thử `dd/MM/yyyy` trước rồi mới thử `MM/dd/yyyy`. Hệ quả: ngày mơ hồ như `03/04/2020` luôn được đọc là ngày 3 tháng 4; chỉ khi ngày > 12 (ví dụ `12/25/2020`) thì mới rơi xuống `MM/dd/yyyy` và bị xem là *định dạng khác*, làm cột bị báo "lẫn định dạng". Do đó detector **không phát hiện được** ngày mơ hồ viết sai thứ tự.

**Ngày không tồn tại.** `strptime` từ chối các ngày như `31/02/2020` hay `29/02/2023` (không nhuận) và `13/13/2000`; các ô này bị báo `invalid_date`.

```python
# detectors/dates.py:42-59
            labels = map_unique(present, lambda value: (parse_date(value) or (None,))[0])
            invalid = present[labels.isna()]
            if len(invalid):
                issues.append(
                    DetectionIssue(
                        issue_type="invalid_format",
                        column=str(column),
                        severity=severity_by_ratio(
                            len(invalid) / len(present), high=0.1, medium=0.02
                        ),
                        message=(
                            f"Cột ngày '{column}' có {len(invalid)} giá trị không phải ngày hợp lệ "
                            f"(vd. {', '.join(repr(x) for x in first_examples(invalid, 3))})."
                        ),
                        affected_row_indices=[int(i) for i in invalid.index],
                        extra={"kind": "invalid_date", "examples": first_examples(invalid)},
                    )
                )
```

*Đoạn mã 4.10. DatesDetector – ngày không hợp lệ (`detectors/dates.py:42-59`).*

Cột lẫn định dạng bị báo `mixed_date_format` kèm số dòng của từng định dạng; "định dạng chủ đạo" là định dạng nhiều nhất và các dòng thuộc định dạng còn lại là dòng bị ảnh hưởng (`detectors/dates.py:85-104`).

**Năm vô lý.** Ô ngày hợp lệ nhưng có năm ngoài khoảng từ 1900 đến (năm hiện tại + 1) bị báo `implausible_year` (loại `invalid_format`). Biên dưới là hằng `MIN_PLAUSIBLE_YEAR` (`detectors/dates.py:16`), biên trên lấy theo đồng hồ hệ thống lúc chạy (`detectors/dates.py:60`).

```python
# detectors/dates.py:60-63
            max_year = datetime.now().year + 1
            years = pd.to_numeric(map_unique(present, _year_of), errors="coerce")
            implausible = present[(years < MIN_PLAUSIBLE_YEAR) | (years > max_year)]
            if len(implausible):
```

*Đoạn mã 4.11. Phát hiện năm vô lý (`detectors/dates.py:60-63`).*

Hàm lấy năm là `_year_of` (`detectors/dates.py:19-21`). Một ngày không tồn tại (như `31/02/2020`) không có năm nên không bị báo hai lần.

**Ví dụ.** Trên `khach_hang_ban.csv`, cột `ngay_sinh` lẫn `dd/MM/yyyy` và `yyyy-MM-dd`: 13 dòng thuộc định dạng thiểu số. Trên `loi_du_lieu_mau.csv`, `2099-01-01` và `1800-01-01` bị báo `implausible_year`, còn `2024-05-05` thì không.

## 4.7. Phát hiện số điện thoại

**Ý tưởng.** Hai bước: nhận biết cột là cột điện thoại, rồi kiểm tra từng số và kiểu trình bày.

**Nhận biết cột.** Một giá trị "trông giống" số điện thoại Việt Nam nếu, sau khi bỏ khoảng trắng, dấu chấm, gạch ngang và ngoặc, nó khớp `^(?:\+?84|0)\d{8,10}$` (`profiling/values.py:32-33`, `profiling/values.py:105-107`). Cột được xếp kiểu `phone` khi từ 80% giá trị khớp.

**Kiểm tra hợp lệ.** Dùng thư viện `phonenumbers` với vùng `VN`:

```python
# profiling/values.py:110-117
@lru_cache(maxsize=100_000)
def is_valid_phone(value: str) -> bool:
    """Số điện thoại VN hợp lệ theo thư viện phonenumbers."""
    cleaned = _PHONE_STRIP_RE.sub("", value.strip())
    try:
        return phonenumbers.is_valid_number(phonenumbers.parse(cleaned, "VN"))
    except phonenumbers.NumberParseException:
        return False
```

*Đoạn mã 4.12. Kiểm tra số điện thoại hợp lệ (`profiling/values.py:110-117`).*

**Kiểu trình bày.** Hàm `phone_shape` (`profiling/values.py:120`) phân loại mỗi số hợp lệ thành: quốc tế (+84), có khoảng trắng, có dấu phân cách, hoặc chỉ gồm chữ số. Nếu cột có nhiều hơn một kiểu, issue `mixed_phone_format` được tạo (`detectors/phones.py:50-64`).

```python
# detectors/phones.py:31-34
            present = series[~null_mask(series)].astype(str)
            valid = map_unique(present, is_valid_phone).astype(bool)
            invalid = present[~valid]
            if len(invalid):
```

*Đoạn mã 4.13. PhonesDetector (`detectors/phones.py:31-34`).*

**Ví dụ.** Trên dữ liệu thử: `12345` và `0123456789` bị báo sai (đầu số `01` không hợp lệ); `0912 345 678`, `+84 933 445 566`, `090-555-1234` bị báo là kiểu trình bày khác với số viết liền.

## 4.8. Phát hiện email

**Kiểm tra cú pháp.** Dùng một biểu thức chính quy duy nhất (`profiling/values.py:27-30`):

`^[A-Za-z0-9_%+\-]+(?:\.[A-Za-z0-9_%+\-]+)*@[A-Za-z0-9\-]+(?:\.[A-Za-z0-9\-]+)*\.[A-Za-z]{2,}$`

Phần trước `@` gồm các đoạn ký tự cách nhau bằng **đúng một** dấu chấm, nên bị từ chối: hai dấu chấm liền nhau (`a..b@x.com`), dấu chấm ở đầu (`.a@x.com`) hoặc ở cuối (`a.@x.com`). Tên miền phải có ít nhất một dấu chấm và đuôi tối thiểu 2 chữ cái (nên `a@x` bị từ chối). Hàm `is_email` cắt khoảng trắng hai đầu trước khi kiểm tra (`profiling/values.py:86-91`).

```python
# detectors/emails.py:30-47
            valid = map_unique(present, is_email).astype(bool)
            invalid = present[~valid]
            if len(invalid):
                issues.append(
                    DetectionIssue(
                        issue_type="invalid_format",
                        column=str(column),
                        severity=severity_by_ratio(
                            len(invalid) / len(present), high=0.1, medium=0.02
                        ),
                        message=(
                            f"Cột '{column}' có {len(invalid)} email sai cú pháp "
                            f"(vd. {', '.join(repr(x) for x in first_examples(invalid, 3))})."
                        ),
                        affected_row_indices=[int(i) for i in invalid.index],
                        extra={"kind": "invalid_email", "examples": first_examples(invalid)},
                    )
                )
```

*Đoạn mã 4.14. EmailsDetector – email sai cú pháp (`detectors/emails.py:30-47`).*

Ngoài ra, email *hợp lệ* nhưng có khoảng trắng thừa hoặc chữ hoa bị báo riêng với mã `email_case_whitespace` và mức *low* khi dưới 20% (`detectors/emails.py:48-62`).

**Tác động của việc siết regex lên các module khác.** `is_email` còn được ba nơi khác dùng; em đã kiểm tra từng nơi trước khi sửa:

- `profiling/type_inference.py:17`: nhận diện kiểu cột `email` (ngưỡng 80%). Cột có nhiều email lỗi cú pháp có thể bị xếp thành `text` hơn trước.
- `rules/ops/contact_ops.py:66` (op `standardize_email`): email như `a..b@x.com` nay bị coi là sai cú pháp; khi người dùng chọn `drop_invalid` thì ô đó bị xóa.
- `ai/masking.py:20`: che email trước khi gửi mẫu dữ liệu cho AI. Nếu dùng regex chặt hơn, email bất thường sẽ **không còn được che** và có thể lộ ra ngoài. Vì vậy em thêm hàm `looks_like_email` ở dạng lỏng (`profiling/values.py:94-99`: có `@`, không có khoảng trắng) và đổi `masking.py` sang dùng hàm này, để mọi giá trị trông giống email đều được che.

**Ví dụ.** `abc@`, `a@b`, `a..b@x.com`, `.a@x.com`, `a.@x.com` bị báo sai cú pháp; ` Tran@GMAIL.com ` hợp lệ nhưng bị báo thừa khoảng trắng và chữ hoa. Regex vẫn không hỗ trợ dạng nháy kép hay địa chỉ có chữ Unicode (mục 5.5).

## 4.9. Mở rộng ngoài yêu cầu

Ba detector dưới đây không nằm trong yêu cầu của đề bài, được thêm để dữ liệu thực tế được kiểm tra đầy đủ hơn.

### 4.9.1. Trùng lặp gần đúng (near-duplicate)

Phát hiện các dòng chỉ khác nhau do khoảng trắng, hoa/thường, dấu hoặc lỗi gõ nhẹ. Hai dòng là bản sao gần đúng khi **cùng thỏa**:

- **Cột email và số điện thoại: giống nhau sau chuẩn hóa, không so khớp mờ.** Email được cắt khoảng trắng và đổi chữ thường; số điện thoại được đưa về dạng `0xxxxxxxxx` (bỏ khoảng trắng và dấu, `+84`/`84` ở đầu đổi thành `0`) (`detectors/duplicates.py:17-24`, `detectors/duplicates.py:106-116`). Lý do: hai email hay hai số điện thoại chỉ khác một ký tự là hai người khác nhau, nên so khớp mờ trên các cột này gây báo nhầm.
- **Cột văn bản (`text`): so khớp mờ trên khóa ghép.** Mỗi dòng ghép các ô văn bản thành một khóa sau `normalize_key` (bỏ dấu, chữ thường, chỉ giữ chữ-số) (`detectors/duplicates.py:117-124`); chỉ khóa dài từ 8 ký tự mới được so (`detectors/duplicates.py:14`, `detectors/duplicates.py:139`) với `rapidfuzz.fuzz.ratio` ngưỡng 95/100 (`detectors/duplicates.py:12`, `detectors/duplicates.py:142-149`).

Các dòng được chia thành nhóm theo giá trị email/SĐT đã chuẩn hóa, rồi chỉ so khớp mờ phần văn bản **trong từng nhóm**:

```python
# detectors/duplicates.py:127-141
        groups: dict[tuple[str, ...], list[int]] = {}
        for position, key in enumerate(identity):
            groups.setdefault(key, []).append(position)

        redundant: set[int] = set()
        for key, members in groups.items():
            if len(members) < 2:
                continue
            if not text_cols:
                if any(key):  # chỉ có email/SĐT: giống nhau sau chuẩn hóa là bản sao
                    redundant.update(members[1:])
                continue
            usable = [p for p in members if len(text_keys[p]) >= MIN_KEY_LENGTH]
            if len(usable) < 2:
                continue
```

*Đoạn mã 4.15. Chia nhóm theo email/SĐT rồi so khớp mờ văn bản (`detectors/duplicates.py:127-141`).*

Nếu bảng không có cột văn bản mà chỉ có email/SĐT thì các dòng giống nhau sau chuẩn hóa là bản sao (`detectors/duplicates.py:135-138`). Cột số và ngày không tham gia (chúng thường khác nhau giữa hai bản ghi hợp lệ). Vì phải so từng cặp trong nhóm (O(n²)), phát hiện này **bị bỏ qua khi bảng có hơn 2000 dòng** (`detectors/duplicates.py:13`, `detectors/duplicates.py:98`).

**Ví dụ.** "Nguyễn Văn An" và "Nguyen Van An " (khóa chuẩn hóa giống hệt) vẫn bị báo; hai dòng cùng tên nhưng email khác nhau thì không; cột gồm 21 email `uN@gmail.com` không còn bị báo nhầm (Bảng 4.4).

### 4.9.2. Khoảng trắng và hoa/thường

`WhitespaceCaseDetector` phát hiện khoảng trắng đầu/cuối/giữa dư bằng regex `^\s|\s$|[ \t ]{2,}` (`detectors/whitespace_case.py:15`) và chữ hoa/thường không nhất quán. Mỗi giá trị được phân loại `upper`, `lower`, `title` hoặc `other`; từ viết tắt ngắn (HCM, VIP) viết hoa là hợp lệ nên không tính (`detectors/whitespace_case.py:20-33`). Cột có độ dài trung bình lớn hơn 40 ký tự (ghi chú) bị bỏ qua (`detectors/whitespace_case.py:16`, `detectors/whitespace_case.py:79`). Kiểm tra khoảng trắng áp dụng cho mọi cột trừ email và điện thoại (vì đã có detector riêng) (`detectors/whitespace_case.py:48`).

### 4.9.3. Giá trị viết không nhất quán

`InconsistencyDetector` phát hiện các biến thể của cùng một giá trị, ví dụ "HCM", "TP.HCM", "Hồ Chí Minh". Chỉ xét cột phân loại (tối đa 100 giá trị khác nhau, tỉ lệ khác nhau ≤ 0,5) (`detectors/inconsistency.py:13-14`). Với cột tỉnh/thành (≥ 30% giá trị khớp danh sách trong `data/provinces_vn.json`), các giá trị được gom về tên chuẩn của tỉnh; với cột phân loại thường, các giá trị được gom khi cùng khóa sau khi bỏ dấu/hoa thường/dấu câu, hoặc giống nhau từ 90/100 (`detectors/inconsistency.py:15-17`, `detectors/inconsistency.py:51`, `detectors/inconsistency.py:97`).

## 4.10. Phát hiện sai định dạng số – NumbersDetector

### 4.10.1. Lý do bổ sung

Ban đầu phần "sai định dạng số" chỉ có một phần: các ô không đọc được thành số trong cột số được báo bởi `OutliersDetector` (mục 4.5), còn bốn tình huống sau **không được xử lý**:

1. Dấu phân cách hàng nghìn gây nhập nhằng: `1,000` hoặc `1.000` bị `to_number()` đọc thành 1 một cách âm thầm.
2. Cột trộn kiểu Mỹ (`1,234.5`) và kiểu Việt Nam (`1.234,5`).
3. Số kiểu `1.234,5` bị báo là "không phải số", thông tin chưa đủ để người dùng hiểu.
4. Cột gần như toàn số nhưng bị xếp thành văn bản (do quá 20% giá trị không phải số) thì không bị kiểm tra gì.

`NumbersDetector` (`detectors/numbers.py`) được thêm vào để xử lý các tình huống này, **không thay đổi** hàm `to_number()` mà các module khác đang dùng.

### 4.10.2. Phân loại một chuỗi số

Hàm `classify_number` phân loại mỗi chuỗi vào một trong sáu lớp, kiểm tra theo thứ tự plain → ambiguous → grouped_us → grouped_vn → decimal → invalid. Các biểu thức chính quy tương ứng nằm ở `detectors/numbers.py:36-40`.

```python
# detectors/numbers.py:43-56
def classify_number(value: str) -> str:
    """Phân loại một chuỗi (đã cắt khoảng trắng hai đầu): xem docstring của module."""
    text = value.strip()
    if _PLAIN_RE.match(text):
        return "plain"
    if _AMBIGUOUS_RE.match(text):
        return "ambiguous"
    if _GROUPED_US_RE.match(text):
        return "grouped_us"
    if _GROUPED_VN_RE.match(text):
        return "grouped_vn"
    if _DECIMAL_RE.match(text):
        return "decimal"
    return "invalid"
```

*Đoạn mã 4.16. Phân loại chuỗi số (`detectors/numbers.py:43-56`).*

| Lớp | Ví dụ | Quy tắc |
|---|---|---|
| plain | `12`, `-5` | số nguyên, không có dấu phân cách |
| decimal | `1.5`, `1,5`, `0,500` | một dấu, phần sau không đúng 3 chữ số (hoặc phần nguyên là 0) |
| ambiguous | `1,000`, `1.000` | một dấu và đúng 3 chữ số sau dấu; có thể là hàng nghìn hoặc thập phân |
| grouped_us | `1,234.5`, `1,234,567` | dấu phẩy ngăn hàng nghìn, dấu chấm thập phân |
| grouped_vn | `1.234,5`, `1.234.567` | dấu chấm ngăn hàng nghìn, dấu phẩy thập phân |
| invalid | `12abc`, `$100`, `1 234` | mọi chuỗi còn lại |

*Bảng 4.2. Kết quả phân loại chuỗi số của `classify_number` (kiểm chứng bằng 18 ca trong `tests/unit/test_number_detector.py`).*

### 4.10.3. Quy tắc phát hiện

Detector xét cột kiểu `integer`, `float`, và cột kiểu `text` có từ 50% giá trị trở lên giống số (`detectors/numbers.py:30`, `detectors/numbers.py:98-108`). Với mỗi cột, tối đa bốn loại issue:

- `ambiguous_number_format` (loại `invalid_format`): các ô nhập nhằng như `1,000`.
- `mixed_number_format` (loại `inconsistent`, mức *high*): cột có cả kiểu Mỹ và kiểu Việt Nam. Nếu chỉ có một kiểu thì thay bằng `grouped_number_format` (loại `invalid_format`) để người dùng chuẩn hóa. Hai loại này loại trừ nhau, không báo cùng lúc (`detectors/numbers.py:145-184`).
- `non_numeric_in_numeric` (loại `type_mismatch`): **chỉ cho cột text gần-như-số**. Với cột `integer/float`, loại lỗi này vẫn do `OutliersDetector` báo như cũ, để không báo trùng (`detectors/numbers.py:186-207`).

```python
# detectors/numbers.py:94-112
        types = self.types_of(df, column_types)
        issues: list[DetectionIssue] = []
        for column in df.columns:
            kind_of_column = types[column]
            if kind_of_column not in ("integer", "float", "text"):
                continue
            series = df[column]
            present = series[~null_mask(series)].astype(str).str.strip()
            if present.empty:
                continue
            classes = map_unique(present, classify_number)
            if kind_of_column == "text":
                numeric_like = (classes != "invalid").sum()
                if numeric_like / len(present) < NEAR_NUMERIC_SHARE:
                    continue
                if _looks_like_code_column(str(column), present, classes):
                    continue
            issues.extend(self._column_issues(str(column), kind_of_column, present, classes))
        return issues
```

*Đoạn mã 4.17. Vòng lặp chính của NumbersDetector (`detectors/numbers.py:94-112`).*

**Tránh báo trùng với OutliersDetector.** Ô thuộc lớp `grouped_us`, `grouped_vn` hoặc `ambiguous` được loại khỏi tập "không phải số" của `OutliersDetector` (`detectors/outliers.py:49-50`), và khỏi tập tính IQR (`detectors/outliers.py:65-66`). Test `test_grouped_number_not_double_reported_as_non_numeric` kiểm tra điều này.

### 4.10.4. Giảm báo nhầm cho cột mã

Cột mã như `KH001`, `001`, `SKU` có nhiều giá trị "giống số" nhưng không phải để tính toán. Một cột text gần-như-số **không** bị kiểm tra nếu thỏa một trong ba điều kiện (`detectors/numbers.py:64-82`):

1. Tên cột chứa một *từ* thuộc {`ma`, `id`, `code`, `sku`} hoặc cặp từ `so hieu`, không phân biệt hoa thường và bỏ dấu (`detectors/numbers.py:32`, `detectors/numbers.py:64-71`). Tên được tách thành từ nên `format` hay `name` không bị coi là chứa `ma`.
2. Từ 20% giá trị dạng số có số 0 đứng đầu (`001`, `0123`) (`detectors/numbers.py:31`, `detectors/numbers.py:33`, `detectors/numbers.py:78-80`).
3. Tất cả giá trị không phải số đều có dạng mã chữ-số `^[A-Za-z]{1,4}\d+$`, như `A03` (`detectors/numbers.py:34`, `detectors/numbers.py:81-82`).

Lưu ý: điều kiện này chỉ áp dụng cho cột *đã bị xếp text*. Cột có từ 80% giá trị là số vẫn được coi là cột số, và khi đó `OutliersDetector` báo các ô không phải số như trước (mục 5.5).

### 4.10.5. So sánh trước và sau khi sửa

Bảng 4.3 là kết quả chạy thật: cột gồm 20 số nguyên 100–119 cộng thêm giá trị thử; cột "trước" dùng `outliers.py` ở commit `bcc5e63` (nạp lại từ git), cột "sau" dùng `run_all_detectors` hiện tại. Lệnh: `python -I before_after.py old_outliers.py before_after.json` (mô tả ở Phụ lục A).

| Giá trị thử | Kiểu cột | Trước khi sửa | Sau khi sửa |
|---|---|---|---|
| `12abc` | integer | non_numeric_in_numeric | non_numeric_in_numeric (giữ nguyên, báo 1 lần) |
| `$100` | integer | non_numeric_in_numeric | non_numeric_in_numeric (giữ nguyên) |
| `1 234` | integer | non_numeric_in_numeric | non_numeric_in_numeric (giữ nguyên) |
| `1.234,5` | integer | non_numeric_in_numeric ("không phải số") | grouped_number_format |
| `1,234.5` | integer | non_numeric_in_numeric ("không phải số") | grouped_number_format |
| `1,000` | integer | **iqr_outlier** (bị đọc thành 1 nên thành outlier giả) | ambiguous_number_format |
| `1.000` | integer | **iqr_outlier** (outlier giả) | ambiguous_number_format |
| `1,234.5` và `2.345,6` | integer | non_numeric_in_numeric | mixed_number_format |
| `1.000`, `1.5`, `2,5` | integer | iqr_outlier | ambiguous_number_format; iqr_outlier (1.5 và 2,5 là outlier thật của cụm 100–119) |
| cột text 60% số: `10,20,30,ab,cd` | text | (không báo) | non_numeric_in_numeric |
| cột mã `001,002,003,ab,cd` | text | (không báo) | (không báo – đúng) |
| cột toàn kiểu Việt Nam `1.234,5 …` | text | (không báo) | grouped_number_format |

*Bảng 4.3. Giá trị số: trước và sau khi thêm NumbersDetector.*

Điểm đáng chú ý: trước khi sửa, `1,000` không chỉ bị bỏ sót như một lỗi định dạng mà còn bị đọc thành 1 và báo **nhầm** là outlier.

## 4.11. Bốn cải tiến sau đợt đánh giá đầu tiên

Sau khi đánh giá mục 5.5 lần đầu, em sửa bốn điểm yếu của Task 2 (commit `32bae7c`). Bảng 4.4 là kết quả chạy thật: cột "Trước" dùng mã của commit `59db5d8` (giải nén bằng `git archive`), cột "Sau" dùng mã hiện tại; cùng bộ ca, cùng script `before_after_fixes.py` (Phụ lục A). Số trong ngoặc vuông là nhãn dòng được báo.

| Ca thử | Trước | Sau |
|---|---|---|
| 1. Cột 20 giá trị `5` và một giá trị `500` (IQR = 0) | (không báo) | iqr_outlier [20] |
| 1. Cột toàn giá trị `5` | (không báo) | (không báo) |
| 1. 18 giá trị `5`, rồi `6`, `7`, `500` | (không báo) | iqr_outlier [20] (chỉ `500`; `6` và `7` lệch dưới 50%) |
| 2. 21 email `uN@gmail.com` | near_duplicate_rows [10, 11, 12, 13…] (báo nhầm) | (không báo) |
| 2. "Nguyễn Văn An" và "Nguyen Van An " | near_duplicate_rows [1] | near_duplicate_rows [1] (giữ nguyên) |
| 2. Email `a@x.com` và ` A@X.COM` | email_case_whitespace [1] | email_case_whitespace [1]; near_duplicate_rows [1] |
| 2. Cùng tên, email khác nhau | (không báo trùng) | (không báo trùng) |
| 3. Năm `2099` và `1800` | (không báo) | implausible_year [9, 10] |
| 3. Năm `2024` | (không báo) | (không báo) |
| 4. `is_email('a..b@x.com')` | True | False |
| 4. `is_email('.a@x.com')` | True | False |
| 4. `is_email('a.@x.com')` | True | False |
| 4. `is_email('a@x')` | False | False (trước đó đã bị từ chối vì thiếu đuôi tên miền) |
| 4. Cột 16 email + `a..b@x.com` | near_duplicate_rows [10, 11, 12, 13…] (báo nhầm, không thấy email lỗi) | invalid_email [16] |

*Bảng 4.4. Bốn cải tiến: trước và sau.*

Ở ca 4, cột "Trước" cho thấy một hệ quả thú vị: vì `a..b@x.com` được coi là email hợp lệ, nó không bị báo, còn bộ so khớp mờ cũ lại báo nhầm các email đứng trước. Hai lỗi cũ che nhau.

## 4.12. Sắp xếp kết quả và độ bền của pipeline

`run_all_detectors` chạy lần lượt mọi detector trong `ALL_DETECTORS` (`detectors/__init__.py:20-30`), bọc từng detector trong `try/except` để một detector lỗi không làm hỏng cả phân tích (`detectors/__init__.py:44-47`), rồi sắp xếp kết quả theo mức nghiêm trọng (high → medium → low) và số dòng bị ảnh hưởng giảm dần (`detectors/__init__.py:48`).

```python
# detectors/__init__.py:35-48
def run_all_detectors(
    df: pd.DataFrame, column_types: dict[str, str] | None = None
) -> list[DetectionIssue]:
    """Chạy mọi detector; một detector lỗi không làm hỏng các detector còn lại.

    Kết quả sắp xếp từ nghiêm trọng nhất, rồi theo số dòng bị ảnh hưởng giảm dần.
    """
    issues: list[DetectionIssue] = []
    for detector_class in ALL_DETECTORS:
        try:
            issues.extend(detector_class().detect(df, column_types))
        except Exception:  # noqa: BLE001 - lỗi ở một detector không được chặn cả phân tích
            logger.exception("Detector %s gặp lỗi", detector_class.name)
    issues.sort(key=lambda i: (_SEVERITY_ORDER.get(i.severity, 3), -len(i.affected_row_indices)))
```

*Đoạn mã 4.18. Chạy mọi detector (`detectors/__init__.py:35-48`).*

Bảng 4.1 tổng hợp các detector và loại lỗi (mã `kind`) mà chúng tạo ra.

| Detector | Loại lỗi (`issue_type`) | Mã `kind` |
|---|---|---|
| MissingDetector | missing | missing_values |
| DuplicatesDetector | duplicate | exact_duplicate_rows, near_duplicate_rows |
| OutliersDetector | outlier; type_mismatch | iqr_outlier (phương pháp `iqr` hoặc `median_fallback`); non_numeric_in_numeric |
| NumbersDetector | invalid_format; inconsistent; type_mismatch | ambiguous_number_format, grouped_number_format; mixed_number_format; non_numeric_in_numeric |
| DatesDetector | invalid_format; inconsistent | invalid_date, implausible_year; mixed_date_format |
| PhonesDetector | invalid_format; inconsistent | invalid_phone; mixed_phone_format |
| EmailsDetector | invalid_format; inconsistent | invalid_email; email_case_whitespace |
| WhitespaceCaseDetector | inconsistent | extra_whitespace, mixed_case |
| InconsistencyDetector | inconsistent | value_variants |

*Bảng 4.1. Danh sách detector và loại lỗi.*

## 4.13. Giao diện hiển thị

Giao diện nằm ở trang **Tổng quan dữ liệu** (`frontend/views/overview.py`), gọi `get_issues` và `get_quality` (`frontend/views/overview.py:204-205`) và hiển thị trong ba tab (`frontend/views/overview.py:237`):

- **Thống kê cột:** bảng gồm tên cột, kiểu, tỉ lệ thiếu, số giá trị khác nhau, nhỏ nhất, lớn nhất, trung bình, định dạng, giá trị mẫu (`frontend/views/overview.py:43-62`); chọn một cột để xem chi tiết (`frontend/views/overview.py:65-81`).
- **Lỗi đã phát hiện:** bảng mức độ, cột, loại lỗi, số dòng, ví dụ và mô tả (`frontend/views/overview.py:84-103`); phía trên có tổng số nhóm lỗi và số lỗi theo từng mức (`frontend/views/overview.py:116-133`).
- **Biểu đồ:** tỉ lệ thiếu theo cột, cơ cấu kiểu dữ liệu, lỗi theo mức độ và phân bố giá trị của một cột (`frontend/views/overview.py:256-267`, `frontend/components/charts.py:31-67`, `frontend/components/charts.py:70-96`, `frontend/components/charts.py:120-126`).

Bốn thẻ chỉ số (số dòng, số cột, tỉ lệ thiếu trung bình, số nhóm lỗi) và điểm chất lượng nằm ở đầu trang (`frontend/views/overview.py:210-232`). Điểm chất lượng do module của thành viên khác tính.

`[CHÈN ẢNH: Hình 4.1 – màn hình Tổng quan dữ liệu, tab Thống kê cột]`

`[CHÈN ẢNH: Hình 4.2 – màn hình Tổng quan dữ liệu, tab Lỗi đã phát hiện]`

`[CHÈN ẢNH: Hình 4.3 – màn hình Tổng quan dữ liệu, tab Biểu đồ]`

Thành phần `frontend/components/dataset_summary.py:11-38` nạp tóm tắt các dataset gần đây của dự án (phiên bản hiện tại và điểm chất lượng của từng dataset); nó được trang chủ và trang tổng quan dự án dùng (`frontend/views/home.py:98`, `frontend/views/dashboard.py:258`).

# CHƯƠNG 5. KIỂM THỬ VÀ ĐÁNH GIÁ

## 5.1. Môi trường và cách chạy

- Hệ điều hành Windows 11; Python 3.11.9; PostgreSQL 16 chạy trong Docker.
- Test tích hợp dùng cơ sở dữ liệu riêng `data_cleaning_test` (tên suy ra từ `DATABASE_URL` cộng hậu tố `_test` theo `backend/tests/conftest.py:25-26`), không động vào dữ liệu thật.
- Các lệnh đã dùng (chạy trong thư mục `backend/`):

```
python -m pytest -q -p no:cacheprovider                                # toàn bộ test
python -m pytest tests/unit/test_profiling_and_detectors.py tests/unit/test_number_detector.py \
       tests/unit/test_detector_fixes.py tests/integration/test_profiling_api.py -p no:cacheprovider \
       --cov=app.services.detectors --cov=app.services.profiling \
       --cov=app.services.profiling_service --cov=app.api.v1.profiling --cov-report=term-missing
ruff check .      # kiểm tra lint
black --check .   # kiểm tra định dạng
```

## 5.2. Kết quả unit test và coverage

| Nhóm test | Số test | Kết quả |
|---|---|---|
| `tests/unit/test_profiling_and_detectors.py` (profiling và 8 detector) | 41 | Đạt |
| `tests/unit/test_number_detector.py` (NumbersDetector) | 52 | Đạt |
| `tests/unit/test_detector_fixes.py` (bốn cải tiến mục 4.11) | 32 | Đạt |
| `tests/integration/test_profiling_api.py` (API profiling, cần PostgreSQL) | 7 | Đạt |
| **Tổng Task 2** | **132** | **132 passed trong 9,15 giây** |
| Toàn bộ test của dự án | 533 | 533 passed trong 115,46 giây; `ruff` và `black` không báo lỗi |

*Bảng 5.1. Kết quả chạy test.* Số test được tính theo `pytest --collect-only`; ca có tham số (`parametrize`) được tính từng ca. Không có test cũ nào bị lỗi sau các thay đổi.

| Module | Câu lệnh | Thiếu | Độ phủ | Dòng chưa được kiểm |
|---|---|---|---|---|
| `api/v1/profiling.py` | 22 | 0 | 100% | – |
| `detectors/__init__.py` | 24 | 0 | 100% | – |
| `detectors/base.py` | 34 | 1 | 97% | 58 (thân phương thức trừu tượng) |
| `detectors/dates.py` | 35 | 0 | 100% | – |
| `detectors/duplicates.py` | 70 | 1 | 99% | 99 |
| `detectors/emails.py` | 21 | 0 | 100% | – |
| `detectors/inconsistency.py` | 96 | 9 | 91% | 57-60, 63-65, 117, 128 |
| `detectors/missing.py` | 18 | 0 | 100% | – |
| `detectors/numbers.py` | 85 | 0 | 100% | – |
| `detectors/outliers.py` | 60 | 1 | 98% | 116 |
| `detectors/phones.py` | 26 | 0 | 100% | – |
| `detectors/whitespace_case.py` | 55 | 4 | 93% | 24, 53, 80, 89 |
| `profiling/profiler.py` | 58 | 2 | 97% | 40, 44 |
| `profiling/type_inference.py` | 20 | 1 | 95% | 36 |
| `profiling/values.py` | 103 | 13 | 87% | 116-117, 157-167 |
| `profiling_service.py` | 52 | 0 | 100% | – |
| **Tổng** | **779** | **32** | **96%** | |

*Bảng 5.2. Độ phủ (coverage) các module Task 2.*

Phần chưa được kiểm tập trung ở hàm `parse_date_with_preference` (`profiling/values.py:155-167`, dùng cho việc chọn thứ tự ngày/tháng ở Rule Engine chứ không dùng trong phát hiện lỗi) và nhánh xử lý lỗi `NumberParseException` của `is_valid_phone` (`profiling/values.py:116-117`).

## 5.3. Bảng ca kiểm thử

File `docs/bao-cao/test-data/loi_du_lieu_mau.csv` (26 dòng, 13 cột) do em tạo, cài sẵn đủ các ca lỗi. Lệnh tạo: `python make_testdata.py loi_du_lieu_mau.csv`; lệnh chạy: `python run_detect.py result.json <file>` rồi `python expected.py result.json` (Phụ lục A). Số dòng trong bảng là chỉ số dòng bắt đầu từ 0, không tính dòng tiêu đề.

| STT | Cột | Loại lỗi (kind) | Mô tả ca | Mong đợi | Thực tế | Kết quả |
|---|---|---|---|---|---|---|
| 1 | (cả dòng) | exact_duplicate_rows | dòng 24 trùng hệt dòng 1 | [24] | [24] | Đúng |
| 2 | (cả dòng) | near_duplicate_rows | dòng 25 gần trùng dòng 2 (HOA/thường, dấu, khoảng trắng SĐT; email và SĐT giống nhau sau chuẩn hóa) | [25] | [25] | Đúng |
| 3 | ghi_chu | missing_values | ô trống, `N/A`, `-`, `null`, `không có` | cột bị báo | 24 dòng | Đúng |
| 4 | email | missing_values | email trống | [6] | [6] | Đúng |
| 5 | tuoi | iqr_outlier | 150 và -5 | [11, 12] | [11, 12] | Đúng |
| 6 | so_lan | iqr_outlier | 25 giá trị 5 và một giá trị 500 (IQR = 0) | [3] | [3] | Đúng |
| 7 | luong | non_numeric_in_numeric | `12abc`, `$100`, `1 234` | [8, 9, 10] | [8, 9, 10] | Đúng |
| 8 | phi_a | ambiguous_number_format | `1,000` và `1.000` | [4, 5] | [4, 5] | Đúng |
| 9 | phi_b | mixed_number_format | `1,234.5` lẫn `2.345,6` | [6, 7] | [6, 7] | Đúng |
| 10 | diem | non_numeric_in_numeric | cột 61% là số bị xếp text | cột bị báo | 10 dòng | Đúng |
| 11 | ngay_sinh | invalid_date | `31/02/2020`, `13/13/2000` | [13, 14] | [13, 14] | Đúng |
| 12 | ngay_sinh | implausible_year | `2099-01-01`, `1800-01-01` | [9, 10] | [9, 10] | Đúng |
| 13 | ngay_sinh | mixed_date_format | lẫn dd/MM/yyyy, yyyy-MM-dd, MM/dd/yyyy | cột bị báo | 12 dòng | Đúng |
| 14 | so_dien_thoai | invalid_phone | `12345`, `0123456789` | [16, 17] | [16, 17] | Đúng |
| 15 | so_dien_thoai | mixed_phone_format | khoảng trắng, +84, gạch ngang | [18, 19, 20, 25] | [18, 19, 20, 25] | Đúng |
| 16 | email | invalid_email | `a..b@x.com`, `.a@x.com`, `a.@x.com`, `abc@`, `a@b` | [13, 14, 15, 21, 22] | [13, 14, 15, 21, 22] | Đúng |
| 17 | email | email_case_whitespace | ` Tran@GMAIL.com `, `CUONG.LE@GMAIL.COM` | [23, 25] | [23, 25] | Đúng |
| 18 | ho_ten | extra_whitespace | khoảng trắng đầu chuỗi | [3] | [3] | Đúng |
| 19 | ho_ten | mixed_case | `BUI THI HOA`, `LE VAN CUONG` | [7, 25] | [7, 25] | Đúng |
| 20 | tinh_thanh | value_variants | `TPHCM`, `HCM`, `TP.HCM`, `TP. Hồ Chí Minh`; `Da Nang` và `Đà Nẵng` | cột bị báo | 16 dòng | Đúng |
| 21 | ma_kh | – | cột mã `KH001…` không được báo lỗi số | không có issue | không có issue | Đúng |

*Bảng 5.3. Ca kiểm thử: kết quả mong đợi và kết quả thực tế (21/21 khớp).*

**Lưu ý trung thực.** Dữ liệu thử do chính em thiết kế theo các ca đã biết, nên 21/21 khớp chỉ chứng minh các ca *đã dự kiến* hoạt động; nó không chứng minh detector không bỏ sót ca khác. Vì vậy mục 5.5 bổ sung bảng "ca khó". Ngoài mong đợi, detector còn báo thêm một issue: `mixed_case` ở cột `tinh_thanh` (7 dòng), hợp lý vì cột đó lẫn `TPHCM`, `TP.HCM` với `Da Nang`…

## 5.4. Kết quả trên dữ liệu mẫu

Chạy `run_all_detectors` (sau `profile_dataframe`) trên các file trong `sample_data/` qua hàm đọc file của dự án (`read_dataset_file`). Kết quả trên ba file mẫu giống hệt trước khi áp dụng bốn cải tiến (mục 4.11). Lệnh: `python -I run_detect.py result_sample.json ../sample_data/khach_hang_ban.csv ../sample_data/khach_hang_tieu_de_khac.csv ../sample_data/nhan_su_ban.xlsx ../docs/bao-cao/test-data/loi_du_lieu_mau.csv`.

| File | Số dòng × cột | Số nhóm lỗi | Thời gian profiling + detector |
|---|---|---|---|
| `khach_hang_ban.csv` | 30 × 6 | 13 | 15,0 ms + 49,4 ms |
| `khach_hang_tieu_de_khac.csv` | 10 × 7 | 1 | 13,9 ms + 25,8 ms |
| `nhan_su_ban.xlsx` | 30 × 6 | 13 (giống `khach_hang_ban.csv`) | 14,3 ms + 34,4 ms |
| `docs/bao-cao/test-data/loi_du_lieu_mau.csv` | 26 × 13 | 21 | 27,9 ms + 63,1 ms |

*Bảng 5.4. Kết quả phát hiện lỗi trên dữ liệu mẫu.*

Chi tiết `khach_hang_ban.csv` (30 dòng, 6 cột), số dòng tính từ 0:

| Mức | Loại | Mã kind | Cột | Số dòng | Ví dụ |
|---|---|---|---|---|---|
| high | inconsistent | value_variants | tinh_thanh | 18 | `HCM`, `TP.HCM`, `Hồ Chí Minh` |
| high | outlier | iqr_outlier | tuoi | 2 | `150`, `-5` |
| medium | inconsistent | mixed_date_format | ngay_sinh | 13 | `1995-03-12`, `1988-11-02` |
| medium | inconsistent | mixed_phone_format | so_dien_thoai | 7 | `0912 345 678`, `+84 933 445 566`, `090-555-1234` |
| medium | duplicate | exact_duplicate_rows | (cả dòng) | 1 | dòng "Tran Thi Binh" lặp |
| medium | invalid_format | invalid_email | email | 1 | `tranvanchinh@invalid-email` |
| low | inconsistent | email_case_whitespace | email | 5 | ` TranThiBinh@GMAIL.com `, `BUITHIHOA@GMAIL.COM` |
| low | missing | missing_values | tuoi | 4 | ô trống, `-` |
| low | missing | missing_values | ngay_sinh | 3 | ô trống |
| low | inconsistent | mixed_case | tinh_thanh | 3 | `TP.HCM`, `TPHCM` |
| low | missing | missing_values | so_dien_thoai | 2 | ô trống |
| low | missing | missing_values | tinh_thanh | 2 | ô trống, `N/A` |
| low | missing | missing_values | email | 1 | ô trống |

Các lỗi này khớp với bảng lỗi cài sẵn mô tả trong `sample_data/README.md` (trùng dòng, thiếu dữ liệu, ngày lẫn định dạng, số điện thoại nhiều kiểu, email không nhất quán, tên tỉnh/thành không nhất quán, outlier tuổi 150 và −5, token null `N/A` và `-`). `nhan_su_ban.xlsx` hiện dùng cùng cấu trúc dữ liệu nên cho kết quả giống hệt (README ghi chú đây là dữ liệu tạm). `khach_hang_tieu_de_khac.csv` chỉ có một lỗi: cột `Ghi chú` thiếu 5/10 giá trị.

## 5.5. Đánh giá: điểm mạnh, hạn chế, ca phát hiện sai hoặc bỏ sót

### 5.5.1. Điểm mạnh

- Phủ đủ các loại lỗi theo yêu cầu: trùng lặp, thiếu, outlier, sai định dạng ngày/số/điện thoại/email, cộng thêm ba mở rộng.
- Kiến trúc dễ mở rộng: thêm detector chỉ cần kế thừa `BaseDetector` và đăng ký vào `ALL_DETECTORS`; một detector lỗi không làm hỏng cả phân tích (`detectors/__init__.py:44-47`).
- Số điện thoại được kiểm tra bằng `phonenumbers` chứ không chỉ regex; ngày được kiểm tra bằng `strptime` nên bắt được ngày không tồn tại.
- Độ phủ test của Task 2 là 96%, trong đó 12/16 module đạt từ 97% trở lên.
- Thời gian tăng gần tuyến tính theo số dòng (Bảng 5.6).

### 5.5.2. Thời gian chạy theo kích thước dữ liệu

Đo trên dữ liệu sinh ngẫu nhiên 8 cột (mã, tên, email, SĐT, ngày, tuổi, lương, tỉnh) trong bộ nhớ. Lệnh: `python -I probe.py` (Phụ lục A). Máy cá nhân, một tiến trình.

| Số dòng | Profiling | Detector |
|---|---|---|
| 1.000 | 0,05 giây | 0,10 giây |
| 10.000 | 0,20 giây | 0,63 giây |
| 100.000 | 1,39 giây | 6,29 giây |
| 500.000 | 7,06 giây | 32,76 giây |

*Bảng 5.6. Thời gian chạy theo kích thước dữ liệu.*

Thời gian của detector tăng xấp xỉ tuyến tính (khoảng 6,3 giây mỗi 100.000 dòng), và các cải tiến ở mục 4.11 không làm chậm đáng kể. Cách tối ưu của mã: áp hàm đắt chỉ trên giá trị duy nhất (`profiling/values.py:77-80`), cache kết quả `phonenumbers` và `strptime`, suy luận kiểu trên mẫu tối đa 5000 giá trị (`profiling/type_inference.py:35-36`). Riêng phần trùng gần đúng là O(n²) trong từng nhóm nên bị giới hạn 2000 dòng. Việc profiling chạy **đồng bộ trong request** HTTP; mã cho tác vụ nền (`backend/app/workers/tasks.py`) hiện chỉ là hàm chưa cài đặt, nên với tệp rất lớn người dùng phải chờ.

### 5.5.3. Các ca khó và điểm bỏ sót

Kết quả đo thật bằng cách chèn một giá trị vào cột sạch, chạy `run_all_detectors` (Phụ lục A, `probe.py`, `probe2.py`, `before_after_fixes.py`). Cột "Đã sửa" ghi các ca đã đổi kết quả so với lần đánh giá đầu (mục 4.11).

| Ca thử | Mong đợi của một bộ kiểm tra tốt | Thực tế hiện tại | Ghi chú |
|---|---|---|---|
| Ngày mơ hồ `03/04/2020` lẫn cột `dd/05/2020` | cảnh báo mơ hồ | **không báo** | Luôn đọc theo dd/MM (`profiling/values.py:39`) |
| Ngày `29/02/2023` (năm không nhuận) | báo sai | báo `invalid_date` | Đúng |
| Năm `2099` và `1800` | cảnh báo ngoài miền hợp lý | báo `implausible_year` | **Đã sửa** |
| Email `a..b@x.com` | báo sai | báo `invalid_email` | **Đã sửa** |
| Email `user.gmail.com` (thiếu `@`) | báo sai | báo `invalid_email` | Đúng |
| Email có chữ có dấu | báo sai | báo `invalid_email` | Đúng |
| SĐT `0123456789` (đầu số 01) | báo sai | báo `invalid_phone` | Đúng |
| SĐT `0900000000` (số giả, đủ độ dài) | báo nghi ngờ | **không báo** | `phonenumbers` coi hợp lệ về mặt định dạng |
| Outlier `1000000000` giữa cụm 100–119 | báo | báo `iqr_outlier` | Đúng |
| Cột chỉ có 7 giá trị, một giá trị 9999 | báo | **không báo** | Dưới `MIN_VALUES = 8` (`detectors/outliers.py:24`) |
| 20 giá trị `5` và một giá trị `500` | báo | báo `iqr_outlier` | **Đã sửa** (phương án dự phòng) |
| `id` trùng nhưng nội dung khác | báo trùng theo khóa | **không báo** | Không có kiểm tra trùng theo khóa |
| Bảng 2000 dòng có 1 dòng gần trùng | báo | báo `near_duplicate_rows` | Đúng |
| Bảng 2001 dòng có 1 dòng gần trùng | báo | **không báo** | Giới hạn `NEAR_DUPLICATE_MAX_ROWS = 2000` (`detectors/duplicates.py:13`) |
| 21 email `uN@gmail.com` (một cột) | không báo trùng | không báo | **Đã sửa** (trước đây báo nhầm 10 dòng) |
| 300 dòng khác nhau chỉ ở số thứ tự (tên và email dài) | không báo trùng | không báo | Đúng |

*Bảng 5.5. Các ca khó và điểm bỏ sót.*

### 5.5.4. Hạn chế đã biết (tổng hợp)

1. **Số:** `to_number()` vẫn đọc `1,000` và `1.000` là 1 (không đổi theo yêu cầu). Do đó thống kê min/max/trung bình của cột (`profiling/profiler.py:70-77`) vẫn dùng giá trị bị hiểu sai này; `NumbersDetector` chỉ *cảnh báo*, không sửa.
2. **Số, cột mã:** heuristic cột mã chỉ áp dụng cho cột đã bị xếp text. Một cột như `["001","002","A03","004","005"]` có 80% giá trị là số nên được xếp `integer`; `NumbersDetector` bỏ qua cột này, nhưng `OutliersDetector` vẫn báo `A03` là "không phải số". Đây là hành vi có sẵn của `OutliersDetector`, chưa được xử lý.
3. **Số, cột text gần-như-số:** cột mã mà tên cột không chứa từ khóa, không có số 0 đứng đầu và có giá trị chữ không theo dạng `^[A-Za-z]{1,4}\d+$` vẫn có thể bị báo nhầm.
4. **Outlier:** không có Z-score; không áp dụng cho cột ít hơn 8 giá trị; cột có IQR = 0 nhưng dưới 80% giá trị bằng trung vị không được đánh giá; các ngưỡng 80% và 50% của phương án dự phòng là quy ước kinh nghiệm. Ngoài ra, khi người dùng áp dụng gợi ý `flag_outliers` (phương pháp IQR) lên cột có IQR = 0, Rule Engine (`rules/ops/outlier_ops.py:42-45`) đánh dấu mọi giá trị khác trung vị: với cột 18 giá trị `5`, rồi `6`, `7`, `500`, detector chỉ báo `500` còn Rule Engine gắn cờ cả ba dòng (đã chạy thử). Hai bên chưa thống nhất.
5. **Ngày:** không phân biệt được `dd/MM` với `MM/dd` khi ngày ≤ 12. Khoảng năm hợp lý [1900; năm nay + 1] là cố định và theo đồng hồ hệ thống nên kết quả có thể đổi theo thời gian; dữ liệu lịch sử trước 1900 hoặc cột hạn chót xa hơn một năm sẽ bị báo `implausible_year` dù hợp lệ.
6. **Email, điện thoại:** regex email vẫn đơn giản (không hỗ trợ dạng nháy kép, chữ Unicode, tên miền bắt đầu hoặc kết thúc bằng dấu gạch ngang vẫn được chấp nhận); email bất thường nay có thể làm cột email bị xếp `text` nếu quá 20% giá trị lỗi. Số điện thoại chỉ kiểm tra theo `phonenumbers`, không biết số có thật hay không.
7. **Trùng lặp:** không có trùng theo khóa; trùng gần đúng chỉ cho bảng ≤ 2000 dòng. Vì email và SĐT phải giống nhau sau chuẩn hóa, hai dòng cùng một người nhưng gõ sai email, hoặc một dòng thiếu email còn dòng kia có, sẽ không bị báo là gần trùng.
8. **Missing:** danh sách token thiếu cố định trong `data/null_tokens.json`; giá trị như `không có` luôn bị coi là thiếu dù trong ngữ cảnh nào đó có thể là câu trả lời hợp lệ.
9. **Kiểu cột:** ngưỡng 80% có thể xếp sai cột có nhiều giá trị bẩn thành `text`; cột dài hơn 5000 giá trị chỉ suy luận kiểu trên mẫu.
10. **Lưu trữ:** mỗi issue chỉ lưu 100 chỉ số dòng đầu (`profiling_service.py:18-20`), nên xem đầy đủ các dòng lỗi lớn cần tính lại.
11. **Hiệu năng:** chạy đồng bộ; chưa có tác vụ nền cho tệp rất lớn.
12. **Liên quan module khác (điểm chất lượng):** các mã `kind` `ambiguous_number_format`, `grouped_number_format`, `mixed_number_format` và `implausible_year` chưa nằm trong `VALIDITY_KINDS` và `CONSISTENCY_KINDS` của `services/quality.py:22-36`, nên chưa được tính vào điểm. Phương án dự phòng của outlier dùng chung `kind = "iqr_outlier"` nên được tính bình thường. Việc đăng ký `kind` mới cần phối hợp với thành viên phụ trách module đó.

# CHƯƠNG 6. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN

## 6.1. Kết quả đạt được

Phần Task 2 đã hoàn thành các nội dung: phân tích schema (suy luận kiểu và thống kê cột), phát hiện trùng lặp, thiếu, outlier, sai định dạng ngày, số, điện thoại và email; ba mở rộng gồm trùng gần đúng, khoảng trắng/hoa thường và giá trị viết không nhất quán. Kết quả được lưu vào cơ sở dữ liệu, cung cấp qua ba endpoint và hiển thị ở trang Tổng quan dữ liệu. Có 132 test cho Task 2 đều đạt với độ phủ 96%; toàn bộ 533 test của dự án đều đạt.

Trong quá trình làm, em phát hiện phần "sai định dạng số" chỉ được xử lý một phần và đã bổ sung `NumbersDetector` (commit `59db5d8`) để báo số nhập nhằng, số có dấu phân cách hàng nghìn, cột trộn kiểu Mỹ/Việt Nam và cột gần-như-số bị xếp text, đồng thời sửa lỗi `1,000` bị coi là outlier giả. Sau đợt đánh giá đầu, em sửa thêm bốn điểm yếu (commit `32bae7c`): outlier khi IQR = 0, bỏ so khớp mờ cho email/số điện thoại, báo năm vô lý và siết regex email.

## 6.2. Hạn chế

Các hạn chế chính (mục 5.5.4): không có Z-score, không kiểm tra trùng theo khóa, không phân biệt được ngày mơ hồ, trùng gần đúng giới hạn 2000 dòng, thống kê cột vẫn dùng `to_number()` đọc sai `1,000`, Rule Engine và detector chưa thống nhất cách đánh dấu outlier ở cột IQR = 0, các `kind` mới chưa được tính vào điểm chất lượng, và xử lý đồng bộ trong request.

## 6.3. Hướng phát triển

- Thêm Z-score (hoặc MAD – median absolute deviation) cho outlier và cho phép người dùng chọn ngưỡng; thống nhất ngưỡng giữa detector và Rule Engine.
- Cho phép chọn khóa để kiểm tra trùng lặp theo khóa; dùng kỹ thuật chia nhóm (blocking) để bỏ giới hạn 2000 dòng của trùng gần đúng.
- Cho phép người dùng chọn thứ tự ngày/tháng của cột, cấu hình khoảng năm hợp lý và cảnh báo ngày mơ hồ.
- Chuyển profiling của tệp lớn sang tác vụ nền với thanh tiến trình.
- Đăng ký các `kind` mới vào module điểm chất lượng (phối hợp với thành viên phụ trách).

# TÀI LIỆU THAM KHẢO

1. Wang, R. Y., & Strong, D. M. (1996). Beyond accuracy: What data quality means to data consumers. *Journal of Management Information Systems*, 12(4), 5–33.
2. Batini, C., Cappiello, C., Francalanci, C., & Maurino, A. (2009). Methodologies for data quality assessment and improvement. *ACM Computing Surveys*, 41(3), Article 16.
3. Tukey, J. W. (1977). *Exploratory Data Analysis*. Addison-Wesley.
4. pandas documentation. https://pandas.pydata.org/docs/
5. FastAPI documentation. https://fastapi.tiangolo.com/
6. SQLAlchemy 2.0 documentation. https://docs.sqlalchemy.org/en/20/
7. Python `re` – Regular expression operations. https://docs.python.org/3/library/re.html
8. python-phonenumbers (thư viện `phonenumbers`). https://github.com/daviddrysdale/python-phonenumbers
9. RapidFuzz documentation. https://rapidfuzz.github.io/RapidFuzz/
10. Streamlit documentation. https://docs.streamlit.io/
11. PostgreSQL 16 documentation. https://www.postgresql.org/docs/16/
12. pytest documentation. https://docs.pytest.org/

# PHỤ LỤC

## Phụ lục A. Hướng dẫn cài đặt và chạy

Các bước chạy toàn bộ hệ thống (trích từ `README.md` của dự án), thực hiện trong thư mục `data-cleaning-platform/`:

1. Tạo file môi trường: `cp .env.example .env` (Windows PowerShell: `Copy-Item .env.example .env`); kiểm tra `DATABASE_URL` khớp `POSTGRES_PORT`.
2. Chạy PostgreSQL bằng Docker Compose (xem `docker-compose.yml`, dịch vụ `postgres`).
3. Tạo môi trường Python 3.11 và cài thư viện trong `backend/requirements-dev.txt`.
4. Chạy migration: `cd backend && alembic upgrade head`.
5. Chạy backend: `uvicorn app.main:app --port 8000` (trong `backend/`).
6. Chạy frontend: `streamlit run app.py` (trong `frontend/`, đặt `BACKEND_URL` nếu khác `http://localhost:8000`).
7. Mở `http://localhost:8501`; tài khoản dùng thử xem `README.md`. Trên giao diện: tạo dự án → tải file → mở trang Tổng quan dữ liệu.

Các script đo đạc dùng trong báo cáo nằm trong `docs/bao-cao/scripts/`; chạy từ thư mục `backend/` bằng `python -I <script>` (các script nhận đường dẫn file kết quả làm đối số, xem đầu mỗi file). Riêng `before_after.py` cần bản cũ của `outliers.py`, lấy bằng: `git show bcc5e63:data-cleaning-platform/backend/app/services/detectors/outliers.py > old_outliers.py`.

- `make_testdata.py` – sinh `docs/bao-cao/test-data/loi_du_lieu_mau.csv`.
- `run_detect.py` – đọc file bằng `read_dataset_file`, chạy `profile_dataframe` và `run_all_detectors`, in từng issue (Bảng 5.3, 5.4).
- `probe.py`, `probe2.py` – các ca khó và đo thời gian (Bảng 5.5, 5.6).
- `before_after.py` – so sánh `outliers.py` của commit `bcc5e63` với phiên bản hiện tại (Bảng 4.3).
- `before_after_fixes.py` – chạy cùng bộ ca trên hai thư mục backend: commit `59db5d8` (giải nén bằng `git archive 59db5d8 backend/app`) và mã hiện tại (Bảng 4.4).
- `expected.py` – so kết quả `run_detect.py` với danh sách kết quả mong đợi (Bảng 5.3).

## Phụ lục B. Danh sách file của Task 2

| Nhóm | File |
|---|---|
| Profiling | `backend/app/services/profiling/profiler.py`, `type_inference.py`, `values.py`, `backend/app/services/profiling_service.py` |
| Detector | `backend/app/services/detectors/__init__.py`, `base.py`, `missing.py`, `duplicates.py`, `outliers.py`, `numbers.py`, `dates.py`, `phones.py`, `emails.py` |
| Mở rộng | `backend/app/services/detectors/whitespace_case.py`, `inconsistency.py`, `backend/app/data/provinces_vn.json` |
| Dữ liệu cấu hình | `backend/app/data/null_tokens.json` |
| API | `backend/app/api/v1/profiling.py` |
| Tác động phụ | `backend/app/services/ai/masking.py` (dùng `looks_like_email` thay `is_email`, mục 4.8) |
| Model, schema | `backend/app/models/schema_profile.py`, `data_issue.py`, `backend/app/schemas/profile.py`, `issue.py` |
| Migration | `backend/alembic/versions/0003_data_issue_details.py` |
| Test | `backend/tests/unit/test_profiling_and_detectors.py`, `test_number_detector.py`, `test_detector_fixes.py`, `backend/tests/integration/test_profiling_api.py` |
| Dữ liệu thử | `backend/tests/fixtures/dirty_sample.csv`, `sample_data/*`, `docs/bao-cao/test-data/loi_du_lieu_mau.csv`, các script trong `docs/bao-cao/scripts/` |
| Frontend | `frontend/views/overview.py`, `frontend/components/dataset_summary.py`, `frontend/components/charts.py` |

Commit liên quan: `02b6bb0` (profiling và các detector, ngày 03/11/2026), `59db5d8` (NumbersDetector) và `32bae7c` (bốn cải tiến mục 4.11).

## Phụ lục C. Mã nguồn sơ đồ Mermaid

Các sơ đồ ở Hình 3.1 – 3.4 được viết bằng Mermaid trong file `bao-cao-task2.md`. Trong file `.docx` chúng được giữ ở dạng mã nguồn kèm ghi chú `[CHÈN SƠ ĐỒ]` vì máy không có công cụ `mmdc` để xuất thành ảnh.

Mã nguồn các sơ đồ nằm ngay tại Chương 3 (các khối `mermaid`) của file này.
