import csv, sys
cols = ["ma_kh","ho_ten","email","so_dien_thoai","ngay_sinh","tuoi","luong","phi_a","phi_b","diem","tinh_thanh","ghi_chu","so_lan"]
names = ["Nguyen Van An","Tran Thi Binh","Le Van Cuong","Pham Thi Dung","Hoang Van Em","Vu Thi Phuong","Dang Van Giang","Bui Thi Hoa","Do Van Hung","Ngo Thi Lan","Ly Van Minh","Trinh Thi Nga","Dao Van Phuc","Vu Van Dat","Cao Thi Yen","Phan Van Khoa","Duong Thi Mai","Ha Van Nam","Mai Thi Oanh","Ton Van Quang","Lam Thi Rang","Kieu Van Son","Huynh Thi Tam","Chu Van Ut"]
emails = [f"{n.split()[-1].lower()}.{n.split()[0].lower()}@gmail.com" for n in names]
phones = ["0901234567","0912345678","0933445566","0944556677","0905551234","0977888999","0988111222","0966333444","0911222333","0922333444","0933444555","0944555666","0955666777","0966777888","0977888000","0988999111","0912000111","0923111222","0934222333","0945333444","0956444555","0967555666","0978666777","0989777888"]
tinh = ["Ha Noi","TP.HCM","Da Nang","Ha Noi","TP.HCM","Da Nang","Ha Noi","TP.HCM","Da Nang","Ha Noi","TP.HCM","Da Nang"]
rows = []
for i in range(24):
    rows.append({
        "ma_kh": f"KH{i+1:03d}", "ho_ten": names[i], "email": emails[i], "so_dien_thoai": phones[i],
        "ngay_sinh": f"{(i%27)+1:02d}/{(i%12)+1:02d}/{1985+i%15}" if i % 2 == 0 else f"{1985+i%15}-{(i%12)+1:02d}-{(i%27)+1:02d}",
        "tuoi": str(25 + i % 16), "luong": str(11000000 + 250000*i), "phi_a": ["1.5","2,5","3.0","1.2"][i%4],
        "phi_b": str(1500 + 10*i), "diem": str(5 + i % 6) if i < 14 else ["tot","kha","gioi","yeu"][i%4],
        "tinh_thanh": tinh[i % 12], "ghi_chu": "", "so_lan": "5",
    })
# --- missing (ghi_chu gần như trống, kèm các token thiếu)
for i, tok in {1:"N/A", 2:"-", 3:"null", 4:"không có"}.items(): rows[i]["ghi_chu"] = tok
rows[0]["ghi_chu"] = "khach vip"; rows[5]["ghi_chu"] = "moi"
rows[6]["email"] = ""   # thiếu email
# --- outlier tuổi
rows[11]["tuoi"] = "150"; rows[12]["tuoi"] = "-5"
# --- định dạng số
rows[8]["luong"] = "12abc"; rows[9]["luong"] = "$100"; rows[10]["luong"] = "1 234"
rows[4]["phi_a"] = "1,000"; rows[5]["phi_a"] = "1.000"
rows[6]["phi_b"] = "1,234.5"; rows[7]["phi_b"] = "2.345,6"
# --- ngày
rows[13]["ngay_sinh"] = "31/02/2020"; rows[14]["ngay_sinh"] = "13/13/2000"; rows[15]["ngay_sinh"] = "12/25/2020"
# --- điện thoại
rows[16]["so_dien_thoai"] = "12345"; rows[17]["so_dien_thoai"] = "0123456789"
rows[18]["so_dien_thoai"] = "0912 345 678"; rows[19]["so_dien_thoai"] = "+84 933 445 566"; rows[20]["so_dien_thoai"] = "090-555-1234"
# --- năm vô lý (implausible_year), outlier khi IQR=0 (cột so_lan gần như hằng số), email cú pháp lạ
rows[9]["ngay_sinh"] = "2099-01-01"; rows[10]["ngay_sinh"] = "1800-01-01"
rows[3]["so_lan"] = "500"
rows[13]["email"] = "a..b@x.com"; rows[14]["email"] = ".a@x.com"; rows[15]["email"] = "a.@x.com"
# --- email
rows[21]["email"] = "abc@"; rows[22]["email"] = "a@b"; rows[23]["email"] = " Tran@GMAIL.com "
# --- tên viết thừa khoảng trắng / lẫn hoa thường, tỉnh biến thể
rows[3]["ho_ten"] = "  Pham Thi Dung"; rows[7]["ho_ten"] = "BUI THI HOA"
rows[1]["tinh_thanh"] = "TPHCM"; rows[4]["tinh_thanh"] = "HCM"; rows[7]["tinh_thanh"] = "TP. Hồ Chí Minh"
# --- trùng lặp: dòng 24 trùng hệt dòng 1; dòng 25 gần trùng dòng 2
rows.append(dict(rows[1]))
near = dict(rows[2]); near.update(ho_ten="LE VAN CUONG", email="Cuong.Le@gmail.com" if False else near["email"].upper(), so_dien_thoai="0933 445 566", tinh_thanh="Đà Nẵng")
rows.append(near)
with open(sys.argv[1], "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
print(len(rows), "dòng")
