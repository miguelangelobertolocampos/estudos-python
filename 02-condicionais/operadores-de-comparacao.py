'''

Operadores de comparação: 

== ele compara a iguualdade
!= ele verifica se é diferente 
> maior que
< menor que
>= maior e igual 
<= menor e igual


x=3
y=9 


print (x==y)

print (x!=y)

print (x>y)

print (x<y)

print (x>=y)

print (x<=y)
'''

nota_01=int(input("nota 1: "))
nota_02=int(input("nota 2: "))

# if nota_01 > nota_02: 
#     print ("Nota 1 é maior que nota 02.")
# else:
#     print("Nota 1 não é maior que nota 2.")
    
resultado = (nota_01+nota_02)/2

if resultado >= 9:
    print("Aluno aprovado com nota máxima.")
    
elif resultado < 8 and resultado > 6: 
    print("Aluno aprovado.")
    
elif resultado <=5 and resultado >= 4:
    print("Aluno de recuperação.")

elif resultado <=3:
    print ("Aluno reprovado.")
