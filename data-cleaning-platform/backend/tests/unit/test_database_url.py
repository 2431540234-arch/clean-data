"""Chuỗi kết nối kiểu Render (postgres://) phải được đổi sang driver psycopg 3."""

import pytest

from app.core.config import Settings, normalize_database_url


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("postgres://u:p@h:5432/db", "postgresql+psycopg://u:p@h:5432/db"),
        ("postgresql://u:p@h/db", "postgresql+psycopg://u:p@h/db"),
        ("postgresql+psycopg://u:p@h/db", "postgresql+psycopg://u:p@h/db"),
    ],
)
def test_normalize_database_url(raw: str, expected: str) -> None:
    assert normalize_database_url(raw) == expected


def test_settings_applies_normalization() -> None:
    assert Settings(DATABASE_URL="postgres://u:p@h/db").DATABASE_URL.startswith(
        "postgresql+psycopg://"
    )
