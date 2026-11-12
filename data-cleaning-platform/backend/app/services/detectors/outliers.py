"""Detector phát hiện outlier và giá trị sai kiểu trên các cột số.

Phương pháp phát hiện outlier:
  1. IQR (Tukey): giá trị ngoài [Q1 - 1,5*IQR, Q3 + 1,5*IQR] là outlier; ngoài hệ số 3,0 là rất xa.
  2. Dự phòng khi IQR = 0 (hơn nửa giá trị bằng nhau nên khoảng IQR suy biến): nếu từ 80% giá trị
     bằng đúng trung vị thì cột được coi là "gần như hằng số", và giá trị lệch khỏi trung vị quá
     50% |trung vị| là outlier (trung vị bằng 0 thì dùng độ lệch tuyệt đối 1). Rất xa khi lệch
     hơn 3 lần ngưỡng đó. Cột có IQR = 0 nhưng dưới 80% giá trị bằng trung vị: không đánh giá.
Cả hai nhánh cần tối thiểu 8 giá trị số hợp lệ và đều dùng mã `kind` là "iqr_outlier" (trường
`extra["method"]` cho biết nhánh nào) để các module khác xử lý chung.
"""

import pandas as pd

from app.services.detectors.base import (
    BaseDetector,
    DetectionIssue,
    first_examples,
    severity_by_ratio,
)
from app.services.detectors.numbers import is_valid_grouped_number
from app.services.profiling.values import format_number, null_mask, percent, to_number

MIN_VALUES = 8  # ít hơn thì thống kê tứ phân vị không đáng tin
IQR_FACTOR = 1.5  # ngoài [Q1 - 1,5*IQR, Q3 + 1,5*IQR] là outlier
IQR_FACTOR_EXTREME = 3.0  # ngoài hệ số này là outlier rất xa
CONSTANT_SHARE = 0.8  # IQR = 0: từ ngưỡng này giá trị bằng trung vị thì dùng phương án dự phòng
CONSTANT_REL_DEVIATION = 0.5  # phương án dự phòng: lệch quá 50% |trung vị| là outlier
CONSTANT_ZERO_MEDIAN_DEVIATION = 1.0  # trung vị = 0: lệch tuyệt đối quá giá trị này là outlier


class OutliersDetector(BaseDetector):
    """Phát hiện giá trị bất thường (outlier) và giá trị không phải số trên cột số."""

    name = "outliers"

    def detect(
        self, df: pd.DataFrame, column_types: dict[str, str] | None = None
    ) -> list[DetectionIssue]:
        """Với mỗi cột số: giá trị không phải số -> type_mismatch; ngoài ngưỡng IQR -> outlier."""
        types = self.types_of(df, column_types)
        issues = []
        for column in df.columns:
            if types[column] not in ("integer", "float"):
                continue
            series = df[column]
            present = series[~null_mask(series)].astype(str).str.strip()
            numbers = present.map(to_number)
            # Số có dấu phân cách hàng nghìn (1.234,5): NumbersDetector báo, không báo trùng.
            bad = present[numbers.isna() & ~present.map(is_valid_grouped_number)]
            if len(bad):
                issues.append(
                    DetectionIssue(
                        issue_type="type_mismatch",
                        column=str(column),
                        severity=severity_by_ratio(len(bad) / len(present), high=0.1, medium=0.02),
                        message=(
                            f"Cột số '{column}' có {len(bad)} giá trị không phải số "
                            f"(vd. {', '.join(repr(x) for x in first_examples(bad, 3))})."
                        ),
                        affected_row_indices=[int(i) for i in bad.index],
                        extra={"kind": "non_numeric_in_numeric", "examples": first_examples(bad)},
                    )
                )
            # 1,000 / 1.000 / 1.234,5 chưa rõ giá trị thật (xem NumbersDetector): không đưa vào IQR.
            valid = numbers[~present.map(is_valid_grouped_number)].dropna()
            issue = self._outliers(str(column), valid, present)
            if issue:
                issues.append(issue)
        return issues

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
        outliers = valid[mask]
        return DetectionIssue(
            issue_type="outlier",
            column=column,
            severity="high" if extreme else "medium",
            message=(
                f"Cột '{column}' có {count} giá trị bất thường ({percent(count, len(valid))}), "
                f"ngoài khoảng [{format_number(float(low))}; {format_number(float(high))}]."
            ),
            affected_row_indices=[int(i) for i in outliers.index],
            extra={
                "kind": "iqr_outlier",
                "method": "iqr",
                "lower_bound": float(low),
                "upper_bound": float(high),
                "examples": first_examples(present[outliers.index]),
            },
        )

    @staticmethod
    def _median_outliers(
        column: str, valid: pd.Series, present: pd.Series
    ) -> DetectionIssue | None:
        """Phương án dự phòng khi IQR = 0: so với trung vị của cột gần như hằng số."""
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
        outliers = valid[mask]
        low, high = median - tolerance, median + tolerance
        return DetectionIssue(
            issue_type="outlier",
            column=column,
            severity="high" if extreme else "medium",
            message=(
                f"Cột '{column}' gần như toàn một giá trị ({format_number(median)}) nhưng có "
                f"{count} giá trị lệch xa trung vị, ngoài khoảng "
                f"[{format_number(low)}; {format_number(high)}]."
            ),
            affected_row_indices=[int(i) for i in outliers.index],
            extra={
                "kind": "iqr_outlier",
                "method": "median_fallback",
                "median": median,
                "lower_bound": low,
                "upper_bound": high,
                "examples": first_examples(present[outliers.index]),
            },
        )
