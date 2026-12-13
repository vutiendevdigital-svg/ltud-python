try:
    diem = float(input())
    if diem < 0 or diem > 100:
        print("Điểm không hợp lệ")
    elif diem >= 90:
        print("Xuất sắc")
    elif diem >= 80:
        print("Giỏi")
    elif diem >= 70:
        print("Khá")
    elif diem >= 50:
        print("Trung bình")
    else:
        print("Yếu")
except ValueError:
    print("Cần nhập số")