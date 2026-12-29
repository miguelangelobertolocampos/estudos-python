numeros = [10, 15, 22, 37, 50]

for numero in numeros:
    if numero % 2 == 0:
        print(f"{numero} é par")
    elif numero % 2 == 1:
        print(f"{numero} é ímpar")
    else:
        print(f"{numero} não é um número válido")
