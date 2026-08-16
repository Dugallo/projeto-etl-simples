"""
EXEMPLOS DE USO DO ETL
======================

Este arquivo contém exemplos práticos de como usar cada módulo
do ETL independentemente ou em combinação.

Para executar: python exemplos.py
"""

import sys
import os

# Adicionar o diretório pai ao path para importar os módulos
sys.path.insert(0, os.path.dirname(__file__))

from extract import extrair_dados_csv
from transform import (
    limpar_dados,
    validar_dados,
    transformar_tipos,
    calcular_metricas,
    executar_pipeline_transformacao
)
from load import salvar_csv, salvar_excel, gerar_relatorio_html, gerar_estatisticas


def obter_caminho_projeto():
    """Obtém o caminho raiz do projeto."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    if os.path.basename(script_dir) == 'src':
        return os.path.dirname(script_dir)
    return script_dir


# Obter diretório raiz do projeto
dir_projeto = obter_caminho_projeto()
print("=" * 70)
print("EXEMPLOS DE USO DO ETL - EXTRACT, TRANSFORM, LOAD")
print("=" * 70)


# ============================================================================
# EXEMPLO 1: Usar apenas EXTRACT
# ============================================================================
print("\n\nEXEMPLO 1: APENAS EXTRACAO")
print("-" * 70)
print("""
Neste exemplo, vamos extrair dados de um arquivo CSV e visualizar.
Util para: analise rapida, inspeccao de dados, verificacao de integridade.
""")

arquivo_teste = os.path.join(dir_projeto, "data", "vendas_entrada.csv")
dados = extrair_dados_csv(arquivo_teste)

if dados is not None:
    print("\nPrimeiros 3 registros:")
    print(dados.head(3))


# ============================================================================
# EXEMPLO 2: EXTRACT + TRANSFORM (pipeline completo)
# ============================================================================
print("\n\nEXEMPLO 2: EXTRACAO + TRANSFORMACAO COMPLETA")
print("-" * 70)
print("""
Neste exemplo, vamos executar o pipeline completo de transformacao.
Util para: limpeza geral de dados com todas as validacoes.
""")

arquivo_teste = os.path.join(dir_projeto, "data", "vendas_entrada.csv")
dados_brutos = extrair_dados_csv(arquivo_teste)

if dados_brutos is not None:
    dados_limpos = executar_pipeline_transformacao(dados_brutos)
    
    if dados_limpos is not None:
        print("\nDados apos transformacao:")
        print(dados_limpos[['cliente_nome', 'categoria', 'total', 'total_desconto', 'faixa_valor']].head(5))


# ============================================================================
# EXEMPLO 3: EXTRACT + TRANSFORM passo-a-passo
# ============================================================================
print("\n\nEXEMPLO 3: TRANSFORMACAO PASSO-A-PASSO")
print("-" * 70)
print("""
Neste exemplo, vamos executar cada etapa de transformacao separadamente.
Util para: debug, entendimento de cada etapa, customizacoes.
""")

arquivo_teste = os.path.join(dir_projeto, "data", "vendas_entrada.csv")
dados = extrair_dados_csv(arquivo_teste)

if dados is not None:
    print(f"\nPasso 1: Dados originais: {len(dados)} registros")
    
    print(f"\nPasso 2: Apos limpeza:")
    dados = limpar_dados(dados)
    print(f"    {len(dados)} registros")
    
    print(f"\nPasso 3: Apos validacao:")
    dados = validar_dados(dados)
    print(f"    {len(dados)} registros validos")
    
    print(f"\nPasso 4: Apos conversao de tipos:")
    dados = transformar_tipos(dados)
    print(f"    Tipos convertidos")
    
    print(f"\nPasso 5: Apos calculo de metricas:")
    dados = calcular_metricas(dados)
    print(f"    Novas colunas adicionadas")
    print(f"    Colunas: {list(dados.columns)}")


# ============================================================================
# EXEMPLO 4: Filtrar dados transformados
# ============================================================================
print("\n\nEXEMPLO 4: FILTRAR E EXPORTAR DADOS ESPECIFICOS")
print("-" * 70)
print("""
Neste exemplo, vamos filtrar dados e exportar apenas um subconjunto.
Util para: relatorios segmentados, analise por categoria/regiao.
""")

arquivo_teste = os.path.join(dir_projeto, "data", "vendas_entrada.csv")
dados = extrair_dados_csv(arquivo_teste)

if dados is not None:
    dados = executar_pipeline_transformacao(dados)
    
    # Filtrar apenas Eletrônicos
    print("\nFiltrando apenas vendas de Eletronicos...")
    eletronicos = dados[dados['categoria'] == 'Eletrônicos']
    print(f"   Encontrados: {len(eletronicos)} registros")
    print(eletronicos[['cliente_nome', 'preco', 'total_desconto']].head())
    
    arquivo_saida = os.path.join(dir_projeto, "output", "vendas_eletronicos.csv")
    salvar_csv(eletronicos, arquivo_saida)
    
    # Filtrar apenas região Sul
    print("\nFiltrando apenas vendas da regiao Sul...")
    sul = dados[dados['regiao'] == 'Sul']
    print(f"   Encontrados: {len(sul)} registros")
    arquivo_saida = os.path.join(dir_projeto, "output", "vendas_sul.csv")
    salvar_csv(sul, arquivo_saida)
    
    # Filtrar vendas de alto valor (total_desconto > 400)
    print("\nFiltrando apenas vendas Premium (valor > R$ 400)...")
    premium = dados[dados['total_desconto'] > 400]
    print(f"   Encontrados: {len(premium)} registros")
    arquivo_saida = os.path.join(dir_projeto, "output", "vendas_premium.csv")
    salvar_csv(premium, arquivo_saida)


# ============================================================================
# EXEMPLO 5: Análises exploratórias
# ============================================================================
print("\n\nEXEMPLO 5: ANALISES EXPLORATORIAS")
print("-" * 70)
print("""
Neste exemplo, vamos fazer analises dos dados transformados.
Util para: business intelligence, insights dos dados.
""")

arquivo_teste = os.path.join(dir_projeto, "data", "vendas_entrada.csv")
dados = extrair_dados_csv(arquivo_teste)

if dados is not None:
    dados = executar_pipeline_transformacao(dados)
    
    print("\nTotal de vendas por categoria:")
    print(dados.groupby('categoria')['total_desconto'].sum())
    
    print("\nQuantidade media de itens por pedido:")
    print(dados.groupby('categoria')['quantidade'].mean())
    
    print("\nVendas por regiao (ordenadas por valor):")
    vendas_regiao = dados.groupby('regiao')['total_desconto'].sum().sort_values(ascending=False)
    print(vendas_regiao)
    
    print("\nDistribuicao por faixa de valor:")
    print(dados['faixa_valor'].value_counts())


# ============================================================================
# EXEMPLO 6: Gerar múltiplos relatórios
# ============================================================================
print("\n\nEXEMPLO 6: GERAR MULTIPLOS RELATORIOS")
print("-" * 70)
print("""
Neste exemplo, vamos gerar varios relatorios HTML.
Util para: compartilhamento de dados, apresentacoes, analises.
""")

arquivo_teste = os.path.join(dir_projeto, "data", "vendas_entrada.csv")
dados = extrair_dados_csv(arquivo_teste)

if dados is not None:
    dados = executar_pipeline_transformacao(dados)
    
    # Relatório geral
    print("\nGerando relatorio geral...")
    arquivo_saida = os.path.join(dir_projeto, "output", "relatorio_geral.html")
    gerar_relatorio_html(dados, arquivo_saida)
    
    # Relatório de Eletrônicos
    print("Gerando relatorio de Eletronicos...")
    eletronicos = dados[dados['categoria'] == 'Eletrônicos']
    arquivo_saida = os.path.join(dir_projeto, "output", "relatorio_eletronicos.html")
    gerar_relatorio_html(eletronicos, arquivo_saida)
    
    # Estatísticas
    print("\nEstatisticas gerais:")
    gerar_estatisticas(dados)

dir_output = os.path.join(dir_projeto, 'output')
print(f"\nArquivos gerados em '{dir_output}'")
print("\n\n" + "=" * 70)
print("EXEMPLOS CONCLUIDOS COM SUCESSO!")
print("=" * 70)
print("\nDicas:")
print("   - Modifique os exemplos para explorar os dados")
print("   - Combine filtros para analises mais especificas")
print("   - Use pandas para analises mais avancadas")
print("   - Consulte a documentacao do README para mais detalhes")
