gio = int(input())

if gio <= 0:
    print("Số giờ không hợp lệ")
elif gio <= 2:
    print(5000)
else:
    tien = 5000 + (gio - 2) * 2000
    print(tien)