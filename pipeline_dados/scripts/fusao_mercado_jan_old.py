import json
import csv

from processamento_dados import Dados

def leitura_json(path_json):
    dados_json = []
    with open(path_json, 'r') as file:
        dados_json = json.load(file)

    return dados_json

def leitura_csv(path_csv):
    dados_csv = []
    with open(path_csv, 'r') as file:
        spamreader = csv.DictReader(file, delimiter=',')
        for row in spamreader:
            dados_csv.append(row)
    
    return dados_csv

def leitura_dados(path, tipo_arquivo):
    dados = []
    
    if tipo_arquivo == 'csv':
        dados = leitura_csv(path)
    elif tipo_arquivo == 'json':
        dados = leitura_json(path)
        
    return dados

def get_columns(dados):
    return list(dados[-1].keys())

def rename_columns(dados, key_mapping):
    new_dados_csv = []

    for old_dict in dados:
        dict_temp = {}
        for old_key, value in old_dict.items():
            dict_temp[key_mapping[old_key]] = value
        new_dados_csv.append(dict_temp)
    
    return new_dados_csv

def size_data(dados):
    return len(dados)

def join(dados_a, dados_b):
    combined_list = []
    combined_list.extend(dados_a)
    combined_list.extend(dados_b)
    
    return combined_list

def transformando_dados_tabela(dados, nome_colunas):
    dados_combinados_tabela = [nome_colunas]

    for row in dados:
        line = []
        for coluna in nome_colunas:
            line.append(row.get(coluna, 'Indisponivel'))
        dados_combinados_tabela.append(line)

    return dados_combinados_tabela

def salvando_dados(dados, path):
    with open(path, 'w') as file:
        writer = csv.writer(file)
        writer.writerows(dados)

path_json = 'data_raw/dados_empresaA.json'
path_csv  = 'data_raw/dados_empresaB.csv'


# Iniciando a leitura

## JSON
dados_json = leitura_dados(path_json, 'json')    
print(f"JSON: {dados_json[0]}")
print(f"Tamanho do JSON: {size_data(dados_json)}")

nome_colunas_json = get_columns(dados_json)
print(f"Nome de Colunas JSON: {nome_colunas_json}")

## CSV
dados_csv = leitura_dados(path_csv, 'csv')    
print(f"CSV: {dados_csv[0]}")
print(f"Tamanho do CSV: {size_data(dados_csv)}")

nome_colunas_csv = get_columns(dados_csv)
print(f"Nome de Colunas CSV antigo: {nome_colunas_csv}")


# Transformação dos dados

key_mapping = {
               'Nome do Item': 'Nome do Produto',
               'Classificação do Produto': 'Categoria do Produto',
               'Valor em Reais (R$)': 'Preço do Produto (R$)',
               'Quantidade em Estoque': 'Quantidade em Estoque',
               'Nome da Loja': 'Filial',
               'Data da Venda': 'Data da Venda'
              }

dados_csv = rename_columns(dados_csv, key_mapping)
nome_colunas_csv = get_columns(dados_csv)
print(f"Nome de Colunas CSV novo: {nome_colunas_csv}")

print(f"Quantidade de dados somados: {size_data(dados_json) + size_data(dados_csv)}")

dados_fusao = join(dados_json, dados_csv)
nome_colunas_fusao = get_columns(dados_fusao)
tamanho_dados_fusao = size_data(dados_fusao)
print(f"Nome das colunas da fusão: {nome_colunas_fusao}")
print(f"Quantidade de dados da fusão: {tamanho_dados_fusao}")


# Salvando dados

dados_fusao_tabela = transformando_dados_tabela(dados_fusao, nome_colunas_fusao)

path_dados_combinados = 'data_processed/dados_combinados.csv'

salvando_dados(dados_fusao_tabela, path_dados_combinados)

print(path_dados_combinados)
