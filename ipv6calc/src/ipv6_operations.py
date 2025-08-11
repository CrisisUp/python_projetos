# src/ipv6_operations.py
import ipaddress
from colorama import Fore, Style # Removi 'init' daqui, pois ele deve estar apenas no ponto de entrada principal

# Removido init(autoreset=True) daqui, pois ele deve estar apenas no cli_parser.py


def validar_ipv6(endereco_str):
    """Valida se uma string é um endereço IPv6 válido."""
    try:
        ipaddress.IPv6Address(endereco_str)
        return True, f"{Fore.GREEN}'{endereco_str}' é um endereço IPv6 válido. ✅{Style.RESET_ALL}"
    except ipaddress.AddressValueError:
        return False, f"{Fore.RED}Erro: '{endereco_str}' NÃO é um endereço IPv6 válido. ❌{Style.RESET_ALL}"

def incrementar_ipv6(endereco_str):
    """Incrementa um endereço IPv6 em 1."""
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        proximo_ipv6 = ipv6_obj + 1
        return f"{Fore.GREEN}O próximo endereço IPv6 após '{endereco_str}' é: {proximo_ipv6} ✅{Style.RESET_ALL}"
    except Exception as e:
        return f"{Fore.RED}Erro ao incrementar: {e} ❌{Style.RESET_ALL}"

def decrementar_ipv6(endereco_str):
    """Decrementa um endereço IPv6 em 1."""
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        anterior_ipv6 = ipv6_obj - 1
        return f"{Fore.GREEN}O endereço IPv6 anterior a '{endereco_str}' é: {anterior_ipv6} ✅{Style.RESET_ALL}"
    except Exception as e:
        return f"{Fore.RED}Erro ao decrementar: {e} ❌{Style.RESET_ALL}"

def verificar_pertencimento_subrede(endereco_ip_str, rede_str):
    """Verifica se um endereço IPv6 pertence a uma sub-rede."""
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_ip_str)
        rede_obj = ipaddress.IPv6Network(rede_str, strict=False)
        
        if ipv6_obj in rede_obj:
            return f"{Fore.GREEN}O endereço '{endereco_ip_str}' PERTENCE à sub-rede '{rede_str}'. ✅{Style.RESET_ALL}"
        else:
            return f"{Fore.YELLOW}O endereço '{endereco_ip_str}' NÃO PERTENCE à sub-rede '{rede_str}'. ❌{Style.RESET_ALL}"
    except ipaddress.AddressValueError:
        return f"{Fore.RED}Erro: Endereço IP ou formato de rede inválido. ❌{Style.RESET_ALL}"
    except Exception as e:
        return f"{Fore.RED}Ocorreu um erro inesperado: {e} ❌{Style.RESET_ALL}"

def informacoes_subrede_ipv6(rede_str):
    """Exibe informações sobre uma sub-rede IPv6."""
    output_lines = []
    try:
        rede_obj = ipaddress.IPv6Network(rede_str, strict=False)
        output_lines.append(f"\n--- {Fore.CYAN}Informações da Sub-rede IPv6{Style.RESET_ALL} ---")
        output_lines.append(f"  Endereço de Rede: {Fore.GREEN}{rede_obj.network_address} ✅{Style.RESET_ALL}")
        output_lines.append(f"  Prefixo (CIDR): /{rede_obj.prefixlen}")
        output_lines.append(f"  Número de Endereços: {rede_obj.num_addresses}") 

        if rede_obj.num_addresses > 1:
            primeiro = next(rede_obj.hosts())
            ultimo_da_rede = rede_obj[-1]
            output_lines.append(f"  Primeiro Endereço Utilizável: {primeiro}")
            output_lines.append(f"  Último Endereço Utilizável: {ultimo_da_rede}")
        else:
            output_lines.append(f"  Esta sub-rede tem apenas {rede_obj.num_addresses} endereço(s).")
            output_lines.append(f"  Endereços: {rede_obj.network_address}")

        output_lines.append(f"-----------------------------------\n")
        return "\n".join(output_lines)

    except ipaddress.AddressValueError:
        return f"{Fore.RED}Erro: '{rede_str}' não é uma rede IPv6 válida (ex: 2001:db8::/64). ❌{Style.RESET_ALL}"
    except Exception as e:
        return f"{Fore.RED}Ocorreu um erro inesperado: {e} ❌{Style.RESET_ALL}"

def comprimir_ipv6(endereco_str):
    """Comprime um endereço IPv6 para sua forma mais curta."""
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        return f"{Fore.GREEN}Endereço '{endereco_str}' comprimido: {ipv6_obj.compressed} ✅{Style.RESET_ALL}"
    except ipaddress.AddressValueError:
        return f"{Fore.RED}Erro: '{endereco_str}' NÃO é um endereço IPv6 válido. ❌{Style.RESET_ALL}"
    except Exception as e:
        return f"{Fore.RED}Erro ao comprimir: {e} ❌{Style.RESET_ALL}"

def expandir_ipv6(endereco_str):
    """Expande um endereço IPv6 para sua forma completa."""
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        return f"{Fore.GREEN}Endereço '{endereco_str}' expandido: {ipv6_obj.exploded} ✅{Style.RESET_ALL}"
    except ipaddress.AddressValueError:
        return f"{Fore.RED}Erro: '{endereco_str}' NÃO é um endereço IPv6 válido. ❌{Style.RESET_ALL}"
    except Exception as e:
        return f"{Fore.RED}Erro ao expandir: {e} ❌{Style.RESET_ALL}"

def converter_para_binario(endereco_str):
    """Converte um endereço IPv6 para sua representação binária completa."""
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        binario = bin(int(ipv6_obj))[2:].zfill(128)
        return f"{Fore.GREEN}Endereço '{endereco_str}' em binário (128 bits):{Style.RESET_ALL}\n{binario}"
    except ipaddress.AddressValueError:
        return f"{Fore.RED}Erro: '{endereco_str}' NÃO é um endereço IPv6 válido. ❌{Style.RESET_ALL}"
    except Exception as e:
        return f"{Fore.RED}Erro ao converter para binário: {e} ❌{Style.RESET_ALL}"

def converter_para_inteiro(endereco_str):
    """Converte um endereço IPv6 para sua representação de número inteiro."""
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        inteiro = int(ipv6_obj)
        return f"{Fore.GREEN}Endereço '{endereco_str}' como número inteiro: {inteiro} ✅{Style.RESET_ALL}"
    except ipaddress.AddressValueError:
        return f"{Fore.RED}Erro: '{endereco_str}' NÃO é um endereço IPv6 válido. ❌{Style.RESET_ALL}"
    except Exception as e:
        return f"{Fore.RED}Ocorreu um erro inesperado: {e} ❌{Style.RESET_ALL}"

def dividir_subrede_ipv6(rede_str, novo_prefixo):
    """Divide uma rede IPv6 maior em sub-redes menores."""
    output_lines = []
    try:
        rede_original = ipaddress.IPv6Network(rede_str, strict=False)
        novo_prefixo = int(novo_prefixo)

        if not (rede_original.prefixlen < novo_prefixo <= 128):
            return f"{Fore.RED}Erro: O novo prefixo ({novo_prefixo}) deve ser maior que o prefixo da rede original ({rede_original.prefixlen}) e menor ou igual a 128. ❌{Style.RESET_ALL}"

        output_lines.append(f"\n{Fore.CYAN}Dividindo a sub-rede '{rede_str}' em sub-redes com prefixo /{novo_prefixo}...{Style.RESET_ALL}")
        subredes = list(rede_original.subnets(new_prefix=novo_prefixo))
        
        if not subredes:
             output_lines.append(f"{Fore.YELLOW}Nenhuma sub-rede gerada com o prefixo especificado. Verifique os valores. ℹ️{Style.RESET_ALL}")
             return "\n".join(output_lines)

        output_lines.append(f"{Fore.GREEN}Sub-redes geradas: ✅{Style.RESET_ALL}")
        for i, sub in enumerate(subredes):
            output_lines.append(f"  {i+1}. {sub}")
        output_lines.append(f"{Fore.GREEN}Total de {len(subredes)} sub-redes geradas.{Style.RESET_ALL}")
        return "\n".join(output_lines)

    except ipaddress.AddressValueError:
        return f"{Fore.RED}Erro: Formato de rede IPv6 inválido ou prefixo inválido. ❌{Style.RESET_ALL}"
    except ValueError:
        return f"{Fore.RED}Erro: O novo prefixo deve ser um número inteiro válido. ❌{Style.RESET_ALL}"
    except Exception as e:
        return f"{Fore.RED}Ocorreu um erro inesperado ao dividir a sub-rede: {e} ❌{Style.RESET_ALL}"

def combinar_superrede_ipv6(redes_str_list, formatar_saida=True):
    """Combina múltiplas redes IPv6 em uma super-rede (se forem contíguas)."""
    try:
        # Converter e normalizar todas as redes
        redes = []
        for r_str in redes_str_list:
            try:
                net = ipaddress.IPv6Network(r_str, strict=False)
                # Normaliza para o primeiro endereço do bloco
                normalized_net = ipaddress.IPv6Network((net.network_address, net.prefixlen), strict=False)
                redes.append(normalized_net)
            except ipaddress.AddressValueError:
                if formatar_saida:
                    return f"{Fore.RED}Erro: Rede inválida '{r_str}' ❌{Style.RESET_ALL}"
                return None

        if len(redes) < 2:
            if formatar_saida:
                return f"{Fore.YELLOW}Forneça pelo menos 2 redes válidas para combinar. ℹ️{Style.RESET_ALL}"
            return redes

        # Ordenar as redes
        redes.sort()
        
        # Tentar agregar
        superredes = []
        current_supernet = redes[0]
        
        for net in redes[1:]:
            try:
                # Tenta encontrar um supernet comum
                common_prefix = max(
                    ipaddress.get_mixed_type_key(current_supernet)[0] ^ 
                    ipaddress.get_mixed_type_key(net)[0]
                ).bit_length()
                
                if common_prefix < current_supernet.prefixlen:
                    new_prefix = common_prefix
                    supernet = ipaddress.IPv6Network(
                        (current_supernet.network_address, new_prefix), 
                        strict=False
                    )
                    if net.subnet_of(supernet):
                        current_supernet = supernet
                        continue
            
            except (TypeError, ValueError):
                pass
            
            superredes.append(current_supernet)
            current_supernet = net
        
        superredes.append(current_supernet)
        
        # Verificar se houve agregação
        aggregated = len(superredes) < len(redes)
        
        if not formatar_saida:
            return superredes

        output = []
        output.append(f"\n{Fore.CYAN}Tentando combinar {len(redes)} redes IPv6...{Style.RESET_ALL}")
        
        if aggregated:
            output.append(f"{Fore.GREEN}Super-redes combinadas: ✅{Style.RESET_ALL}")
            for net in superredes:
                output.append(f"  {net.compressed}")
            output.append(f"{Fore.GREEN}Total de super-redes: {len(superredes)}{Style.RESET_ALL}")
        else:
            output.append(f"{Fore.YELLOW}Nenhuma agregação possível. Redes originais: ℹ️{Style.RESET_ALL}")
            for net in redes:
                output.append(f"  {net.compressed}")
        
        return "\n".join(output)

    except Exception as e:
        if formatar_saida:
            return f"{Fore.RED}Erro durante agregação: {str(e)} ❌{Style.RESET_ALL}"
        raise e