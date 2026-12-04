#!/bin/sh
# Khởi động backend: chạy migration rồi mở API. Render cấp cổng qua $PORT (local mặc định 8000).
set -e
alembic upgrade head
exec uvicorn app.main:app --host 0.0.0.0 --port "${PORT:-8000}"
