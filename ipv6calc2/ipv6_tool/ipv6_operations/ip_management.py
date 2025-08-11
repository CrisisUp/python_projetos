import ipaddress
from ipv6_tool.utils.helpers import print_success, print_error, print_warning, print_info

def validar_ipv6(endereco_str):
    """Valida se uma string é um endereço IPv6 válido."""
    try:
        ipaddress.IPv6Address(endereco_str)
        print_success(f"'{endereco_str}' é um endereço IPv6 válido. ✅")
        return True
    except ipaddress.AddressValueError:
        print_error(f"Erro: '{endereco_str}' NÃO é um endereço IPv6 válido. ❌")
        return False

def incrementar_ipv6(endereco_str):
    """Incrementa um endereço IPv6 em 1."""
    if not validar_ipv6(endereco_str):
        return
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        proximo_ipv6 = ipv6_obj + 1
        print_success(f"O próximo endereço IPv6 após '{endereco_str}' é: {proximo_ipv6} ✅")
    except Exception as e:
        print_error(f"Erro ao incrementar: {e} ❌")

def decrementar_ipv6(endereco_str):
    """Decrementa um endereço IPv6 em 1."""
    if not validar_ipv6(endereco_str):
        return
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        anterior_ipv6 = ipv6_obj - 1
        print_success(f"O endereço IPv6 anterior a '{endereco_str}' é: {anterior_ipv6} ✅")
    except Exception as e:
        print_error(f"Erro ao decrementar: {e} ❌")

def verificar_pertencimento_subrede(endereco_ip_str, rede_str):
    """Verifica se um endereço IPv6 pertence a uma sub-rede."""
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_ip_str)
        rede_obj = ipaddress.IPv6Network(rede_str, strict=False)
        if ipv6_obj in rede_obj:
            print_success(f"O endereço '{endereco_ip_str}' PERTENCE à sub-rede '{rede_str}'. ✅")
        else:
            print_warning(f"O endereço '{endereco_ip_str}' NÃO PERTENCE à sub-rede '{rede_str}'. ❌")
    except ipaddress.AddressValueError:
        print_error(f"Erro: Endereço IP ou formato de rede inválido. ❌")
    except Exception as e:
        print_error(f"Ocorreu um erro inesperado: {e} ❌")

def informacoes_subrede_ipv6(rede_str):
    """Exibe informações sobre uma sub-rede IPv6."""
    try:
        rede_obj = ipaddress.IPv6Network(rede_str, strict=False)
        print_info("\n--- Informações da Sub-rede IPv6 ---")
        print_success(f"  Endereço de Rede: {rede_obj.network_address} ✅")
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
        print("-----------------------------------\n")
    except ipaddress.AddressValueError:
        print_error(f"Erro: '{rede_str}' não é uma rede IPv6 válida (ex: 2001:db8::/64). ❌")
    except Exception as e:
        print_error(f"Ocorreu um erro inesperado: {e} ❌")

def comprimir_ipv6(endereco_str):
    """Comprime um endereço IPv6 para sua forma mais curta."""
    if not validar_ipv6(endereco_str):
        return
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        print_success(f"Endereço '{endereco_str}' comprimido: {ipv6_obj.compressed} ✅")
        return ipv6_obj.compressed
    except Exception as e:
        print_error(f"Erro ao comprimir: {e} ❌")

def expandir_ipv6(endereco_str):
    """Expande um endereço IPv6 para sua forma completa."""
    if not validar_ipv6(endereco_str):
        return
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        print_success(f"Endereço '{endereco_str}' expandido: {ipv6_obj.exploded} ✅")
    except Exception as e:
        print_error(f"Erro ao expandir: {e} ❌")

def converter_para_binario(endereco_str):
    """Converte um endereço IPv6 para sua representação binária completa."""
    if not validar_ipv6(endereco_str):
        return
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        binario = bin(int(ipv6_obj))[2:].zfill(128)
        print_success(f"Endereço '{endereco_str}' em binário (128 bits):\n{binario}")
    except Exception as e:
        print_error(f"Erro ao converter para binário: {e} ❌")

def converter_para_inteiro(endereco_str):
    """Converte um endereço IPv6 para sua representação de número inteiro."""
    if not validar_ipv6(endereco_str):
        return
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        inteiro = int(ipv6_obj)
        print_success(f"Endereço '{endereco_str}' como número inteiro: {inteiro} ✅")
    except Exception as e:
        print_error(f"Erro ao converter para inteiro: {e} ❌")

def dividir_subrede_ipv6(rede_str, novo_prefixo):
    """Divide uma rede IPv6 maior em sub-redes menores."""
    try:
        rede_original = ipaddress.IPv6Network(rede_str, strict=False)
        novo_prefixo = int(novo_prefixo)
        if not (rede_original.prefixlen < novo_prefixo <= 128):
            print_error(f"Erro: O novo prefixo ({novo_prefixo}) deve ser maior que o prefixo da rede original ({rede_original.prefixlen}) e menor ou igual a 128. ❌")
            return
        print_info(f"\nDividindo a sub-rede '{rede_str}' em sub-redes com prefixo /{novo_prefixo}...")
        subredes = list(rede_original.subnets(new_prefix=novo_prefixo))
        if not subredes:
            print_warning(f"Nenhuma sub-rede gerada com o prefixo especificado. Verifique os valores. ℹ️")
            return
        print_success("Sub-redes geradas: ✅")
        for i, sub in enumerate(subredes):
            print(f"  {i+1}. {sub}")
        print_success(f"Total de {len(subredes)} sub-redes geradas.")
    except ipaddress.AddressValueError:
        print_error(f"Erro: Formato de rede IPv6 inválido ou prefixo inválido. ❌")
    except ValueError:
        print_error(f"Erro: O novo prefixo deve ser um número inteiro válido. ❌")
    except Exception as e:
        print_error(f"Ocorreu um erro inesperado ao dividir a sub-rede: {e} ❌")

def combinar_superrede_ipv6(redes_str):
    """Combina múltiplas redes IPv6 em uma super-rede (se forem contíguas)."""
    try:
        redes_ipv6 = []
        for r_str in redes_str:
            redes_ipv6.append(ipaddress.IPv6Network(r_str, strict=False))
        if not redes_ipv6:
            print_warning(f"Nenhuma rede válida fornecida para combinar. ℹ️")
            return
        print_info(f"\nTentando combinar as redes fornecidas em uma super-rede...")
        superredes = list(ipaddress.collapse_addresses(redes_ipv6))
        if not superredes:
            print_warning(f"Não foi possível combinar as redes em uma super-rede contígua. ⚠️")
        else:
            print_success("Super-redes combinadas: ✅")
            for super in superredes:
                print(f"  {super}")
            if len(superredes) == 1:
                print_success("As redes foram combinadas em uma única super-rede.")
            else:
                print_warning("As redes foram combinadas em múltiplas super-redes (não totalmente contíguas).")
    except ipaddress.AddressValueError as e:
        print_error(f"Erro: Uma das redes IPv6 fornecidas é inválida: {e} ❌")
    except Exception as e:
        print_error(f"Ocorreu um erro inesperado ao combinar as super-redes: {e} ❌")

def calcular_mascara_inversa(rede_str):
    """
    Calcula a máscara inversa (wildcard mask) para uma sub-rede IPv6.

    Exemplo:
        calcular_mascara_inversa("2001:db8::/64")
    """
    try:
        rede = ipaddress.IPv6Network(rede_str, strict=False)
        prefixo = rede.prefixlen
        wildcard_int = (1 << (128 - prefixo)) - 1  # Bits variáveis com 1s
        wildcard_bin = bin(wildcard_int)[2:].zfill(128)
        
        # Converte para formato IPv6 com grupos de 16 bits
        grupos_hex = [f"{int(wildcard_bin[i:i+16], 2):x}" for i in range(0, 128, 16)]
        wildcard_ipv6 = ":".join(grupos_hex)
        wildcard_ipv6 = ipaddress.IPv6Address(int(wildcard_bin, 2)).compressed

        print_info(f"\n--- Máscara Inversa (Wildcard Mask) ---")
        print_success(f"Rede: {rede_str}")
        print_success(f"Prefixo: /{prefixo}")
        print_success(f"Máscara Inversa (IPv6): {wildcard_ipv6}")
        print_success(f"Máscara Inversa (binário): {wildcard_bin}")
        print("---------------------------------------\n")

        return wildcard_ipv6
    except Exception as e:
        print_error(f"Erro ao calcular máscara inversa: {e} ❌")