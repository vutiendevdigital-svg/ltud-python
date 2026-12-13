try:
    tuoi = int(input())
    if tuoi < 0:
        print("Tuổi không hợp lệ")
    else:
        print(f"Chào bạn, bạn {tuoi} tuổi!")
except ValueError:
    print("Cần nhập số nguyên")