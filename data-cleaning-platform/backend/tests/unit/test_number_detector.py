"""NumbersDetector: định dạng số nhập nhằng, trộn kiểu US/VN, cột gần như số bị xếp thành text."""

import pandas as pd
import pytest

from app.services.detectors import ALL_DETECTORS, run_all_detectors
from app.services.detectors.numbers import NumbersDetector, classify_number
from app.services.detectors.outliers import OutliersDetector
from app.services.profiling.type_inference import infer_column_type
from app.services.profiling.values import to_number

BASE = [str(x) for x in range(10, 30)]  # 20 số nguyên sạch -> cột được suy luận là integer


def frame(**columns) -> pd.DataFrame:
    return pd.DataFrame({k: list(v) for k, v in columns.items()}, dtype=str)


def kinds(issues):
    return sorted(i.extra["kind"] for i in issues)


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("12", "plain"),
        ("-5", "plain"),
        ("1.5", "decimal"),
        ("1,5", "decimal"),
        ("0,500", "decimal"),  # phần nguyên là 0 -> không thể là hàng nghìn
        ("1,000", "ambiguous"),
        ("1.000", "ambiguous"),
        ("12.345", "ambiguous"),
        ("1,234.5", "grouped_us"),
        ("1,234,567", "grouped_us"),
        ("1.234,5", "grouped_vn"),
        ("1.234.567", "grouped_vn"),
        ("12abc", "invalid"),
        ("$100", "invalid"),
        ("1 234", "invalid"),
        ("abc", "invalid"),
        ("1e3", "invalid"),
        ("1.234.5", "invalid"),
    ],
)
def test_classify_number(value, expected):
    assert classify_number(value) == expected


def test_to_number_behaviour_is_unchanged():
    """Detector mới không đổi to_number(): vẫn đọc 1,000 thành 1.0 và từ chối 1.234,5."""
    assert to_number("1,000") == 1.0
    assert to_number("1.000") == 1.0
    assert to_number("1.234,5") is None


def test_ambiguous_thousands_separator_is_reported_not_silently_read_as_one():
    for value in ("1,000", "1.000"):
        df = frame(gia=[*BASE, value])
        issues = NumbersDetector().detect(df)
        assert kinds(issues) == ["ambiguous_number_format"]
        assert issues[0].issue_type == "invalid_format"
        assert issues[0].affected_row_indices == [20]


def test_ambiguous_mixed_with_real_decimals_in_same_column():
    df = frame(gia=[*BASE, "1.000", "1.5", "2,5"])
    issues = NumbersDetector().detect(df)
    assert kinds(issues) == ["ambiguous_number_format"]
    assert issues[0].affected_row_indices == [20]  # chỉ 1.000; 1.5 và 2,5 là thập phân rõ ràng


def test_mixed_us_and_vn_styles():
    df = frame(gia=[*BASE, "1,234.5", "2.345,6"])
    issues = NumbersDetector().detect(df)
    assert kinds(issues) == ["mixed_number_format"]
    assert issues[0].issue_type == "inconsistent" and issues[0].severity == "high"
    assert issues[0].extra["styles"] == {"us": 1, "vn": 1}
    assert issues[0].affected_row_indices == [20, 21]


@pytest.mark.parametrize(("value", "style"), [("1,234.5", "us"), ("1.234,5", "vn")])
def test_single_grouped_style_is_reported_once(value, style):
    df = frame(gia=[*BASE, value])
    issues = NumbersDetector().detect(df)
    assert kinds(issues) == ["grouped_number_format"]
    assert issues[0].extra["style"] == style


def test_strange_characters_in_numeric_column_reported_once_by_outliers_only():
    """12abc, $100, 1 234 trong cột số: đúng một issue non_numeric, không báo trùng."""
    for value in ("12abc", "$100", "1 234"):
        df = frame(gia=[*BASE, value])
        assert infer_column_type(df["gia"]) == "integer"
        assert NumbersDetector().detect(df) == []  # nhường cho OutliersDetector
        out = [
            i for i in OutliersDetector().detect(df) if i.extra["kind"] == "non_numeric_in_numeric"
        ]
        assert len(out) == 1 and out[0].affected_row_indices == [20]
        allissues = run_all_detectors(df)
        assert sum(i.extra["kind"] == "non_numeric_in_numeric" for i in allissues) == 1


def test_grouped_number_not_double_reported_as_non_numeric():
    df = frame(gia=[*BASE, "1.234,5"])
    allissues = run_all_detectors(df)
    assert kinds([i for i in allissues if i.column == "gia"]) == ["grouped_number_format"]
    assert [i for i in OutliersDetector().detect(df) if i.issue_type == "type_mismatch"] == []


def test_near_numeric_text_column_is_still_reported():
    """Cột 60% là số nhưng bị xếp text (chỉ <80% khớp) -> vẫn báo giá trị không phải số."""
    df = frame(gia=["10", "20", "30", "40", "50", "60", "ab", "cd", "x1", "y2"])
    assert infer_column_type(df["gia"]) == "text"
    issues = NumbersDetector().detect(df)
    assert kinds(issues) == ["non_numeric_in_numeric"]
    assert issues[0].issue_type == "type_mismatch"
    assert issues[0].extra["column_type"] == "text"
    assert issues[0].affected_row_indices == [6, 7, 8, 9]


def test_near_numeric_text_column_with_vn_format_only():
    df = frame(gia=["1.234,5", "2.000,0", "3.100,5", "4.200,75", "5.000,0"])
    assert infer_column_type(df["gia"]) == "text"
    assert kinds(NumbersDetector().detect(df)) == ["grouped_number_format"]


def test_text_column_below_half_numeric_is_ignored():
    df = frame(ten=["An", "Binh", "Cuong", "Dung", "Em", "Phuc", "10", "20"])
    assert NumbersDetector().detect(df) == []


def test_clean_and_non_numeric_types_are_ignored():
    assert NumbersDetector().detect(frame(gia=BASE)) == []
    assert NumbersDetector().detect(frame(gia=["1.5", "2,5", "3.25"] * 4)) == []
    emails = frame(e=["a@x.com", "b@y.vn", "c@z.org"] * 3)
    assert NumbersDetector().detect(emails) == []
    assert NumbersDetector().detect(frame(a=[""] * 5)) == []  # toàn ô trống


def test_registered_and_run_all_detectors_includes_numbers():
    assert NumbersDetector in ALL_DETECTORS
    df = frame(gia=[*BASE, "1,000"])
    assert "ambiguous_number_format" in kinds(run_all_detectors(df))


def test_issue_row_indices_are_labels_of_dataframe():
    df = frame(gia=[*BASE, "1,000"])
    df.index = [f for f in range(100, 121)]
    issues = NumbersDetector().detect(df)
    assert issues[0].affected_row_indices == [120]


# ---------------------------------------------------------------- giảm báo nhầm cột mã
# Lưu ý: cột có >= 80% giá trị là số được suy luận là integer; khi đó ô lạ do OutliersDetector báo.
# NumbersDetector chỉ xét cột text, nên các cột dưới đây có 60% giá trị là số (cột text thật).


def test_user_example_code_column_is_not_reported_by_numbers_detector():
    df = frame(gia=["001", "002", "A03", "004", "005"])
    assert NumbersDetector().detect(df) == []


def test_text_code_column_with_leading_zeros_is_not_reported():
    df = frame(gia=["001", "002", "003", "ab", "cd"])
    assert infer_column_type(df["gia"]) == "text"
    assert NumbersDetector().detect(df) == []


def test_leading_zero_share_threshold():
    letters = ["ab", "cd", "ef", "gh"]
    at_20 = frame(x=["007", "20", "30", "40", "50", *letters])  # 1/5 = 20% -> cột mã, bỏ qua
    assert NumbersDetector().detect(at_20) == []
    below_20 = frame(x=["007", "20", "30", "40", "50", "60", *letters])  # 1/6 = 16,7% -> vẫn báo
    assert kinds(NumbersDetector().detect(below_20)) == ["non_numeric_in_numeric"]
    none = frame(x=["7", "20", "30", "40", "50", *letters])  # 0% -> vẫn báo
    assert kinds(NumbersDetector().detect(none)) == ["non_numeric_in_numeric"]


CODE_VALUES = ["10", "20", "ab", "cd", "50"]


@pytest.mark.parametrize(
    "name",
    ["ma_kh", "Mã", "MÃ_KHÁCH_HÀNG", "customer_id", "ID", "SKU", "so_hieu", "Product-Code"],
)
def test_code_column_names_are_skipped(name):
    df = pd.DataFrame({name: CODE_VALUES}, dtype=str)
    assert infer_column_type(df[name]) == "text"
    assert NumbersDetector().detect(df) == []


@pytest.mark.parametrize("name", ["gia", "format_tien", "name_gia", "diem", "so_luong"])
def test_ordinary_column_names_are_not_treated_as_code(name):
    df = pd.DataFrame({name: CODE_VALUES}, dtype=str)
    assert kinds(NumbersDetector().detect(df)) == ["non_numeric_in_numeric"]


def test_non_numeric_values_that_are_all_alnum_codes_are_skipped():
    df = frame(gia=["10", "20", "SP1", "AB12", "50"])
    assert infer_column_type(df["gia"]) == "text"
    assert NumbersDetector().detect(df) == []


def test_near_numeric_with_plain_letters_is_still_reported():
    df = frame(gia=["10", "20", "ab", "cd", "50"])
    issues = NumbersDetector().detect(df)
    assert kinds(issues) == ["non_numeric_in_numeric"]
    assert issues[0].affected_row_indices == [2, 3]


def test_user_example_with_letters_is_reported_once_in_full_pipeline():
    """["10","20","ab","40","50"] có 80% số -> integer -> OutliersDetector báo, đúng một lần."""
    df = frame(gia=["10", "20", "ab", "40", "50"])
    found = [i for i in run_all_detectors(df) if i.extra["kind"] == "non_numeric_in_numeric"]
    assert len(found) == 1 and found[0].affected_row_indices == [2]


# ---------------------------------------------------------------- outlier không tính 1,000 là 1

CLUSTER = [str(x) for x in range(100, 120)]  # 1.0 chắc chắn là outlier của cụm này


def test_ambiguous_value_is_excluded_from_iqr():
    control = OutliersDetector().detect(frame(gia=[*CLUSTER, "1"]))
    assert kinds(control) == ["iqr_outlier"]  # số 1 thật sự là outlier
    assert to_number("1,000") == 1.0  # to_number không đổi: trước đây "1,000" bị tính thành 1
    for value in ("1,000", "1.000", "1.234,5", "1,234.5"):
        issues = OutliersDetector().detect(frame(gia=[*CLUSTER, value]))
        assert issues == [], value
