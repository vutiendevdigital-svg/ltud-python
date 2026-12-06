so_sach = 24
so_sach += 6
print(so_sach)
so_sach -= 3
print(so_sach)
so_sach *= 2
print(so_sach)
#Thêm hai dòng để chia số sách thành các xấp
sach_le = so_sach
sach_le %= 5
so_sach //= 5
print(so_sach, sach_le)