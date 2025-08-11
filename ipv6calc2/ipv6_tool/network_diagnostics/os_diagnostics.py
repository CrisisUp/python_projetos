import subprocess
import platform
from ipv6_tool.utils.helpers import print_success, print_error, print_warning, print_info

def realizar_ping_so(endereco_destino):
    """Realiza um ping (ICMPv6) para um endereço IPv6 usando o comando do SO."""

    sistema_operacional = platform.system()
    comando_ping = []

    if sistema_operacional == "Windows":
        comando_ping = ["ping", "-6", endereco_destino]
    elif sistema_operacional in ["Linux", "Darwin"]: # macOS é "Darwin"
        comando_ping = ["ping6", "-c", "4", endereco_destino]
    else:
        print_error(f"Sistema operacional '{sistema_operacional}' não suportado para ping. ❌")
        return

    print_info(f"\nRealizando ping para {endereco_destino} (via SO)...")
    try:
        process = subprocess.Popen(comando_ping, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        stdout, stderr = process.communicate()

        print(stdout)
        if stderr:
            print_error(f"Erro no ping: {stderr}")
        elif "tempo limite esgotado" in stdout.lower() or "request timed out" in stdout.lower() or "100% packet loss" in stdout.lower():
            print_warning("Ping falhou: Host inalcançável ou pacote perdido. ⚠️")
        elif "0% packet loss" in stdout.lower():
            print_success("Ping bem-sucedido! ✅")
        else:
            print_info("Ping concluído, verifique a saída acima. ℹ️")

    except FileNotFoundError:
        print_error("Comando ping não encontrado. Certifique-se de que o ping está instalado e no PATH do sistema. ❌")
    except Exception as e:
        print_error(f"Ocorreu um erro ao executar o ping: {e} ❌")