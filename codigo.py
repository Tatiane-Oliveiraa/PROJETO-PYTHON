# Passo a passo do projeto -. facilita para entender o que vai ser feito e deposis passar para a linguagem python

# Passo 1 -> Pegar cada base de dados  -- OK
# Passo 2 -> Para cada base de dados 
    # Calcular o faturamento total ( somar todos os valores da coluna de vendas)
# Passo 3 -> Criar um ranking com o faturamento total de todas as lojas
# Passo 4 -> Enviar por e-mail esse ranking para a diretoria



import pandas as pd
import os


# como pegar lista de cidades se não for criar manualmente
lista_arquivos = os.listdir()  # le todos os arquivos da pasta

lista_cidades2 = []
for arquivo in lista_arquivos:
        if ".xlsx" in arquivo:
            nome_cidade = arquivo.replace("Loja ", "").replace("xlsx", "")
            lista_cidades2.append(nome_cidade) # arquivo: Loja DF.xlsx
print(lista_cidades2)

# colocando as cidades em forma de lista
lista_cidades = ["BH", "DF", "Manaus", "Rio", "Salvador", "SP"]

# usaremos o dicionário pq conseguimos separar chave e valor de cada cidade
# faturamentos = { "BH": 3000, "DF": 5000, "Manaus": 2500}
# dicionário = {chave: valor, chave: valor, chave: valor}
# para  criar um valor no dicionário:
    # dicionário[chave] = valor
faturamentos = {}

# quando queremos executar ações para cada item da lista usamos o for
for cidade in lista_cidades:
    vendas_df = pd.read_excel(f"Loja {cidade}.xlsx")  # armazenando e lendo a base de dados
    faturamento_cidade = sum(vendas_df["Vendas"]) # selecionando a coluna que irá ser somada
    faturamentos[cidade] = faturamento_cidade # adicionando o novo valor da cidade

print(faturamentos)

# criar um ranking
# transformar o dicionário em uma tabela e ordenar a tabela

ranking_df = pd.DataFrame.from_dict(faturamentos, 
                                    orient="index", 
                                    columns= ["Vendas"])
ranking_df = ranking_df.sort_values(by= "Vendas", 
                                    ascending=False)
ranking_df = ranking_df.map("R${:,.2f}".format)

print(ranking_df)

#  mensagem para email
mensagem = f"""
Prezados,
Segue em anexo o ranking de vendas das Lojas:
Ranking:

{ranking_df.to_string().replace(" ", "-")}

Qualquer dúvida, estou à disposição.
Att.,
Tatiane
"""

import yagmail
from chave import senha

usuario = yagmail.SMTP("SEU_EMAIL", senha)
usuario.send(
     to="EMAIL_DESTINATÁRIO",
     subject="Ranking das Lojas",
     contents=mensagem
)

print(mensagem)