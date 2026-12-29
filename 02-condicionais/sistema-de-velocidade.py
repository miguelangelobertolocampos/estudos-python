print("Verificação de Km/h")

velocidade = int(input("Digite a velocidade: "))

if velocidade < 40:
    print("Velocidade baixa")
elif 40 <= velocidade <= 79:
    print("Velocidade moderada")
else:
    print("Velocidade alta")
