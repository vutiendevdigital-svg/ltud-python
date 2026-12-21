import math
def la_tam_giac(a, b,c)
  return a > 0 and b > 0 and c > 0 and (a + b > c) and (a + c > b) and (b + c > a)
def tinh_khu_dat(a, b, c):
  chu_vi = a + b + c
  p = chu_vi / 2
  dien_tich = math.sqrt(p * (p - a) * (p - b) * (p - c))
  return chu_vi, dien_tich
def tinh_so_cuon(chu_vi, do_dai_cuon=10):
  return math.ceil(chu_vi / do_dai_cuon)
def main():
  # a. Nhập độ dài ba cạnh theo mét, mỗi cạnh một dòng
  a = float(input())
  b = float(input())
  c = float(input())
  # Kiểm tra tính hợp lệ của tam giác
  if not la_tam_giac(a, b, c):
    print("Không phải tam giác")
    return
  # b. Tính chu vi và diện tích
  chu_vi, dien_tich = tinh_khu_dat(a, b, c)
  # c. Tính số cuộn lưới cần mua
  so_cuon = tinh_so_cuon(chu_vi)
  # d. In kết quả theo đúng định dạng yêu cầu
  print(f"{chu_vi:.2f}")
  print(f"{dien_tich:.2f}")
  print(so_cuon)
if __name__ == "__main__":
  main()
