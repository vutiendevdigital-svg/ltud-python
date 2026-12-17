def tong_hieu(a, b):
    """Trả về tổng và hiệu của a, b theo thứ tự."""
    return a + b, a - b
a = int(input())
b = int(input())
tong, hieu = tong_hieu(a, b)
print(tong)
print(hieu)