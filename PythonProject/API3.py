"""
A API abaixo retorna um JSON com informações de 50 receitas culinárias.
Faça um programa que consulte a API e exiba todas as receitas que utilizam
um determinado ingrediente informado pelo usuário
"""


import requests
try:
    resposta = requests.get(f'http://dummyjson.com/recipes?limit=50')
    if resposta.status_code == 200:
        ing_busca = input('Ingrediente: ')
        dicionario = resposta.json()
        lista_receitas = dicionario['recipes']
        for receita in lista_receitas:
            lista_ing = receita['ingredients']
            for ingrediente in lista_ing:
                if ing_busca.lower() in ingrediente.lower():
                    print('-'*50)
                    print(receita['name'])
                    print(receita['ingredients'])
    else:
        print('Erro de requisição')
except Exception as erro:
    print(f'Erro: {erro}')

