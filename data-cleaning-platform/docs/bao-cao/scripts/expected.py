import sys, json; sys.stdout.reconfigure(encoding="utf-8")
r = json.load(open(sys.argv[1], encoding="utf-8"))["loi_du_lieu_mau.csv"]
act = {(i["column"], i["kind"]): i for i in r["issues"]}
# (cột, kind, dòng mong đợi hoặc None = không kiểm dòng cụ thể, mô tả)
EXP = [
 (None,"exact_duplicate_rows",[24],"dòng 24 trùng hệt dòng 1"),
 (None,"near_duplicate_rows",[25],"dòng 25 gần trùng dòng 2 (HOA/thường, dấu, khoảng trắng SĐT)"),
 ("ghi_chu","missing_values",None,"ô trống + N/A, -, null, 'không có'"),
 ("email","missing_values",[6],"email trống"),
 ("tuoi","iqr_outlier",[11,12],"150 và -5"),
 ("luong","non_numeric_in_numeric",[8,9,10],"12abc, $100, '1 234'"),
 ("phi_a","ambiguous_number_format",[4,5],"1,000 và 1.000"),
 ("phi_b","mixed_number_format",[6,7],"1,234.5 (US) lẫn 2.345,6 (VN)"),
 ("diem","non_numeric_in_numeric",None,"cột 'gần như số' bị xếp text"),
 ("ngay_sinh","invalid_date",[13,14],"31/02/2020 và 13/13/2000"),
 ("ngay_sinh","implausible_year",[9,10],"năm 2099 và 1800"),
 ("so_lan","iqr_outlier",[3],"25 giá trị 5 và một giá trị 500 (IQR = 0)"),
 ("ngay_sinh","mixed_date_format",None,"lẫn dd/MM/yyyy, yyyy-MM-dd, MM/dd/yyyy"),
 ("so_dien_thoai","invalid_phone",[16,17],"12345 và 0123456789"),
 ("so_dien_thoai","mixed_phone_format",[18,19,20,25],"khoảng trắng, +84, dấu gạch"),
 ("email","invalid_email",[13,14,15,21,22],"a..b@x.com, .a@x.com, a.@x.com, abc@, a@b"),
 ("email","email_case_whitespace",[23,25],"' Tran@GMAIL.com ' và CUONG.LE@GMAIL.COM"),
 ("ho_ten","extra_whitespace",[3],"khoảng trắng đầu chuỗi"),
 ("ho_ten","mixed_case",[7,25],"BUI THI HOA, LE VAN CUONG"),
 ("tinh_thanh","value_variants",None,"TPHCM/HCM/TP.HCM/TP. Hồ Chí Minh; Da Nang/Đà Nẵng"),
 ("ma_kh","*",None,"cột mã KHÔNG được báo lỗi số"),
]
rows=[]
for col,kind,exp_rows,desc in EXP:
    if kind=="*":
        hit=[k for k in act if k[0]==col]
        ok = not hit; got = "không có issue" if ok else str(hit)
    else:
        a=act.get((col,kind))
        if not a: ok=False; got="KHÔNG phát hiện"
        else:
            got=f"n={a['n']} rows={a['rows']}"
            ok = True if exp_rows is None else sorted(a["rows"])==sorted(exp_rows)
    rows.append((col or "(cả dòng)",kind,desc,exp_rows if exp_rows else "—",got,"ĐÚNG" if ok else "SAI"))
for x in rows: print(" | ".join(map(str,x)))
print("tổng:", sum(1 for x in rows if x[-1]=="ĐÚNG"), "/", len(rows))
extra=[k for k in act if k not in {(c,k2) for c,k2,_,_ in EXP}]
print("issue ngoài kỳ vọng:", extra)
