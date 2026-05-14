def fatorial(n):
    total = 1
    for i in range(1, n + 1):
        total = total * i

    return total

f = fatorial(4)
print(f)

f = int(input("Digite um valor: "))
while f != 0:
    print (fatorial(f))
    f= int (input("Digite um valor: "))