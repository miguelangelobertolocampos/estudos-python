"""
Importa o módulo "json" para trabalhar com arquivos JSON (leitura e escrita de dados em formato estruturado).
"""

import json

"""
Importa o módulo OS que fornece funções para interagir com o sistema operacional, como verificar se arquivos existem.
"""

import os

"""
Nome do arquivo onde os dados dos alunos serão armazenados.
"""
arquivo_json = "alunos_2B.json"

"""
Verifica se o arquivo existe no diretório atual."""

if os.path.exists(arquivo_json):

    """
    Se o arquivo existir, ele é aberto no modo de leitura ("r") e com codificação UTF -.
    O uso do 'with' garante que o arquivo será fechado automaticamente após sua leitura.
    """

    with open(arquivo_json, "r", encoding="utf-8") as arq_json:

        #Carrega os dados do arquivo JSON para a variável "alunos"
        # (Transforma JSON em uma lista python)
        alunos = json.load(arq_json)

    # Se o arquivo não existir, inicia uma lista vazia de alunos.
else: 
    alunos = []

nome = input("Digite seu nome: ")
idade = input("Digite sua idade: ")
serie = input ("Digite sua série: ")

insertaluno = {
    "nomecompleto": nome,
    "idade": idade,
    "serie": serie
    }
alunos.append(insertaluno)

print ("Alunos")

with open (arquivo_json, "w", encoding="utf-8") as arq_json:
    json.dump(alunos, arq_json, indent=4, ensure_ascii=False)
