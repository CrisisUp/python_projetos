# ipv6_tool/__main__.py
import argparse
import os

# Importa as funções modularizadas
# As importações devem ser relativas ao pacote 'ipv6_tool'
from ipv6_tool.utils.helpers import clear_screen, print_success, print_error, print_warning, print_info
from ipv6_tool.ipv6_operations.ip_management import (
    validar_ipv6, incrementar_ipv6, decrementar_ipv6,
    verificar_pertencimento_subrede, informacoes_subrede_ipv6,
    comprimir_ipv6, expandir_ipv6, converter_para_binario,
    converter_para_inteiro, dividir_subrede_ipv6, combinar_superrede_ipv6
)
from ipv6_tool.network_diagnostics.scapy_functions import enviar_ping_scapy, capturar_pacotes_scapy
from ipv6_tool.network_diagnostics.os_diagnostics import realizar_ping_so
from ipv6_tool.dns_utils.dns_resolver import consultar_dns_ipv6

def main(): # Esta é a função principal que será executada
    parser = argparse.ArgumentParser(
        description=f"{print_info('Ferramenta de Manipulação e Diagnóstico IPv6.')}\n\n"
                            f"Esta ferramenta permite validar, manipular, obter informações e realizar diagnósticos\n"
                            f"básicos com endereços IPv6 diretamente da linha de comando.\n\n"
                            f"Para ajuda com um comando específico, use: python -m ipv6_tool [comando] --help", # Ajuste na ajuda
        formatter_class=argparse.RawTextHelpFormatter
    )

    subparsers = parser.add_subparsers(dest="command", help="Comandos disponíveis")

    # Comando 'wildcard'
    parser_wildcard = subparsers.add_parser(
        "wildcard",
        help=f"Calcula a máscara inversa (wildcard) de uma sub-rede IPv6. Ex: {print_warning(f'python -m ipv6_tool wildcard 2001:db8::/64')}"
    )
    parser_wildcard.add_argument("rede", type=str, help="Sub-rede IPv6 (ex: 2001:db8::/64)")

    # Comando 'validar'
    parser_validate = subparsers.add_parser(
        "validar",
        help=f"Valida se um endereço IPv6 é válido. Ex: {print_warning(f'python -m ipv6_tool validar 2001:db8::1')}"
    )
    parser_validate.add_argument("endereco", type=str, help="Endereço IPv6 para validar.")

    # Comando 'incrementar'
    parser_increment = subparsers.add_parser(
        "incrementar",
        help=f"Incrementa um endereço IPv6 em 1. Ex: {print_warning(f'python -m ipv6_tool incrementar fe80::100')}"
    )
    parser_increment.add_argument("endereco", type=str, help="Endereço IPv6 para incrementar.")

    # Comando 'decrementar'
    parser_decrement = subparsers.add_parser(
        "decrementar",
        help=f"Decrementa um endereço IPv6 em 1. Ex: {print_warning(f'python -m ipv6_tool decrementar 2001:db8::ff')}"
    )
    parser_decrement.add_argument("endereco", type=str, help="Endereço IPv6 para decrementar.")

    # Comando 'pertence' (verificar pertencimento à sub-rede)
    parser_belongs = subparsers.add_parser(
        "pertence",
        help=f"Verifica se um endereço IPv6 pertence a uma sub-rede. Ex: {print_warning(f'python -m ipv6_tool pertence 2001:db8::10 2001:db8::/64')}"
    )
    parser_belongs.add_argument("endereco_ip", type=str, help="Endereço IPv6 a verificar.")
    parser_belongs.add_argument("rede", type=str, help="Sub-rede IPv6 (ex: 2001:db8::/64).")

    # Comando 'info' (informações da sub-rede)
    parser_info = subparsers.add_parser(
        "info",
        help=f"Exibe informações sobre uma sub-rede IPv6. Ex: {print_warning(f'python -m ipv6_tool info --network 2001:db8:abcd::/48')}"
    )
    parser_info.add_argument("--network", "-n", type=str, required=True,
                             help="Sub-rede IPv6 para obter informações (ex: 2001:db8:abcd::/48).")

    # Comando 'comprimir'
    parser_compress = subparsers.add_parser(
        "comprimir",
        help=f"Comprime um endereço IPv6 para sua forma mais curta. Ex: {print_warning(f'python -m ipv6_tool comprimir 2001:0db8:0000:0000:0000:0000:0000:0001')}"
    )
    parser_compress.add_argument("endereco", type=str, help="Endereço IPv6 para comprimir.")

    # Comando 'expandir'
    parser_expand = subparsers.add_parser(
        "expandir",
        help=f"Expande um endereço IPv6 para sua forma completa. Ex: {print_warning(f'python -m ipv6_tool expandir ::1')}"
    )
    parser_expand.add_argument("endereco", type=str, help="Endereço IPv6 para expandir.")

    # Comando 'binario'
    parser_binario = subparsers.add_parser(
        "binario",
        help=f"Converte um endereço IPv6 para sua representação binária (128 bits). Ex: {print_warning(f'python -m ipv6_tool binario 2001:db8::1')}"
    )
    parser_binario.add_argument("endereco", type=str, help="Endereço IPv6 para converter.")

    # Comando 'inteiro'
    parser_inteiro = subparsers.add_parser(
        "inteiro",
        help=f"Converte um endereço IPv6 para sua representação de número inteiro. Ex: {print_warning(f'python -m ipv6_tool inteiro ::1')}"
    )
    parser_inteiro.add_argument("endereco", type=str, help="Endereço IPv6 para converter.")

    # Comando 'subnetar' (Subnetting)
    parser_subnet = subparsers.add_parser(
        "subnetar",
        help=f"Divide uma rede IPv6 em sub-redes menores com um novo prefixo. Ex: {print_warning(f'python -m ipv6_tool subnetar 2001:db8::/48 64')}"
    )
    parser_subnet.add_argument("rede", type=str, help="Rede IPv6 original a ser dividida (ex: 2001:db8::/48).")
    parser_subnet.add_argument("novo_prefixo", type=int, help="Novo comprimento do prefixo para as sub-redes (ex: 64).")

    # Comando 'supernetar' (Supernetting)
    parser_supernet = subparsers.add_parser(
        "supernetar",
        help=f"""Combina múltiplas redes IPv6 contíguas em uma super-rede. Ex: {print_warning('python -m ipv6_tool supernetar "2001:db8:0::/64" "2001:db8:1::/64"')}\n"""
             f"  Para múltiplas redes, use aspas em cada uma se contiver espaços ou caracteres especiais.\n"
             f"  As redes devem ser contíguas para combinar em uma única super-rede."
    )
    parser_supernet.add_argument("redes", type=str, nargs='+', help="Lista de redes IPv6 a serem combinadas (ex: 2001:db8:1::/64 2001:db8:2::/64).")

    # Comando 'ping_so'
    parser_ping_so = subparsers.add_parser(
        "ping_so",
        help=f"Realiza um ping (ICMPv6) usando o comando do sistema operacional. Ex: {print_warning(f'python -m ipv6_tool ping_so ipv6.google.com')}"
    )
    parser_ping_so.add_argument("destino", type=str, help="Endereço IPv6 ou hostname para o ping.")

    # NOVO COMANDO SCAPY: 'scapy_ping' - ESTE ESTAVA FALTANDO COMPLETAMENTE OU INCOMPLETO!
    parser_scapy_ping = subparsers.add_parser(
        "scapy_ping",
        help=f"Envia pacotes ICMPv6 Echo Request com Scapy. Requer privilégios de admin/root. Ex: {print_warning(f'sudo python -m ipv6_tool scapy_ping 2001:4860:4860::8888')}"
    )
    parser_scapy_ping.add_argument("destino", type=str, help="Endereço IPv6 ou hostname para ping.")
    parser_scapy_ping.add_argument("--count", "-c", type=int, default=4, help="Número de pacotes a enviar.")

    # NOVO COMANDO SCAPY: 'scapy_capture' - ESTE TAMBÉM PODE TER ESTADO FALTANDO!
    exemplo = print_warning('sudo python -m ipv6_tool scapy_capture --iface "Wi-Fi" -c 5')
    parser_scapy_capture = subparsers.add_parser(
        "scapy_capture",
        help=f"Captura pacotes de rede com Scapy. Requer privilégios de admin/root. Ex: {exemplo}"
    )
    parser_scapy_capture.add_argument("--iface", "-i", type=str, default=None, help="Interface de rede para capturar (ex: 'Ethernet', 'Wi-Fi', 'eth0'). Se omitido, Scapy tentará auto-detectar.")
    parser_scapy_capture.add_argument("--count", "-c", type=int, default=1, help="Número de pacotes a capturar.")

    # Comando 'dns' - VERIFIQUE SE ESTE ESTÁ LÁ!
    parser_dns = subparsers.add_parser(
        "dns",
        help=f"Consulta registros AAAA (IPv6) e A (IPv4) para um hostname. Ex: {print_warning(f'python -m ipv6_tool dns google.com')}"
    )
    parser_dns.add_argument("hostname", type=str, help="Hostname para consultar.")

    args = parser.parse_args()

    if args.command:
        clear_screen()
    else:
        parser.print_help()
        exit()

    

    # Lógica de despacho dos comandos - TODOS OS 'ELIF' ABAIXO PRECISAM ESTAR COMPLETOS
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
    elif args.command == "binario":
        converter_para_binario(args.endereco)
    elif args.command == "inteiro":
        converter_para_inteiro(args.endereco)
    elif args.command == "subnetar":
        dividir_subrede_ipv6(args.rede, args.novo_prefixo)
    elif args.command == "supernetar":
        combinar_superrede_ipv6(args.redes)
    elif args.command == "ping_so":
        realizar_ping_so(args.destino)
    elif args.command == "scapy_ping":
        enviar_ping_scapy(None, args.destino, args.count)
    elif args.command == "scapy_capture":
        capturar_pacotes_scapy(args.iface, args.count)
    elif args.command == "dns":
        consultar_dns_ipv6(args.hostname)
    elif args.command == "wildcard":
        from ipv6_tool.ipv6_operations.ip_management import calcular_mascara_inversa
        calcular_mascara_inversa(args.rede)

# ESTE BLOCO É FUNDAMENTAL:
if __name__ == "__main__":
    main()