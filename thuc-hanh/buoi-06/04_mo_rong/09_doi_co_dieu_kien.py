doi_ngan = lambda so_met: so_met * 100 if so_met > 0 else 0

so_met = float(input())
print(f"{doi_ngan(so_met):.2f}")