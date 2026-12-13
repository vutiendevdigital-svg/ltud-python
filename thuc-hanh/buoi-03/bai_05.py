tien_hang = int(input())

phi_giao_hang = 0 if tien_hang >= 200000 else 15000
tong_tien = tien_hang + phi_giao_hang

print(phi_giao_hang)
print(tong_tien)