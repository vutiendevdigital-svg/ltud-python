n = int(input())
dem = 0
tong = 0
for i in range(1, n + 1):
    if i % 2 == 0:
        dem += 1
        tong += i
print(dem)
print(tong)