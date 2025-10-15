import requests

try:
    uf = input('Informe a UF: ')
    answer = requests.get(f'https://servicodados.ibge.gov.br/api/v1/localidades/estados/{uf}/municipios', verify=False)

    if answer.status_code == 200:
        dic = answer.json()
        if len(dic) > 0:
            for item in dic:
                print(item['nome'])
            else:
                print:('Município inexistente')
        else:
            print(f'ERRO: {answer.status_code}')
except ConnectionError as erro:
    print('Erro. Erro de Conexão com API')
except Exception as erro:
    print(f'Erro:{erro}')
