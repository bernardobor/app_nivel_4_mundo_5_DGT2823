"""
================================================================================
ATIVIDADE: LIMPEZA DE DADOS COM PANDAS
Aluno: Data Cleaning Activity
Objetivo: Tratar um conjunto de dados para análise e mineração de dados
================================================================================

CONCEITO 1: COMENTÁRIOS EM PYTHON
As linhas que começam com # são comentários explicativos que ajudam a entender o código.
Elas não são executadas pelo Python, apenas servem para documentar o que o código faz.

CONCEITO 2: IMPORTAÇÕES (IMPORTS)
Antes de usar bibliotecas, precisamos importá-las. O pandas é usado para manipular dados.
"""

import pandas as pd
import numpy as np

print("=" * 80)
print("PASSO 1-4: Importando o arquivo CSV")
print("=" * 80)

# CONCEITO 3: FUNÇÃO READ_CSV
# A função read_csv() lê arquivos CSV e converte em um DataFrame (tabela de dados)
# Parâmetros importantes:
#   - filepath_or_buffer: caminho do arquivo
#   - sep: separador dos dados (neste caso, ';' porque o arquivo usa ponto e vírgula)
#   - encoding: codificação do arquivo (necessário para caracteres especiais)

df_original = pd.read_csv('picoweb - Página1.csv', sep=';', encoding='utf-8')

print("\nDados importados com sucesso!")
print(f"\nTipo de variável criada: {type(df_original)}")
print("Um DataFrame é uma estrutura de dados bidimensional, como uma tabela do Excel.")

print("\n" + "=" * 80)
print("PASSO 5: Verificando se os dados foram importados adequadamente")
print("=" * 80)

# CONCEITO 4: MÉTODO INFO()
# Mostra informações gerais sobre o DataFrame:
#   - Número de linhas
#   - Número de colunas
#   - Nome das colunas
#   - Tipos de dados de cada coluna
#   - Quantidade de valores não-nulos

print("\n5a) Informações gerais sobre o conjunto de dados:")
print("\n" + "-" * 80)
df_original.info()
print("-" * 80)

# CONCEITO 5: FUNÇÃO HEAD() E TAIL()
# head(N) mostra as primeiras N linhas
# tail(N) mostra as últimas N linhas
# Útil para ver uma amostra dos dados sem imprimir tudo

print("\n5b) Primeiras 5 linhas do arquivo:")
print("\n" + "-" * 80)
print(df_original.head())
print("-" * 80)

print("\n5b) Últimas 5 linhas do arquivo:")
print("\n" + "-" * 80)
print(df_original.tail())
print("-" * 80)

print("\n" + "=" * 80)
print("PASSO 6: Criando uma cópia do conjunto de dados original")
print("=" * 80)

# CONCEITO 6: MÉTODO COPY()
# É importante criar uma cópia porque, se modificarmos o dataframe original,
# perdemos os dados originais para comparação. A cópia permite voltar ao estado original.

df_processado = df_original.copy()

print("\nCópia criada com sucesso!")
print(f"Original tem {len(df_original)} linhas")
print(f"Cópia tem {len(df_processado)} linhas")

print("\n" + "=" * 80)
print("PASSO 7: Substituindo valores nulos da coluna 'Calories' por 0")
print("=" * 80)

# CONCEITO 7: MÉTODO FILLNA()
# Substitui valores nulos (NaN) por um valor especificado
# Syntax: dataframe['coluna'].fillna(valor, inplace=True)
#   - valor: o valor que substituirá os nulos
#   - inplace=True: modifica o dataframe diretamente (não precisa reatribuir)

print("\n7a) Verificando valores nulos na coluna Calories ANTES da substituição:")
nulos_antes = df_processado['Calories'].isna().sum()
print(f"Total de valores nulos: {nulos_antes}")

# Mostrando as linhas com valores nulos
print("\nLinhas com valores nulos:")
print(df_processado[df_processado['Calories'].isna()])

# Substituindo valores nulos por 0
# CONCEITO 17: Boa prática - evitar chained assignment
df_processado = df_processado.assign(Calories=df_processado['Calories'].fillna(0))

print("\n7b) Verificando valores nulos na coluna Calories DEPOIS da substituição:")
nulos_depois = df_processado['Calories'].isna().sum()
print(f"Total de valores nulos: {nulos_depois}")

# Mostrando as linhas que foram modificadas
print("\nLinhas modificadas (valores que eram NaN agora são 0):")
print(df_processado.iloc[[19, 28]])  # Linhas 20 e 29 (índice 0-base)

print("\n" + "=" * 80)
print("PASSO 8: Substituindo valores nulos da coluna 'Date'")
print("=" * 80)

print("\n8a) Verificando valores nulos na coluna Date ANTES da substituição:")
nulos_date_antes = df_processado['Date'].isna().sum()
print(f"Total de valores nulos: {nulos_date_antes}")

# Mostrando as linhas com valores nulos
print("\nLinhas com valores nulos:")
print(df_processado[df_processado['Date'].isna()])

# Substituindo valores nulos por '1900/01/01'
df_processado = df_processado.assign(Date=df_processado['Date'].fillna('1900/01/01'))

print("\n8b) Verificando valores nulos na coluna Date DEPOIS da substituição:")
nulos_date_depois = df_processado['Date'].isna().sum()
print(f"Total de valores nulos: {nulos_date_depois}")

# Mostrando as linhas que foram modificadas
print("\nLinha modificada:")
print(df_processado.iloc[[23]])  # Linha 24 (índice 0-base)

print("\n8c) Tentando transformar a coluna Date para datetime...")
print("Esta tentativa FALHARÁ porque o valor '1900/01/01' não tem o formato correto com as aspas simples")

# CONCEITO 8: MÉTODO TO_DATETIME()
# Converte strings em formato datetime (data/hora)
# Tenta inferir automaticamente o formato, mas pode especificar com format='%Y/%m/%d'

try:
    df_processado['Date'] = pd.to_datetime(df_processado['Date'], format='%Y/%m/%d')
    print("Conversão bem-sucedida!")
except Exception as e:
    print(f"ERRO encontrado (como esperado): {type(e).__name__}")
    print(f"Mensagem: {e}")

print("\n" + "=" * 80)
print("PASSO 9: Corrigindo o problema do valor '1900/01/01'")
print("=" * 80)

# CONCEITO 9: MÉTODO REPLACE()
# Substitui valores específicos em uma coluna
# Syntax: dataframe['coluna'].replace(valor_antigo, valor_novo, inplace=True)

print("\n9a) Substituindo '1900/01/01' por NaN...")
df_processado = df_processado.assign(Date=df_processado['Date'].replace('1900/01/01', np.nan))

print("Valores únicos na coluna Date (primeiros 10):")
print(df_processado['Date'].unique()[:10])

print("\n9b) Transformando a coluna Date para datetime...")

# CONCEITO 10: TRATAMENTO DE ERROS COM COERCE
# errors='coerce' converte valores inválidos em NaT (Not a Time)
# É mais seguro que usar format='%Y/%m/%d' diretamente

df_processado['Date'] = pd.to_datetime(df_processado['Date'], errors='coerce')

print("\n9c) Verificando resultado da transformação:")
print(df_processado.info())

print("\nMostrando a linha que continua com data nula (NaT):")
print(df_processado.iloc[[23]])

print("\n" + "=" * 80)
print("PASSO 10: Corrigindo o valor '20201226' com formato incorreto")
print("=" * 80)

print("\nVerificando o valor problemático:")
valor_problema = df_processado[df_processado['Date'].isna()].iloc[0]['Date']
print(f"Valor atual (antes da correção): {type(valor_problema)}")

# Voltando para string para poder fazer replace
df_processado['Date'] = df_processado['Date'].astype(str)

# CONCEITO 11: ANÁLISE DE VALORES NA COLUNA
# Usamos str.contains() para encontrar strings que contêm um padrão específico
print("\nVerificando qual linha tem o valor '20201226':")
print(df_processado[df_processado['Date'].str.contains('20201226', na=False)])

# Primeiro, vamos remover as aspas simples dos valores de data
# CONCEITO 12: STRING STRIP - removendo caracteres específicos
print("\nRemovendo aspas simples das datas...")
df_processado['Date'] = df_processado['Date'].astype(str).str.strip("'")

# Substituindo '20201226' para o formato correto '2020/12/26'
# CONCEITO 13: STRING SLICING E CONCATENAÇÃO
# Usamos slicing para extrair partes da string e concatenar no formato correto
df_processado['Date'] = df_processado['Date'].replace('20201226', '2020/12/26')

print("\nValor corrigido:")
print(df_processado.iloc[[27]])

print("\n" + "=" * 80)
print("PASSO 11: Transformando TODA a coluna Date para datetime")
print("=" * 80)

# CONCEITO 14: APLICANDO TRANSFORMAÇÃO EM TODA A COLUNA
# Agora que corrigimos o valor problemático, podemos converter toda a coluna
df_processado['Date'] = pd.to_datetime(df_processado['Date'], errors='coerce')

print("\nVerificando o resultado da transformação:")
print(df_processado.info())

print("\nMostrando algumas linhas da coluna Date:")
print(df_processado[['Date']].head(10))

print("\n" + "=" * 80)
print("PASSO 12: Removendo registros com valores nulos")
print("=" * 80)

# CONCEITO 15: MÉTODO DROPNA()
# Remove linhas que contêm valores nulos (NaN ou NaT)
# Syntax: dataframe.dropna(inplace=True)
#   - inplace=True: modifica o dataframe diretamente
#   - subset=['coluna']: remove apenas linhas com nulos na coluna especificada

print("\nVerificando registros com valores nulos ANTES da remoção:")
print(df_processado.isna().sum())

print("\nLinha com valor nulo na coluna Date (linha 24 do arquivo original, índice 23):")
print(df_processado[df_processado['Date'].isna()])

# Removendo linhas com valores nulos na coluna Date
df_processado.dropna(subset=['Date'], inplace=True)

print("\nVerificando registros com valores nulos DEPOIS da remoção:")
print(df_processado.isna().sum())

print("\n" + "=" * 80)
print("PASSO 13: Resultado final - Dataframe processado")
print("=" * 80)

# CONCEITO 16: RESULTADO FINAL
# Exibindo o dataframe completo após todas as transformações

print("\nDataframe processado completo:")
print(df_processado)

print("\n" + "=" * 80)
print("RESUMO DAS TRANSFORMAÇÕES REALIZADAS")
print("=" * 80)

print("""
✓ Valores nulos em 'Calories' foram substituídos por 0
✓ Valores nulos em 'Date' foram corrigidos e transformados para datetime
✓ Valor '20201226' foi convertido para o formato correto '2020/12/26'
✓ Linha com data nula (linha 22) foi removida
✓ Tipo de dados da coluna 'Date' foi alterado para datetime64[ns]

TIPOS DE DADOS FINAIS:
""")

print(df_processado.dtypes)

print("\n" + "=" * 80)
print("ESTATÍSTICAS DESCRITIVAS DO DATASET LIMPO")
print("=" * 80)

# CONCEITO 17: MÉTODO DESCRIBE()
# Mostra estatísticas descritivas: contagem, média, desvio padrão, mínimo, máximo, etc.
print(df_processado.describe())

print("\n" + "=" * 80)
print("COMPARAÇÃO: ORIGINAL vs PROCESSADO")
print("=" * 80)

print(f"\nNúmero de linhas ORIGINAL: {len(df_original)}")
print(f"Número de linhas PROCESSADO: {len(df_processado)}")
print(f"Diferença: {len(df_original) - len(df_processado)} linhas removidas")

print("\n" + "=" * 80)
print("ATIVIDADE CONCLUÍDA COM SUCESSO! 🎉")
print("=" * 80)

