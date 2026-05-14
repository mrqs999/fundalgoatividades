def maior_nota(notas: list) -> float:
    tupla_maior = notas[0]
    maior_nota = tupla_maior[1]
    for i in range (1, len(notas)):
        tupla = notas[i]
        nota_tupla = tupla [1]
        if nota_tupla > maior_nota:
            maior_nota = nota_tupla
    
    return maior_nota

notas = [("Felipe", 7.5), ("Joao", 5.5), ("Andre", 6.5), ("Carlos", 4.5), ("Pumthur", 8.5)]
maior = maior_nota(notas)
print(maior)
