import ipaddress
import os
import subprocess
import platform
import socket
import argparse # Novo módulo para argumentos de linha de comando

# --- Funções Auxiliares (mantidas ou levemente adaptadas) ---

def clear_screen():
    # Detecta o sistema operacional para usar o comando correto
    os.system('cls' if os.name == 'nt' else 'clear')

# --- Funções de Operação IPv6 (adaptadas para receber argumentos) ---

def validar_ipv6(endereco_str):
    """Valida se uma string é um endereço IPv6 válido."""
    try:
        ipaddress.IPv6Address(endereco_str)
        print(f"'{endereco_str}' é um endereço IPv6 válido. ✅")
        return True
    except ipaddress.AddressValueError:
        print(f"Erro: '{endereco_str}' NÃO é um endereço IPv6 válido. ❌")
        return False

def incrementar_ipv6(endereco_str):
    """Incrementa um endereço IPv6 em 1."""
    if not validar_ipv6(endereco_str):
        return

    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        proximo_ipv6 = ipv6_obj + 1
        print(f"O próximo endereço IPv6 após '{endereco_str}' é: {proximo_ipv6} ✅")
    except Exception as e:
        print(f"Erro ao incrementar: {e} ❌")

def decrementar_ipv6(endereco_str):
    """Decrementa um endereço IPv6 em 1."""
    if not validar_ipv6(endereco_str):
        return

    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        anterior_ipv6 = ipv6_obj - 1
        print(f"O endereço IPv6 anterior a '{endereco_str}' é: {anterior_ipv6} ✅")
    except Exception as e:
        print(f"Erro ao decrementar: {e} ❌")

def verificar_pertencimento_subrede(endereco_ip_str, rede_str):
    """Verifica se um endereço IPv6 pertence a uma sub-rede."""
    # Validação de formato ocorre no argparse, mas aqui garantimos que são objetos IP
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_ip_str)
        rede_obj = ipaddress.IPv6Network(rede_str, strict=False)
        
        if ipv6_obj in rede_obj:
            print(f"O endereço '{endereco_ip_str}' PERTENCE à sub-rede '{rede_str}'. ✅")
        else:
            print(f"O endereço '{endereco_ip_str}' NÃO PERTENCE à sub-rede '{rede_str}'. ❌")
    except ipaddress.AddressValueError:
        print(f"Erro: Endereço IP ou formato de rede inválido. ❌")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e} ❌")

def informacoes_subrede_ipv6(rede_str):
    """Exibe informações sobre uma sub-rede IPv6."""
    try:
        rede_obj = ipaddress.IPv6Network(rede_str, strict=False)
        print(f"\n--- Informações da Sub-rede IPv6 ---")
        print(f"  Endereço de Rede: {rede_obj.network_address} ✅")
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
        print(f"Erro: '{rede_str}' não é uma rede IPv6 válida (ex: 2001:db8::/64). ❌")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e} ❌")

def comprimir_ipv6(endereco_str):
    """Comprime um endereço IPv6 para sua forma mais curta."""
    if not validar_ipv6(endereco_str):
        return
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        print(f"Endereço '{endereco_str}' comprimido: {ipv6_obj.compressed} ✅")
    except Exception as e:
        print(f"Erro ao comprimir: {e} ❌")

def expandir_ipv6(endereco_str):
    """Expande um endereço IPv6 para sua forma completa."""
    if not validar_ipv6(endereco_str):
        return
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        print(f"Endereço '{endereco_str}' expandido: {ipv6_obj.exploded} ✅")
    except Exception as e:
        print(f"Erro ao expandir: {e} ❌")

def realizar_ping_ipv6(endereco_destino):
    """Realiza um ping (ICMPv6) para um endereço IPv6."""
    
    # Adicionando validação para garantir que o input é um IP ou hostname
    # Não validamos como IPv6Address aqui, pois pode ser um hostname
    
    sistema_operacional = platform.system()
    comando_ping = []

    if sistema_operacional == "Windows":
        comando_ping = ["ping", "-6", endereco_destino]
    elif sistema_operacional in ["Linux", "Darwin"]:
        comando_ping = ["ping6", "-c", "4", endereco_destino]
    else:
        print(f"Sistema operacional '{sistema_operacional}' não suportado para ping. ❌")
        return

    print(f"Realizando ping para {endereco_destino}...")
    try:
        resultado = subprocess.run(comando_ping, capture_output=True, text=True, check=False)
        print(resultado.stdout)
        if resultado.stderr:
            print(f"Erro no ping: {resultado.stderr}")
    except FileNotFoundError:
        print("Comando ping não encontrado. Certifique-se de que o ping está instalado e no PATH do sistema. ❌")
    except Exception as e:
        print(f"Ocorreu um erro ao executar o ping: {e} ❌")

def consultar_dns_ipv6(hostname):
    """Consulta registros AAAA (IPv6) e A (IPv4) para um hostname."""
    
    print(f"Consultando registros DNS para '{hostname}'...")
    try:
        ipv6_found = False
        try:
            ipv6_records = socket.getaddrinfo(hostname, None, socket.AF_INET6)
            if ipv6_records:
                print("--- Endereços IPv6 (AAAA Records) --- ✅")
                for record in ipv6_records:
                    print(f"  {record[4][0]}")
                ipv6_found = True
        except socket.gaierror:
            pass # Nenhuma entrada AAAA, isso não é um erro para o hostname

        if not ipv6_found:
             print("Nenhum registro IPv6 (AAAA) encontrado. ℹ️")

        ipv4_found = False
        try:
            ipv4_records = socket.getaddrinfo(hostname, None, socket.AF_INET)
            if ipv4_records:
                print("\n--- Endereços IPv4 (A Records) --- ℹ️")
                for record in ipv4_records:
                    print(f"  {record[4][0]}")
                ipv4_found = True
        except socket.gaierror:
            pass # Nenhuma entrada A, isso não é um erro para o hostname
        
        if not ipv4_found and not ipv6_found:
             print(f"Nenhum registro DNS (IPv4 ou IPv6) encontrado para '{hostname}' ou hostname inválido. ❌")

    except Exception as e:
        print(f"Ocorreu um erro ao consultar DNS: {e} ❌")

# --- Lógica de Argumentos de Linha de Comando com argparse ---
if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Ferramenta de Manipulação e Diagnóstico IPv6.",
        formatter_class=argparse.RawTextHelpFormatter # Preserva quebras de linha na descrição
    )

    # Subparsers para diferentes comandos (validar, incrementar, ping, etc.)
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
    if args.command:
        clear_screen()

    # Chamar a função apropriada baseada no comando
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
        # Se nenhum comando específico for dado, mostrar ajuda
        parser.print_help()