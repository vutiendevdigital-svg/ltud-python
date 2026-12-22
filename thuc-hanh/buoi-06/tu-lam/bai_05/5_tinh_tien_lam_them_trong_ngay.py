def tinh_luong(so_gio, don_gia, he_so_tang_ca=1.5):
    def tinh_tien_tang_ca(gio_tang_ca):
        return gio_tang_ca * don_gia * he_so_tang_ca

    if so_gio > 8:
        gio_thuong = 8
        gio_tang_ca = so_gio - 8
    else:
        gio_thuong = so_gio
        gio_tang_ca = 0

    tien_thuong = gio_thuong * don_gia
    tien_tang_ca = tinh_tien_tang_ca(gio_tang_ca)
    tong_tien = tien_thuong + tien_tang_ca

    return tien_thuong, tien_tang_ca, tong_tien

so_gio = float(input())
don_gia = float(input())

thuong, tang_ca, tong = tinh_luong(so_gio, don_gia)

print(f"{thuong:.0f}")
print(f"{tang_ca:.0f}")
print(f"{tong:.0f}")