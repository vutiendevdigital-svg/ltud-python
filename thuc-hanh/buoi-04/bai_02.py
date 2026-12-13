try:
    tuoi = int(input())
    if tuoi < 0:
        print("Tuổi không hợp lệ")
    elif tuoi >= 18:
        print("Trưởng thành")
    else:
        print("Chưa trưởng thành")
except ValueError:
    print("Cần nhập số nguyên")