"""Outlier khi IQR=0, trùng gần đúng không fuzzy email/SĐT, năm hợp lý, regex email chặt hơn."""

from datetime import datetime

import pandas as pd
import pytest

from app.services.ai.masking import mask_value
from app.services.detectors import run_all_detectors
from app.services.detectors.dates import DatesDetector
from app.services.detectors.duplicates import DuplicatesDetector
from app.services.detectors.emails import EmailsDetector
from app.services.detectors.outliers import OutliersDetector
from app.services.profiling.type_inference import infer_column_type
from app.services.profiling.values import is_email, looks_like_email


def frame(**columns) -> pd.DataFrame:
    return pd.DataFrame({k: list(v) for k, v in columns.items()}, dtype=str)


def kinds(issues):
    return sorted(i.extra["kind"] for i in issues)


# ---------------------------------------------------------------- 1. outlier khi IQR = 0


def test_constant_column_with_one_huge_value_is_reported():
    df = frame(a=["5"] * 20 + ["500"])
    (issue,) = OutliersDetector().detect(df)
    assert issue.issue_type == "outlier" and issue.severity == "high"
    assert issue.affected_row_indices == [20]
    assert issue.extra["kind"] == "iqr_outlier" and issue.extra["method"] == "median_fallback"
    assert issue.extra["median"] == 5.0


def test_all_equal_column_is_not_reported():
    assert OutliersDetector().detect(frame(a=["5"] * 21)) == []


def test_small_deviations_in_constant_column_are_not_outliers():
    # 6 và 7 lệch 20% và 40% so với trung vị 5 (dưới ngưỡng 50%), chỉ 500 là outlier
    df = frame(a=["5"] * 18 + ["6", "7", "500"])
    (issue,) = OutliersDetector().detect(df)
    assert issue.affected_row_indices == [20]


def test_constant_column_below_80_percent_is_not_evaluated():
    df = frame(a=["5"] * 13 + ["9"] * 8)  # 62% bằng trung vị, IQR = 0
    assert OutliersDetector().detect(df) == []


def test_zero_median_uses_absolute_deviation():
    (issue,) = OutliersDetector().detect(frame(a=["0"] * 20 + ["3"]))
    assert issue.affected_row_indices == [20] and issue.severity == "medium"
    assert OutliersDetector().detect(frame(a=["0"] * 20 + ["1"])) == []  # lệch đúng 1: chưa vượt


def test_constant_fallback_needs_min_values():
    assert OutliersDetector().detect(frame(a=["5"] * 6 + ["500"])) == []  # 7 giá trị < 8


def test_regular_iqr_path_reports_method_iqr():
    ages = ["29", "34", "37", "32", "26", "40", "31", "33", "150", "30", "28"]
    (issue,) = OutliersDetector().detect(frame(a=ages))
    assert issue.extra["method"] == "iqr"


# ---------------------------------------------------------------- 2. trùng gần đúng


def test_similar_emails_are_not_near_duplicates():
    df = frame(e=[f"u{i}@gmail.com" for i in range(21)])
    assert DuplicatesDetector().detect(df) == []
    assert kinds([i for i in run_all_detectors(df) if i.issue_type == "duplicate"]) == []


def test_accented_name_still_near_duplicate():
    df = frame(ten=["Nguyễn Văn An", "Nguyen Van An ", "Trần Thị Bình"])
    (issue,) = DuplicatesDetector().detect(df)
    assert issue.extra["kind"] == "near_duplicate_rows" and issue.affected_row_indices == [1]


def test_email_equal_after_trim_and_lowercase_is_near_duplicate():
    df = frame(e=["a@x.com", " A@X.COM", "b@y.com"])
    (issue,) = DuplicatesDetector().detect(df)
    assert issue.affected_row_indices == [1]


def test_phone_equal_after_normalisation_is_near_duplicate():
    df = frame(p=["0912345678", "+84 912 345 678", "84912345678", "0912345679", "0988111222"])
    (issue,) = DuplicatesDetector().detect(df, {"p": "phone"})
    assert issue.affected_row_indices == [1, 2]


def test_same_name_but_different_email_is_not_a_duplicate():
    df = frame(ten=["Nguyen Van An", "NGUYEN VAN AN "], e=["an1@x.com", "an2@x.com"])
    assert DuplicatesDetector().detect(df) == []


def test_same_name_and_same_normalised_email_is_a_duplicate():
    df = frame(ten=["Nguyen Van An", "NGUYEN VAN AN "], e=["an@x.com", " AN@x.com"])
    (issue,) = DuplicatesDetector().detect(df)
    assert issue.affected_row_indices == [1]


def test_short_text_is_not_fuzzy_matched():
    df = frame(ten=["An", "AN ", "Bình"])  # khóa "an" chỉ 2 ký tự < 8
    assert DuplicatesDetector().detect(df) == []


def test_typo_in_long_text_is_still_matched():
    df = frame(ten=["Nguyen Van Anh", "Nguyen Van An", "Tran Thi Binh"])
    (issue,) = DuplicatesDetector().detect(df)
    assert issue.affected_row_indices == [1]


# ---------------------------------------------------------------- 3. năm hợp lý

DATES = [f"2020-0{m}-10" for m in range(1, 10)]


def test_implausible_years_are_reported_as_invalid_format():
    df = frame(d=[*DATES, "2099-01-01", "1800-01-01", "2024-05-05"])
    (issue,) = [i for i in DatesDetector().detect(df) if i.extra["kind"] == "implausible_year"]
    assert issue.issue_type == "invalid_format"
    assert issue.affected_row_indices == [9, 10]  # 2099 và 1800; 2024 không bị báo
    assert issue.extra["min_year"] == 1900 and issue.extra["max_year"] == datetime.now().year + 1


def test_year_boundaries():
    this_year = datetime.now().year
    ok = [f"{this_year + 1}-01-01", "1900-01-01"]
    bad = [f"{this_year + 2}-01-01", "1899-12-31"]
    df = frame(d=[*DATES, *ok, *bad])
    (issue,) = [i for i in DatesDetector().detect(df) if i.extra["kind"] == "implausible_year"]
    assert issue.affected_row_indices == [11, 12]


def test_plausible_dates_have_no_year_issue():
    assert DatesDetector().detect(frame(d=[*DATES, "2024-05-05"])) == []


def test_impossible_date_is_not_double_reported_as_implausible_year():
    df = frame(d=[*DATES, "31/02/2020"])
    assert "implausible_year" not in kinds(DatesDetector().detect(df))


# ---------------------------------------------------------------- 4. regex email


@pytest.mark.parametrize(
    "value", ["a..b@x.com", ".a@x.com", "a.@x.com", "a@x", "a@x..com", "a@.com"]
)
def test_stricter_email_rejects(value):
    assert is_email(value) is False


@pytest.mark.parametrize(
    "value", ["a@x.com", "a.b@x.com", "a_b+tag@sub.x.co", "A-B%c@x.vn", " a@x.com "]
)
def test_stricter_email_still_accepts_valid(value):
    assert is_email(value) is True


def test_emails_detector_reports_the_new_invalid_forms():
    good = [f"u{i}@gmail.com" for i in range(16)]
    bad = ["a..b@x.com", ".a@x.com", "a.@x.com", "a@x"]
    df = frame(e=[*good, *bad])
    assert infer_column_type(df["e"]) == "email"
    (issue,) = [i for i in EmailsDetector().detect(df) if i.extra["kind"] == "invalid_email"]
    assert issue.affected_row_indices == [16, 17, 18, 19]


def test_malformed_emails_are_still_masked_before_sending_to_ai():
    assert mask_value("a..b@x.com") == "a***@x.com"
    assert mask_value(".a@x.com") == ".***@x.com"
    assert mask_value("user@localhost") == "u***@localhost"
    assert looks_like_email("a..b@x.com") and not looks_like_email("Hà Nội")
