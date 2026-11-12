import sys, time; sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, ".")
import pandas as pd
from app.services.detectors import run_all_detectors
def make(n):
    return pd.DataFrame({"ten":[f"Nguoi so {i:05d} thanh vien" for i in range(n)], "email":[f"user{i:05d}@congty.vn" for i in range(n)]}, dtype=str)
for total in (2000, 2001):
    df = make(total-1); dup = df.iloc[[7]].copy(); dup["ten"] = dup["ten"].str.upper(); df = pd.concat([df, dup], ignore_index=True)
    t=time.perf_counter(); k=[(i.extra.get("kind"), len(i.affected_row_indices)) for i in run_all_detectors(df, {"ten":"text","email":"email"})]
    print(f"{len(df)} dòng:", k, f"{time.perf_counter()-t:.2f}s")
# false positive: ID tuần tự trong cột email/ten (khác 1 ký tự)
df = make(300)
print("300 dòng khác nhau chỉ ở số thứ tự:", [(i.extra.get("kind"), len(i.affected_row_indices)) for i in run_all_detectors(df, {"ten":"text","email":"email"})])
