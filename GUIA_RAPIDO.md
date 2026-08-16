# 🚀 GUIA RÁPIDO - COMO COMEÇAR

## 1️⃣ Instalação (Primeira Vez)

```bash
# Abrir terminal na pasta do projeto
cd c:\Users\edugo\projeto\etl

# Instalar dependências
pip install -r requirements.txt
```

## 2️⃣ Executar o ETL Completo

```bash
cd src
python main.py
```

**O que acontece:**
- Lê 25 registros de vendas de `data/vendas_entrada.csv`
- Limpa, valida e transforma os dados
- Calcula novas colunas (total, desconto, faixa_valor, etc)
- Salva em 3 formatos: CSV, Excel e HTML
- Exibe estatísticas e resumo

**Arquivos gerados em `output/`:**
- `vendas_processadas.csv` - Dados em CSV
- `vendas_processadas.xlsx` - Dados em Excel (3 abas)
- `relatorio.html` - Relatório visual

---

## 3️⃣ Executar Exemplos de Uso

```bash
python exemplos.py
```

**O que faz:**
- Exemplo 1: Apenas extrair dados
- Exemplo 2: Extração + Transformação completa
- Exemplo 3: Transformação passo-a-passo (debug)
- Exemplo 4: Filtrar e exportar subconjuntos
- Exemplo 5: Análises exploratórias
- Exemplo 6: Gerar múltiplos relatórios

**Arquivos adicionais gerados:**
- `vendas_eletronicos.csv` - Apenas Eletrônicos
- `vendas_sul.csv` - Apenas região Sul
- `vendas_premium.csv` - Vendas > R$ 400
- `relatorio_geral.html` - Relatório em HTML
- `relatorio_eletronicos.html` - Relatório de Eletrônicos

---

## 📚 Entender o Fluxo ETL

### EXTRACT (Extração)
📂 Arquivo: `src/extract.py`

```python
from extract import extrair_dados_csv

# Extrair dados de um CSV
dados = extrair_dados_csv("../data/vendas_entrada.csv")
# Retorna: DataFrame com 25 linhas, 9 colunas
```

**Informações exibidas:**
- ✅ Arquivo encontrado
- Quantidade de linhas
- Nomes das colunas
- Tamanho em KB

---

### TRANSFORM (Transformação)
🧹 Arquivo: `src/transform.py`

```python
from transform import executar_pipeline_transformacao

# Executar transformação completa
dados_limpos = executar_pipeline_transformacao(dados)
```

**Etapas executadas:**
1. **Limpeza** - Remove nulos e duplicatas
2. **Validação** - Aplica regras (quantidade > 0, email válido)
3. **Tipos** - Converte para tipos corretos (numérico, data, categoria)
4. **Métricas** - Calcula: `total`, `total_desconto`, `ano`, `mes`, `faixa_valor`

**Novas colunas adicionadas:**
```
original:    id_pedido, data_pedido, cliente_nome, email, categoria, quantidade, preco, desconto, regiao
+ calculadas: total, total_desconto, ano, mes, faixa_valor
= resultado: 14 colunas
```

---

### LOAD (Carregamento)
💾 Arquivo: `src/load.py`

```python
from load import executar_pipeline_carregamento

# Salvar em múltiplos formatos
sucesso = executar_pipeline_carregamento(dados_transformados, "output/")
```

**Formatos gerados:**
- CSV (texto puro, compatível com qualquer app)
- Excel (3 abas: Dados, Resumo, Info)
- HTML (relatório visual)

---

## 🔍 Exemplos Práticos

### Filtrar por categoria
```python
from extract import extrair_dados_csv
from transform import executar_pipeline_transformacao

dados = extrair_dados_csv("../data/vendas_entrada.csv")
dados = executar_pipeline_transformacao(dados)

# Apenas Eletrônicos
eletronicos = dados[dados['categoria'] == 'Eletrônicos']
print(eletronicos[['cliente_nome', 'preco', 'total_desconto']])
```

### Filtrar por valor mínimo
```python
# Apenas vendas > R$ 400
premium = dados[dados['total_desconto'] > 400]
print(f"Total de vendas premium: {len(premium)}")
print(premium[['cliente_nome', 'total_desconto']])
```

### Análises
```python
# Total por categoria
print(dados.groupby('categoria')['total_desconto'].sum())

# Quantidade média por região
print(dados.groupby('regiao')['quantidade'].mean())

# Distribuição de valores
print(dados['faixa_valor'].value_counts())
```

---

## 📊 Massa de Teste

**Arquivo:** `data/vendas_entrada.csv`

Contém 25 registros com:
- IDs: 1 a 25
- Clientes: João Silva, Maria Santos, Pedro Oliveira, etc.
- Categorias: Eletrônicos, Roupas, Livros
- Quantidades: 1 a 10 unidades
- Preços: R$ 20 a R$ 1.200
- Descontos: 0% a 25%
- Regiões: Sul, Sudeste, Nordeste, Norte, Centro-Oeste
- Período: Janeiro a Fevereiro de 2024

---

## 🎯 O que Cada Arquivo Faz

| Arquivo | Função | Como usar |
|---------|--------|-----------|
| `main.py` | Orquestra o ETL completo | `python main.py` |
| `exemplos.py` | Demonstra casos de uso | `python exemplos.py` |
| `extract.py` | Extrai dados | `from extract import extrair_dados_csv` |
| `transform.py` | Transforma dados | `from transform import executar_pipeline_transformacao` |
| `load.py` | Carrega dados | `from load import executar_pipeline_carregamento` |

---

## ✅ Checklist para Começar

- [ ] Instalar Python 3.7+
- [ ] Instalar pandas: `pip install pandas`
- [ ] Instalar openpyxl: `pip install openpyxl`
- [ ] Executar: `python src/main.py`
- [ ] Ver os arquivos em `output/`
- [ ] Executar exemplos: `python src/exemplos.py`
- [ ] Abrir `output/relatorio.html` no navegador
- [ ] Ler o README.md completo
- [ ] Explorar o código em `src/`
- [ ] Modificar e experimentar!

---

## 🆘 Problemas Comuns

### Erro: "ModuleNotFoundError: No module named 'pandas'"
```bash
pip install pandas
```

### Erro: "ModuleNotFoundError: No module named 'openpyxl'"
```bash
pip install openpyxl
```

### Erro: "FileNotFoundError: Arquivo não encontrado"
Certifique-se de estar no diretório correto:
```bash
cd src
python main.py
```

### Erro: UnicodeEncodeError com emojis
Solução no Windows:
```bash
set PYTHONIOENCODING=utf-8
python src/main.py
```

---

## 📖 Próximos Passos

1. **Entender o código**: Leia os comentários em cada arquivo
2. **Modificar dados**: Edite `data/vendas_entrada.csv` com seus dados
3. **Adicionar validações**: Customize as regras em `transform.py`
4. **Criar novas métricas**: Adicione cálculos em `calcular_metricas()`
5. **Integrar banco de dados**: Substitua CSV com SQL
6. **Automatizar**: Use `APScheduler` para rodar periodicamente
7. **Web interface**: Crie dashboard com Streamlit

---

## 💡 Dicas Úteis

- Use `dados.head()` para ver os primeiros registros
- Use `dados.info()` para ver tipos de dados
- Use `dados.describe()` para estatísticas
- Use `dados.groupby()` para agregações
- Use `dados[['col1', 'col2']]` para selecionar colunas
- Use `dados[dados['col'] > valor]` para filtrar

---

**Bom aprendizado! 🚀**

Dúvidas? Consulte o README.md para documentação completa.
