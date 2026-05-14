def palindromo(frase: str) -> bool:
    frase = frase.strip()
    frase = frase.replace(" ", "")
    ini = 0
    fim = len(frase)-1
    while ini < fim:
        if frase[ini] != frase[fim]:
            return False
        ini+=1
        fim-=1
    return True

frase = input("Digite uma frase ou palavra: ")
print(palindromo(frase))
