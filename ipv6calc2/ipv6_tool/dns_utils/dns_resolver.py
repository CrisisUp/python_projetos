import socket
from ipv6_tool.utils.helpers import print_success, print_error, print_warning, print_info

def consultar_dns_ipv6(hostname):
    """Consulta registros AAAA (IPv6) e A (IPv4) para um hostname."""
    print_info(f"\nConsultando DNS para '{hostname}'...")
    ipv6_found = False
    ipv4_found = False

    try:
        # Tenta obter registros AAAA (IPv6)
        print_info("  Tentando resolver registros AAAA (IPv6):")
        ipv6_addresses = socket.getaddrinfo(hostname, None, socket.AF_INET6)
        unique_ipv6s = sorted(list(set([addr[4][0] for addr in ipv6_addresses])))
        if unique_ipv6s:
            for ip in unique_ipv6s:
                print_success(f"    IPv6: {ip} ✅")
                ipv6_found = True
        else:
            print_warning("    Nenhum registro AAAA (IPv6) encontrado. ℹ️")
    except socket.gaierror as e:
        print_warning(f"    Não foi possível resolver registros AAAA: {e} ℹ️")
    except Exception as e:
        print_error(f"    Ocorreu um erro inesperado na consulta AAAA: {e} ❌")

    print_info("\n  Tentando resolver registros A (IPv4):")
    try:
        # Tenta obter registros A (IPv4)
        ipv4_addresses = socket.getaddrinfo(hostname, None, socket.AF_INET)
        unique_ipv4s = sorted(list(set([addr[4][0] for addr in ipv4_addresses])))
        if unique_ipv4s:
            for ip in unique_ipv4s:
                print_success(f"    IPv4: {ip} ✅")
                ipv4_found = True
        else:
            print_warning("    Nenhum registro A (IPv4) encontrado. ℹ️")
    except socket.gaierror as e:
        print_warning(f"    Não foi possível resolver registros A: {e} ℹ️")
    except Exception as e:
        print_error(f"    Ocorreu um erro inesperado na consulta A: {e} ❌")

    if not ipv6_found and not ipv4_found:
        print_error(f"\nNão foi possível resolver nenhum endereço para '{hostname}'. ❌")
    else:
        print_success(f"\nConsulta DNS para '{hostname}' concluída. ✅")