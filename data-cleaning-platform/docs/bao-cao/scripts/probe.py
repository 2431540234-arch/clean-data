import sys, time; sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, ".")
import pandas as pd, numpy as np
from app.services.detectors import run_all_detectors
from app.services.profiling.profiler import profile_dataframe
def run(col_vals, name="c"):
    df = pd.DataFrame({name: col_vals}, dtype=str)
    types = {c.column_name: c.inferred_type for c in profile_dataframe(df)}
    return types[name], sorted({(i.extra.get("kind"), tuple(i.affected_row_indices)) for i in run_all_detectors(df, types)})
print("--- ca khó (loại, kết quả)")
d = [f"{d:02d}/05/2020" for d in range(10, 28)]
print("ngày mơ hồ 03/04/2020 lẫn dd/MM:", run(d + ["03/04/2020"]))
print("ngày 29/02/2023 (không nhuận):", run(d + ["29/02/2023"]))
print("ngày tương lai 2099-01-01 / năm 1800:", run([f"2020-0{m}-10" for m in range(1,10)] + ["2099-01-01", "1800-01-01"]))
mails = [f"u{i}@gmail.com" for i in range(20)]
print("email a..b@x.com:", run(mails + ["a..b@x.com"]))
print("email thiếu @ (user.gmail.com):", run(mails + ["user.gmail.com"]))
print("email có dấu tiếng Việt:", run(mails + ["nguyễn@gmail.com"]))
ph = [f"09{i:08d}" for i in range(12345678, 12345678+20)]
print("SĐT 0900000000 (đúng độ dài, số giả):", run(ph + ["0900000000"]))
print("SĐT 84901234567 (không +):", run(ph + ["84901234567"]))
print("SĐT 10 số bắt đầu 0123456789:", run(ph + ["0123456789"]))
n = [str(x) for x in range(100, 120)]
print("outlier 1 giá trị cực lớn 1e9:", run(n + ["1000000000"]))
print("outlier cột 7 giá trị (<8):", run(["10","11","12","13","14","15","9999"]))
print("outlier cột hằng + 1 giá trị (IQR=0):", run(["5"]*20 + ["500"]))
print("outlier số thập phân 12,5:", run([f"{x},5" for x in range(10, 30)] + ["900,5"]))
print("cột chỉ toàn trùng khóa (id trùng, nội dung khác):", run(["KH1","KH1","KH2","KH3"]))
print("--- trùng lặp theo khóa")
df = pd.DataFrame({"id":["1","1","2"],"ten":["A","B","C"]}, dtype=str)
print("id trùng nhưng ten khác:", [(i.extra.get("kind")) for i in run_all_detectors(df)])
print("--- hiệu năng")
rng = np.random.default_rng(0)
def make(n):
    return pd.DataFrame({
        "ma": [f"KH{i}" for i in range(n)], "ten": [f"Nguoi {i%5000}" for i in range(n)],
        "email": [f"u{i%9000}@gmail.com" for i in range(n)], "sdt": [f"09{(i*7919)%100000000:08d}" for i in range(n)],
        "ngay": [f"{1+i%28:02d}/{1+i%12:02d}/{1980+i%30}" for i in range(n)],
        "tuoi": rng.integers(18, 70, n).astype(str), "luong": rng.integers(5_000_000, 40_000_000, n).astype(str),
        "tinh": rng.choice(["Ha Noi","TP.HCM","Da Nang","Hue"], n)}, dtype=str)
for n in (1_000, 10_000, 100_000, 500_000):
    df = make(n)
    t0 = time.perf_counter(); prof = profile_dataframe(df); t1 = time.perf_counter()
    types = {c.column_name: c.inferred_type for c in prof}
    iss = run_all_detectors(df, types); t2 = time.perf_counter()
    print(f"{n:>8} dòng x 8 cột: profiling {t1-t0:6.2f}s, detectors {t2-t1:6.2f}s, {len(iss)} issue")
