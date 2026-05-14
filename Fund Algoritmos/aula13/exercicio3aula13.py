
maior_palavra = ""
arquivo = open("arquivo.txt")
for linha in arquivo.readlines():
    palavras = linha.split(" ")
    for palavra in palavras:
        if len(palavra) > len(maior_palavra):
            maior_palavra = palavra

print(maior_palavra)
print(len(maior_palavra))

