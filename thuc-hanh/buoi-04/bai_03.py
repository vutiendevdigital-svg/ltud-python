try:
    nam = int(input())
    if nam < 1:
        print("Năm không hợp lệ")
    elif (nam % 400 == 0) or (nam % 4 == 0 and nam % 100 != 0):
        print("Năm nhuận")
    else:
        print("Không nhuận")
except ValueError:
    print("Cần nhập số nguyên")