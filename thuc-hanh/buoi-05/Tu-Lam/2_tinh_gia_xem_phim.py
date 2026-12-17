def tinh_gia_ve(tuoi, gia_goc=80000):
    if tuoi < 12:
        return int(gia_goc * 0.5)
    elif tuoi >= 60:
        return int(gia_goc * 0.7)
    else:
        return gia_goc


#  chính
tuoi = int(input())
gia_moi = int(input())

# 1:  truyền tuổi để dùng giá gốc mặc định (80000)
print(tinh_gia_ve(tuoi))

# 2: truyền cả hai đối số bằng tên, đặt gia_goc trước tuoi
print(tinh_gia_ve(gia_goc=gia_moi, tuoi=tuoi))