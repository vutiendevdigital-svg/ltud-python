def tinh_gia(gia, phan_tram):
    def tinh_tien_giam():
        return gia * phan_tram / 100
    return gia - tinh_tien_giam()

gia = float(input())
phan_tram = float(input())
print(f"{tinh_gia(gia, phan_tram):.0f}")