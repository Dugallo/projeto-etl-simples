"""
Módulo de CARREGAMENTO do ETL
=============================

Este módulo é responsável por carregar os dados transformados
em diferentes destinos (banco de dados, arquivos, etc).

Conceitos importantes:
- Salvamento de dados
- Criação de backup
- Validação de integridade
- Logging de operações
"""

import pandas as pd
import os
from datetime import datetime
from typing import Optional


def salvar_csv(df: pd.DataFrame, caminho_saida: str, adicionar_timestamp: bool = False) -> bool:
    """
    Salva o DataFrame em um arquivo CSV.
    
    Args:
        df (pd.DataFrame): DataFrame a salvar
        caminho_saida (str): Caminho do arquivo de saída
        adicionar_timestamp (bool): Se True, adiciona timestamp ao nome
        
    Returns:
        bool: True se bem-sucedido, False caso contrário
    """
    print(f"\nLOAD - CSV: Salvando dados...")
    
    try:
        # Criar diretório se não existir
        diretorio = os.path.dirname(caminho_saida)
        if diretorio and not os.path.exists(diretorio):
            os.makedirs(diretorio)
            print(f"   Diretório criado: {diretorio}")
        
        # Adicionar timestamp se solicitado
        if adicionar_timestamp:
            nome, extensao = os.path.splitext(caminho_saida)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            caminho_saida = f"{nome}_{timestamp}{extensao}"
        
        # Salvar CSV
        df.to_csv(caminho_saida, index=False, encoding='utf-8')
        
        tamanho_kb = os.path.getsize(caminho_saida) / 1024
        print(f"[OK] Arquivo salvo: {caminho_saida}")
        print(f"   Linhas: {len(df)}")
        print(f"   Tamanho: {tamanho_kb:.2f} KB")
        
        return True
        
    except Exception as e:
        print(f"[ERRO] Erro ao salvar CSV: {e}")
        return False


def salvar_excel(df: pd.DataFrame, caminho_saida: str) -> bool:
    """
    Salva o DataFrame em um arquivo Excel com múltiplas abas.
    
    Args:
        df (pd.DataFrame): DataFrame a salvar
        caminho_saida (str): Caminho do arquivo de saída
        
    Returns:
        bool: True se bem-sucedido, False caso contrário
    """
    print(f"\nLOAD - Excel: Salvando dados...")
    
    try:
        # Criar diretório se não existir
        diretorio = os.path.dirname(caminho_saida)
        if diretorio and not os.path.exists(diretorio):
            os.makedirs(diretorio)
        
        # Usar ExcelWriter para múltiplas abas
        with pd.ExcelWriter(caminho_saida, engine='openpyxl') as writer:
            # Aba 1: Dados completos
            df.to_excel(writer, sheet_name='Dados', index=False)
            
            # Aba 2: Resumo estatístico (se houver colunas numéricas)
            numericas = df.select_dtypes(include=['number']).columns
            if len(numericas) > 0:
                resumo = df[numericas].describe().T
                resumo.to_excel(writer, sheet_name='Resumo')
            
            # Aba 3: Info
            info_df = pd.DataFrame({
                'Métrica': ['Total de linhas', 'Total de colunas', 'Data do processamento', 'Colunas'],
                'Valor': [len(df), len(df.columns), datetime.now().strftime("%Y-%m-%d %H:%M:%S"), ', '.join(df.columns)]
            })
            info_df.to_excel(writer, sheet_name='Info', index=False)
        
        tamanho_kb = os.path.getsize(caminho_saida) / 1024
        print(f"[OK] Arquivo Excel salvo: {caminho_saida}")
        print(f"   Linhas: {len(df)}")
        print(f"   Colunas: {len(df.columns)}")
        print(f"   Tamanho: {tamanho_kb:.2f} KB")
        
        return True
        
    except Exception as e:
        print(f"[ERRO] Erro ao salvar Excel: {e}")
        print("   Dica: Instale openpyxl com: pip install openpyxl")
        return False


def gerar_relatorio_html(df: pd.DataFrame, caminho_saida: str) -> bool:
    """
    Gera um relatório HTML com visualização dos dados.
    
    Args:
        df (pd.DataFrame): DataFrame a relatar
        caminho_saida (str): Caminho do arquivo HTML
        
    Returns:
        bool: True se bem-sucedido, False caso contrário
    """
    print(f"\nLOAD - HTML: Gerando relatorio...")
    
    try:
        # Criar diretório se não existir
        diretorio = os.path.dirname(caminho_saida)
        if diretorio and not os.path.exists(diretorio):
            os.makedirs(diretorio)
        
        # Gerar HTML
        html = f"""
        <html>
        <head>
            <meta charset="UTF-8">
            <title>Relatório ETL</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; }}
                h1 {{ color: #2c3e50; }}
                table {{ border-collapse: collapse; width: 100%; margin: 20px 0; }}
                th {{ background-color: #3498db; color: white; padding: 10px; text-align: left; }}
                td {{ border: 1px solid #bdc3c7; padding: 10px; }}
                tr:nth-child(even) {{ background-color: #ecf0f1; }}
                .info {{ background-color: #d5f4e6; padding: 10px; border-radius: 5px; }}
            </style>
        </head>
        <body>
            <h1>📊 Relatório de Processamento ETL</h1>
            <div class="info">
                <p><strong>Data/Hora:</strong> {datetime.now().strftime("%d/%m/%Y %H:%M:%S")}</p>
                <p><strong>Total de Registros:</strong> {len(df)}</p>
                <p><strong>Total de Colunas:</strong> {len(df.columns)}</p>
            </div>
            
            <h2>Primeiros 10 Registros</h2>
            {df.head(10).to_html(index=False)}
            
            <h2>Informações das Colunas</h2>
            <table>
                <tr><th>Coluna</th><th>Tipo</th><th>Não-Nulos</th><th>Nulos</th></tr>
        """
        
        for col in df.columns:
            tipo = str(df[col].dtype)
            nao_nulos = df[col].notna().sum()
            nulos = df[col].isna().sum()
            html += f"<tr><td>{col}</td><td>{tipo}</td><td>{nao_nulos}</td><td>{nulos}</td></tr>"
        
        html += """
            </table>
        </body>
        </html>
        """
        
        with open(caminho_saida, 'w', encoding='utf-8') as f:
            f.write(html)
        
        print(f"[OK] Relatorio HTML gerado: {caminho_saida}")
        
        return True
        
    except Exception as e:
        print(f"[ERRO] Erro ao gerar relatorio HTML: {e}")
        return False


def gerar_estatisticas(df: pd.DataFrame) -> None:
    """
    Exibe estatísticas dos dados.
    
    Args:
        df (pd.DataFrame): DataFrame para análise
    """
    print(f"\nLOAD - Estatisticas:")
    print(f"   Total de registros: {len(df)}")
    print(f"   Total de colunas: {len(df.columns)}")
    
    # Estatísticas por coluna numérica
    numericas = df.select_dtypes(include=['number']).columns
    if len(numericas) > 0:
        print(f"\n   Resumo numérico:")
        print(df[numericas].describe().to_string())


def executar_pipeline_carregamento(df: pd.DataFrame, diretorio_saida: str = "output") -> bool:
    """
    Executa o pipeline completo de carregamento em múltiplos formatos.
    
    Args:
        df (pd.DataFrame): DataFrame a carregar
        diretorio_saida (str): Diretório onde salvar os arquivos
        
    Returns:
        bool: True se todos os carregamentos foram bem-sucedidos
    """
    print("\n" + "="*60)
    print("INICIANDO PIPELINE DE CARREGAMENTO")
    print("="*60)
    
    sucesso = True
    
    try:
        # Criar diretório de saída se não existir
        if not os.path.exists(diretorio_saida):
            os.makedirs(diretorio_saida)
        
        # 1. Salvar em CSV
        if not salvar_csv(df, os.path.join(diretorio_saida, "vendas_processadas.csv")):
            sucesso = False
        
        # 2. Salvar em Excel
        if not salvar_excel(df, os.path.join(diretorio_saida, "vendas_processadas.xlsx")):
            sucesso = False
        
        # 3. Gerar relatório HTML
        if not gerar_relatorio_html(df, os.path.join(diretorio_saida, "relatorio.html")):
            sucesso = False
        
        # 4. Gerar estatísticas
        gerar_estatisticas(df)
        
        if sucesso:
            print("\n" + "="*60)
            print("[OK] PIPELINE DE CARREGAMENTO CONCLUIDO COM SUCESSO")
            print("="*60)
        
        return sucesso
        
    except Exception as e:
        print(f"\n[ERRO] Erro no pipeline de carregamento: {e}")
        return False


if __name__ == "__main__":
    print("Módulo de carregamento carregado com sucesso!")
