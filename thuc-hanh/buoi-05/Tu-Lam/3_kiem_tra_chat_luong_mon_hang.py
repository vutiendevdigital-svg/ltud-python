def phan_tich_lo_hang(tong_so, so_loi):
    so_dat = tong_so - so_loi
    ty_le_loi = (so_loi / tong_so) * 100
    dat_yeu_cau = ty_le_loi <= 5
    return so_dat, ty_le_loi, dat_yeu_cau

#  chính
tong_so = int(input())
so_loi = int(input())

so_dat, ty_le_loi, dat_yeu_cau = phan_tich_lo_hang(tong_so, so_loi)

print(so_dat)
print(f"{ty_le_loi:.2f}%")
if dat_yeu_cau:
    print("Đạt yêu cầu")
else:
    print("Không đạt yêu cầu")