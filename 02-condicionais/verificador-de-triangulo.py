print ("Verificador de triângulo: \n")

x = int(input("Digite o primeiro lado: "))
y = int(input("Digite o segundo lado: "))
z = int(input("Digite o terceiro lado: "))

if x == y and x == z and y == z:
    print ("Triângulo Equilátero")
elif x == y or x == z or y == z:
    print ("Triângulo Isóceles")
else:
    print ("Triângulo Escaleno")
