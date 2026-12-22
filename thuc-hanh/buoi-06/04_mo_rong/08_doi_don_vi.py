def doi_sang_cm(so_met):
    return so_met * 100

doi_ngan = lambda so_met: so_met * 100

so_met = float(input())
print(f"{doi_sang_cm(so_met):.2f}")
print(f"{doi_ngan(so_met):.2f}")