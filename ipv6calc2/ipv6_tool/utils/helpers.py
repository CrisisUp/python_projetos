import os
from colorama import Fore, Style, init

# Inicializa Colorama para que as cores funcionem em diferentes terminais
init(autoreset=True)

def clear_screen():
    """Limpa a tela do console."""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_success(message):
    """Imprime uma mensagem de sucesso."""
    print(f"{Fore.GREEN}{message}{Style.RESET_ALL}")

def print_error(message):
    """Imprime uma mensagem de erro."""
    print(f"{Fore.RED}{message}{Style.RESET_ALL}")

def print_warning(message):
    """Imprime uma mensagem de aviso."""
    print(f"{Fore.YELLOW}{message}{Style.RESET_ALL}")

def print_info(message):
    """Imprime uma mensagem informativa."""
    print(f"{Fore.CYAN}{message}{Style.RESET_ALL}")