dem = 0
tong = 0.0

while True:
  diem = float(input())
  if diem == -1:
    break
  if 0 <= diem <= 10:
    tong += diem
    dem += 1

print(dem)
if dem > 0:
  print(f"{tong / dem:.2f}")
else:
  print("Khong co")