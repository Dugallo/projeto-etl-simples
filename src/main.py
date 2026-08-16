"""
ORQUESTRADOR PRINCIPAL DO ETL
=============================

Este é o script principal que orquestra todo o fluxo ETL:
Extract → Transform → Load

Fluxo:
1. Extrai dados de uma fonte (CSV)
2. Transforma e limpa os dados
3. Carrega os dados em múltiplos formatos

Como usar:
    python main.py
"""

import os
import sys
from datetime import datetime

# Importar os módulos do ETL
from extract import extrair_dados_csv
from transform import executar_pipeline_transformacao
from load import executar_pipeline_carregamento


def obter_caminho_projeto():
    """Obtém o caminho raiz do projeto."""
    # Se está em src/, vai um nível acima
    script_dir = os.path.dirname(os.path.abspath(__file__))
    if os.path.basename(script_dir) == 'src':
        return os.path.dirname(script_dir)
    return script_dir


def exibir_titulo():
    """Exibe o título do ETL de forma visual."""
    print("\n")
    print("=" * 60)
    print("ETL - EXTRACT, TRANSFORM, LOAD".center(60))
    print("=" * 60)
    print()


def main():
    """Função principal do ETL."""
    
    exibir_titulo()
    
    # Obter diretório raiz do projeto
    dir_projeto = obter_caminho_projeto()
    
    # Configurações
    arquivo_entrada = os.path.join(dir_projeto, "data", "vendas_entrada.csv")
    diretorio_saida = os.path.join(dir_projeto, "output")
    
    print(f"Data/Hora: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"Arquivo entrada: {arquivo_entrada}")
    print(f"Diretorio saida: {diretorio_saida}")
    print()
    
    # ====== ETAPA 1: EXTRACT ======
    print("-" * 60)
    dados_brutos = extrair_dados_csv(arquivo_entrada)
    
    if dados_brutos is None:
        print("\nFalha na extracao. Encerrando ETL.")
        return False
    
    print("\nAmostra dos dados brutos:")
    print(dados_brutos.head())
    
    # ====== ETAPA 2: TRANSFORM ======
    print("\n" + "-" * 60)
    dados_transformados = executar_pipeline_transformacao(dados_brutos)
    
    if dados_transformados is None:
        print("\nFalha na transformacao. Encerrando ETL.")
        return False
    
    print("\nAmostra dos dados transformados:")
    print(dados_transformados.head())
    
    # ====== ETAPA 3: LOAD ======
    print("\n" + "-" * 60)
    sucesso_load = executar_pipeline_carregamento(dados_transformados, diretorio_saida)
    
    if not sucesso_load:
        print("\nAlguns carregamentos falharam.")
        return False
    
    # ====== RESUMO FINAL ======
    print("\n" + "-" * 60)
    print("\nETL CONCLUIDO COM SUCESSO!")
    print("\nResumo do processamento:")
    print(f"   - Registros iniciais: {len(dados_brutos)}")
    print(f"   - Registros finais: {len(dados_transformados)}")
    print(f"   - Registros removidos: {len(dados_brutos) - len(dados_transformados)}")
    print(f"   - Taxa de retencao: {(len(dados_transformados) / len(dados_brutos) * 100):.1f}%")
    print(f"\nArquivos gerados em '{diretorio_saida}/':")
    
    if os.path.exists(diretorio_saida):
        for arquivo in os.listdir(diretorio_saida):
            caminho_completo = os.path.join(diretorio_saida, arquivo)
            tamanho = os.path.getsize(caminho_completo) / 1024
            print(f"   - {arquivo} ({tamanho:.2f} KB)")
    
    print("\n" + "="*60)
    
    return True


if __name__ == "__main__":
    try:
        sucesso = main()
        sys.exit(0 if sucesso else 1)
    except Exception as e:
        print(f"\nErro critico: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
