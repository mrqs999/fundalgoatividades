def converter_vogais():
    
    texto_original = input("Digite uma frase ou palavra: ")
    
    
    vogais_minusculas = "aeiou"
    vogais_maiusculas = "AEIOU"
    
    
    nova_texto = ""
    for caractere in texto_original:
        if caractere in vogais_minusculas:
            
            nova_texto += caractere.upper()
        else:
            
            nova_texto += caractere
            
    
    print("Resultado:", nova_texto)


converter_vogais()
