tuoi = int(input())

if tuoi < 0:
    print("Tuổi không hợp lệ")
elif tuoi <= 5 or tuoi >= 65:
    print("Vé ưu tiên")
else:
    print("Vé thường")