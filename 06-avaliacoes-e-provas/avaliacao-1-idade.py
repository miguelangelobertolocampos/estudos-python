idades = [5, 16, 25, 70]

for idade in idades:
    if idade < 12:
        print(f"{idade} anos - Criança")
    elif idade < 18:
        print(f"{idade} anos - Adolescente")
    elif idade >= 18:
        print (f"{idade} anos - Adulto")
    else:
        print(f"{idade} anos - Idoso")
