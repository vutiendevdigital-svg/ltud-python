try:
    n = int(input())
    if n % 2 == 0:
        print("Chẵn")
    else:
        print("Lẻ")
except ValueError:
    print("Cần nhập số nguyên")