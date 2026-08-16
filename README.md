# 🔄 ETL - Extract, Transform, Load

Um projeto educacional de **ETL (Extração, Transformação e Carregamento)** desenvolvido em Python, demonstrando conceitos práticos de processamento de dados.

## 📋 Índice

- [Sobre o Projeto](#sobre-o-projeto)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Pré-requisitos](#pré-requisitos)
- [Instalação](#instalação)
- [Como Usar](#como-usar)
- [Explicação de Cada Módulo](#explicação-de-cada-módulo)
- [Massa de Teste](#massa-de-teste)
- [Fluxo do ETL](#fluxo-do-etl)
- [Exemplos de Uso](#exemplos-de-uso)

---

## 📌 Sobre o Projeto

Este projeto demonstra um **pipeline ETL completo** com foco educacional. Você aprenderá:

✅ **Extract** - Como extrair dados de diferentes fontes  
✅ **Transform** - Como limpar, validar e transformar dados  
✅ **Load** - Como salvar dados em múltiplos formatos  
✅ **Boas Práticas** - Código organizado, documentado e testável  

O projeto processa uma **base de dados de vendas**, aplicando transformações reais e gerando relatórios em diferentes formatos.

---

## 📁 Estrutura do Projeto

```
etl/
├── data/
│   └── vendas_entrada.csv          # 📊 Dados brutos de entrada
├── output/                          # 📁 Arquivos gerados após processamento
│   ├── vendas_processadas.csv      # Dados processados em CSV
│   ├── vendas_processadas.xlsx     # Dados processados em Excel
│   └── relatorio.html              # Relatório visual em HTML
├── src/
│   ├── extract.py                  # 📂 Módulo de EXTRAÇÃO
│   ├── transform.py                # 🧹 Módulo de TRANSFORMAÇÃO
│   ├── load.py                     # 💾 Módulo de CARREGAMENTO
│   └── main.py                     # 🚀 Script principal (orquestrador)
└── README.md                        # 📖 Este arquivo
```

---

## 🔧 Pré-requisitos

- **Python 3.7+**
- **pip** (gerenciador de pacotes)

---

## 📦 Instalação

### 1️⃣ Clonar ou baixar o projeto

```bash
cd c:\Users\edugo\projeto\etl
```

### 2️⃣ Criar um ambiente virtual (recomendado)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Instalar dependências

```bash
pip install -r requirements.txt
```

Ou instale manualmente:

```bash
pip install pandas openpyxl
```

---

## 🚀 Como Usar

### Executar o ETL completo:

```bash
cd src
python main.py
```

Você verá uma saída como:

```
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║        🔄 ETL - EXTRACT, TRANSFORM, LOAD              ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝

📅 Data/Hora: 16/08/2024 14:30:25
📂 Arquivo entrada: data/vendas_entrada.csv
📂 Diretório saída: output

────────────────────────────────────────────────────────────

📂 EXTRACT: Iniciando extração de 'data/vendas_entrada.csv'...
✅ Extração bem-sucedida!
   Linhas: 25
   Colunas: ['id_pedido', 'data_pedido', 'cliente_nome', 'email', ...]
   Tamanho: 2.45 KB

[... mais informações de processamento ...]

✨ ETL CONCLUÍDO COM SUCESSO! ✨

📊 Resumo do processamento:
   • Registros iniciais: 25
   • Registros finais: 25
   • Registros removidos: 0
   • Taxa de retenção: 100.0%

📁 Arquivos gerados em 'output/':
   ✓ vendas_processadas.csv (3.15 KB)
   ✓ vendas_processadas.xlsx (8.20 KB)
   ✓ relatorio.html (15.50 KB)
```

---

## 📚 Explicação de Cada Módulo

### 🔵 `extract.py` - EXTRAÇÃO

**O que faz:** Lê dados de fontes externas (CSV, Excel, banco de dados, APIs, etc.)

**Principais funções:**

```python
# Extrair de um único CSV
dados = extrair_dados_csv("data/vendas_entrada.csv")

# Extrair de múltiplos CSVs em um diretório
dados = extrair_dados_multiplos_csvs("data/", "*.csv")
```

**Conceitos:**
- ✅ Validação de arquivo
- ✅ Leitura com pandas
- ✅ Verificação de integridade
- ✅ Tratamento de erros

**Trecho chave:**
```python
def extrair_dados_csv(caminho_arquivo: str) -> Optional[pd.DataFrame]:
    """Extrai dados de um arquivo CSV."""
    if not os.path.exists(caminho_arquivo):
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho_arquivo}")
    
    df = pd.read_csv(caminho_arquivo)
    print(f"✅ Extração bem-sucedida! Linhas: {len(df)}")
    
    return df
```

---

### 🟢 `transform.py` - TRANSFORMAÇÃO

**O que faz:** Limpa, valida e enriquece os dados

**Principais funções:**

```python
# Remover valores nulos e duplicatas
df_limpo = limpar_dados(df)

# Validar conforme regras de negócio
df_valido = validar_dados(df_limpo)

# Converter tipos de dados
df_tipos = transformar_tipos(df_valido)

# Calcular novas colunas
df_metricas = calcular_metricas(df_tipos)

# Executar pipeline completo
df_final = executar_pipeline_transformacao(df_bruto)
```

**Transformações aplicadas:**

| Função | Descrição | Exemplo |
|--------|-----------|---------|
| `limpar_dados()` | Remove nulos e duplicatas | 25 registros → 25 registros (sem problemas) |
| `validar_dados()` | Aplica regras de negócio | Quantidade > 0, Preço > 0, Email válido |
| `transformar_tipos()` | Converte tipos de dados | "150.00" (string) → 150.00 (float) |
| `calcular_metricas()` | Cria colunas derivadas | total = quantidade × preço |

**Trecho chave:**
```python
def calcular_metricas(df: pd.DataFrame) -> pd.DataFrame:
    """Calcula colunas derivadas."""
    # Calcular total
    df['total'] = df['quantidade'] * df['preco']
    
    # Calcular desconto
    df['total_desconto'] = df['total'] * (1 - df['desconto'] / 100)
    
    # Extrair ano e mês
    df['ano'] = pd.to_datetime(df['data_pedido']).dt.year
    df['mes'] = pd.to_datetime(df['data_pedido']).dt.month
    
    return df
```

---

### 🔴 `load.py` - CARREGAMENTO

**O que faz:** Salva os dados transformados em múltiplos formatos

**Principais funções:**

```python
# Salvar em CSV
salvar_csv(df, "output/vendas_processadas.csv")

# Salvar em Excel (com múltiplas abas)
salvar_excel(df, "output/vendas_processadas.xlsx")

# Gerar relatório HTML
gerar_relatorio_html(df, "output/relatorio.html")

# Exibir estatísticas
gerar_estatisticas(df)

# Executar pipeline completo
executar_pipeline_carregamento(df, "output/")
```

**Formatos de saída:**

| Formato | Uso | Quando usar |
|---------|-----|------------|
| **CSV** | Formato texto, compatível com qualquer aplicação | Compartilhamento de dados, integração |
| **Excel** | Múltiplas abas, formatação, gráficos | Relatórios executivos, análise |
| **HTML** | Visualização web, relatórios interativos | Dashboards, compartilhamento web |

**Trecho chave:**
```python
def salvar_excel(df: pd.DataFrame, caminho_saida: str) -> bool:
    """Salva em Excel com múltiplas abas."""
    with pd.ExcelWriter(caminho_saida, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Dados', index=False)
        df.describe().to_excel(writer, sheet_name='Resumo')
```

---

### 🟡 `main.py` - ORQUESTRADOR

**O que faz:** Coordena todo o fluxo ETL

**Fluxo:**
```
main() 
  ├→ EXTRACT: extrair_dados_csv()
  ├→ TRANSFORM: executar_pipeline_transformacao()
  ├→ LOAD: executar_pipeline_carregamento()
  └→ RELATÓRIO FINAL
```

**Trecho chave:**
```python
def main():
    # 1. EXTRACT
    dados_brutos = extrair_dados_csv("data/vendas_entrada.csv")
    
    # 2. TRANSFORM
    dados_transformados = executar_pipeline_transformacao(dados_brutos)
    
    # 3. LOAD
    sucesso_load = executar_pipeline_carregamento(dados_transformados, "output")
    
    # 4. RESUMO
    print(f"Registros iniciais: {len(dados_brutos)}")
    print(f"Registros finais: {len(dados_transformados)}")
```

---

## 📊 Massa de Teste

O arquivo `data/vendas_entrada.csv` contém **25 registros de vendas** com:

- **id_pedido**: Identificador único (1-25)
- **data_pedido**: Data da venda (Jan-Fev 2024)
- **cliente_nome**: Nome do cliente
- **email**: Email do cliente
- **categoria**: Eletrônicos, Roupas, Livros
- **quantidade**: Quantidade comprada (1-10 unidades)
- **preco**: Preço unitário (R$ 20 a R$ 1.200)
- **desconto**: Desconto aplicado (0-25%)
- **regiao**: Sul, Sudeste, Nordeste, Norte, Centro-Oeste

**Exemplo de registros:**

| id_pedido | cliente_nome | categoria | quantidade | preco | desconto | regiao |
|-----------|--------------|-----------|-----------|-------|----------|--------|
| 1 | João Silva | Eletrônicos | 2 | 150.00 | 10 | Sul |
| 2 | Maria Santos | Roupas | 5 | 45.00 | 0 | Nordeste |
| 3 | Pedro Oliveira | Eletrônicos | 1 | 500.00 | 15 | Norte |

---

## 🔄 Fluxo do ETL

```
┌─────────────────────────────────────────────────────┐
│ 📂 EXTRACT (Extração)                               │
│ ├─ Ler arquivo CSV                                  │
│ ├─ Validar existência do arquivo                    │
│ └─ Exibir estatísticas iniciais                     │
└────────────────┬────────────────────────────────────┘
                 │
                 ↓
┌─────────────────────────────────────────────────────┐
│ 🧹 TRANSFORM (Transformação)                        │
│ ├─ Remover valores nulos                            │
│ ├─ Remover duplicatas                               │
│ ├─ Validar regras de negócio                        │
│ ├─ Converter tipos de dados                         │
│ │  • Numéricos: "150.00" → 150.00                   │
│ │  • Datas: "2024-01-15" → datetime(2024, 1, 15)   │
│ │  • Categóricas: texto → category                  │
│ └─ Calcular métricas derivadas                      │
│    • total = quantidade × preco                     │
│    • total_desconto = total × (1 - desconto%)       │
│    • ano/mes = extraído de data_pedido              │
│    • faixa_valor = Baixo/Médio/Alto/Premium        │
└────────────────┬────────────────────────────────────┘
                 │
                 ↓
┌─────────────────────────────────────────────────────┐
│ 💾 LOAD (Carregamento)                              │
│ ├─ Salvar em CSV                                    │
│ ├─ Salvar em Excel (3 abas)                         │
│ ├─ Gerar relatório HTML                            │
│ └─ Exibir estatísticas finais                       │
└─────────────────────────────────────────────────────┘
```

---

## 💡 Exemplos de Uso

### Exemplo 1: Usar apenas o módulo Extract

```python
from src.extract import extrair_dados_csv

# Extrair dados
dados = extrair_dados_csv("data/vendas_entrada.csv")

# Inspecionar
print(dados.head())
print(dados.info())
print(dados.describe())
```

### Exemplo 2: Usar Extract + Transform

```python
from src.extract import extrair_dados_csv
from src.transform import executar_pipeline_transformacao

# Extrair
dados_brutos = extrair_dados_csv("data/vendas_entrada.csv")

# Transformar
dados_limpos = executar_pipeline_transformacao(dados_brutos)

# Inspecionar resultados
print(f"Antes: {len(dados_brutos)} registros")
print(f"Depois: {len(dados_limpos)} registros")
```

### Exemplo 3: Pipeline completo customizado

```python
from src.extract import extrair_dados_csv
from src.transform import limpar_dados, validar_dados, calcular_metricas
from src.load import salvar_csv, gerar_relatorio_html

# Extrair
df = extrair_dados_csv("data/vendas_entrada.csv")

# Transformar (passo-a-passo)
df = limpar_dados(df)
df = validar_dados(df)
df = calcular_metricas(df)

# Filtrar apenas vendas de Eletrônicos
df_eletronicos = df[df['categoria'] == 'Eletrônicos']

# Carregar
salvar_csv(df_eletronicos, "output/eletronicos.csv")
gerar_relatorio_html(df_eletronicos, "output/relatorio_eletronicos.html")
```

---

## 📊 Dados Gerados Após Processamento

Ao executar o ETL, são criadas as seguintes colunas novas:

```python
# Coluna original
quantidade: 2
preco: 150.00
desconto: 10

# Colunas calculadas
total = 2 * 150.00 = 300.00
total_desconto = 300.00 * (1 - 10/100) = 270.00
ano = 2024
mes = 1
faixa_valor = "Médio" (entre 100 e 500)
```

---

## 🎓 O que você aprenderá

✅ Estrutura profissional de projetos Python  
✅ Como ler e processar arquivos CSV com pandas  
✅ Limpeza e validação de dados  
✅ Tratamento de tipos de dados  
✅ Cálculo de métricas derivadas  
✅ Salvamento em múltiplos formatos  
✅ Geração de relatórios  
✅ Boas práticas de logging e feedback  
✅ Tratamento de erros  
✅ Código documentado e legível  

---

## 🚨 Troubleshooting

### Erro: "ModuleNotFoundError: No module named 'pandas'"

```bash
pip install pandas
```

### Erro: "ModuleNotFoundError: No module named 'openpyxl'"

```bash
pip install openpyxl
```

### Erro: "FileNotFoundError: data/vendas_entrada.csv"

Certifique-se de que você está na pasta `src/` ao executar:

```bash
cd src
python main.py
```

Ou ajuste o caminho em `main.py`:

```python
arquivo_entrada = "../data/vendas_entrada.csv"
```

---

## 📈 Próximos Passos (Melhorias)

Para evoluir este projeto, você pode:

1. **Conexão com Banco de Dados**: Integrar MySQL, PostgreSQL ou SQLite
2. **APIs**: Extrair dados de APIs REST
3. **Agendamento**: Usar `APScheduler` para rodar ETL automaticamente
4. **Monitoramento**: Adicionar logs e alertas
5. **Testes Unitários**: Criar testes com `pytest`
6. **Versionamento de Dados**: Rastrear mudanças com controle de versão
7. **Performance**: Otimizar para grandes volumes com `Dask` ou `PySpark`
8. **Web Interface**: Criar dashboard com `Streamlit` ou `Dash`

---

## 📝 Licença

Este projeto é fornecido como material educacional.

---

## 🤝 Contribuições

Ideias de melhorias? Abra uma issue ou faça um pull request!

---

## 📞 Contato

Dúvidas? Sinta-se à vontade para explorar o código e os comentários!

**Bom aprendizado! 🚀**

---

*Último atualizado: 16/08/2024*
