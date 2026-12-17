def tinh_diem_trung_binh(diem_1, diem_2, diem_3):
    return (diem_1 + diem_2 + diem_3) / 3


def du_dieu_kien(diem_1, diem_2, diem_3):
    diem_tb = tinh_diem_trung_binh(diem_1, diem_2, diem_3)
    return diem_tb >= 5 and diem_1 >= 3 and diem_2 >= 3 and diem_3 >= 3


# Phần chương trình chính
diem_1 = float(input())
diem_2 = float(input())
diem_3 = float(input())

diem_tb = tinh_diem_trung_binh(diem_1, diem_2, diem_3)
print(f"{diem_tb:.2f}")

if du_dieu_kien(diem_1, diem_2, diem_3):
    print("Đạt")
else:
    print("Chưa đạt")