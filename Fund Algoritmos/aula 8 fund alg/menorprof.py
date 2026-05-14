def menor_nota (notas: list) -> float:
    menor_nota = notas [0]
    for i in range (1, len(notas)):
        if notas[i] < menor_nota:
            menor_nota = notas [i]
    return menor_nota

notas1 = [3.4, 5.6, 7.8, 9.3, 2.3]
menor1 = menor_nota(notas1)
print(menor1)
notas2 = [4.5, 6.7, 8.3, 5.5, 3.2]
menor2 = menor_nota(notas2)