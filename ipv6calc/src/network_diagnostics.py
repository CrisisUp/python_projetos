# src/network_diagnostics.py
import os
import subprocess
import platform
import socket
import time
from colorama import Fore, Style # Não precisamos de 'init' aqui

# Importar Scapy (AGORA PRECISAMOS DELE)
try:
    from scapy.all import *  # Importa todas as funcionalidades do Scapy
except ImportError:
    print(f"{Fore.RED}Erro: A biblioteca Scapy não está instalada ou suas dependências de sistema estão faltando.\n"
              f"Por favor, execute 'uv pip install scapy' e instale Npcap (Windows) ou libpcap-dev (Linux).{Style.RESET_ALL}")
    # Nota: Aqui, em um módulo, é melhor informar o erro e encerrar a execução.
    import sys
    sys.exit(1)

def realizar_ping_so(endereco_destino):
    """Realiza um ping (ICMPv6) para um endereço IPv6 usando o comando do SO."""
    output_lines = []
    
    sistema_operacional = platform.system()
    comando_ping = []

    if sistema_operacional == "Windows":
        comando_ping = ["ping", "-6", endereco_destino]
    elif sistema_operacional in ["Linux", "Darwin"]:
        comando_ping = ["ping6", "-c", "4", endereco_destino]
    else:
        return f"{Fore.RED}Sistema operacional '{sistema_operacional}' não suportado para ping. ❌{Style.RESET_ALL}"

    output_lines.append(f"\n{Fore.CYAN}Realizando ping para {endereco_destino} (via SO)...{Style.RESET_ALL}")
    try:
        process = subprocess.Popen(comando_ping, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        stdout, stderr = process.communicate()
        
        output_lines.append(stdout) # Adiciona a saída bruta do ping
        if stderr:
            output_lines.append(f"{Fore.RED}Erro no ping: {stderr}{Style.RESET_ALL}")
        elif "tempo limite esgotado" in stdout.lower() or "request timed out" in stdout.lower() or "100% packet loss" in stdout.lower():
            output_lines.append(f"{Fore.YELLOW}Ping falhou: Host inalcançável ou pacote perdido. ⚠️{Style.RESET_ALL}")
        elif "0% packet loss" in stdout.lower():
            output_lines.append(f"{Fore.GREEN}Ping bem-sucedido! ✅{Style.RESET_ALL}")
        else:
            output_lines.append(f"{Fore.CYAN}Ping concluído, verifique a saída acima. ℹ️{Style.RESET_ALL}")
        
        return "\n".join(output_lines)

    except FileNotFoundError:
        return f"{Fore.RED}Comando ping não encontrado. Certifique-se de que o ping está instalado e no PATH do sistema. ❌{Style.RESET_ALL}"
    except Exception as e:
        return f"{Fore.RED}Ocorreu um erro ao executar o ping: {e} ❌{Style.RESET_ALL}"

def consultar_dns_ipv6(hostname):
    """Consulta registros AAAA (IPv6) e A (IPv4) para um hostname."""
    output_lines = []
    
    output_lines.append(f"\n{Fore.CYAN}Consultando registros DNS para '{hostname}'...{Style.RESET_ALL}")
    try:
        ipv6_found = False
        try:
            ipv6_records = socket.getaddrinfo(hostname, None, socket.AF_INET6)
            if ipv6_records:
                output_lines.append(f"{Fore.GREEN}--- Endereços IPv6 (AAAA Records) --- ✅{Style.RESET_ALL}")
                for record in ipv6_records:
                    output_lines.append(f"  {record[4][0]}")
                ipv6_found = True
        except socket.gaierror:
            pass 

        if not ipv6_found:
             output_lines.append(f"{Fore.YELLOW}Nenhum registro IPv6 (AAAA) encontrado. ℹ️{Style.RESET_ALL}")

        ipv4_found = False
        try:
            ipv4_records = socket.getaddrinfo(hostname, None, socket.AF_INET)
            if ipv4_records:
                output_lines.append(f"\n{Fore.CYAN}--- Endereços IPv4 (A Records) --- ℹ️{Style.RESET_ALL}")
                for record in ipv4_records:
                    output_lines.append(f"  {record[4][0]}")
                ipv4_found = True
            else:
                output_lines.append(f"{Fore.YELLOW}Nenhum registro IPv4 (A) encontrado. ℹ️{Style.RESET_ALL}")
        except socket.gaierror:
            pass 
        
        if not ipv4_found and not ipv6_found:
             output_lines.append(f"{Fore.RED}Nenhum registro DNS (IPv4 ou IPv6) encontrado para '{hostname}' ou hostname inválido. ❌{Style.RESET_ALL}")
        elif ipv4_found or ipv6_found:
             output_lines.append(f"{Fore.GREEN}Consulta DNS concluída. ✅{Style.RESET_ALL}")
        
        return "\n".join(output_lines)

    except Exception as e:
        return f"{Fore.RED}Ocorreu um erro ao consultar DNS: {e} ❌{Style.RESET_ALL}"

def enviar_ping_scapy(origem, destino, count):
    """Envia pacotes ICMPv6 Echo Request com Scapy."""
    output_lines = []
    conf.L3socket = None 

    try:
        try:
            destino_ip = socket.getaddrinfo(destino, None, socket.AF_INET6)[0][4][0]
        except socket.gaierror:
            return f"{Fore.RED}Erro: Hostname ou endereço de destino '{destino}' inválido ou não resolvível. ❌{Style.RESET_ALL}"
        
        output_lines.append(f"\n{Fore.CYAN}Enviando {count} pacotes ICMPv6 Echo Request para {destino_ip} (via Scapy)...{Style.RESET_ALL}")
        
        ans = []
        unans = []

        for i in range(count):
            pkt = IPv6(dst=destino_ip) / ICMPv6EchoRequest(id=os.getpid() & 0xFFFF, seq=i)
            response = sr1(pkt, timeout=1, verbose=0)
            
            if response:
                ans.append((pkt, response))
                rtt_ms = int((response.time - pkt.sent_time) * 1000) if hasattr(pkt, 'sent_time') else 'N/A'
                output_lines.append(f"  Resposta de {response.src}: icmp_seq={i} time={rtt_ms}ms ✅")
            else:
                unans.append(pkt)
                output_lines.append(f"  Pacote {i+1} para {destino_ip}: Tempo limite esgotado. ❌")
            time.sleep(0.1)

        sent_count = count
        received_count = len(ans)
        lost_count = sent_count - received_count

        output_lines.append(f"\n{Fore.CYAN}--- Resumo do Ping Scapy para {destino_ip} ---{Style.RESET_ALL}")
        output_lines.append(f"  Pacotes enviados: {sent_count}")
        output_lines.append(f"  Pacotes recebidos: {received_count}")
        output_lines.append(f"  Pacotes perdidos: {lost_count}")

        if received_count > 0:
            output_lines.append(f"{Fore.GREEN}Ping Scapy concluído com sucesso! ✅{Style.RESET_ALL}")
        else:
            output_lines.append(f"{Fore.RED}Ping Scapy falhou: Nenhum pacote recebido. ❌{Style.RESET_ALL}")
        
        return "\n".join(output_lines)

    except PermissionError:
        return f"{Fore.RED}Erro de Permissão: Scapy precisa de privilégios de administrador/root para enviar pacotes. Tente executar como administrador. ❌{Style.RESET_ALL}"
    except Exception as e:
        return f"{Fore.RED}Ocorreu um erro inesperado ao enviar ping com Scapy: {e} {type(e).__name__} ❌{Style.RESET_ALL}"
        # Detailed error messages
        if "No such device" in str(e):
            return f"{Fore.YELLOW}Verifique se a interface de rede está ativa ou se o destino é alcançável. ⚠️{Style.RESET_ALL}"
        elif "No route to host" in str(e):
            return f"{Fore.YELLOW}Não há rota para o host de destino. Verifique sua tabela de roteamento. ⚠️{Style.RESET_ALL}"
        elif "WinPcap is not installed" in str(e) or "Npcap is not installed" in str(e):
            return f"{Fore.RED}Scapy no Windows requer Npcap/WinPcap. Por favor, instale Npcap com o modo de compatibilidade WinPcap. ❌{Style.RESET_ALL}"
        # Fallback for generic errors
        return f"{Fore.RED}Ocorreu um erro inesperado ao enviar ping com Scapy: {e} {type(e).__name__} ❌{Style.RESET_ALL}"


def capturar_pacotes_scapy(interface=None, count=1):
    """Captura um número 'count' de pacotes em uma interface específica."""
    output_lines = []
    conf.L3socket = None
    
    output_lines.append(f"\n{Fore.CYAN}Iniciando captura de {count} pacote(s) na interface '{interface if interface else 'padrão'}'...{Style.RESET_ALL}")
    output_lines.append(f"{Fore.YELLOW}Pode ser necessário privilégios de administrador/root para a captura. ⚠️{Style.RESET_ALL}")
    
    try:
        pacotes = sniff(iface=interface, count=count, timeout=10, verbose=0)
        
        if pacotes:
            output_lines.append(f"\n{Fore.GREEN}Captura concluída. {len(pacotes)} pacote(s) capturado(s): ✅{Style.RESET_ALL}")
            for i, pkt in enumerate(pacotes):
                output_lines.append(f"\n--- Pacote {i+1} ---")
                output_lines.append(pkt.show(dump=True)) # Use dump=True para obter a string
                output_lines.append("-" * 20)
        else:
            output_lines.append(f"{Fore.YELLOW}Nenhum pacote capturado dentro do tempo limite ou na interface especificada. ℹ️{Style.RESET_ALL}")
        
        return "\n".join(output_lines)

    except PermissionError:
        return f"{Fore.RED}Erro de Permissão: Scapy precisa de privilégios de administrador/root para capturar pacotes. Tente executar como administrador. ❌{Style.RESET_ALL}"
    except Exception as e:
        error_msg = f"{Fore.RED}Ocorreu um erro inesperado durante a captura de pacotes: {e} ❌{Style.RESET_ALL}"
        if "No such device" in str(e):
            error_msg += f"\n{Fore.YELLOW}Verifique o nome da interface de rede. Use 'ipconfig' (Windows) ou 'ifconfig' / 'ip a' (Linux/macOS) para listar.{Style.RESET_ALL}"
        return error_msg