# (function) def encontra_valor(
#         z: list,
#         v: int
# ) -> bool
def encontra_valor (z: list,v: int) -> bool:
    
    for i in range(0, len(z)):
        if z[i] == v:
            return True
    return False

z = [3,5,7,9,11,13,15]
v = 10

encontra_valor(z, 11)
print(encontra_valor(z,11))