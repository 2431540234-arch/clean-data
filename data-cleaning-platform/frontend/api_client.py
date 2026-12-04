"""Client gọi API backend bằng httpx, tự gắn JWT token (nếu có) vào header Authorization.

Đặt biến môi trường FRONTEND_MOCK=1 để chuyển sang dữ liệu mẫu (mock_api.py) thay vì gọi
backend thật. Đây là nơi DUY NHẤT chọn giữa mock và thật: các trang/component không biết.
"""

import contextlib
import hashlib
import os
from collections.abc import Callable
from typing import Any

import httpx


def _normalize_backend_url(value: str) -> str:
    """Thêm https:// nếu thiếu scheme (vd. chỉ dán tên miền .onrender.com) và bỏ dấu / cuối."""
    value = value.strip().rstrip("/")
    if value and "://" not in value:
        value = "https://" + value
    return value


BACKEND_URL = _normalize_backend_url(os.environ.get("BACKEND_URL", "http://localhost:8000"))
MOCK = os.environ.get("FRONTEND_MOCK", "").strip().lower() in {"1", "true", "yes"}

_SERVER_ERROR_MESSAGE = "Máy chủ gặp sự cố hoặc chức năng này chưa sẵn sàng. Vui lòng thử lại sau."
_CONNECTION_MESSAGE = "Không kết nối được tới máy chủ. Vui lòng kiểm tra mạng và thử lại."
_TIMEOUT_MESSAGE = "Máy chủ phản hồi quá lâu. Vui lòng thử lại sau ít phút."


class APIError(Exception):
    """Lỗi khi gọi API backend, giữ lại status_code và thông báo lỗi để hiển thị cho người dùng.

    `detail` là thông điệp tiếng Việt thân thiện cho người dùng; `technical` giữ nội dung gốc
    (nếu có) để hiển thị trong phần "Chi tiết kỹ thuật".
    """

    def __init__(self, status_code: int, detail: str, technical: str | None = None) -> None:
        self.status_code = status_code
        self.detail = detail
        self.technical = technical
        super().__init__(detail)


class APIConnectionError(APIError):
    """Không kết nối được hoặc quá thời gian chờ (status_code = 0)."""

    def __init__(self, detail: str, technical: str | None = None) -> None:
        super().__init__(0, detail, technical)


def data_source_label() -> str | None:
    """Nhãn nguồn dữ liệu để giao diện hiển thị khi không dùng backend thật, None nếu là thật."""
    return "Chế độ dữ liệu mẫu" if MOCK else None


def data_source_hint() -> str | None:
    """Gợi ý dùng thử (ví dụ tài khoản mẫu) đi kèm nhãn nguồn dữ liệu, None nếu là thật."""
    if not MOCK:
        return None
    import mock_api

    return mock_api.DEMO_HINT


def _headers(token: str | None) -> dict[str, str]:
    """Dựng header Authorization nếu có token."""
    if token:
        return {"Authorization": f"Bearer {token}"}
    return {}


def _format_detail(body: Any) -> str | None:
    """Rút gọn trường `detail` của backend (chuỗi, hoặc danh sách lỗi Pydantic) thành một câu."""
    if not isinstance(body, dict):
        return None
    detail = body.get("detail")
    if isinstance(detail, str):
        return detail
    if isinstance(detail, list):
        parts = []
        for item in detail:
            if isinstance(item, dict):
                field = ".".join(str(p) for p in item.get("loc", []) if p not in ("body", "query"))
                msg = str(item.get("msg", ""))
                parts.append(f"{field}: {msg}" if field else msg)
        return "; ".join(p for p in parts if p) or None
    return None


def _raise_for_response(response: httpx.Response) -> None:
    """Chuyển response lỗi (>= 400) thành APIError với thông điệp thân thiện."""
    try:
        body = response.json()
    except ValueError:
        body = None
    detail = _format_detail(body)
    technical = response.text[:500] or None

    if response.status_code >= 500 or detail is None:
        # Lỗi 5xx của backend (kể cả NotImplementedError) trả text thô: không đưa cho người dùng.
        message = (
            _SERVER_ERROR_MESSAGE
            if response.status_code >= 500
            else (f"Yêu cầu không thành công (mã {response.status_code}).")
        )
        raise APIError(response.status_code, message, technical)
    raise APIError(response.status_code, detail, technical)


def request(
    method: str,
    path: str,
    token: str | None = None,
    json: Any = None,
    params: dict[str, Any] | None = None,
    files: dict[str, Any] | None = None,
    timeout: float = 30.0,
    raw: bool = False,
    headers_out: dict[str, str] | None = None,
) -> Any:
    """Gọi API backend tại BACKEND_URL + path, raise APIError nếu không thành công.

    Args:
        method: "GET" | "POST" | "PUT" | "PATCH" | "DELETE".
        path: đường dẫn API, ví dụ "/api/v1/auth/login".
        token: JWT access token, nếu có sẽ gắn vào header Authorization.
        json: body JSON (dict hoặc list).
        raw: True để nhận nguyên bytes của response (dùng cho tải file xuất).
        headers_out: nếu có, được điền header phản hồi (khóa viết thường) để đọc `x-ai-status`.

    Raises:
        APIError: backend trả lỗi (status >= 400).
        APIConnectionError: không kết nối được hoặc quá thời gian chờ.
    """
    if MOCK:
        import mock_api

        result = mock_api.handle(
            method, path, token=token, json=json, params=params, files=files, raw=raw
        )
        if headers_out is not None:
            status = mock_api.ai_status(method, path, result)
            if status:
                headers_out["x-ai-status"] = status
        return result

    url = f"{BACKEND_URL}{path}"
    try:
        with httpx.Client(timeout=timeout) as client:
            response = client.request(
                method, url, headers=_headers(token), json=json, params=params, files=files
            )
    except httpx.TimeoutException as exc:
        raise APIConnectionError(_TIMEOUT_MESSAGE, repr(exc)) from exc
    except httpx.TransportError as exc:
        raise APIConnectionError(_CONNECTION_MESSAGE, repr(exc)) from exc

    if response.status_code >= 400:
        _raise_for_response(response)

    if headers_out is not None:
        headers_out.update({k.lower(): v for k, v in response.headers.items()})
    if raw:
        return response.content
    if response.content:
        return response.json()
    return None


def login(email: str, password: str) -> dict[str, Any]:
    """Đăng nhập, trả về {"access_token": ..., "token_type": "bearer"}."""
    return request("POST", "/api/v1/auth/login", json={"email": email, "password": password})


def register(email: str, password: str, full_name: str) -> dict[str, Any]:
    """Đăng ký tài khoản mới (luôn tạo role 'user')."""
    return request(
        "POST",
        "/api/v1/auth/register",
        json={"email": email, "password": password, "full_name": full_name},
    )


def get_me(token: str) -> dict[str, Any]:
    """Lấy thông tin user hiện tại từ token."""
    return request("GET", "/api/v1/auth/me", token=token)


def list_projects(token: str) -> list[dict[str, Any]]:
    """Danh sách project: admin thấy tất cả, user thường chỉ thấy của mình (ProjectOut)."""
    return request("GET", "/api/v1/projects", token=token)


def create_project(token: str, name: str) -> dict[str, Any]:
    """Tạo project mới thuộc về user đang đăng nhập."""
    return request("POST", "/api/v1/projects", token=token, json={"name": name})


def update_project(token: str, project_id: int, name: str) -> dict[str, Any]:
    """Đổi tên project."""
    return request("PUT", f"/api/v1/projects/{project_id}", token=token, json={"name": name})


def delete_project(token: str, project_id: int) -> dict[str, Any]:
    """Xóa project (chỉ owner hoặc admin)."""
    return request("DELETE", f"/api/v1/projects/{project_id}", token=token)


def upload_dataset(
    token: str, project_id: int, filename: str, content: bytes, mime: str | None = None
) -> dict[str, Any]:
    """Tải file CSV/Excel lên một project (DatasetUploadResponse). Có thể mất vài giây."""
    return request(
        "POST",
        "/api/v1/datasets/upload",
        token=token,
        params={"project_id": project_id},
        files={"file": (filename, content, mime or "application/octet-stream")},
        timeout=120.0,
    )


def start_chunked_upload(
    token: str, project_id: int, filename: str, size: int, sha256: str | None = None
) -> dict[str, Any]:
    """Mở phiên tải CSV lớn theo từng phần: {upload_id, part_size_bytes, max_bytes, ...}.

    `sha256` (hex) là mã SHA-256 của cả file để backend kiểm tra sau khi ghép các phần.
    """
    body: dict[str, Any] = {"filename": filename, "size": size}
    if sha256 is not None:
        body["sha256"] = sha256
    return request(
        "POST",
        "/api/v1/datasets/uploads",
        token=token,
        params={"project_id": project_id},
        json=body,
    )


def send_upload_part(
    token: str, upload_id: str, index: int, content: bytes, sha256: str | None = None
) -> dict[str, Any]:
    """Gửi phần thứ `index` (từ 0) của một phiên; gửi lại cùng số thì ghi đè.

    `sha256` (hex) là mã SHA-256 của phần này; backend từ chối phần không khớp.
    """
    return request(
        "PUT",
        f"/api/v1/datasets/uploads/{upload_id}/parts/{index}",
        token=token,
        params={"sha256": sha256} if sha256 is not None else None,
        files={"file": ("part", content, "application/octet-stream")},
        timeout=120.0,
    )


def complete_chunked_upload(token: str, upload_id: str, parts: int) -> dict[str, Any]:
    """Ghép các phần, đọc và tạo dataset (DatasetUploadResponse). File lớn có thể mất vài phút."""
    return request(
        "POST",
        f"/api/v1/datasets/uploads/{upload_id}/complete",
        token=token,
        json={"parts": parts},
        timeout=900.0,
    )


def abort_chunked_upload(token: str, upload_id: str) -> None:
    """Hủy phiên tải lên và xóa các phần đã gửi."""
    request("DELETE", f"/api/v1/datasets/uploads/{upload_id}", token=token)


_PART_RETRIES = 2  # số lần gửi lại một phần khi mạng chập chờn (không gửi lại khi backend báo lỗi)


def upload_dataset_in_parts(
    token: str,
    project_id: int,
    filename: str,
    content: bytes,
    on_progress: Callable[[int, int], None] | None = None,
) -> dict[str, Any]:
    """Tải CSV lớn: tự tách thành các phần, gửi lần lượt rồi để backend ghép và xử lý cả bộ.

    `on_progress(đã_gửi, tổng_phần)` được gọi sau mỗi phần. Lỗi giữa chừng thì hủy phiên đã mở.
    """
    session = start_chunked_upload(
        token, project_id, filename, len(content), hashlib.sha256(content).hexdigest()
    )
    upload_id, part_size = session["upload_id"], session["part_size_bytes"]
    total = -(-len(content) // part_size)
    try:
        for index in range(total):
            chunk = content[index * part_size : (index + 1) * part_size]
            for attempt in range(_PART_RETRIES + 1):
                try:
                    send_upload_part(
                        token, upload_id, index, chunk, sha256=hashlib.sha256(chunk).hexdigest()
                    )
                    break
                except APIConnectionError:
                    if attempt == _PART_RETRIES:
                        raise
            if on_progress is not None:
                on_progress(index + 1, total)
        return complete_chunked_upload(token, upload_id, total)
    except APIError as exc:
        if exc.status_code != 422 or "thiếu" not in exc.detail:  # thiếu phần: để phiên cho gửi bù
            with contextlib.suppress(APIError):  # phiên cũng tự hết hạn; không che lỗi gốc
                abort_chunked_upload(token, upload_id)
        raise


def get_dataset(token: str, dataset_id: int) -> dict[str, Any]:
    """Thông tin một dataset (DatasetOut)."""
    return request("GET", f"/api/v1/datasets/{dataset_id}", token=token)


def list_dataset_versions(token: str, dataset_id: int) -> list[dict[str, Any]]:
    """Mọi phiên bản của một dataset (DatasetVersionOut)."""
    return request("GET", f"/api/v1/datasets/{dataset_id}/versions", token=token)


def select_sheet(token: str, dataset_id: int, sheet_name: str) -> dict[str, Any]:
    """Chọn lại sheet khác của file Excel đã tải lên (DatasetUploadResponse)."""
    return request(
        "POST",
        f"/api/v1/datasets/{dataset_id}/select-sheet",
        token=token,
        params={"sheet_name": sheet_name},
        timeout=60.0,
    )


def get_profiling(token: str, version_id: int) -> dict[str, Any]:
    """Kết quả profiling đã lưu của một phiên bản (ProfilingResult); 404 nếu chưa chạy."""
    return request("GET", f"/api/v1/profiling/{version_id}", token=token)


def run_profiling(token: str, version_id: int) -> dict[str, Any]:
    """Chạy profiling cho một phiên bản và lưu kết quả (ProfilingResult)."""
    return request("POST", f"/api/v1/profiling/{version_id}/run", token=token, timeout=600.0)


def get_quality(token: str, version_id: int) -> dict[str, Any]:
    """Điểm chất lượng của một phiên bản (QualityReportOut)."""
    return request("GET", f"/api/v1/quality/{version_id}", token=token, timeout=300.0)


def list_project_datasets(token: str, project_id: int) -> list[dict[str, Any]]:
    """Dataset của một project, mới nhất trước (list[DatasetOut])."""
    return request("GET", f"/api/v1/projects/{project_id}/datasets", token=token)


def get_issues(token: str, version_id: int) -> list[dict[str, Any]]:
    """Lỗi dữ liệu đã phát hiện của một phiên bản (list[DataIssueOut]); 404 nếu chưa profiling."""
    return request("GET", f"/api/v1/profiling/{version_id}/issues", token=token, timeout=300.0)


def get_rows(
    token: str, dataset_id: int, version_id: int, offset: int = 0, limit: int = 100
) -> dict[str, Any]:
    """Một trang dòng dữ liệu của phiên bản (DatasetRowsPage: total, columns, rows)."""
    return request(
        "GET",
        f"/api/v1/datasets/{dataset_id}/versions/{version_id}/rows",
        token=token,
        params={"offset": offset, "limit": limit},
        timeout=60.0,
    )


def get_project(token: str, project_id: int) -> dict[str, Any]:
    """Thông tin một project (ProjectOut)."""
    return request("GET", f"/api/v1/projects/{project_id}", token=token)


def suggest_mapping(
    token: str,
    version_id: int,
    target_schema: list[str],
    status_out: dict[str, str] | None = None,
) -> dict[str, str | None]:
    """Gợi ý mapping cột nguồn -> cột đích (None nếu không khớp); body là mảng JSON cột chuẩn."""
    return request(
        "POST",
        f"/api/v1/mapping/{version_id}/suggest",
        token=token,
        json=target_schema,
        timeout=120.0,  # tầng 2 có thể gọi AI nên chậm hơn
        headers_out=status_out,
    )


def generate_suggestions(
    token: str, version_id: int, status_out: dict[str, str] | None = None
) -> list[dict[str, Any]]:
    """Sinh gợi ý làm sạch mới cho một phiên bản (list[SuggestionOut]). Có thể gọi AI nên chậm.

    `status_out` (tùy chọn) được điền header phản hồi; xem `ai_status_of`.
    """
    return request(
        "POST",
        "/api/v1/suggestions/generate",
        token=token,
        json={"version_id": version_id},
        timeout=300.0,
        headers_out=status_out,
    )


def list_suggestions(
    token: str, version_id: int, status_out: dict[str, str] | None = None
) -> list[dict[str, Any]]:
    """Mọi gợi ý đã có của một phiên bản (list[SuggestionOut])."""
    return request(
        "GET",
        f"/api/v1/suggestions/by-version/{version_id}",
        token=token,
        headers_out=status_out,
    )


def ai_status_of(headers: dict[str, str]) -> str | None:
    """Trạng thái AI ("used" | "disabled" | "fallback") từ `X-AI-Status`; None nếu không rõ."""
    value = headers.get("x-ai-status")
    return value if value in ("used", "disabled", "fallback") else None


def decide_suggestion(token: str, suggestion_id: int, decision: str) -> dict[str, Any]:
    """Chấp nhận ("accepted") hoặc từ chối ("rejected") một gợi ý (SuggestionOut)."""
    return request(
        "POST",
        f"/api/v1/suggestions/{suggestion_id}/decision",
        token=token,
        json={"decision": decision},
    )


def preview_rules(
    token: str, version_id: int, steps: list[dict[str, Any]], sample_rows: int = 50
) -> dict[str, Any]:
    """Xem trước kết quả khi áp dụng các bước rule (PreviewResult), chưa ghi dữ liệu thật."""
    return request(
        "POST",
        "/api/v1/preview",
        token=token,
        json={"version_id": version_id, "rule_set": {"steps": steps}, "sample_rows": sample_rows},
        timeout=300.0,
    )


def apply_rules(token: str, dataset_id: int, steps: list[dict[str, Any]]) -> dict[str, Any]:
    """Áp dụng các bước rule lên phiên bản hiện tại, tạo phiên bản mới (DatasetVersionOut)."""
    return request(
        "POST",
        f"/api/v1/versions/{dataset_id}/apply",
        token=token,
        json={"steps": steps},
        timeout=600.0,
    )


def undo_version(token: str, dataset_id: int) -> dict[str, Any]:
    """Quay lại phiên bản cha của phiên bản hiện tại (trả DatasetVersionOut mới hiện tại)."""
    return request("POST", f"/api/v1/versions/{dataset_id}/undo", token=token)


def redo_version(token: str, dataset_id: int) -> dict[str, Any]:
    """Tiến tới phiên bản con gần nhất của phiên bản hiện tại (DatasetVersionOut)."""
    return request("POST", f"/api/v1/versions/{dataset_id}/redo", token=token)


def restore_version(token: str, dataset_id: int, version_id: int) -> dict[str, Any]:
    """Đặt một phiên bản trong lịch sử thành phiên bản hiện tại (DatasetVersionOut)."""
    return request("POST", f"/api/v1/versions/{dataset_id}/restore/{version_id}", token=token)


def export_csv(token: str, version_id: int) -> bytes:
    """Nội dung file CSV (UTF-8 có BOM) của một phiên bản."""
    return request("GET", f"/api/v1/export/{version_id}/csv", token=token, raw=True, timeout=600.0)


def export_excel(token: str, version_id: int) -> bytes:
    """Nội dung file Excel nhiều sheet (dữ liệu + báo cáo chất lượng) của một phiên bản."""
    return request(
        "GET", f"/api/v1/export/{version_id}/excel", token=token, raw=True, timeout=900.0
    )


def audit_me(token: str) -> list[dict[str, Any]]:
    """Nhật ký hoạt động của chính user (list[AuditLogOut], mới nhất trước)."""
    return request("GET", "/api/v1/audit/me", token=token)


def audit_all(token: str) -> list[dict[str, Any]]:
    """Nhật ký toàn hệ thống (chỉ admin)."""
    return request("GET", "/api/v1/audit/all", token=token)


def admin_list_users(token: str) -> list[dict[str, Any]]:
    """Danh sách mọi user (chỉ admin) (list[UserOut])."""
    return request("GET", "/api/v1/admin/users", token=token)


def change_password(token: str, old_password: str, new_password: str) -> dict[str, Any]:
    """Đổi mật khẩu của chính user đang đăng nhập.

    Mọi token cũ bị vô hiệu; phản hồi có `access_token` mới cho phiên hiện tại.
    """
    return request(
        "POST",
        "/api/v1/auth/change-password",
        token=token,
        json={"old_password": old_password, "new_password": new_password},
    )


def admin_update_user(
    token: str, user_id: int, *, role: str | None = None, is_active: bool | None = None
) -> dict[str, Any]:
    """Đổi quyền và/hoặc khóa/mở một user (chỉ admin); chỉ gửi các trường được truyền."""
    payload: dict[str, Any] = {}
    if role is not None:
        payload["role"] = role
    if is_active is not None:
        payload["is_active"] = is_active
    return request("PATCH", f"/api/v1/admin/users/{user_id}", token=token, json=payload)


def admin_reset_password(token: str, user_id: int) -> dict[str, Any]:
    """Đặt lại mật khẩu cho một user; response có thể kèm `new_password` (mật khẩu tạm)."""
    return request("POST", f"/api/v1/admin/users/{user_id}/reset-password", token=token)


def admin_stats(token: str) -> dict[str, Any]:
    """Thống kê tổng quan hệ thống (SystemStatsOut, chỉ admin)."""
    return request("GET", "/api/v1/admin/stats", token=token)


def list_rule_templates(token: str, project_id: int) -> list[dict[str, Any]]:
    """Lấy danh sách các mẫu quy tắc đã lưu trong dự án."""
    return request("GET", f"/api/v1/rules/by-project/{project_id}", token=token)


def create_rule_template(
    token: str,
    project_id: int,
    name: str,
    description: str | None = None,
    rule_set: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Tạo mẫu quy tắc mới trong dự án."""
    payload: dict[str, Any] = {"name": name, "rule_set": rule_set or {"steps": []}}
    if description:
        payload["description"] = description
    return request("POST", f"/api/v1/rules/by-project/{project_id}", token=token, json=payload)


def delete_rule_template(token: str, rule_id: int) -> dict[str, Any]:
    """Xóa một mẫu quy tắc."""
    return request("DELETE", f"/api/v1/rules/{rule_id}", token=token)
