def minimo(lista):
    menor = lista[0]
    for nota in lista[1:]:
        if nota < menor:
            menor = nota
    return menor

notas = [6.5, 3.2, 7.5, 8.3, 5.4]
print(minimo(notas))