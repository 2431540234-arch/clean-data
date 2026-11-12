"""Detector phát hiện dòng trùng lặp tuyệt đối và gần đúng (chuẩn hóa, fuzzy cho cột text)."""

import re

import numpy as np
import pandas as pd
from rapidfuzz import fuzz, process

from app.services.detectors.base import BaseDetector, DetectionIssue, severity_by_ratio
from app.services.profiling.values import normalize_key, percent

NEAR_DUPLICATE_SCORE = 95  # độ giống tối thiểu (0-100) để coi là trùng gần đúng
NEAR_DUPLICATE_MAX_ROWS = 2000  # ma trận so sánh cặp O(n^2): bỏ qua với bảng lớn hơn
MIN_KEY_LENGTH = 8  # khóa quá ngắn thì giống nhau là chuyện thường, không đáng tin


def _normalize_phone(value: str) -> str:
    """SĐT về dạng 0xxxxxxxxx: bỏ khoảng trắng/dấu, +84 hoặc 84 ở đầu đổi thành 0."""
    digits = re.sub(r"[^\d+]", "", value)
    if digits.startswith("+84"):
        return "0" + digits[3:]
    if digits.startswith("84") and len(digits) >= 11:
        return "0" + digits[2:]
    return digits


def _row_preview(row: pd.Series, limit: int = 3) -> str:
    cells = [f"{col}={val}" for col, val in row.items() if str(val).strip()][:limit]
    return "; ".join(cells)


class DuplicatesDetector(BaseDetector):
    """Phát hiện dòng trùng lặp tuyệt đối (df.duplicated()) và gần đúng (chuẩn hóa, rapidfuzz)."""

    name = "duplicates"

    def detect(
        self, df: pd.DataFrame, column_types: dict[str, str] | None = None
    ) -> list[DetectionIssue]:
        """Trả về DetectionIssue cho dòng trùng hoàn toàn và dòng gần như trùng.

        Dòng "bị ảnh hưởng" là các bản sao đứng sau bản đầu tiên (xóa chúng là xong).
        """
        total = len(df)
        if total < 2:
            return []
        issues = []
        exact = df.duplicated(keep="first")
        count = int(exact.sum())
        if count:
            issues.append(
                DetectionIssue(
                    issue_type="duplicate",
                    column=None,
                    severity=severity_by_ratio(count / total, high=0.1, medium=0.02),
                    message=(
                        f"Có {count} dòng trùng hoàn toàn với dòng khác ({percent(count, total)})."
                    ),
                    affected_row_indices=[int(i) for i in df.index[exact]],
                    extra={
                        "kind": "exact_duplicate_rows",
                        "examples": [_row_preview(row) for _, row in df[exact].head(3).iterrows()],
                    },
                )
            )
        near = self._near_duplicates(df[~exact], self.types_of(df, column_types))
        if near:
            issues.append(
                DetectionIssue(
                    issue_type="duplicate",
                    column=None,
                    severity="medium" if len(near) / total >= 0.02 else "low",
                    message=(
                        f"Có {len(near)} dòng gần như trùng với dòng khác "
                        f"(chỉ khác khoảng trắng, hoa/thường, dấu hoặc lỗi gõ nhẹ)."
                    ),
                    affected_row_indices=near,
                    extra={
                        "kind": "near_duplicate_rows",
                        "examples": [_row_preview(df.loc[i]) for i in near[:3]],
                    },
                )
            )
        return issues

    @staticmethod
    def _near_duplicates(df: pd.DataFrame, types: dict[str, str]) -> list[int]:
        """Nhãn dòng là bản sao gần đúng của một dòng đứng trước nó.

        Hai dòng là bản sao gần đúng khi cùng thỏa:
          - cột email và SĐT: GIỐNG NHAU sau chuẩn hóa (cắt khoảng trắng, chữ thường; SĐT về dạng
            0xxxxxxxxx). Hai cột này KHÔNG so khớp mờ: email hay SĐT chỉ khác một ký tự là hai
            người khác nhau;
          - cột văn bản (text): khóa ghép đã bỏ dấu/hoa thường/dấu câu dài từ 8 ký tự và giống
            nhau từ 95/100 (rapidfuzz). Khóa ngắn hơn không được so khớp mờ.
        Cột số và ngày thường khác nhau giữa hai bản ghi hợp lệ nên không tham gia.
        """
        if len(df) < 2 or len(df) > NEAR_DUPLICATE_MAX_ROWS:
            return []
        text_cols = [c for c in df.columns if types.get(c) == "text"]
        id_cols = [c for c in df.columns if types.get(c) in ("email", "phone")]
        if not text_cols and not id_cols:
            return []

        n_rows = len(df)
        identity = (
            [
                tuple(
                    _normalize_phone(str(x)) if types.get(c) == "phone" else str(x).strip().lower()
                    for c, x in zip(id_cols, values, strict=True)
                )
                for values in df[id_cols].itertuples(index=False, name=None)
            ]
            if id_cols
            else [()] * n_rows
        )
        text_keys = (
            [
                " ".join(normalize_key(str(x)) for x in values if str(x).strip())
                for values in df[text_cols].itertuples(index=False, name=None)
            ]
            if text_cols
            else [""] * n_rows
        )
        labels = list(df.index)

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
            scores = process.cdist(
                [text_keys[p] for p in usable],
                [text_keys[p] for p in usable],
                scorer=fuzz.ratio,
                dtype=np.uint8,
                score_cutoff=NEAR_DUPLICATE_SCORE,
                workers=1,
            )
            skipped: set[int] = set()
            for a in range(len(usable)):
                if a in skipped:
                    continue
                for b in range(a + 1, len(usable)):
                    if scores[a, b] >= NEAR_DUPLICATE_SCORE:
                        skipped.add(b)
            redundant.update(usable[b] for b in skipped)
        return [int(labels[p]) for p in sorted(redundant)]
