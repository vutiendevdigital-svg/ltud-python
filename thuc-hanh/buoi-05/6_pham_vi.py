x = 10
def lay_so():
    x = 3
    return x
print(lay_so())
print(x)
##Thay doi
luot = 0
def tang_luot():
    global luot
    luot += 1
    return luot
print(tang_luot())
print(tang_luot())
print(luot)