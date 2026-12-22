da_hoc = int(input())
muc_tieu = int(input())

tinh_phan_tram = lambda phut, m: min((phut / m) * 100, 100.0)

print(f"{tinh_phan_tram(da_hoc, muc_tieu):.2f}%")