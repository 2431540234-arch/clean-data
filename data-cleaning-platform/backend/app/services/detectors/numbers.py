"""Detector phát hiện sai định dạng số: dấu phân cách nhập nhằng, trộn kiểu US/VN, cột "gần như số".

Không đổi hành vi của `to_number()` (module khác đang dùng). Detector này tự phân loại từng chuỗi:

  plain          12, -5            số nguyên không có dấu phân cách
  decimal        1.5, 1,5, 0,500   một dấu, phần sau không đúng 3 chữ số (hoặc phần đầu là 0)
  ambiguous      1,000  1.000      một dấu + đúng 3 chữ số: có thể là hàng nghìn hoặc thập phân
  grouped_us     1,234.5  1,234,567   phẩy ngăn nghìn, chấm thập phân (kiểu Mỹ)
  grouped_vn     1.234,5  1.234.567   chấm ngăn nghìn, phẩy thập phân (kiểu VN)
  invalid        12abc, $100, 1 234, abc   mọi chuỗi còn lại

Phạm vi: cột kiểu integer/float, và cột bị xếp là text nhưng có >= 50% giá trị trông giống số.
Các ô `invalid` của cột integer/float do OutliersDetector báo (kind non_numeric_in_numeric);
detector này chỉ báo chúng ở cột text gần-như-số để không báo trùng.
"""

import re

import pandas as pd
from unidecode import unidecode

from app.services.detectors.base import (
    BaseDetector,
    DetectionIssue,
    first_examples,
    severity_by_ratio,
)
from app.services.profiling.values import map_unique, null_mask

NEAR_NUMERIC_SHARE = 0.5  # cột text có từ ngưỡng này giá trị giống số trở lên thì được kiểm tra
LEADING_ZERO_SHARE = 0.2  # >= ngưỡng này số có số 0 đứng đầu (001, 0123) -> cột mã, bỏ qua
_CODE_NAME_TOKENS = frozenset({"ma", "id", "code", "sku"})  # từ trong tên cột báo hiệu cột mã
_LEADING_ZERO_RE = re.compile(r"^[+-]?0\d")
_CODE_VALUE_RE = re.compile(r"^[A-Za-z]{1,4}\d+$")  # mã chữ-số: A03, SP001

_PLAIN_RE = re.compile(r"^[+-]?\d+$")
_AMBIGUOUS_RE = re.compile(r"^[+-]?[1-9]\d{0,2}[.,]\d{3}$")
_GROUPED_US_RE = re.compile(r"^[+-]?[1-9]\d{0,2}(?:,\d{3})+(?:\.\d+)?$")
_GROUPED_VN_RE = re.compile(r"^[+-]?[1-9]\d{0,2}(?:\.\d{3})+(?:,\d+)?$")
_DECIMAL_RE = re.compile(r"^[+-]?\d+[.,]\d+$")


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


def is_valid_grouped_number(value: str) -> bool:
    """True nếu là số hợp lệ có dấu phân cách hàng nghìn (kiểu US hoặc VN) hoặc nhập nhằng."""
    return classify_number(value) in ("grouped_us", "grouped_vn", "ambiguous")


def _is_code_column_name(name: str) -> bool:
    """Tên cột là cột mã? So khớp theo TỪ (không phân biệt hoa thường, bỏ dấu): ma_kh, Mã, SKU,
    customer_id, so_hieu. So theo từ để 'format' hay 'name' không bị coi là chứa 'ma'.
    """
    tokens = [t for t in re.split(r"[^a-z0-9]+", unidecode(name).lower()) if t]
    if any(t in _CODE_NAME_TOKENS for t in tokens):
        return True
    return any(a == "so" and b == "hieu" for a, b in zip(tokens, tokens[1:], strict=False))


def _looks_like_code_column(name: str, present: pd.Series, classes: pd.Series) -> bool:
    """Cột text gần-như-số nhưng thực chất là cột mã (không phải số để tính toán)?"""
    if _is_code_column_name(name):
        return True
    numeric = present[classes != "invalid"]
    if len(numeric) and numeric.str.match(_LEADING_ZERO_RE).mean() >= LEADING_ZERO_SHARE:
        return True
    invalid = present[classes == "invalid"]
    return bool(len(invalid)) and bool(invalid.str.match(_CODE_VALUE_RE).all())


class NumbersDetector(BaseDetector):
    """Phát hiện định dạng số nhập nhằng, trộn kiểu US/VN và cột gần như số bị xếp thành text."""

    name = "numbers"

    def detect(
        self, df: pd.DataFrame, column_types: dict[str, str] | None = None
    ) -> list[DetectionIssue]:
        """Mỗi cột đủ điều kiện có thể sinh: ambiguous_number_format, mixed/grouped, non_numeric."""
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

    @staticmethod
    def _column_issues(
        column: str, column_type: str, present: pd.Series, classes: pd.Series
    ) -> list[DetectionIssue]:
        issues: list[DetectionIssue] = []
        total = len(present)

        ambiguous = present[classes == "ambiguous"]
        if len(ambiguous):
            issues.append(
                DetectionIssue(
                    issue_type="invalid_format",
                    column=column,
                    severity=severity_by_ratio(len(ambiguous) / total, high=0.3, medium=0.0),
                    message=(
                        f"Cột '{column}' có {len(ambiguous)} số có định dạng nhập nhằng "
                        f"(vd. {', '.join(repr(x) for x in first_examples(ambiguous, 3))}): "
                        f"có thể là dấu phân cách hàng nghìn hoặc dấu thập phân."
                    ),
                    affected_row_indices=[int(i) for i in ambiguous.index],
                    extra={
                        "kind": "ambiguous_number_format",
                        "column_type": column_type,
                        "examples": first_examples(ambiguous),
                    },
                )
            )

        us = present[classes == "grouped_us"]
        vn = present[classes == "grouped_vn"]
        grouped = present[classes.isin(["grouped_us", "grouped_vn"])]
        if len(us) and len(vn):
            issues.append(
                DetectionIssue(
                    issue_type="inconsistent",
                    column=column,
                    severity="high",
                    message=(
                        f"Cột '{column}' trộn hai kiểu viết số: kiểu Mỹ (1,234.5) {len(us)} dòng "
                        f"và kiểu Việt Nam (1.234,5) {len(vn)} dòng."
                    ),
                    affected_row_indices=[int(i) for i in grouped.index],
                    extra={
                        "kind": "mixed_number_format",
                        "column_type": column_type,
                        "styles": {"us": int(len(us)), "vn": int(len(vn))},
                        "examples": first_examples(grouped),
                    },
                )
            )
        elif len(grouped):
            style = "us" if len(us) else "vn"
            issues.append(
                DetectionIssue(
                    issue_type="invalid_format",
                    column=column,
                    severity=severity_by_ratio(len(grouped) / total, high=0.3, medium=0.02),
                    message=(
                        f"Cột '{column}' có {len(grouped)} số kèm dấu phân cách hàng nghìn "
                        f"(vd. {', '.join(repr(x) for x in first_examples(grouped, 3))}), "
                        f"cần chuẩn hóa trước khi tính toán."
                    ),
                    affected_row_indices=[int(i) for i in grouped.index],
                    extra={
                        "kind": "grouped_number_format",
                        "column_type": column_type,
                        "style": style,
                        "examples": first_examples(grouped),
                    },
                )
            )

        if column_type == "text":  # cột integer/float: OutliersDetector đã báo ô không phải số
            invalid = present[classes == "invalid"]
            if len(invalid):
                issues.append(
                    DetectionIssue(
                        issue_type="type_mismatch",
                        column=column,
                        severity=severity_by_ratio(len(invalid) / total, high=0.1, medium=0.02),
                        message=(
                            f"Cột '{column}' gần như là cột số nhưng bị xếp là văn bản vì có "
                            f"{len(invalid)} giá trị không phải số "
                            f"(vd. {', '.join(repr(x) for x in first_examples(invalid, 3))})."
                        ),
                        affected_row_indices=[int(i) for i in invalid.index],
                        extra={
                            "kind": "non_numeric_in_numeric",
                            "column_type": "text",
                            "examples": first_examples(invalid),
                        },
                    )
                )
        return issues
