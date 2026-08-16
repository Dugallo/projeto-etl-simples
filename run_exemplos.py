#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script para executar exemplos sem problemas de encoding.
"""

import os
import sys

# Configurar encoding
os.environ['PYTHONIOENCODING'] = 'utf-8'

# Adicionar o diretório ao path
sys.path.insert(0, os.path.dirname(__file__))

# Importar e executar
exec(open('exemplos.py').read())
