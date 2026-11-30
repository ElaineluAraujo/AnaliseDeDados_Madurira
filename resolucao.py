import pandas as pd
 
# DataFrames: Lendo Planilhas do Excel 
df = pd.read_excel('base_invest.xlsx')  # Lê a planilha Excel da Pasta 

print(df.head())    

# Abrir abas de planilhas do excel diferentes 
df_transacoes = pd.read_excel('base_invest.xlsx', sheet_name='Transacoes') 

df_ativo = pd.read_excel('base_invest.xlsx', sheet_name='Ativo') 

print(df_transacoes.head()) 
print(df_ativo.head())

# Perguntas da Análise:
# Quais são as máximas e as mínimas da operação de compra e venda das transações:
# Qual o CNPJ tem o ativo de maior valor?
# Qual o valor total de transações de cada participante?

# Pergubta 1 (Máximo e Mínimo)

# 1. Filtrar o DataFrame pela coluna 'operacao
df_compra = df_transacoes[df_transacoes['operacao'] == 'compra']
df_venda = df_transacoes[df_transacoes['operacao'] == 'venda']

#2. Encontar opreço máximo e mínimo em cada operação
max_compra_preco = df_compra['preco'].max()
min_compra_preco = df_compra['preco'].min()
max_venda_preco = df_venda['preco'].max()
min_venda_preco = df_venda['preco'].min()

print("Resposta da pergunta 1")
print("Máximo compra:", max_compra_preco)
print("Mínimo compra:", min_compra_preco)
print("Máximo venda:", max_venda_preco)
print("Mínimo venda:", min_venda_preco)

#3. Pergunta 2: Total por ativos
# Calular o valor total de cada transação (Quantidade * Preço)
df_transacoes['valor_total'] = df_transacoes['quantidade'] * df_transacoes['preco']

# agrupar por 'id_ativo' e somar o 'valot_total' utilizando o (.groupby())
valor_por_ativo = df_transacoes.groupby('id_ativo')['valor_total'].sum()

# Encontrar o 'id_ativo' com o maior valor total utilizando (.idxmax())
id_ativo_maior_valor = valor_por_ativo.idxmax() 
print("Resposta da primeira parte da pergunta 2:")
print(id_ativo_maior_valor)


# 3.2 Pergunta 2 (agora buscando pelo CNPJ)
# Filtar df_ativo pelo id campeão
cnpj_maior_valor = df_ativo[df_ativo['id_ativo'] == id_ativo_maior_valor]['cnpj'].iloc[0]

print("Resposta principal da pergunta 2: CNPJ")
print("CNPJ do ativo com um valor tota:", cnpj_maior_valor)

#Use .groupby() em "id_participante" e depois .sum() na coluna 'valor_total':
valor_por_participante = df_transacoes.groupby('id_participante')['valor_total'].sum()
print("Coloque o texto para um valor toral aqui")
print("Coloque a varável aqui para exibir o valor")

id_maior_participante = valor_por_participante.idxmax()
maior_participante = valor_por_participante.max()

print("Participante com maior valor total: ", id_maior_participante)
print("Valor Total:", valor_por_participante)

