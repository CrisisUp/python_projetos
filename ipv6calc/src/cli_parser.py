# src/cli_parser.py
import argparse
import os
import sys # Necessário para sys.exit()
from colorama import init, Fore, Style

# Importa as funções dos novos módulos
from src.ipv6_operations import (
    validar_ipv6, incrementar_ipv6, decrementar_ipv6,
    verificar_pertencimento_subrede, informacoes_subrede_ipv6,
    comprimir_ipv6, expandir_ipv6, converter_para_binario,
    converter_para_inteiro, dividir_subrede_ipv6, combinar_superrede_ipv6
)
from src.network_diagnostics import (
    realizar_ping_so, consultar_dns_ipv6, 
    enviar_ping_scapy, capturar_pacotes_scapy
)

# Inicializa Colorama para que as cores funcionem em diferentes terminais
init(autoreset=True)

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    parser = argparse.ArgumentParser(
        description=f"{Fore.CYAN}Ferramenta de Manipulação e Diagnóstico IPv6.\n\n{Style.RESET_ALL}"
                    f"Esta ferramenta permite validar, manipular, obter informações e realizar diagnósticos\n"
                    f"básicos com endereços IPv6 diretamente da linha de comando.\n\n"
                    f"Para ajuda com um comando específico, use: python {os.path.basename(__file__)} [comando] --help",
        formatter_class=argparse.RawTextHelpFormatter
    )

    subparsers = parser.add_subparsers(dest="command", help="Comandos disponíveis")

    # --- Comandos de IPv6 Operations ---
    parser_validate = subparsers.add_parser(
        "validar", 
        help=f"Valida se um endereço IPv6 é válido. Ex: {Fore.YELLOW}python {os.path.basename(__file__)} validar 2001:db8::1{Style.RESET_ALL}"
    )
    parser_validate.add_argument("endereco", type=str, help="Endereço IPv6 para validar.")

    parser_increment = subparsers.add_parser(
        "incrementar", 
        help=f"Incrementa um endereço IPv6 em 1. Ex: {Fore.YELLOW}python {os.path.basename(__file__)} incrementar fe80::100{Style.RESET_ALL}"
    )
    parser_increment.add_argument("endereco", type=str, help="Endereço IPv6 para incrementar.")

    parser_decrement = subparsers.add_parser(
        "decrementar", 
        help=f"Decrementa um endereço IPv6 em 1. Ex: {Fore.YELLOW}python {os.path.basename(__file__)} decrementar 2001:db8::ff{Style.RESET_ALL}"
    )
    parser_decrement.add_argument("endereco", type=str, help="Endereço IPv6 para decrementar.")

    parser_belongs = subparsers.add_parser(
        "pertence", 
        help=f"Verifica se um endereço IPv6 pertence a uma sub-rede. Ex: {Fore.YELLOW}python {os.path.basename(__file__)} pertence 2001:db8::10 2001:db8::/64{Style.RESET_ALL}"
    )
    parser_belongs.add_argument("endereco_ip", type=str, help="Endereço IPv6 a verificar.")
    parser_belongs.add_argument("rede", type=str, help="Sub-rede IPv6 (ex: 2001:db8::/64).")

    parser_info = subparsers.add_parser(
        "info", 
        help=f"Exibe informações sobre uma sub-rede IPv6. Ex: {Fore.YELLOW}python {os.path.basename(__file__)} info --network 2001:db8:abcd::/48{Style.RESET_ALL}"
    )
    parser_info.add_argument("--network", "-n", type=str, required=True, 
                              help="Sub-rede IPv6 para obter informações (ex: 2001:db8:abcd::/48).")

    parser_compress = subparsers.add_parser(
        "comprimir", 
        help=f"Comprime um endereço IPv6 para sua forma mais curta. Ex: {Fore.YELLOW}python {os.path.basename(__file__)} comprimir 2001:0db8:0000:0000:0000:0000:0000:0001{Style.RESET_ALL}"
    )
    parser_compress.add_argument("endereco", type=str, help="Endereço IPv6 para comprimir.")

    parser_expand = subparsers.add_parser(
        "expandir", 
        help=f"Expande um endereço IPv6 para sua forma completa. Ex: {Fore.YELLOW}python {os.path.basename(__file__)} expandir ::1{Style.RESET_ALL}"
    )
    parser_expand.add_argument("endereco", type=str, help="Endereço IPv6 para expandir.")

    parser_binario = subparsers.add_parser(
        "binario",
        help=f"Converte um endereço IPv6 para sua representação binária (128 bits). Ex: {Fore.YELLOW}python {os.path.basename(__file__)} binario 2001:db8::1{Style.RESET_ALL}"
    )
    parser_binario.add_argument("endereco", type=str, help="Endereço IPv6 para converter.")

    parser_inteiro = subparsers.add_parser(
        "inteiro",
        help=f"Converte um endereço IPv6 para sua representação de número inteiro. Ex: {Fore.YELLOW}python {os.path.basename(__file__)} inteiro ::1{Style.RESET_ALL}"
    )
    parser_inteiro.add_argument("endereco", type=str, help="Endereço IPv6 para converter.")

    parser_subnet = subparsers.add_parser(
        "subnetar",
        help=f"Divide uma rede IPv6 em sub-redes menores com um novo prefixo. Ex: {Fore.YELLOW}python {os.path.basename(__file__)} subnetar 2001:db8::/48 64{Style.RESET_ALL}"
    )
    parser_subnet.add_argument("rede", type=str, help="Rede IPv6 original a ser dividida (ex: 2001:db8::/48).")
    parser_subnet.add_argument("novo_prefixo", type=int, help="Novo comprimento do prefixo para as sub-redes (ex: 64).")

    parser_supernet = subparsers.add_parser(
        "supernetar",
        help=f"Combina múltiplas redes IPv6 contíguas em uma super-rede. Ex: {Fore.YELLOW}python {os.path.basename(__file__)} supernetar '2001:db8:0::/64' '2001:db8:1::/64'{Style.RESET_ALL}\n"
             f"  (Para múltiplas redes, use aspas em cada uma se contiver espaços ou caracteres especiais.\n"
             f"   As redes devem ser contíguas para combinar em uma única super-rede.)"
    )
    parser_supernet.add_argument("redes", type=str, nargs='+', help="Lista de redes IPv6 a serem combinadas (ex: 2001:db8:1::/64 2001:db8:2::/64).")

    # --- Comandos de Network Diagnostics ---
    parser_ping_so = subparsers.add_parser(
        "ping_so", 
        help=f"Realiza um ping (ICMPv6) usando o comando do sistema operacional. Ex: {Fore.YELLOW}python {os.path.basename(__file__)} ping_so ipv6.google.com{Style.RESET_ALL}"
    )
    parser_ping_so.add_argument("destino", type=str, help="Endereço IPv6 ou hostname para o ping.")


    parser_scapy_ping = subparsers.add_parser(
        "scapy_ping", 
        help=f"Envia pacotes ICMPv6 Echo Request com Scapy. Requer privilégios de admin/root. Ex: {Fore.YELLOW}sudo python {os.path.basename(__file__)} scapy_ping 2001:4860:4860::8888{Style.RESET_ALL}"
    )
    parser_scapy_ping.add_argument("destino", type=str, help="Endereço IPv6 ou hostname para ping.")
    parser_scapy_ping.add_argument("--count", "-c", type=int, default=4, help="Número de pacotes a enviar.")

    parser_scapy_capture = subparsers.add_parser(
        "scapy_capture", 
        help=f"Captura pacotes de rede com Scapy. Requer privilégios de admin/root. Ex: {Fore.YELLOW}sudo python {os.path.basename(__file__)} scapy_capture --iface 'Wi-Fi' -c 5{Style.RESET_ALL}"
    )
    parser_scapy_capture.add_argument("--iface", "-i", type=str, default=None, help="Interface de rede para capturar (ex: 'Ethernet', 'Wi-Fi', 'eth0'). Se omitido, Scapy tentará auto-detectar.")
    parser_scapy_capture.add_argument("--count", "-c", type=int, default=1, help="Número de pacotes a capturar.")


    parser_dns = subparsers.add_parser(
        "dns", 
        help=f"Consulta registros AAAA (IPv6) e A (IPv4) para um hostname. Ex: {Fore.YELLOW}python {os.path.basename(__file__)} dns google.com{Style.RESET_ALL}"
    )
    parser_dns.add_argument("hostname", type=str, help="Hostname para consultar.")

    args = parser.parse_args()

    if args.command:
        clear_screen()
    else: # Se nenhum comando for especificado, mostrar ajuda e sair
        parser.print_help()
        sys.exit(0) # Saída bem-sucedida para o --help

    # Chamada das funções baseadas nos argumentos
    # As funções agora são importadas dos seus respectivos módulos
    if args.command == "validar":
        # validar_ipv6 retorna True/False e a mensagem
        is_valid, message = validar_ipv6(args.endereco)
        print(message)
        if not is_valid: sys.exit(1) # Sai com erro se a validação falhar
    elif args.command == "incrementar":
        print(incrementar_ipv6(args.endereco))
    elif args.command == "decrementar":
        print(decrementar_ipv6(args.endereco))
    elif args.command == "pertence":
        print(verificar_pertencimento_subrede(args.endereco_ip, args.rede))
    elif args.command == "info":
        print(informacoes_subrede_ipv6(args.network))
    elif args.command == "comprimir":
        print(comprimir_ipv6(args.endereco))
    elif args.command == "expandir":
        print(expandir_ipv6(args.endereco))
    elif args.command == "binario":
        print(converter_para_binario(args.endereco))
    elif args.command == "inteiro":
        print(converter_para_inteiro(args.endereco))
    elif args.command == "subnetar":
        print(dividir_subrede_ipv6(args.rede, args.novo_prefixo))
    elif args.command == "supernetar":
        print(combinar_superrede_ipv6(args.redes))
    elif args.command == "ping_so":
        print(realizar_ping_so(args.destino))
    elif args.command == "scapy_ping":
        # enviar_ping_scapy pode não retornar nada ou uma mensagem de erro, ele imprime direto o resultado do ping
        # A função em si já imprime, então não precisamos de print(enviar_ping_scapy(...))
        enviar_ping_scapy(None, args.destino, args.count)
    elif args.command == "scapy_capture":
        # capturar_pacotes_scapy também imprime o resultado da captura
        print(capturar_pacotes_scapy(args.iface, args.count))
    elif args.command == "dns":
        print(consultar_dns_ipv6(args.hostname))