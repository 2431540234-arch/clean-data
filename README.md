# clean-data — Data Cleaning Platform

Nền tảng làm sạch dữ liệu: tải CSV/Excel, phát hiện lỗi (thiếu giá trị, trùng, sai định dạng, ngoại lai...), gợi ý và áp dụng quy tắc làm sạch có thể hoàn tác. Gồm PostgreSQL 16, backend FastAPI và frontend Streamlit.

Toàn bộ mã nguồn, cách chạy local bằng Docker Compose và tài liệu kỹ thuật nằm trong [`data-cleaning-platform/`](data-cleaning-platform/README.md).

## Deploy lên Render

File [`render.yaml`](render.yaml) (Blueprint) tạo 3 thành phần trên gói Free, region Singapore: Postgres `dataclean-db`, backend `dataclean-backend`, frontend `dataclean-frontend`. Mỗi lần push lên `main`, Render tự deploy lại. Backend tự chạy `alembic upgrade head` khi khởi động.

### Các bước

1. Render → **Blueprints** → **New Blueprint Instance** → chọn repo `clean-data`, nhánh `main` → **Apply**.
2. Chờ deploy xong. Mở service `dataclean-backend`, chép địa chỉ công khai (vd. `https://dataclean-backend.onrender.com`); kiểm tra `<địa chỉ>/health` trả `{"status": ...}`.
3. Service `dataclean-frontend` → **Environment** → đặt `BACKEND_URL` = địa chỉ công khai của backend (bắt buộc dùng địa chỉ công khai `https://…onrender.com`, vì web service Free không nhận lưu lượng mạng nội bộ) → lưu, Render tự deploy lại.
4. Nếu địa chỉ frontend không phải `https://dataclean-frontend.onrender.com` (Render thêm hậu tố khi tên bị trùng), sửa `CORS_ORIGINS` của backend thành `["https://<địa-chỉ-frontend>"]` (danh sách JSON).

### Biến môi trường cần tự điền

| Service | Biến | Gợi ý |
|---|---|---|
| frontend | `BACKEND_URL` | `https://dataclean-backend.onrender.com` (bắt buộc) |
| backend | `ANTHROPIC_API_KEY` / `OPENAI_API_KEY` | Tùy chọn. Để trống thì AI tự tắt, hệ thống chỉ dùng gợi ý theo quy tắc |
| backend | `STORAGE_ENDPOINT`, `STORAGE_BUCKET`, `STORAGE_ACCESS_KEY`, `STORAGE_SECRET_KEY` | Tùy chọn. Chỉ cần khi muốn lưu tệp lâu dài trên S3-compatible (Supabase Storage, Cloudflare R2) |
| backend | `CORS_ORIGINS` | Chỉ sửa khi tên miền frontend khác mặc định (xem bước 4) |

`DATABASE_URL` (từ database) và `JWT_SECRET` (tự sinh) do Blueprint tự đặt; không cần điền.

### Tạo tài khoản quản trị

Trong Render, mở database `dataclean-db` → **Connections** → chép **External Database URL**. Sau đó, từ máy cá nhân (đã cài `requirements.txt` của backend), chạy trong thư mục `data-cleaning-platform/backend`:

PowerShell:

```powershell
$env:DATABASE_URL = "<External Database URL>"
python scripts/create_admin.py --email admin@example.com --password "<mật-khẩu-mạnh>" --full-name "Admin"
```

bash:

```bash
DATABASE_URL="<External Database URL>" python scripts/create_admin.py --email admin@example.com --password "<mật-khẩu-mạnh>" --full-name "Admin"
```

Dạng `postgres://…` được tự đổi sang `postgresql+psycopg://…`. Không commit URL này vào repo.

### Lưu ý gói Free

- Dịch vụ **ngủ sau 15 phút** không có truy cập; lần mở đầu sau khi ngủ chậm khoảng 1 phút (cả frontend lẫn backend).
- Hệ thống tệp là tạm thời: **tệp tải lên và tệp Parquet bị mất** khi dịch vụ khởi động lại hoặc ngủ (bản ghi trong Postgres vẫn còn). Muốn giữ lâu dài, cấu hình lưu trữ S3-compatible qua các biến `STORAGE_*` ở trên.
- Database Free của Render có thời hạn và dung lượng giới hạn; xem điều khoản hiện hành của Render.
