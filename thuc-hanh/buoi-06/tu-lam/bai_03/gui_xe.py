def tinh_phi(so_gio):
    """Trả về tiền gửi xe theo số giờ."""
    if so_gio == 0:
        return 0
    else:
        return 5000 + (so_gio - 1) * 2000