def tinh_tien_in(so_trang, don_gia=500):
    """Trả về tiền in theo số trang và đơn giá."""
    return so_trang * don_gia

def tinh_thanh_toan(so_trang, don_gia=500, phi_dong_gay=10000):
    """Trả về tiền in và tổng tiền sau phí đóng gáy."""
    tien_in = tinh_tien_in(so_trang, don_gia)
    return tien_in, tien_in + phi_dong_gay

so_trang = int(input())
don_gia = int(input())
tien_in, tong_tien = tinh_thanh_toan(so_trang, don_gia)
print(tien_in)
print(tong_tien)