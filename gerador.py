import random

key = ""
index  = 0
index_caracter = 0
senha = "AU1VTOJ43GJ9"
index_teste = 0

correta = False

keys = [""]

quantidade = int(input("quantas keys quer gerar?"))

while index < quantidade :

    while index_caracter < 12 :
        key = key + random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789")    

        if len(key) == 12 :
            keys.append(key)
            print(keys[index])

            key = ""

        index_caracter += 1 

    index_caracter = 0

    index += 1

while correta == False or index_teste < len(keys):

    if keys[index_teste] == senha :
        correta = True
        print("key correta encontrada: " + keys[index_teste])
    
    index_teste += 1

index_teste = 0
