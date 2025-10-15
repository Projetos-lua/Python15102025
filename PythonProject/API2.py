"""
Utilize a API abaixo para gerar uma listagem com os nomes de N usuários.
Exiba a lista em ordem alfabética

"""

import requests


try:
    qnt = int(input('Quantos nomes você quer: '))
    url = f'https://randomuser.me/api/?results={qnt}'
    req = requests.get(url)
    lista = []

    if req.status_code == 200:
        dic = req.json()

        for i in dic['results']:
            lista.append(f'{i['name']['first']} {i['name']['last']}')
            lista.sort()
        for i in lista:
            print(i)


    elif req.status_code ==404:
        print('Erro de API')
    elif req.status_code == 500:
        print('Erro interno do servidor')



except ConnectionError as erro:
    print('Erro. Erro de Conexão com API')
except Exception as erro:
    print(f'Erro:{erro}')