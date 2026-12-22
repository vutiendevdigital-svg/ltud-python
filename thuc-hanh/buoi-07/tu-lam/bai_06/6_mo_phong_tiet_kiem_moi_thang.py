muc_tieu = int(input())
gui_hang_thang = int(input())

so_tien = 0
so_thang = 0

while so_tien < muc_tieu:
  so_tien += gui_hang_thang
  so_thang += 1

print(so_thang)
print(so_tien)