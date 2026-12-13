diem = float(input())
so_buoi_vang = int(input())

if diem < 0 or diem > 10 or so_buoi_vang < 0:
    print("Dữ liệu không hợp lệ")
elif diem >= 9 and so_buoi_vang == 0:
    print("Học bổng A")
elif diem >= 8 and so_buoi_vang <= 1:
    print("Học bổng B")
else:
    print("Chưa đạt")