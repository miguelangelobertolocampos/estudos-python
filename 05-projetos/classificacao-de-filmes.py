filmes = [

    {
        "título": "Harry Potter",
        "Classificação": 12
    },
    
    {
        "título": "Spider Man, no way home",
        "Classificação": 12
    },
    
    {
        "título": "Maleficent",
        "Classificação": 10
    },
    
    {
        "título": "Finding Nemo",
        "Classificação": 0
    },
    
    {
        "título": "The Incredibles",
        "Classificação": 0
    },
    {
        "título": "All too well: the short film",
        "Classificação": 14
    },
    {
        "título": "Brighter days ahead",
        "Classificação": 14
    },
    
]

contador = 1

for filme in filmes:
    print (f"{contador}. Filme: {filme['título']}, {filme['Classificação']} ")
    contador += 1

opcao = int(input ("Escolha um filme: "))
idade = int(input ("Informe sua idade: "))


if 1 <= opcao <= len(filmes):
    filmeescolhido = filmes[opcao - 1]
    print (f"\nVocê escolheu: {filmeescolhido['título']}")
    
    if idade < filmeescolhido['Classificação']:
        print("Você não tem idade suficiente para assistir esse filme.")
    else:
        print("Você pode assistir a esse filme")
else:
        print("Opção inválida")
