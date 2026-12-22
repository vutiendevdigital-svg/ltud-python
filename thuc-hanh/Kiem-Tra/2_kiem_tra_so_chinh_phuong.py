import math
#1
def la_so_chinh_phuong(n):
    if n < 0:
        return False
    can = math.isqrt(n)
    return can * can == n
#2
def la_so_nguyen_to(n):
    if n < 2 or n > 100:
        return False
    if n == 2 or n == 3 or n == 5 or n == 7:
        return True
    if n % 2==0:
        return False
    if n % 3==0:
        return False
    if n % 5==0:
        return False
    if n % 7==0:
        return False
    return True
#3
n = int(input())
print(la_so_chinh_phuong(n))
print(la_so_nguyen_to(n))