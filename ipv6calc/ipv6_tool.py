# ipv6_tool.py (novo arquivo principal na raiz do projeto)
import sys
import os

# Adiciona o diretório 'src' ao PATH do Python para que ele possa encontrar os módulos
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

# Importa a função principal do módulo cli_parser
from src.cli_parser import main

if __name__ == "__main__":
    main()