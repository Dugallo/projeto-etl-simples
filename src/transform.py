"""
Módulo de TRANSFORMAÇÃO do ETL
==============================

Este módulo é responsável por transformar e limpar os dados.
Aplicamos regras de negócio, validações e enriquecimentos.

Conceitos importantes:
- Limpeza de dados (valores nulos, duplicatas)
- Validação de dados
- Transformações de tipos
- Enriquecimento de dados
- Agregações
"""

import pandas as pd
import numpy as np
from datetime import datetime
from typing import Optional


def limpar_dados(df: pd.DataFrame) -> pd.DataFrame:
    """
    Remove valores nulos, duplicatas e faz limpeza básica.
    
    Args:
        df (pd.DataFrame): DataFrame a limpar
        
    Returns:
        pd.DataFrame: DataFrame limpo
    """
    print(f"\nTRANSFORM - Limpeza: Iniciando...")
    
    linhas_antes = len(df)
    
    # Remover linhas com valores nulos
    df_limpo = df.dropna()
    linhas_removidas_nulos = linhas_antes - len(df_limpo)
    
    if linhas_removidas_nulos > 0:
        print(f"   Removidas {linhas_removidas_nulos} linhas com valores nulos")
    
    # Remover duplicatas
    df_limpo = df_limpo.drop_duplicates()
    linhas_removidas_duplicatas = len(df) - len(df_limpo) - linhas_removidas_nulos
    
    if linhas_removidas_duplicatas > 0:
        print(f"   Removidas {linhas_removidas_duplicatas} linhas duplicadas")
    
    # Remover espaços em branco em colunas de texto
    for col in df_limpo.select_dtypes(include=['object']).columns:
        df_limpo[col] = df_limpo[col].str.strip()
    
    print(f"[OK] Limpeza concluida: {len(df_limpo)} linhas restantes")
    
    return df_limpo


def validar_dados(df: pd.DataFrame) -> pd.DataFrame:
    """
    Valida os dados conforme regras de negócio.
    
    Args:
        df (pd.DataFrame): DataFrame a validar
        
    Returns:
        pd.DataFrame: DataFrame com dados válidos
    """
    print(f"\nTRANSFORM - Validacao: Verificando regras...")
    
    linhas_antes = len(df)
    
    # Validação 1: Quantidade deve ser > 0
    if 'quantidade' in df.columns:
        df = df[df['quantidade'] > 0]
        print(f"   Validação quantidade > 0: removidas {linhas_antes - len(df)} linhas")
    
    # Validação 2: Preço deve ser > 0
    if 'preco' in df.columns:
        linhas_antes_preco = len(df)
        df = df[df['preco'] > 0]
        print(f"   Validação preço > 0: removidas {linhas_antes_preco - len(df)} linhas")
    
    # Validação 3: Email válido (se houver coluna email)
    if 'email' in df.columns:
        linhas_antes_email = len(df)
        # Validação simples de email
        df = df[df['email'].str.contains('@', na=False)]
        print(f"   Validação email: removidas {linhas_antes_email - len(df)} linhas")
    
    print(f"[OK] Validacao concluida: {len(df)} linhas validas")
    
    return df


def transformar_tipos(df: pd.DataFrame) -> pd.DataFrame:
    """
    Converte colunas para os tipos de dados corretos.
    
    Args:
        df (pd.DataFrame): DataFrame a transformar
        
    Returns:
        pd.DataFrame: DataFrame com tipos corretos
    """
    print(f"\nTRANSFORM - Tipos: Convertendo colunas...")
    
    # Convertendo colunas numéricas
    for col in ['quantidade', 'preco', 'desconto', 'total']:
        if col in df.columns:
            try:
                df[col] = pd.to_numeric(df[col], errors='coerce')
                print(f"   {col}: convertido para numérico")
            except:
                pass
    
    # Convertendo datas
    for col in ['data_pedido', 'data_entrega', 'data_criacao']:
        if col in df.columns:
            try:
                df[col] = pd.to_datetime(df[col], format='%Y-%m-%d', errors='coerce')
                print(f"   {col}: convertido para datetime")
            except:
                pass
    
    # Convertendo categóricas
    for col in ['categoria', 'status', 'regiao']:
        if col in df.columns:
            df[col] = df[col].astype('category')
            print(f"   {col}: convertido para category")
    
    print(f"[OK] Conversao de tipos concluida")
    
    return df


def calcular_metricas(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula novas colunas com métricas derivadas.
    
    Args:
        df (pd.DataFrame): DataFrame base
        
    Returns:
        pd.DataFrame: DataFrame com colunas calculadas
    """
    print(f"\nTRANSFORM - Metricas: Calculando campos derivados...")
    
    # Calcular total se houver quantidade e preço
    if 'quantidade' in df.columns and 'preco' in df.columns:
        df['total'] = df['quantidade'] * df['preco']
        print(f"   Calculado: total = quantidade × preço")
    
    # Calcular total com desconto
    if 'total' in df.columns and 'desconto' in df.columns:
        df['total_desconto'] = df['total'] * (1 - df['desconto'] / 100)
        print(f"   Calculado: total_desconto = total × (1 - desconto%)")
    
    # Extrair ano da data
    if 'data_pedido' in df.columns:
        df['ano'] = pd.to_datetime(df['data_pedido'], errors='coerce').dt.year
        df['mes'] = pd.to_datetime(df['data_pedido'], errors='coerce').dt.month
        print(f"   Calculado: ano e mês da data_pedido")
    
    # Criar faixas de valor
    if 'total_desconto' in df.columns:
        df['faixa_valor'] = pd.cut(
            df['total_desconto'],
            bins=[0, 100, 500, 1000, float('inf')],
            labels=['Baixo', 'Médio', 'Alto', 'Premium']
        )
        print(f"   Calculado: faixa_valor (Baixo/Médio/Alto/Premium)")
    
    print(f"[OK] Calculo de metricas concluido")
    
    return df


def executar_pipeline_transformacao(df: pd.DataFrame) -> Optional[pd.DataFrame]:
    """
    Executa o pipeline completo de transformação.
    
    Este é o orquestrador que chama todas as funções de transformação
    na ordem correta.
    
    Args:
        df (pd.DataFrame): DataFrame bruto
        
    Returns:
        pd.DataFrame: DataFrame transformado
    """
    print("\n" + "="*60)
    print("INICIANDO PIPELINE DE TRANSFORMACAO")
    print("="*60)
    
    try:
        # Passo 1: Limpeza
        df_limpo = limpar_dados(df)
        
        # Passo 2: Validação
        df_valido = validar_dados(df_limpo)
        
        # Passo 3: Conversão de tipos
        df_tipos = transformar_tipos(df_valido)
        
        # Passo 4: Cálculo de métricas
        df_final = calcular_metricas(df_tipos)
        
        print("\n" + "="*60)
        print("[OK] PIPELINE DE TRANSFORMACAO CONCLUIDO COM SUCESSO")
        print("="*60)
        
        return df_final
        
    except Exception as e:
        print(f"\n[ERRO] Erro no pipeline de transformacao: {e}")
        return None


if __name__ == "__main__":
    # Teste rápido
    print("Módulo de transformação carregado com sucesso!")
