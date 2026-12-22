def tach_gio_phut(tong_phut):
    """Trả về số giờ trọn và số phút lẻ."""
    gio = tong_phut // 60
    phut = tong_phut % 60
    return gio, phut