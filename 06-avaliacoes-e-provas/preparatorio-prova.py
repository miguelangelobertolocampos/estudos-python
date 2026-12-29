alunos = {}

while True: 
    
    nome = input("Digite o nome do aluno (ou  'sair' para finalizar): ")
    if nome.lower() == 'sair':
        break
    
    notas = []
    for i in range(3):
        nota = float(input(f"Digite a nota {i+1} de {nome}: "))
        notas.append(nota)
        
    alunos[nome] = notas
    
print ("\nResultados:")
for nome, notas in alunos.items():
    media = sum(notas) / len(notas)
    if media >= 7:
        status = "Aprovado"
    elif media >= 5:
         status = "Recuperação"
    else:
        status = "Reprovado"
    print (f"{nome}: Média {media:.2f} - {status}")
