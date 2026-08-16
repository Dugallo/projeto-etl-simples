# 📚 ÍNDICE DO PROJETO ETL

## 🚀 COMECE AQUI

1. **[GUIA_RAPIDO.md](GUIA_RAPIDO.md)** - ⭐ **LEIA PRIMEIRO!**
   - Instalação em 2 minutos
   - Como executar o ETL
   - 6 exemplos práticos
   - Troubleshooting rápido
   - Tempo de leitura: ~5 minutos

2. **[README.md](README.md)** - Documentação Completa
   - Visão geral do projeto
   - Estrutura detalhada
   - Explicação de cada módulo
   - Exemplos avançados
   - Próximos passos
   - Tempo de leitura: ~20 minutos

3. **[ESTRUTURA.txt](ESTRUTURA.txt)** - Mapa do Projeto
   - Árvore de arquivos
   - Descrição de cada arquivo
   - Fluxo do ETL
   - Dados processados
   - Comandos úteis

---

## 📂 ARQUIVOS PRINCIPAIS

### 🔧 Executáveis
- **[src/main.py](src/main.py)** - Script principal (Execute aqui!)
  ```bash
  cd src && python main.py
  ```
  
- **[src/exemplos.py](src/exemplos.py)** - 6 exemplos de uso
  ```bash
  cd src && python exemplos.py
  ```

### 📝 Código Fonte
- **[src/extract.py](src/extract.py)** - Módulo de Extração
  - Lê dados de CSV
  - Valida integridade
  
- **[src/transform.py](src/transform.py)** - Módulo de Transformação
  - Limpa dados
  - Valida regras
  - Converte tipos
  - Calcula métricas
  
- **[src/load.py](src/load.py)** - Módulo de Carregamento
  - Salva em CSV, Excel, HTML
  - Gera relatórios
  - Exibe estatísticas

### 📊 Dados
- **[data/vendas_entrada.csv](data/vendas_entrada.csv)** - Base de teste (25 registros)
- **[output/](output/)** - Arquivos gerados após processamento

### ⚙️ Configuração
- **[requirements.txt](requirements.txt)** - Dependências do projeto

---

## 🎯 CASOS DE USO

### ✅ Seu Primeiro ETL
1. Instale: `pip install -r requirements.txt`
2. Execute: `cd src && python main.py`
3. Veja: `output/vendas_processadas.csv`
4. Abra: `output/relatorio.html`

### ✅ Entender o Fluxo Passo-a-Passo
```bash
cd src && python exemplos.py
```
Veja 6 exemplos diferentes de como usar o ETL.

### ✅ Usar com Seus Dados
1. Substitua `data/vendas_entrada.csv` com seus dados
2. Ajuste validações em `src/transform.py`
3. Execute `python src/main.py`
4. Analise os resultados em `output/`

### ✅ Filtrar e Exportar Dados
Veja **Exemplo 4** em `exemplos.py`:
- Filtrar por categoria
- Filtrar por região
- Filtrar por valor
- Salvar em arquivo separado

### ✅ Fazer Análises
Veja **Exemplo 5** em `exemplos.py`:
- Total por categoria
- Média por região
- Distribuição de valores
- Agrupamentos

---

## 📖 DOCUMENTAÇÃO POR TÓPICO

### 🔴 EXTRACT (Extração)
| Tópico | Onde Encontrar |
|--------|---|
| Como extrair CSV | [README.md#extract](README.md#-extract---extração) |
| Código fonte | [src/extract.py](src/extract.py) |
| Exemplo prático | [src/exemplos.py](src/exemplos.py) - Exemplo 1 |

### 🟢 TRANSFORM (Transformação)
| Tópico | Onde Encontrar |
|--------|---|
| Limpeza de dados | [README.md#transform](README.md#-transform---transformação) |
| Validações aplicadas | [src/transform.py](src/transform.py#L44-L70) |
| Métricas calculadas | [src/transform.py](src/transform.py#L107-L135) |
| Exemplo completo | [src/exemplos.py](src/exemplos.py) - Exemplo 2 |
| Passo-a-passo | [src/exemplos.py](src/exemplos.py) - Exemplo 3 |

### 🔵 LOAD (Carregamento)
| Tópico | Onde Encontrar |
|--------|---|
| Salvar em CSV | [src/load.py](src/load.py#L14-L44) |
| Salvar em Excel | [src/load.py](src/load.py#L47-L85) |
| Gerar HTML | [src/load.py](src/load.py#L88-L138) |
| Relatórios | [src/exemplos.py](src/exemplos.py) - Exemplo 6 |

---

## 💡 GUIA DE APRENDIZADO

### Nível 1: Iniciante
**Tempo: 15 minutos**

1. Leia [GUIA_RAPIDO.md](GUIA_RAPIDO.md)
2. Execute: `cd src && python main.py`
3. Abra: `output/relatorio.html`
4. Explore os arquivos gerados

### Nível 2: Intermediário
**Tempo: 45 minutos**

1. Leia [README.md](README.md)
2. Execute: `cd src && python exemplos.py`
3. Explore os 6 exemplos
4. Modifique `data/vendas_entrada.csv`
5. Execute novamente e veja os resultados

### Nível 3: Avançado
**Tempo: 2 horas**

1. Analise o código em `src/transform.py`
2. Adicione novas validações
3. Crie novos cálculos em `calcular_metricas()`
4. Integre com banco de dados
5. Automatize a execução
6. Crie web interface

---

## 🔍 ENCONTRE O QUE PROCURA

### Preciso...
| Necessidade | Recurso |
|---|---|
| Começar rápido | [GUIA_RAPIDO.md](GUIA_RAPIDO.md) |
| Entender arquitetura | [README.md#-estrutura-do-projeto](README.md#-estrutura-do-projeto) |
| Ver exemplos | [src/exemplos.py](src/exemplos.py) |
| Modificar validações | [src/transform.py](src/transform.py#L44-L70) |
| Adicionar cálculos | [src/transform.py](src/transform.py#L107-L135) |
| Mudar formato de saída | [src/load.py](src/load.py) |
| Ver dados processados | [output/vendas_processadas.csv](output/vendas_processadas.csv) |
| Abrir relatório visual | [output/relatorio.html](output/relatorio.html) |
| Resolver erro | [GUIA_RAPIDO.md#-problemas-comuns](GUIA_RAPIDO.md#-problemas-comuns) |

---

## 🎓 TÓPICOS EDUCACIONAIS

### Python & Pandas
- Leitura de CSV: [src/extract.py](src/extract.py#L33-L47)
- DataFrames: [src/transform.py](src/transform.py)
- Filtros: [src/exemplos.py](src/exemplos.py#L130-L150)
- Agrupamentos: [src/exemplos.py](src/exemplos.py#L165-L177)

### Engenharia de Software
- Modularização: [src/](src/) (3 módulos separados)
- Documentação: [README.md](README.md), [GUIA_RAPIDO.md](GUIA_RAPIDO.md)
- Tratamento de erros: [src/extract.py](src/extract.py#L35-L59)
- Logging: [src/main.py](src/main.py#L40-L55)

### Data Engineering
- ETL Pattern: [README.md#-fluxo-do-etl](README.md#-fluxo-do-etl)
- Limpeza de dados: [src/transform.py](src/transform.py#L14-L42)
- Validação de dados: [src/transform.py](src/transform.py#L45-L73)
- Transformação de tipos: [src/transform.py](src/transform.py#L76-L103)

---

## 🚀 PRÓXIMAS AÇÕES

### Seu Plano de Ação
- [ ] Ler [GUIA_RAPIDO.md](GUIA_RAPIDO.md) (5 min)
- [ ] Executar `python src/main.py` (1 min)
- [ ] Abrir `output/relatorio.html` (1 min)
- [ ] Ler [README.md](README.md) (20 min)
- [ ] Executar `python src/exemplos.py` (3 min)
- [ ] Explorar o código em `src/` (15 min)
- [ ] Modificar e testar (30 min)
- [ ] Integrar seus dados (varível)

**Total: ~75 minutos para aprendizado básico**

---

## 📊 RESUMO RÁPIDO

```
ENTRADA (data/vendas_entrada.csv)
    ↓
    25 registros de vendas
    9 colunas: id, data, cliente, email, categoria, quantidade, preço, desconto, região
    ↓
PROCESSAMENTO (src/extract.py → transform.py → load.py)
    ↓
    Limpeza + Validação + Transformação + Cálculos
    Resultado: 25 registros, 14 colunas
    ↓
SAÍDA (output/)
    ↓
    ✓ vendas_processadas.csv
    ✓ vendas_processadas.xlsx
    ✓ relatorio.html
    ✓ Filtros: eletronicos.csv, sul.csv, premium.csv
    ✓ Relatórios adicionais
```

---

## ❓ DÚVIDAS FREQUENTES

| Pergunta | Resposta |
|---|---|
| Por onde começo? | Leia [GUIA_RAPIDO.md](GUIA_RAPIDO.md) |
| Como executar? | `cd src && python main.py` |
| Onde estão os resultados? | Em [output/](output/) |
| Como modificar dados? | Edite [data/vendas_entrada.csv](data/vendas_entrada.csv) |
| Posso usar meus dados? | Sim! Substitua o arquivo CSV |
| Como adicionar validações? | Em [src/transform.py](src/transform.py#L45) |
| Onde ver exemplos? | [src/exemplos.py](src/exemplos.py) |
| Preciso de banco de dados? | Não, CSV já funciona! |
| Posso automatizar? | Sim, leia [README.md#-próximos-passos](README.md#-próximos-passos) |

---

## 📞 SUPORTE

1. **Erro ao executar?**
   → Veja [GUIA_RAPIDO.md#-problemas-comuns](GUIA_RAPIDO.md#-problemas-comuns)

2. **Dúvida sobre o código?**
   → Leia os comentários em [src/](src/)

3. **Quer aprender mais?**
   → Leia [README.md](README.md)

4. **Precisa de exemplos?**
   → Execute [src/exemplos.py](src/exemplos.py)

---

## 🎉 VAMOS COMEÇAR!

**Próximo passo:** Abra [GUIA_RAPIDO.md](GUIA_RAPIDO.md)

---

*Última atualização: 16/08/2024*
