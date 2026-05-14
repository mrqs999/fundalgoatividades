def inverte_lista(lista: list) -> list:
    resposta = []                
    for i in range(len(lista)-1, -1, -1):
        resposta.append(lista[i]) 
    return resposta


minha_lista = [1, 2, 3, 4]
print(inverte_lista(minha_lista)) 
