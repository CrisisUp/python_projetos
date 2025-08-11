import ipaddress
import os
import time
import subprocess
import platform
import socket
import argparse
from colorama import Fore, Style, init

# Importar Scapy (AGORA PRECISAMOS DELE)
try:
    from scapy.all import * # Importa todas as funcionalidades do Scapy
except ImportError:
    print(f"{Fore.RED}Erro: A biblioteca Scapy não está instalada ou suas dependências de sistema estão faltando.")
    print(f"{Fore.RED}Por favor, execute 'uv pip install scapy' e instale Npcap (Windows) ou libpcap-dev (Linux).{Style.RESET_ALL}")
    exit(1) # Sai do programa se Scapy não puder ser importado

# Inicializa Colorama para que as cores funcionem em diferentes terminais
init(autoreset=True)

# --- Funções Auxiliares ---

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# --- Funções de Operação IPv6 (anteriores, mantidas) ---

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
    if not validar_ipv6(endereco_str):
        return
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        proximo_ipv6 = ipv6_obj + 1
        print(f"{Fore.GREEN}O próximo endereço IPv6 após '{endereco_str}' é: {proximo_ipv6} ✅{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Erro ao incrementar: {e} ❌{Style.RESET_ALL}")

def decrementar_ipv6(endereco_str):
    """Decrementa um endereço IPv6 em 1."""
    if not validar_ipv6(endereco_str):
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
        print(f"{Fore.RED}Erro: Endereço IP ou formato de rede inválido. ❌{Style.RESET_ALL}")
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
    if not validar_ipv6(endereco_str):
        return
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        print(f"{Fore.GREEN}Endereço '{endereco_str}' comprimido: {ipv6_obj.compressed} ✅{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Erro ao comprimir: {e} ❌{Style.RESET_ALL}")

def expandir_ipv6(endereco_str):
    """Expande um endereço IPv6 para sua forma completa."""
    if not validar_ipv6(endereco_str):
        return
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        print(f"{Fore.GREEN}Endereço '{endereco_str}' expandido: {ipv6_obj.exploded} ✅{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Erro ao expandir: {e} ❌{Style.RESET_ALL}")

def converter_para_binario(endereco_str):
    """Converte um endereço IPv6 para sua representação binária completa."""
    if not validar_ipv6(endereco_str):
        return
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        binario = bin(int(ipv6_obj))[2:].zfill(128)
        print(f"{Fore.GREEN}Endereço '{endereco_str}' em binário (128 bits):{Style.RESET_ALL}\n{binario}")
    except Exception as e:
        print(f"{Fore.RED}Erro ao converter para binário: {e} ❌{Style.RESET_ALL}")

def converter_para_inteiro(endereco_str):
    """Converte um endereço IPv6 para sua representação de número inteiro."""
    if not validar_ipv6(endereco_str):
        return
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        inteiro = int(ipv6_obj)
        print(f"{Fore.GREEN}Endereço '{endereco_str}' como número inteiro: {inteiro} ✅{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Erro ao converter para inteiro: {e} ❌{Style.RESET_ALL}")

def dividir_subrede_ipv6(rede_str, novo_prefixo):
    """Divide uma rede IPv6 maior em sub-redes menores."""
    try:
        rede_original = ipaddress.IPv6Network(rede_str, strict=False)
        novo_prefixo = int(novo_prefixo)
        if not (rede_original.prefixlen < novo_prefixo <= 128):
            print(f"{Fore.RED}Erro: O novo prefixo ({novo_prefixo}) deve ser maior que o prefixo da rede original ({rede_original.prefixlen}) e menor ou igual a 128. ❌{Style.RESET_ALL}")
            return
        print(f"\n{Fore.CYAN}Dividindo a sub-rede '{rede_str}' em sub-redes com prefixo /{novo_prefixo}...{Style.RESET_ALL}")
        subredes = list(rede_original.subnets(new_prefix=novo_prefixo))
        if not subredes:
             print(f"{Fore.YELLOW}Nenhuma sub-rede gerada com o prefixo especificado. Verifique os valores. ℹ️{Style.RESET_ALL}")
             return
        print(f"{Fore.GREEN}Sub-redes geradas: ✅{Style.RESET_ALL}")
        for i, sub in enumerate(subredes):
            print(f"  {i+1}. {sub}")
        print(f"{Fore.GREEN}Total de {len(subredes)} sub-redes geradas.{Style.RESET_ALL}")
    except ipaddress.AddressValueError:
        print(f"{Fore.RED}Erro: Formato de rede IPv6 inválido ou prefixo inválido. ❌{Style.RESET_ALL}")
    except ValueError:
        print(f"{Fore.RED}Erro: O novo prefixo deve ser um número inteiro válido. ❌{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Ocorreu um erro inesperado ao dividir a sub-rede: {e} ❌{Style.RESET_ALL}")

def combinar_superrede_ipv6(redes_str):
    """Combina múltiplas redes IPv6 em uma super-rede (se forem contíguas)."""
    try:
        redes_ipv6 = []
        for r_str in redes_str:
            redes_ipv6.append(ipaddress.IPv6Network(r_str, strict=False))
        if not redes_ipv6:
            print(f"{Fore.YELLOW}Nenhuma rede válida fornecida para combinar. ℹ️{Style.RESET_ALL}")
            return
        print(f"\n{Fore.CYAN}Tentando combinar as redes fornecidas em uma super-rede...{Style.RESET_ALL}")
        superredes = list(ipaddress.collapse_addresses(redes_ipv6))
        if not superredes:
            print(f"{Fore.YELLOW}Não foi possível combinar as redes em uma super-rede contígua. ⚠️{Style.RESET_ALL}")
        else:
            print(f"{Fore.GREEN}Super-redes combinadas: ✅{Style.RESET_ALL}")
            for super in superredes:
                print(f"  {super}")
            if len(superredes) == 1:
                print(f"{Fore.GREEN}As redes foram combinadas em uma única super-rede.{Style.RESET_ALL}")
            else:
                print(f"{Fore.YELLOW}As redes foram combinadas em múltiplas super-redes (não totalmente contíguas).{Style.RESET_ALL}")
    except ipaddress.AddressValueError as e:
        print(f"{Fore.RED}Erro: Uma das redes IPv6 fornecidas é inválida: {e} ❌{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Ocorreu um erro inesperado ao combinar as super-redes: {e} ❌{Style.RESET_ALL}")

# --- Funções Scapy ---

def enviar_ping_scapy(origem, destino, count):
    """Envia pacotes ICMPv6 Echo Request com Scapy."""
    # --- NOVO: Força o reset do socket Scapy antes de cada operação ---
    conf.L3socket = None # Garante que Scapy crie um novo socket na próxima operação
    # (Removemos a tentativa de close() direta, pois gerou o erro 'self' na sua versão)

    try:
        # ... (Restante do código da função enviar_ping_scapy permanece o mesmo) ...

        # Tenta resolver o destino para um IP se for hostname
        try:
            destino_ip = socket.getaddrinfo(destino, None, socket.AF_INET6)[0][4][0]
        except socket.gaierror:
            print(f"{Fore.RED}Erro: Hostname ou endereço de destino '{destino}' inválido ou não resolvível. ❌{Style.RESET_ALL}")
            return

        print(f"\n{Fore.CYAN}Enviando {count} pacotes ICMPv6 Echo Request para {destino_ip} (via Scapy)...{Style.RESET_ALL}")

        ans = [] # Lista para armazenar respostas
        unans = [] # Lista para armazenar pacotes não respondidos

        for i in range(count):
            pkt = IPv6(dst=destino_ip) / ICMPv6EchoRequest(id=os.getpid() & 0xFFFF, seq=i)

            response = sr1(pkt, timeout=1, verbose=0)

            if response:
                ans.append((pkt, response))
                rtt_ms = int((response.time - pkt.sent_time) * 1000) if hasattr(pkt, 'sent_time') else 'N/A'
                print(f"  Resposta de {response.src}: icmp_seq={i} time={rtt_ms}ms ✅")
            else:
                unans.append(pkt)
                print(f"  Pacote {i+1} para {destino_ip}: Tempo limite esgotado. ❌")
            time.sleep(0.1) # Pequena pausa entre pings para não sobrecarregar

        sent_count = count
        received_count = len(ans)
        lost_count = sent_count - received_count

        print(f"\n{Fore.CYAN}--- Resumo do Ping Scapy para {destino_ip} ---{Style.RESET_ALL}")
        print(f"  Pacotes enviados: {sent_count}")
        print(f"  Pacotes recebidos: {received_count}")
        print(f"  Pacotes perdidos: {lost_count}")

        if received_count > 0:
            print(f"{Fore.GREEN}Ping Scapy concluído com sucesso! ✅{Style.RESET_ALL}")
        else:
            print(f"{Fore.RED}Ping Scapy falhou: Nenhum pacote recebido. ❌{Style.RESET_ALL}")

    except PermissionError:
        print(f"{Fore.RED}Erro de Permissão: Scapy precisa de privilégios de administrador/root para enviar pacotes. Tente executar como administrador. ❌{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Ocorreu um erro inesperado ao enviar ping com Scapy: {e} {type(e).__name__} ❌{Style.RESET_ALL}")
        if "No such device" in str(e):
             print(f"{Fore.YELLOW}Verifique se a interface de rede está ativa ou se o destino é alcançável. ⚠️{Style.RESET_ALL}")
        elif "No route to host" in str(e):
            print(f"{Fore.YELLOW}Não há rota para o host de destino. Verifique sua tabela de roteamento. ⚠️{Style.RESET_ALL}")
        elif "WinPcap is not installed" in str(e) or "Npcap is not installed" in str(e):
            print(f"{Fore.RED}Scapy no Windows requer Npcap/WinPcap. Por favor, instale Npcap com o modo de compatibilidade WinPcap. ❌{Style.RESET_ALL}")

def capturar_pacotes_scapy(interface=None, count=1):
    """Captura um número 'count' de pacotes em uma interface específica."""
    print(f"\n{Fore.CYAN}Iniciando captura de {count} pacote(s) na interface '{interface if interface else 'padrão'}'...{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}Pode ser necessário privilégios de administrador/root para a captura. ⚠️{Style.RESET_ALL}")
    
    try:
        # A função sniff retorna uma lista de pacotes
        # filter: opcional, string de filtro no formato pcap (ex: "icmp6")
        # count: número de pacotes a capturar
        # timeout: tempo máximo para esperar por pacotes
        
        pacotes = sniff(iface=interface, count=count, timeout=10, verbose=0) # timeout de 10 segundos
        
        if pacotes:
            print(f"\n{Fore.GREEN}Captura concluída. {len(pacotes)} pacote(s) capturado(s): ✅{Style.RESET_ALL}")
            for i, pkt in enumerate(pacotes):
                print(f"\n--- Pacote {i+1} ---")
                pkt.show() # Exibe as camadas do pacote
                # pkt.summary() # Exibe um resumo de uma linha
                # pkt.sprintf("{IP:%IP.src% -> %IP.dst%}") # Exemplo de formatação específica
                print("-" * 20)
        else:
            print(f"{Fore.YELLOW}Nenhum pacote capturado dentro do tempo limite ou na interface especificada. ℹ️{Style.RESET_ALL}")
    except PermissionError:
        print(f"{Fore.RED}Erro de Permissão: Scapy precisa de privilégios de administrador/root para capturar pacotes. Tente executar como administrador. ❌{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Ocorreu um erro inesperado durante a captura de pacotes: {e} ❌{Style.RESET_ALL}")
        if "No such device" in str(e):
            print(f"{Fore.YELLOW}Verifique o nome da interface de rede. Use 'ipconfig' (Windows) ou 'ifconfig' / 'ip a' (Linux/macOS) para listar.{Style.RESET_ALL}")


def realizar_ping_so(endereco_destino):
    """Realiza um ping (ICMPv6) para um endereço IPv6 usando o comando do SO."""
    
    sistema_operacional = platform.system()
    comando_ping = []

    if sistema_operacional == "Windows":
        comando_ping = ["ping", "-6", endereco_destino]
    elif sistema_operacional in ["Linux", "Darwin"]:
        comando_ping = ["ping6", "-c", "4", endereco_destino]
    else:
        print(f"{Fore.RED}Sistema operacional '{sistema_operacional}' não suportado para ping. ❌{Style.RESET_ALL}")
        return

    print(f"\n{Fore.CYAN}Realizando ping para {endereco_destino} (via SO)...{Style.RESET_ALL}")
    try:
        process = subprocess.Popen(comando_ping, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        stdout, stderr = process.communicate()
        
        print(stdout)
        if stderr:
            print(f"{Fore.RED}Erro no ping: {stderr}{Style.RESET_ALL}")
        elif "tempo limite esgotado" in stdout.lower() or "request timed out" in stdout.lower() or "100% packet loss" in stdout.lower():
            print(f"{Fore.YELLOW}Ping falhou: Host inalcançável ou pacote perdido. ⚠️{Style.RESET_ALL}")
        elif "0% packet loss" in stdout.lower():
            print(f"{Fore.GREEN}Ping bem-sucedido! ✅{Style.RESET_ALL}")
        else:
            print(f"{Fore.CYAN}Ping concluído, verifique a saída acima. ℹ️{Style.RESET_ALL}")

    except FileNotFoundError:
        print(f"{Fore.RED}Comando ping não encontrado. Certifique-se de que o ping está instalado e no PATH do sistema. ❌{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Ocorreu um erro ao executar o ping: {e} ❌{Style.RESET_ALL}")

# --- Lógica de Argumentos de Linha de Comando com argparse ---
if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description=f"{Fore.CYAN}Ferramenta de Manipulação e Diagnóstico IPv6.\n\n{Style.RESET_ALL}"
                    f"Esta ferramenta permite validar, manipular, obter informações e realizar diagnósticos\n"
                    f"básicos com endereços IPv6 diretamente da linha de comando.\n\n"
                    f"Para ajuda com um comando específico, use: python {os.path.basename(__file__)} [comando] --help",
        formatter_class=argparse.RawTextHelpFormatter
    )

    # Subparsers para diferentes comandos
    subparsers = parser.add_subparsers(dest="command", help="Comandos disponíveis")

    # Comando 'validar'
    parser_validate = subparsers.add_parser(
        "validar", 
        help=f"Valida se um endereço IPv6 é válido. Ex: {Fore.YELLOW}python {os.path.basename(__file__)} validar 2001:db8::1{Style.RESET_ALL}"
    )
    parser_validate.add_argument("endereco", type=str, help="Endereço IPv6 para validar.")

    # Comando 'incrementar'
    parser_increment = subparsers.add_parser(
        "incrementar", 
        help=f"Incrementa um endereço IPv6 em 1. Ex: {Fore.YELLOW}python {os.path.basename(__file__)} incrementar fe80::100{Style.RESET_ALL}"
    )
    parser_increment.add_argument("endereco", type=str, help="Endereço IPv6 para incrementar.")

    # Comando 'decrementar'
    parser_decrement = subparsers.add_parser(
        "decrementar", 
        help=f"Decrementa um endereço IPv6 em 1. Ex: {Fore.YELLOW}python {os.path.basename(__file__)} decrementar 2001:db8::ff{Style.RESET_ALL}"
    )
    parser_decrement.add_argument("endereco", type=str, help="Endereço IPv6 para decrementar.")

    # Comando 'pertence' (verificar pertencimento à sub-rede)
    parser_belongs = subparsers.add_parser(
        "pertence", 
        help=f"Verifica se um endereço IPv6 pertence a uma sub-rede. Ex: {Fore.YELLOW}python {os.path.basename(__file__)} pertence 2001:db8::10 2001:db8::/64{Style.RESET_ALL}"
    )
    parser_belongs.add_argument("endereco_ip", type=str, help="Endereço IPv6 a verificar.")
    parser_belongs.add_argument("rede", type=str, help="Sub-rede IPv6 (ex: 2001:db8::/64).")

    # Comando 'info' (informações da sub-rede)
    parser_info = subparsers.add_parser(
        "info", 
        help=f"Exibe informações sobre uma sub-rede IPv6. Ex: {Fore.YELLOW}python {os.path.basename(__file__)} info --network 2001:db8:abcd::/48{Style.RESET_ALL}"
    )
    parser_info.add_argument("--network", "-n", type=str, required=True, 
                              help="Sub-rede IPv6 para obter informações (ex: 2001:db8:abcd::/48).")

    # Comando 'comprimir'
    parser_compress = subparsers.add_parser(
        "comprimir", 
        help=f"Comprime um endereço IPv6 para sua forma mais curta. Ex: {Fore.YELLOW}python {os.path.basename(__file__)} comprimir 2001:0db8:0000:0000:0000:0000:0000:0001{Style.RESET_ALL}"
    )
    parser_compress.add_argument("endereco", type=str, help="Endereço IPv6 para comprimir.")

    # Comando 'expandir'
    parser_expand = subparsers.add_parser(
        "expandir", 
        help=f"Expande um endereço IPv6 para sua forma completa. Ex: {Fore.YELLOW}python {os.path.basename(__file__)} expandir ::1{Style.RESET_ALL}"
    )
    parser_expand.add_argument("endereco", type=str, help="Endereço IPv6 para expandir.")

    # Comando 'binario'
    parser_binario = subparsers.add_parser(
        "binario",
        help=f"Converte um endereço IPv6 para sua representação binária (128 bits). Ex: {Fore.YELLOW}python {os.path.basename(__file__)} binario 2001:db8::1{Style.RESET_ALL}"
    )
    parser_binario.add_argument("endereco", type=str, help="Endereço IPv6 para converter.")

    # Comando 'inteiro'
    parser_inteiro = subparsers.add_parser(
        "inteiro",
        help=f"Converte um endereço IPv6 para sua representação de número inteiro. Ex: {Fore.YELLOW}python {os.path.basename(__file__)} inteiro ::1{Style.RESET_ALL}"
    )
    parser_inteiro.add_argument("endereco", type=str, help="Endereço IPv6 para converter.")

    # Comando 'subnetar' (Subnetting)
    parser_subnet = subparsers.add_parser(
        "subnetar",
        help=f"Divide uma rede IPv6 em sub-redes menores com um novo prefixo. Ex: {Fore.YELLOW}python {os.path.basename(__file__)} subnetar 2001:db8::/48 64{Style.RESET_ALL}"
    )
    parser_subnet.add_argument("rede", type=str, help="Rede IPv6 original a ser dividida (ex: 2001:db8::/48).")
    parser_subnet.add_argument("novo_prefixo", type=int, help="Novo comprimento do prefixo para as sub-redes (ex: 64).")

    # Comando 'supernetar' (Supernetting)
    parser_supernet = subparsers.add_parser(
        "supernetar",
        help=f"Combina múltiplas redes IPv6 contíguas em uma super-rede. Ex: {Fore.YELLOW}python {os.path.basename(__file__)} supernetar '2001:db8:0::/64' '2001:db8:1::/64'{Style.RESET_ALL}\n"
             f"  (Para múltiplas redes, use aspas em cada uma se contiver espaços ou caracteres especiais.\n"
             f"   As redes devem ser contíguas para combinar em uma única super-rede.)"
    )
    parser_supernet.add_argument("redes", type=str, nargs='+', help="Lista de redes IPv6 a serem combinadas (ex: 2001:db8:1::/64 2001:db8:2::/64).")

    # Comando 'ping' (agora ping_so para diferenciar do scapy_ping)
    parser_ping_so = subparsers.add_parser(
        "ping_so", 
        help=f"Realiza um ping (ICMPv6) usando o comando do sistema operacional. Ex: {Fore.YELLOW}python {os.path.basename(__file__)} ping_so ipv6.google.com{Style.RESET_ALL}"
    )
    parser_ping_so.add_argument("destino", type=str, help="Endereço IPv6 ou hostname para o ping.")


    # NOVO COMANDO SCAPY: 'scapy_ping'
    parser_scapy_ping = subparsers.add_parser(
        "scapy_ping", 
        help=f"Envia pacotes ICMPv6 Echo Request com Scapy. Requer privilégios de admin/root. Ex: {Fore.YELLOW}sudo python {os.path.basename(__file__)} scapy_ping 2001:4860:4860::8888{Style.RESET_ALL}"
    )
    parser_scapy_ping.add_argument("destino", type=str, help="Endereço IPv6 ou hostname para ping.")
    parser_scapy_ping.add_argument("--count", "-c", type=int, default=4, help="Número de pacotes a enviar.")

    # NOVO COMANDO SCAPY: 'scapy_capture'
    parser_scapy_capture = subparsers.add_parser(
        "scapy_capture", 
        help=f"Captura pacotes de rede com Scapy. Requer privilégios de admin/root. Ex: {Fore.YELLOW}sudo python {os.path.basename(__file__)} scapy_capture --iface 'Wi-Fi' -c 5{Style.RESET_ALL}"
    )
    parser_scapy_capture.add_argument("--iface", "-i", type=str, default=None, help="Interface de rede para capturar (ex: 'Ethernet', 'Wi-Fi', 'eth0'). Se omitido, Scapy tentará auto-detectar.")
    parser_scapy_capture.add_argument("--count", "-c", type=int, default=1, help="Número de pacotes a capturar.")


    # Comando 'dns'
    parser_dns = subparsers.add_parser(
        "dns", 
        help=f"Consulta registros AAAA (IPv6) e A (IPv4) para um hostname. Ex: {Fore.YELLOW}python {os.path.basename(__file__)} dns google.com{Style.RESET_ALL}"
    )
    parser_dns.add_argument("hostname", type=str, help="Hostname para consultar.")

    # Analisar os argumentos da linha de comando
    args = parser.parse_args()

    # Clear screen apenas se houver um comando válido
    if args.command:
        clear_screen()
    else: # Se nenhum comando for especificado, mostrar ajuda e sair
        parser.print_help()
        exit() 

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
    elif args.command == "binario":
        converter_para_binario(args.endereco)
    elif args.command == "inteiro":
        converter_para_inteiro(args.endereco)
    elif args.command == "subnetar":
        dividir_subrede_ipv6(args.rede, args.novo_prefixo)
    elif args.command == "supernetar":
        # Argumento 'redes' do argparse já vem como lista de strings
        combinar_superrede_ipv6(args.redes)
    elif args.command == "ping_so": # Comand para ping do SO
        realizar_ping_so(args.destino)
    elif args.command == "scapy_ping": # Comando para ping com Scapy
        enviar_ping_scapy(None, args.destino, args.count) # Origem None, Scapy auto-detecta
    elif args.command == "scapy_capture": # Comando para captura com Scapy
        capturar_pacotes_scapy(args.iface, args.count)
    elif args.command == "dns":
        consultar_dns_ipv6(args.hostname)