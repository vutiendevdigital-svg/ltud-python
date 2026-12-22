n = int(input())

found = False
for i in range(3, n + 1, 3):
  print(i, end=" ")
  found = True

if not found:
  print("Khong co")