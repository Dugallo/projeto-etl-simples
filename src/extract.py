"""
Módulo de EXTRAÇÃO do ETL
========================

Este módulo é responsável por extrair dados de diferentes fontes.
Neste exemplo, extrairemos dados de um arquivo CSV.

Conceptos importantes:
- Conexão com a fonte de dados
- Leitura de dados
- Tratamento inicial de erros
"""

import pandas as pd
import os
from typing import Optional


def encontrar_arquivo(caminho_relativo: str) -> Optional[str]:
    """
    Encontra o arquivo em diferentes caminhos possíveis.
    Útil quando o script é executado de diferentes diretórios.
    
    Args:
        caminho_relativo (str): Caminho relativo do arquivo
        
    Returns:
        str: Caminho completo se encontrado, None caso contrário
    """
    # Caminhos a procurar
    caminhos_possiveis = [
        caminho_relativo,  # Relativo ao CWD atual
        os.path.join(os.path.dirname(__file__), caminho_relativo),  # Relativo ao script
        os.path.join(os.path.dirname(__file__), '..', caminho_relativo),  # Um nível acima
    ]
    
    for caminho in caminhos_possiveis:
        if os.path.exists(caminho):
            return os.path.abspath(caminho)
    
    return None


def extrair_dados_csv(caminho_arquivo: str) -> Optional[pd.DataFrame]:
    """
    Extrai dados de um arquivo CSV.
    
    Args:
        caminho_arquivo (str): Caminho do arquivo CSV
        
    Returns:
        pd.DataFrame: DataFrame com os dados extraídos, ou None se houver erro
        
    Raises:
        FileNotFoundError: Se o arquivo não existir
        pd.errors.ParserError: Se o arquivo não puder ser parseado como CSV
    """
    print(f"\nEXTRACT: Iniciando extracao de '{caminho_arquivo}'...")
    
    try:
        # Tentar encontrar o arquivo em caminhos possíveis
        caminho_encontrado = encontrar_arquivo(caminho_arquivo)
        
        if caminho_encontrado is None:
            raise FileNotFoundError(f"Arquivo não encontrado: {caminho_arquivo}")
        
        # Ler o arquivo CSV
        df = pd.read_csv(caminho_encontrado)
        
        # Informações sobre os dados extraídos
        print(f"[OK] Extracao bem-sucedida!")
        print(f"Arquivo: {caminho_encontrado}")
        print(f"Linhas: {len(df)}")
        print(f"Colunas: {list(df.columns)}")
        print(f"Tamanho: {df.memory_usage(deep=True).sum() / 1024:.2f} KB")
        
        return df
        
    except FileNotFoundError as e:
        print(f"[ERRO] Arquivo nao encontrado: {caminho_arquivo}")
        return None
    except pd.errors.ParserError as e:
        print(f"[ERRO] Erro ao parsear CSV: {e}")
        return None
    except Exception as e:
        print(f"[ERRO] Erro inesperado: {e}")
        return None


def extrair_dados_multiplos_csvs(diretorio: str, padrao: str = "*.csv") -> Optional[pd.DataFrame]:
    """
    Extrai dados de múltiplos arquivos CSV em um diretório.
    
    Args:
        diretorio (str): Caminho do diretório contendo CSVs
        padrao (str): Padrão de busca dos arquivos (padrão: "*.csv")
        
    Returns:
        pd.DataFrame: DataFrame consolidado com todos os dados
    """
    print(f"\nEXTRACT: Iniciando extracao multipla de '{diretorio}'...")
    
    import glob
    
    try:
        # Encontrar o diretório
        diretorio_encontrado = encontrar_arquivo(diretorio)
        if diretorio_encontrado is None:
            diretorio_encontrado = diretorio
        
        # Buscar todos os arquivos que correspondem ao padrão
        arquivos = glob.glob(os.path.join(diretorio_encontrado, padrao))
        
        if not arquivos:
            print(f"⚠️ Nenhum arquivo encontrado com padrão '{padrao}' em '{diretorio_encontrado}'")
            return None
        
        print(f"   Encontrados {len(arquivos)} arquivo(s)")
        
        # Concatenar dados de todos os arquivos
        dfs = []
        for arquivo in arquivos:
            print(f"   Lendo: {os.path.basename(arquivo)}")
            df = pd.read_csv(arquivo)
            dfs.append(df)
        
        df_consolidado = pd.concat(dfs, ignore_index=True)
        
        print(f"[OK] Extracao multipla bem-sucedida!")
        print(f"   Linhas totais: {len(df_consolidado)}")
        
        return df_consolidado
        
    except Exception as e:
        print(f"❌ Erro: {e}")
        return None


if __name__ == "__main__":
    # Teste rápido do módulo
    caminho_teste = "../data/vendas_entrada.csv"
    
    if os.path.exists(caminho_teste):
        dados = extrair_dados_csv(caminho_teste)
        if dados is not None:
            print("\nPrimeiras 5 linhas dos dados:")
            print(dados.head())
    else:
        print(f"Arquivo de teste não encontrado: {caminho_teste}")
