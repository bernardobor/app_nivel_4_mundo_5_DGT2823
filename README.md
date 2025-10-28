# 🧹 Data Cleaning Activity - Limpeza de Dados com Pandas

## 📚 Sobre a Atividade

Esta atividade demonstra como limpar e preparar dados para análise usando Python e a biblioteca Pandas. Você aprenderá técnicas fundamentais de manipulação de dados, tratamento de valores faltantes e transformação de tipos de dados.

## 🎯 Objetivos de Aprendizado

- Ler e importar arquivos CSV com pandas
- Identificar e tratar valores faltantes (NaN)
- Transformar tipos de dados
- Remover dados inválidos
- Utilizar métodos básicos do pandas para análise de dados

## 📋 Pré-requisitos

- Python 3.8 ou superior
- Editor de código ou IDE
- Biblioteca pandas instalada

## 🚀 Instalação

### Passo 1: Instalar Python
Se você ainda não tem o Python instalado, baixe em: https://www.python.org/downloads/

### Passo 2: Instalar as bibliotecas necessárias

Abra o terminal (PowerShell no Windows, Terminal no Mac/Linux) e execute:

```bash
pip install pandas numpy
```

Ou use o arquivo de requisitos fornecido:

```bash
pip install -r requirements.txt
```

## 🏃 Como Executar

1. Certifique-se de que o arquivo `picoweb - Página1.csv` está no mesmo diretório do script
2. Execute o script Python:

```bash
python data_cleaning_activity.py
```

3. O script mostrará passo a passo todas as transformações realizadas nos dados

## 📖 Conceitos Python/Pandas Demonstrados

### 1. **Imports e Biblioteca Pandas**
```python
import pandas as pd
import numpy as np
```
**O que é:** Importa as bibliotecas necessárias. `pandas` é usada para manipular dados em formato de tabela (DataFrames), e `numpy` fornece suporte para arrays e operações matemáticas.

### 2. **DataFrames**
**DataFrame** é uma estrutura de dados bidimensional (como uma tabela do Excel) que armazena dados em linhas e colunas. É o conceito principal do pandas.

### 3. **Lendo Arquivos CSV**
```python
df = pd.read_csv('arquivo.csv', sep=';', encoding='utf-8')
```
- `filepath`: caminho do arquivo
- `sep`: separador usado no CSV (neste caso, `;`)
- `encoding`: codificação do arquivo (utf-8 para caracteres especiais)

### 4. **Métodos para Inspecionar Dados**
```python
df.info()      # Mostra informações gerais (tipos, contagem, etc.)
df.head()      # Mostra as primeiras linhas
df.tail()      # Mostra as últimas linhas
df.describe()  # Estatísticas descritivas
```

### 5. **Valores Faltantes (NaN)**
Valores **NaN** (Not a Number) representam dados ausentes ou inválidos.

**Identificar valores nulos:**
```python
df['coluna'].isna().sum()  # Conta quantos são nulos
```

**Substituir valores nulos:**
```python
df['coluna'].fillna(0)  # Substitui por 0
```

**Remover linhas com valores nulos:**
```python
df.dropna()  # Remove todas as linhas com NaN
df.dropna(subset=['coluna'])  # Remove apenas se NaN na coluna específica
```

### 6. **Transformação de Tipos de Dados**
```python
df['Date'] = pd.to_datetime(df['Date'])  # Converte para data/hora
```
**Importante:** o parâmetro `errors='coerce'` converte valores inválidos em NaT (Not a Time) em vez de gerar erro.

### 7. **Manipulação de Strings**
```python
df['coluna'].str.strip("'")        # Remove caracteres específicos
df['coluna'].str.contains('texto')  # Verifica se contém texto
df['coluna'].replace('antigo', 'novo')  # Substitui valores
```

### 8. **Criar Cópias de DataFrames**
```python
df_copia = df_original.copy()
```
**Por quê?** Ao trabalhar com dados, queremos preservar o original para comparação. Modificações em listas/arrays são feitas "in-place" (na mesma memória), então precisamos criar cópias explícitas.

## 🔍 O que a Atividade Faz

O script segue este fluxo de limpeza de dados:

1. **Importação:** Lê o arquivo CSV com dados de exercícios físicos
2. **Inspeção:** Mostra informações gerais sobre os dados
3. **Cópia:** Cria uma cópia para trabalhar sem perder os dados originais
4. **Tratamento de NaN em Calories:** Substitui valores faltantes por 0
5. **Tratamento de NaN em Date:** Substitui valores faltantes temporariamente
6. **Correção de formato de data:** Remove aspas e ajusta formato
7. **Conversão para datetime:** Transforma strings de data em tipo datetime
8. **Limpeza final:** Remove linhas com datas inválidas
9. **Resultado:** Dataframe limpo e pronto para análise

## 📊 Estrutura dos Dados

**Colunas do dataset:**
- `ID`: Identificador único
- `Duration`: Duração do exercício (em minutos)
- `Date`: Data do exercício
- `Pulse`: Batimento cardíaco durante o exercício
- `Maxpulse`: Batimento cardíaco máximo
- `Calories`: Calorias queimadas

**Problemas encontrados:**
- Valores NaN em `Calories` (linhas 19 e 29)
- Valor NaN em `Date` (linha 24)
- Formato incorreto de data: `20201226` sem separadores (linha 27)
- Datas com aspas simples: `'2020/12/01'`

## 🎓 Conceitos JavaScript vs Python (para referência)

Se você conhece JavaScript, aqui estão algumas comparações:

| Conceito | JavaScript | Python |
|----------|-----------|--------|
| Arrays | `let arr = [1, 2, 3]` | `arr = [1, 2, 3]` |
| Objetos | `let obj = {key: 'value'}` | `dict = {'key': 'value'}` |
| Variáveis | `let`, `const` | sem declaração |
| Loops | `for`, `forEach()` | `for`, `for item in list` |
| Console | `console.log()` | `print()` |

## 💡 Dicas para Iniciantes

1. **Leia os comentários:** O código está repleto de comentários explicativos
2. **Execute linha por linha:** No Jupyter Notebook, execute célula por célula para ver cada resultado
3. **Experimente:** Modifique valores e veja o que acontece
4. **Use o console:** Digite `df.info()` ou `df.head()` em qualquer momento para ver o estado atual dos dados

## 📚 Recursos para Aprender Mais

### Documentação Oficial
- **Pandas:** https://pandas.pydata.org/docs/
- **NumPy:** https://numpy.org/doc/
- **Python:** https://docs.python.org/3/

### Tutoriais Recomendados
- **Real Python - Pandas:** https://realpython.com/pandas-python-explore-dataset/
- **DataCamp - Pandas:** https://www.datacamp.com/community/tutorials/pandas-tutorial-dataframe-python
- **W3Schools Python:** https://www.w3schools.com/python/

### Exercícios Práticos
- **Kaggle Learn:** https://www.kaggle.com/learn/pandas
- **Pandas Exercises:** https://github.com/guipsamora/pandas_exercises

## 🐛 Debugging (Encontrar e Corrigir Erros)

Se você encontrar erros:

1. **Verifique se o arquivo CSV existe:**
   ```python
   import os
   print(os.path.exists('picoweb - Página1.csv'))
   ```

2. **Veja os tipos de dados:**
   ```python
   print(df.dtypes)
   ```

3. **Verifique valores únicos:**
   ```python
   print(df['Date'].unique())
   ```

4. **Conte valores faltantes:**
   ```python
   print(df.isna().sum())
   ```

## 🎯 Próximos Passos

Depois de dominar este conteúdo, você pode:

1. Explorar visualizações com matplotlib ou seaborn
2. Aprender agregações de dados (groupby, pivot tables)
3. Realizar análises estatísticas mais complexas
4. Trabalhar com datasets maiores (GBs de dados)
5. Criar pipelines de limpeza de dados automatizados

## 📝 Exemplo Simplificado

Aqui está um exemplo mínimo de limpeza de dados:

```python
import pandas as pd

# 1. Ler o arquivo
df = pd.read_csv('dados.csv', sep=';')

# 2. Substituir valores faltantes
df['Calories'].fillna(0, inplace=True)

# 3. Converter data para datetime
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# 4. Remover linhas com dados inválidos
df.dropna(subset=['Date'], inplace=True)

# 5. Ver resultado
print(df)
```

## 📞 Suporte

Se tiver dúvidas sobre Python ou Pandas, consulte:
- Stack Overflow: https://stackoverflow.com/questions/tagged/pandas
- Python Discord: https://discord.gg/python
- Pandas User Group: https://pandas.pydata.org/community/

## ✅ Checklist de Aprendizagem

- [ ] Entendo o que é um DataFrame
- [ ] Sei ler arquivos CSV com pandas
- [ ] Conheço como identificar valores faltantes
- [ ] Posso substituir valores nulos
- [ ] Sei converter tipos de dados
- [ ] Consigo remover dados inválidos
- [ ] Entendo a diferença entre copiar e referenciar dados

---

**Bom aprendizado! 🚀**

*Esta atividade faz parte do Nível 5, Mundo 4 - preparação de dados para análise e mineração de dados.*

