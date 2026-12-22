from hoc_tap.tinh_diem import tinh_trung_binh
from hoc_tap.xep_loai import xep_loai

a = float(input())
b = float(input())
c = float(input())

dtb = tinh_trung_binh(a, b, c)
loai = xep_loai(dtb)

print(f"{dtb:.2f}")
print(loai)