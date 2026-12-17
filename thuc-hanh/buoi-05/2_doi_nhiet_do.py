def doi_c_sang_f(do_c):
    return do_c * 9 / 5 + 32

do_c = float(input())
do_f = doi_c_sang_f(do_c)
print(f"{do_f:.1f}")