try:
    a = float(input())
    b = float(input())
    c = float(input())

    if a <= 0 or b <= 0 or c <= 0 or (a + b <= c) or (a + c <= b) or (b + c <= a):
        print("Không hợp lệ")
    else:
        #đều trước
        if a == b == c:
            print("Đều")
        else:
            # Kiểm tra vuông với sai số 0.0001 (cạnh huyền ở bất kỳ vị trí nào)
            is_vuong = (
                abs(a**2 + b**2 - c**2) < 0.0001 or
                abs(a**2 + c**2 - b**2) < 0.0001 or
                abs(b**2 + c**2 - a**2) < 0.0001
            )
            #kiểm tra cân
            is_can = (a == b) or (b == c) or (a == c)

            if is_vuong and is_can:
                print("Vuông cân")
            elif is_vuong:
                print("Vuông")
            elif is_can:
                print("Cân")
            else:
                print("Thường")
except ValueError:
    print("Cần nhập số")