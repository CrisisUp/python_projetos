import os
import time
import socket
from ipv6_tool.utils.helpers import print_success, print_error, print_warning, print_info

try:
    from scapy.all import *
except ImportError:
    print_error("Erro: A biblioteca Scapy não está instalada ou suas dependências de sistema estão faltando.")
    print_error("Por favor, execute 'uv pip install scapy' e instale Npcap (Windows) ou libpcap-dev (Linux).")
    exit(1)

def enviar_ping_scapy(origem, destino, count):
    """Envia pacotes ICMPv6 Echo Request com Scapy."""
    # Força o reset do socket Scapy antes de cada operação
    conf.L3socket = None

    try:
        # Tenta resolver o destino para um IP se for hostname
        try:
            destino_ip = socket.getaddrinfo(destino, None, socket.AF_INET6)[0][4][0]
        except socket.gaierror:
            print_error(f"Erro: Hostname ou endereço de destino '{destino}' inválido ou não resolvível. ❌")
            return

        print_info(f"\nEnviando {count} pacotes ICMPv6 Echo Request para {destino_ip} (via Scapy)...")

        ans = []
        unans = []

        for i in range(count):
            pkt = IPv6(dst=destino_ip) / ICMPv6EchoRequest(id=os.getpid() & 0xFFFF, seq=i)
            response = sr1(pkt, timeout=1, verbose=0)

            if response:
                ans.append((pkt, response))
                rtt_ms = int((response.time - pkt.sent_time) * 1000) if hasattr(pkt, 'sent_time') else 'N/A'
                print_success(f"  Resposta de {response.src}: icmp_seq={i} time={rtt_ms}ms ✅")
            else:
                unans.append(pkt)
                print_error(f"  Pacote {i+1} para {destino_ip}: Tempo limite esgotado. ❌")
            time.sleep(0.1)

        sent_count = count
        received_count = len(ans)
        lost_count = sent_count - received_count

        print_info(f"\n--- Resumo do Ping Scapy para {destino_ip} ---")
        print(f"  Pacotes enviados: {sent_count}")
        print(f"  Pacotes recebidos: {received_count}")
        print(f"  Pacotes perdidos: {lost_count}")

        if received_count > 0:
            print_success("Ping Scapy concluído com sucesso! ✅")
        else:
            print_error("Ping Scapy falhou: Nenhum pacote recebido. ❌")

    except PermissionError:
        print_error("Erro de Permissão: Scapy precisa de privilégios de administrador/root para enviar pacotes. Tente executar como administrador. ❌")
    except Exception as e:
        print_error(f"Ocorreu um erro inesperado ao enviar ping com Scapy: {e} {type(e).__name__} ❌")
        if "No such device" in str(e):
            print_warning("Verifique se a interface de rede está ativa ou se o destino é alcançável. ⚠️")
        elif "No route to host" in str(e):
            print_warning("Não há rota para o host de destino. Verifique sua tabela de roteamento. ⚠️")
        elif "WinPcap is not installed" in str(e) or "Npcap is not installed" in str(e):
            print_error("Scapy no Windows requer Npcap/WinPcap. Por favor, instale Npcap com o modo de compatibilidade WinPcap. ❌")

def capturar_pacotes_scapy(interface=None, count=1):
    """Captura um número 'count' de pacotes em uma interface específica."""
    print_info(f"\nIniciando captura de {count} pacote(s) na interface '{interface if interface else 'padrão'}'...")
    print_warning(f"Pode ser necessário privilégios de administrador/root para a captura. ⚠️")

    try:
        pacotes = sniff(iface=interface, count=count, timeout=10)

        if pacotes:
            print_success(f"\nCaptura concluída. {len(pacotes)} pacote(s) capturado(s): ✅")
            for i, pkt in enumerate(pacotes):
                print(f"\n--- Pacote {i+1} ---")
                pkt.show()
                print("-" * 20)
        else:
            print_warning(f"Nenhum pacote capturado dentro do tempo limite ou na interface especificada. ℹ️")
    except PermissionError:
        print_error("Erro de Permissão: Scapy precisa de privilégios de administrador/root para capturar pacotes. Tente executar como administrador. ❌")
    except Exception as e:
        print_error(f"Ocorreu um erro inesperado durante a captura de pacotes: {e} ❌")
        if "No such device" in str(e):
            print_warning("Verifique o nome da interface de rede. Use 'ipconfig' (Windows) ou 'ifconfig' / 'ip a' (Linux/macOS) para listar.")