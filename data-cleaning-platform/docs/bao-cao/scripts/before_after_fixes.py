"""So sánh bốn sửa đổi: chạy cùng bộ ca trên một thư mục backend (đối số 1), in kết quả JSON.

Dùng:  python -I before_after_fixes.py <thư mục backend> <file kết quả .json>
"Trước": thư mục giải nén từ `git archive 59db5d8`; "Sau": thư mục backend hiện tại.
"""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, sys.argv[1])
import pandas as pd
from app.services.detectors import run_all_detectors
from app.services.profiling.profiler import profile_dataframe
from app.services.profiling.values import is_email

def run(values, name="c", extra=None):
    cols = {name: values}
    cols.update(extra or {})
    df = pd.DataFrame(cols, dtype=str)
    types = {c.column_name: c.inferred_type for c in profile_dataframe(df)}
    out = sorted({f"{i.extra.get('kind')}{list(i.affected_row_indices)[:4]}" for i in run_all_detectors(df, types)
                  if i.extra.get("kind") != "exact_duplicate_rows"})
    return "; ".join(out) or "(không báo)"

D = [f"2020-0{m}-10" for m in range(1, 10)]
cases = {
 "1. IQR=0: 20 giá trị 5 + 500": run(["5"] * 20 + ["500"]),
 "1. IQR=0: toàn giá trị 5": run(["5"] * 21),
 "1. IQR=0: 18×5 + 6, 7 + 500": run(["5"] * 18 + ["6", "7", "500"]),
 "2. 21 email uN@gmail.com": run([f"u{i}@gmail.com" for i in range(21)]),
 "2. 'Nguyễn Văn An' vs 'Nguyen Van An '": run(["Nguyễn Văn An", "Nguyen Van An ", "Trần Thị Bình"]),
 "2. email ' A@X.COM' vs 'a@x.com'": run(["a@x.com", " A@X.COM", "b@y.com"]),
 "2. cùng tên, khác email": run(["Nguyen Van An", "NGUYEN VAN AN "], "ten", {"e": ["an1@x.com", "an2@x.com"]}),
 "3. năm 2099 và 1800": run([*D, "2099-01-01", "1800-01-01"]),
 "3. năm 2024": run([*D, "2024-05-05"]),
}
for v in ["a..b@x.com", ".a@x.com", "a.@x.com", "a@x", "a.b@x.com"]:
    cases[f"4. is_email('{v}')"] = str(is_email(v))
    cases[f"4. cột 16 email + '{v}'"] = run([f"u{i}@gmail.com" for i in range(16)] + [v])
json.dump(cases, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, v in cases.items():
    print(f"{k} | {v}")
