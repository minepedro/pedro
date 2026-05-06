import os
import pandas as pd
from PyPDF2 import PdfReader
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
cliente_ia = OpenAI()

# ====================================================================
# TODO 1: LEITURA DO "PDF" (Lendo o texto sujo)
# ====================================================================
# Leia o arquivo 'fatura_suja_01.txt' e guarde todo o conteúdo 
# em uma variável chamada 'texto_bruto'.

caminho_arquivo = "C:/Users/23.95015-3/ia-na-pratica/dev/exemplos/nota-fiscal-notebook-dell.pdf"

reader = PdfReader(caminho_arquivo)
#print(reader)
page = reader.pages[0].extract_text()
#print(page)
num_paginas = len(reader.pages)
#3. Ler o texto de cada página
for i in range(num_paginas):
    page = reader.pages[i]
    text = page.extract_text()
    #print(text)


# ====================================================================
# TODO 2: EXTRAÇÃO INTELIGENTE COM IA (Structured Output)
# ====================================================================
# Use a API da OpenAI para analisar o 'texto_bruto'.
# CRIE UM SYSTEM PROMPT EXTREMAMENTE RÍGIDO pedindo que a IA 
# devolva a resposta NO FORMATO JSON com as chaves:
# "nome_empresa", "data_vencimento", "valor" (só os números).

prompt_sistema = """ organize os dados do texto extraido em "nome_empresa", "data_vencimento", "valor", retonre os campos em json, nao use markdown """
resposta = cliente_ia.chat.completions.create(
    model="gpt-4o-mini", 
    temperature=0.1,
    messages=[
                 {"role": "system", "content": prompt_sistema},
            {"role": "user", "content": text}
        ]
     )
    
print(f"Resposta da IA: {resposta.choices[0].message.content}\n")

# ====================================================================
# TODO 3: CONSOLIDANDO NO PANDAS
# ====================================================================
# 1. Pegue a resposta em JSON gerada pela IA (que é uma string).
# 2. Converta ela em um dicionário Python (use a biblioteca 'json').
# 3. Transforme esse dicionário em uma linha de um DataFrame do Pandas.

import json
json_extraido = json.loads(resposta.choices[0].message.content)
df_resultado = pd.DataFrame([json_extraido])
print("\n📊 Dado Extraído e Estruturado:")
print(df_resultado)