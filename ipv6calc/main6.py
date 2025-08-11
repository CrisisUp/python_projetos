import ipaddress
import os
import subprocess
import platform
import socket
import argparse
from colorama import Fore, Style, init # Importando Colorama

# Inicializa Colorama para que as cores funcionem em diferentes terminais
# autoreset=True garante que a cor volte ao normal após cada print
init(autoreset=True)

# --- Funções Auxiliares ---

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# Função auxiliar para obter input validado (endereço IPv6)
def get_valid_ipv6_address(prompt="Digite o endereço IPv6 (ex: 2001:db8::1): "):
    while True:
        endereco = input(prompt)
        try:
            ipaddress.IPv6Address(endereco)
            return endereco
        except ipaddress.AddressValueError:
            print(f"{Fore.YELLOW}Formato de endereço IPv6 inválido. Tente novamente.{Style.RESET_ALL}")

# Função auxiliar para obter input de rede validado (sub-rede IPv6)
def get_valid_ipv6_network(prompt="Digite a sub-rede IPv6 (ex: 2001:db8::/64): "):
    while True:
        rede = input(prompt)
        try:
            ipaddress.IPv6Network(rede, strict=False)
            return rede
        except ipaddress.AddressValueError:
            print(f"{Fore.YELLOW}Formato de sub-rede IPv6 inválido. Tente novamente.{Style.RESET_ALL}")

# --- Funções de Operação IPv6 ---

def validar_ipv6(endereco_str):
    """Valida se uma string é um endereço IPv6 válido."""
    try:
        ipaddress.IPv6Address(endereco_str)
        print(f"{Fore.GREEN}'{endereco_str}' é um endereço IPv6 válido. ✅{Style.RESET_ALL}")
        return True
    except ipaddress.AddressValueError:
        print(f"{Fore.RED}Erro: '{endereco_str}' NÃO é um endereço IPv6 válido. ❌{Style.RESET_ALL}")
        return False

def incrementar_ipv6(endereco_str):
    """Incrementa um endereço IPv6 em 1."""
    if not validar_ipv6(endereco_str): # A validação já tem cores
        return

    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        proximo_ipv6 = ipv6_obj + 1
        print(f"{Fore.GREEN}O próximo endereço IPv6 após '{endereco_str}' é: {proximo_ipv6} ✅{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Erro ao incrementar: {e} ❌{Style.RESET_ALL}")

def decrementar_ipv6(endereco_str):
    """Decrementa um endereço IPv6 em 1."""
    if not validar_ipv6(endereco_str): # A validação já tem cores
        return

    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        anterior_ipv6 = ipv6_obj - 1
        print(f"{Fore.GREEN}O endereço IPv6 anterior a '{endereco_str}' é: {anterior_ipv6} ✅{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Erro ao decrementar: {e} ❌{Style.RESET_ALL}")

def verificar_pertencimento_subrede(endereco_ip_str, rede_str):
    """Verifica se um endereço IPv6 pertence a uma sub-rede."""
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_ip_str)
        rede_obj = ipaddress.IPv6Network(rede_str, strict=False)
        
        if ipv6_obj in rede_obj:
            print(f"{Fore.GREEN}O endereço '{endereco_ip_str}' PERTENCE à sub-rede '{rede_str}'. ✅{Style.RESET_ALL}")
        else:
            print(f"{Fore.YELLOW}O endereço '{endereco_ip_str}' NÃO PERTENCE à sub-rede '{rede_str}'. ❌{Style.RESET_ALL}")
    except ipaddress.AddressValueError:
        print(f"{Fore.RED}Erro: Certifique-se de que os endereços e a rede estão no formato IPv6 válido. ❌{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Ocorreu um erro inesperado: {e} ❌{Style.RESET_ALL}")

def informacoes_subrede_ipv6(rede_str):
    """Exibe informações sobre uma sub-rede IPv6."""
    try:
        rede_obj = ipaddress.IPv6Network(rede_str, strict=False)
        print(f"\n--- {Fore.CYAN}Informações da Sub-rede IPv6{Style.RESET_ALL} ---")
        print(f"  Endereço de Rede: {Fore.GREEN}{rede_obj.network_address} ✅{Style.RESET_ALL}")
        print(f"  Prefixo (CIDR): /{rede_obj.prefixlen}")
        print(f"  Número de Endereços: {rede_obj.num_addresses}") 

        if rede_obj.num_addresses > 1:
            primeiro = next(rede_obj.hosts())
            ultimo_da_rede = rede_obj[-1]
            print(f"  Primeiro Endereço Utilizável: {primeiro}")
            print(f"  Último Endereço Utilizável: {ultimo_da_rede}")
        else:
            print(f"  Esta sub-rede tem apenas {rede_obj.num_addresses} endereço(s).")
            print(f"  Endereços: {rede_obj.network_address}")

        print(f"-----------------------------------\n")

    except ipaddress.AddressValueError:
        print(f"{Fore.RED}Erro: '{rede_str}' não é uma rede IPv6 válida (ex: 2001:db8::/64). ❌{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Ocorreu um erro inesperado: {e} ❌{Style.RESET_ALL}")

def comprimir_ipv6(endereco_str):
    """Comprime um endereço IPv6 para sua forma mais curta."""
    if not validar_ipv6(endereco_str): # A validação já tem cores
        return
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        print(f"{Fore.GREEN}Endereço '{endereco_str}' comprimido: {ipv6_obj.compressed} ✅{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Erro ao comprimir: {e} ❌{Style.RESET_ALL}")

def expandir_ipv6(endereco_str):
    """Expande um endereço IPv6 para sua forma completa."""
    if not validar_ipv6(endereco_str): # A validação já tem cores
        return
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        print(f"{Fore.GREEN}Endereço '{endereco_str}' expandido: {ipv6_obj.exploded} ✅{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Erro ao expandir: {e} ❌{Style.RESET_ALL}")

def realizar_ping_ipv6(endereco_destino):
    """Realiza um ping (ICMPv6) para um endereço IPv6."""
    
    sistema_operacional = platform.system()
    comando_ping = []

    if sistema_operacional == "Windows":
        comando_ping = ["ping", "-6", endereco_destino]
    elif sistema_operacional in ["Linux", "Darwin"]:
        comando_ping = ["ping6", "-c", "4", endereco_destino]
    else:
        print(f"{Fore.RED}Sistema operacional '{sistema_operacional}' não suportado para ping. ❌{Style.RESET_ALL}")
        return

    print(f"\n{Fore.CYAN}Realizando ping para {endereco_destino}...{Style.RESET_ALL}")
    try:
        resultado = subprocess.run(comando_ping, capture_output=True, text=True, check=False)
        print(resultado.stdout)
        if resultado.stderr:
            print(f"{Fore.RED}Erro no ping: {resultado.stderr}{Style.RESET_ALL}")
    except FileNotFoundError:
        print(f"{Fore.RED}Comando ping não encontrado. Certifique-se de que o ping está instalado e no PATH do sistema. ❌{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Ocorreu um erro ao executar o ping: {e} ❌{Style.RESET_ALL}")

def consultar_dns_ipv6(hostname):
    """Consulta registros AAAA (IPv6) e A (IPv4) para um hostname."""
    
    print(f"\n{Fore.CYAN}Consultando registros DNS para '{hostname}'...{Style.RESET_ALL}")
    try:
        ipv6_found = False
        try:
            ipv6_records = socket.getaddrinfo(hostname, None, socket.AF_INET6)
            if ipv6_records:
                print(f"{Fore.GREEN}--- Endereços IPv6 (AAAA Records) --- ✅{Style.RESET_ALL}")
                for record in ipv6_records:
                    print(f"  {record[4][0]}")
                ipv6_found = True
            else:
                print(f"{Fore.YELLOW}Nenhum registro IPv6 (AAAA) encontrado. ℹ️{Style.RESET_ALL}")
        except socket.gaierror:
            print(f"{Fore.YELLOW}Nenhum registro IPv6 (AAAA) encontrado ou hostname inválido. ℹ️{Style.RESET_ALL}")

        ipv4_found = False
        try:
            ipv4_records = socket.getaddrinfo(hostname, None, socket.AF_INET)
            if ipv4_records:
                print(f"\n{Fore.CYAN}--- Endereços IPv4 (A Records) --- ℹ️{Style.RESET_ALL}")
                for record in ipv4_records:
                    print(f"  {record[4][0]}")
                ipv4_found = True
            else:
                print(f"{Fore.YELLOW}Nenhum registro IPv4 (A) encontrado. ℹ️{Style.RESET_ALL}")
        except socket.gaierror:
            print(f"{Fore.YELLOW}Nenhum registro IPv4 (A) encontrado ou hostname inválido. ℹ️{Style.RESET_ALL}")
        
        if not ipv4_found and not ipv6_found:
             print(f"{Fore.RED}Nenhum registro DNS (IPv4 ou IPv6) encontrado para '{hostname}' ou hostname inválido. ❌{Style.RESET_ALL}")

    except Exception as e:
        print(f"{Fore.RED}Ocorreu um erro ao consultar DNS: {e} ❌{Style.RESET_ALL}")


# --- Lógica de Argumentos de Linha de Comando com argparse ---
if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="""Ferramenta de Manipulação e Diagnóstico IPv6.

Exemplos de uso:
  python ipv6_tool.py validar 2001:db8::1
  python ipv6_tool.py incrementar fe80::100
  python ipv6_tool.py info --network 2001:db8:abcd::/48
  python ipv6_tool.py ping ipv6.google.com
  python ipv6_tool.py dns google.com
""",
        formatter_class=argparse.RawTextHelpFormatter
    )

    # Subparsers para diferentes comandos
    subparsers = parser.add_subparsers(dest="command", help="Comandos disponíveis")

    # Comando 'validar'
    parser_validate = subparsers.add_parser("validar", help="Valida se um endereço IPv6 é válido.")
    parser_validate.add_argument("endereco", type=str, help="Endereço IPv6 para validar.")

    # Comando 'incrementar'
    parser_increment = subparsers.add_parser("incrementar", help="Incrementa um endereço IPv6 em 1.")
    parser_increment.add_argument("endereco", type=str, help="Endereço IPv6 para incrementar.")

    # Comando 'decrementar'
    parser_decrement = subparsers.add_parser("decrementar", help="Decrementa um endereço IPv6 em 1.")
    parser_decrement.add_argument("endereco", type=str, help="Endereço IPv6 para decrementar.")

    # Comando 'pertence' (verificar pertencimento à sub-rede)
    parser_belongs = subparsers.add_parser("pertence", help="Verifica se um endereço IPv6 pertence a uma sub-rede.")
    parser_belongs.add_argument("endereco_ip", type=str, help="Endereço IPv6 a verificar.")
    parser_belongs.add_argument("rede", type=str, help="Sub-rede IPv6 (ex: 2001:db8::/64).")

    # Comando 'info' (informações da sub-rede)
    parser_info = subparsers.add_parser("info", help="Exibe informações sobre uma sub-rede IPv6.")
    parser_info.add_argument("--network", "-n", type=str, required=True, help="Sub-rede IPv6 para obter informações (ex: 2001:db8:abcd::/48).")

    # Comando 'comprimir'
    parser_compress = subparsers.add_parser("comprimir", help="Comprime um endereço IPv6 para sua forma mais curta.")
    parser_compress.add_argument("endereco", type=str, help="Endereço IPv6 para comprimir.")

    # Comando 'expandir'
    parser_expand = subparsers.add_parser("expandir", help="Expande um endereço IPv6 para sua forma completa.")
    parser_expand.add_argument("endereco", type=str, help="Endereço IPv6 para expandir.")

    # Comando 'ping'
    parser_ping = subparsers.add_parser("ping", help="Realiza um ping (ICMPv6) para um endereço IPv6 ou hostname.")
    parser_ping.add_argument("destino", type=str, help="Endereço IPv6 ou hostname para o ping.")

    # Comando 'dns'
    parser_dns = subparsers.add_parser("dns", help="Consulta registros AAAA (IPv6) e A (IPv4) para um hostname.")
    parser_dns.add_argument("hostname", type=str, help="Hostname para consultar (ex: google.com).")

    # Analisar os argumentos da linha de comando
    args = parser.parse_args()

    # Limpar a tela apenas se um comando for executado (não apenas '--help')
    # clear_screen() pode ser chamado antes de parser.parse_args() se preferir
    # que a tela seja limpa mesmo ao pedir --help
    
    # Executa o comando
    if args.command == "validar":
        validar_ipv6(args.endereco)
    elif args.command == "incrementar":
        incrementar_ipv6(args.endereco)
    elif args.command == "decrementar":
        decrementar_ipv6(args.endereco)
    elif args.command == "pertence":
        verificar_pertencimento_subrede(args.endereco_ip, args.rede)
    elif args.command == "info":
        informacoes_subrede_ipv6(args.network)
    elif args.command == "comprimir":
        comprimir_ipv6(args.endereco)
    elif args.command == "expandir":
        expandir_ipv6(args.endereco)
    elif args.command == "ping":
        realizar_ping_ipv6(args.destino)
    elif args.command == "dns":
        consultar_dns_ipv6(args.hostname)
    else:
        parser.print_help() # Mostrar ajuda se nenhum comando for fornecido