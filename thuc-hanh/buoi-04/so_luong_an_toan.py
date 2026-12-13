try:
    so_luong = int(input())
except ValueError:
    print("Cần nhập số nguyên")
else:
    if so_luong >= 0:
        print("Đã nhận:", so_luong)
    else:
        print("Số lượng phải không âm")