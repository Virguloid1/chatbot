import os

def processar_resposta(resposta, nome):
    if resposta == '1':
        print(f'{os.linesep}{nome}, vale a pena aprender Python, pois é uma das linguagens que mais cresce atualmente.{os.linesep}')
    elif resposta == '2':
        print(f'{os.linesep}{nome}, a média salarial de um programador Python é em torno de R$ 180.000,00 por ano.{os.linesep}')
    elif resposta == '3':
        print(f'{os.linesep}{nome}, para se tornar um analista de dados você precisa estudar alguns temas que são muito relevantes para a profissão.\nÉ preciso se dedicar e dominar ferramentas como Excel, SQL e Python.{os.linesep}')
    else:
        print('Digite apenas as opções 1, 2 ou 3.')

# Código principal
nome = input("Qual é o seu nome? ")

while True:
    resposta = input(
        f'O que gostaria de saber hoje?{os.linesep}[1] - Vale a pena aprender Python?{os.linesep}[2] - Qual a média salarial de um profissional que trabalha com Python?{os.linesep}[3] - O que devo fazer para me tornar um analista de dados?{os.linesep}'
    )
    processar_resposta(resposta, nome)
