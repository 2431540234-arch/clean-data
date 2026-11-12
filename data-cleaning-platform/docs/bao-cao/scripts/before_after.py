import sys, importlib.util, json; sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, ".")
import pandas as pd
from app.services.detectors import run_all_detectors
from app.services.profiling.profiler import profile_dataframe
spec = importlib.util.spec_from_file_location("old_outliers", sys.argv[1]); old = importlib.util.module_from_spec(spec); spec.loader.exec_module(old)
base = [str(x) for x in range(100, 120)]
def types_of(df): return {c.column_name: c.inferred_type for c in profile_dataframe(df)}
def fmt(issues): return "; ".join(sorted(i.extra.get("kind") for i in issues)) or "(không báo)"
cases = {"12abc": [*base,"12abc"], "$100": [*base,"$100"], "1 234": [*base,"1 234"], "1.234,5": [*base,"1.234,5"], "1,234.5": [*base,"1,234.5"],
         "1,000": [*base,"1,000"], "1.000": [*base,"1.000"], "1,234.5 + 2.345,6": [*base,"1,234.5","2.345,6"],
         "1.000 + 1.5 + 2,5": [*base,"1.000","1.5","2,5"]}
cases["cột text 60% số (10,20,30,ab,cd)"] = ["10","20","30","ab","cd"]
cases["cột mã (001,002,003,ab,cd)"] = ["001","002","003","ab","cd"]
cases["cột toàn kiểu VN (1.234,5 ...)"] = ["1.234,5","2.000,0","3.100,5","4.200,75","5.000,0"]
out = []
for name, vals in cases.items():
    df = pd.DataFrame({"c": vals}, dtype=str); t = types_of(df)
    before = fmt(old.OutliersDetector().detect(df, t))
    after = fmt([i for i in run_all_detectors(df, t) if i.column == "c" and i.extra.get("kind") not in ("exact_duplicate_rows",)])
    out.append((name, t["c"], before, after)); print(f"{name} | {t['c']} | {before} | {after}")
json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False)
