#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Script de inicialização do Sistema de Gerenciamento de Tarefas
Este script configura e inicia a aplicação Flask
"""

import os
import sys
from database import init_db

def check_dependencies():
    """Verifica se as dependências estão instaladas"""
    try:
        import flask
        import flask_cors
        print("✓ Todas as dependências estão instaladas")
        return True
    except ImportError as e:
        print("✗ Erro: Dependências não encontradas")
        print(f"  {str(e)}")
        print("\nPor favor, instale as dependências:")
        print("  pip install -r requirements.txt")
        return False

def setup_database():
    """Inicializa o banco de dados"""
    try:
        print("\n=== Configurando banco de dados ===")
        init_db()
        print("✓ Banco de dados configurado com sucesso")
        return True
    except Exception as e:
        print(f"✗ Erro ao configurar banco de dados: {str(e)}")
        return False

def start_application():
    """Inicia a aplicação Flask"""
    try:
        print("\n=== Iniciando aplicação ===")
        from app import app
        print("\n" + "="*50)
        print("🚀 Servidor iniciado com sucesso!")
        print("="*50)
        print(f"\n📍 Acesse: http://localhost:5000")
        print(f"📍 Ou: http://127.0.0.1:5000")
        print("\n💡 Pressione CTRL+C para parar o servidor\n")
        print("="*50 + "\n")
        
        app.run(debug=True, host='0.0.0.0', port=5000)
    except Exception as e:
        print(f"\n✗ Erro ao iniciar aplicação: {str(e)}")
        return False

def main():
    """Função principal"""
    print("="*50)
    print("📋 Sistema de Gerenciamento de Tarefas")
    print("="*50)
    
    # Verificar dependências
    if not check_dependencies():
        sys.exit(1)
    
    # Configurar banco de dados
    if not setup_database():
        sys.exit(1)
    
    # Iniciar aplicação
    start_application()

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Aplicação encerrada pelo usuário")
        sys.exit(0)
    except Exception as e:
        print(f"\n✗ Erro inesperado: {str(e)}")
        sys.exit(1)
