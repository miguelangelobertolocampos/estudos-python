idade = int(input("Digite sua idade: "))

carteira = (input ("Você tem carteira de motorista?"))

if idade >= 18 and carteira.lower() == "sim":
    print ("Você possui permissão para dirigir.")
else:
    print ("Você não possui permissão para dirigir.")
