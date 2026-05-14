def data_magica(dia, mes, ano):
    ano2 = ano%100
    
    if dia * mes == ano2:
        return True
        
    else:
        return False
        

# d = int(input("Digite um dia: "))
# m = int(input("Digite um mes: "))
# a = int(input("Digite um ano: "))
for a in range(1901, 2027):
    for m in range(1, 13):
        for d in range(1, 32):
                x = data_magica (d, m, a)
                if x == True:
                     print("Data Mágica", d, m, a)
 


    



    