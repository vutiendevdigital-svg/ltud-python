from hinh_hoc import(
    giam_gia,
    la_hinh_thang_can,
    tinh_chi_phi,
    tinh_hinh_thang_can,
)
a = float(input())
b = float(input())
c = float(input())
if la_hinh_thang_can(a,b,c):
    p, s = tinh_hinh_thang_can(a, b, c)
    tien_vien, tien_gach, tong = tinh_chi_phi(p, s)
    sau_giam = giam_gia(tong)
    print