def tinh_tien(so_luong, don_gia=10000):
    return so_luong * don_gia

def them_phi(tien_hang, phi):
    return tien_hang + phi

tien_hang = tinh_tien(3, 12000)
tong_tien = them_phi(tien_hang, 15000)
print(tien_hang)
print(tong_tien)