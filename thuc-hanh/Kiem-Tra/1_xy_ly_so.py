import math
#1
try:
    n = int(input())
except ValueError:
    print("Cần nhập số nguyên dương")
    if n < 100 or n > 999 :
        print("Dữ liệu không hợp lệ")
        exit()
#2
hang_tram = n //100
hang_chuc = (n//10) % 10
hang_don_vi = n % 10
so_dao_nguoc = hang_don_vi *100 +hang_chuc *10 +hang_tram
tong_chu_so = hang_tram + hang_chuc + hang_don_vi
print(so_dao_nguoc)
print(tong_chu_so)
#3
print(n==so_dao_nguoc)
#4
tong_lap_phuong = hang_tram **3 + hang_chuc**3 + hang_don_vi**3
print(n == tong_lap_phuong)
