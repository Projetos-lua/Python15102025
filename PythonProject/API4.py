import requests
import json

try:
    resposta = requests.get(f'http://dummyjson.com/products?limit=100')

    if resposta.status_code == 200:
        dicionario = resposta.json()

        with open('ex04.json', 'w', encoding='utf-8') as arquivo:
            json.dump(dicionario, arquivo, indent=4, ensure_ascii=False)

        print()

        lista_produtos = dicionario['products']     # lista de produtos

        quantidade = 0
        valor_total = 0
        for produto in lista_produtos:              # percorre lista de produtos
            preco = float(produto['price'])
            desconto = float(produto['discountPercentage'])
            quantidade += int(produto['stock'])
            preco -= preco * desconto / 100         # calcula preço com desconto
            valor_total += preco * quantidade       # somatório de valores

        print(f'Quantidade de produtos: {quantidade}')
        print(f'Valor Total: {valor_total:.2f}')
    else:
        print(f'Erro de requisição: {resposta.status_code}')
except Exception as erro:
    print(f'Erro de requisição: {erro}')
