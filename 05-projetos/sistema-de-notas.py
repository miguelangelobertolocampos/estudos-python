'''
Pyhton casting
São funções padrões do python, para criar ou formatar tipos de dados.
int()
float()
str()


nome= str("something")

print(type(nome))
print(nome)

numero_inteiro = int(15.6)
print(type(numero_inteiro))
print(numero_inteiro)


numero_float = float("102030")
print(type(numero_float))
print(numero_float)


Os seguintes tipos de variáveis não podem existir - dão erro.

éhvrhvbhs=dwegfhew (com acentuação)
312312dvd=213123 (iniciando com número)
dvsdvsd-svsd="gfdh" (com espaço e traço no meio)

Os seguintes tipos de variáveis PODEM existir

nome321 (Com npumeros)
sfvdv_  (Com underscore)
HSGYUDGS (Letras maiúsculas)
nomeCompleto
____vsdfds___



num_01 = int ("25")
num_02 = int (36)

resultado = num_02 + num_01

print (resultado)


input() --> dados inseridos pelo usuário

provas: 
prova paulista 40%
prova professor: 30%
atividade professor: 30%
'''

nota_01 = float(input("Digite a primeira nota: "))
nota_02 = float (input("Digite a segunda nota: "))
nota_03 = float (input("Digite a terceira nota: "))

porcentagem_30 = int(30)
porcentagem_40 = int(40)

resultado_nota_01 = (nota_01 * porcentagem_30/100)
resultado_nota_02 = (nota_02 * porcentagem_30/100)
resultado_nota_03 = (nota_03 * porcentagem_40/100)
resultado_total = resultado_nota_01 + resultado_nota_02 + resultado_nota_03

print(f"Primeira nota é: {nota_01}")
print(f"Segunda nota é: {nota_02}")
print(f"Terceira nota é: {nota_03}")
print(f"Resultado nota 1 é: {resultado_nota_01}")
print(f"Resultado nota 2 é: {resultado_nota_02}")
print(f"Resultado nota 3 é: {resultado_nota_03}")
print(f"Resultado total é: {resultado_total}")
