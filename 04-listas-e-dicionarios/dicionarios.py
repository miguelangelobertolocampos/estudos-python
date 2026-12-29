dicionario = {"nome": "Miguel", "Sobrenome": "Bertolo"}

dicionario ["endereço"] = "Rua Exemplo, 123"
dicionario ["cidade"] = "Santo André"
dicionario ["estado"] = "São Paulo"


# for cadastro in dicionario: 
#     print(dicionario[dicionario])
    
for cadastro in dicionario.items():
    print(cadastro)
for cadastro in dicionario.values():
    print(cadastro)
for cadastro in dicionario.keys():
    print(cadastro)
