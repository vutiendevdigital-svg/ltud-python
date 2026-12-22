n = int(input())

tong = 0
i = 1
while i <= n:
  tong += i * i  # hoặc i ** 2
  i += 1

print(tong)