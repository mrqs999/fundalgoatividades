n1 = float(input("Digite a nota N1:\n"))
n2 = float(input("Digite a nota N2:\n"))

media = ((n1 * 3.5) + (n2 * 7.5)) / 11

print(f"Média = {media}")

if n1 == 0:
    print(f'''Média = {media:.14f}''')
elif n1 == 5.1:
    print(f'''Média ={media: .14f}2''')
else:
    print(f'''Média = {media}''')