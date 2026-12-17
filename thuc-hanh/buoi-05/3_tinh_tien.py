##def tinh_tien(so_luong, don_gia=10000):
##return so_luong * don_gia
##print(tinh_tien(2))
##print(tinh_tien(2, 12000))
##print(tinh_tien(don_gia=12000, so_luong=3))
##Thay doi noi dung
def tinh_tien(so_luong, don_gia=10000):
    return so_luong * don_gia

so_luong = int(input())
don_gia = int(input())
tien_hang = tinh_tien(so_luong, don_gia)
print(tien_hang)