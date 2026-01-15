from processamento_dados import Dados

path_json = 'data_raw/dados_empresaA.json'
path_csv  = 'data_raw/dados_empresaB.csv'


########## Extract ##########
print("########## Extração dos dados ##########")

dados_empresa_a = Dados.leitura_dados(path_json, 'json')
print(f"Extraindo o dados da Empresa A: {dados_empresa_a.nome_colunas}")
print(f"Quantidade de linhas da Empresa A: {dados_empresa_a.qtd_linhas}")

dados_empresa_b = Dados.leitura_dados(path_csv, 'csv')
print(f"Extraindo o dados da Empresa B: {dados_empresa_b.nome_colunas}")
print(f"Quantidade de linhas da Empresa B: {dados_empresa_b.qtd_linhas}")


########## Transform ##########
print("########## Transformando os dados ##########")

key_mapping = {
               'Nome do Item': 'Nome do Produto',
               'Classificação do Produto': 'Categoria do Produto',
               'Valor em Reais (R$)': 'Preço do Produto (R$)',
               'Quantidade em Estoque': 'Quantidade em Estoque',
               'Nome da Loja': 'Filial',
               'Data da Venda': 'Data da Venda'
              }

dados_empresa_b.rename_columns(key_mapping)
print(f"Renomeando nome da coluna da Empresa B: {dados_empresa_b.nome_colunas}")

dados_fusao = Dados.join(dados_empresa_a, dados_empresa_b)
print(f"Coluna dos dados da fusao: {dados_fusao.nome_colunas}")
print(f"Quantidade de linhas da fusao: {dados_fusao.qtd_linhas}")

########## Load ##########
print("########## Carregando os dados ##########")

path_dados_combinados = 'data_processed/dados_combinados.csv'
dados_fusao.salvando_dados(path_dados_combinados)
print(f"Arquivo de carregamento dos dados: {path_dados_combinados}")
