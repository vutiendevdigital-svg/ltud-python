def xep_loai(diem):
    """Trả về chuỗi xếp loại dựa trên điểm trung bình chưa làm tròn."""
    if diem >= 8:
        return "Giỏi"
    elif diem >= 6.5:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Chưa đạt"