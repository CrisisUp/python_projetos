import ipaddress

def validar_ipv6(endereco_str):
    """Valida se uma string é um endereço IPv6 válido."""
    try:
        ipaddress.IPv6Address(endereco_str)
        print(f"\n'{endereco_str}' é um endereço IPv6 válido. ✅")
        return True
    except ipaddress.AddressValueError:
        print(f"\nErro: '{endereco_str}' NÃO é um endereço IPv6 válido. ❌")
        return False

def incrementar_ipv6(endereco_str):
    """Incrementa um endereço IPv6 em 1."""
    if not validar_ipv6(endereco_str):
        return

    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        proximo_ipv6 = ipv6_obj + 1
        print(f"\nO próximo endereço IPv6 após '{endereco_str}' é: {proximo_ipv6} ✅")
    except Exception as e:
        print(f"\nErro ao incrementar: {e} ❌")

def decrementar_ipv6(endereco_str):
    """Decrementa um endereço IPv6 em 1."""
    if not validar_ipv6(endereco_str):
        return

    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        anterior_ipv6 = ipv6_obj - 1
        print(f"\nO endereço IPv6 anterior a '{endereco_str}' é: {anterior_ipv6} ✅")
    except Exception as e:
        print(f"\nErro ao decrementar: {e} ❌")

def verificar_pertencimento_subrede(endereco_ip_str, rede_str):
    """Verifica se um endereço IPv6 pertence a uma sub-rede."""
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_ip_str)
        rede_obj = ipaddress.IPv6Network(rede_str, strict=False) # strict=False permite "hosts" na definição da rede
        
        if ipv6_obj in rede_obj:
            print(f"\nO endereço '{endereco_ip_str}' PERTENCE à sub-rede '{rede_str}'. ✅")
        else:
            print(f"\nO endereço '{endereco_ip_str}' NÃO PERTENCE à sub-rede '{rede_str}'. ❌")
    except ipaddress.AddressValueError:
        print(f"\nErro: Certifique-se de que os endereços e a rede estão no formato IPv6 válido. ❌")
    except Exception as e:
        print(f"\nOcorreu um erro inesperado: {e} ❌")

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
        print(f"\nErro: '{rede_str}' não é uma rede IPv6 válida (ex: 2001:db8::/64). ❌")
    except Exception as e:
        print(f"\nOcorreu um erro inesperado: {e} ❌")

def comprimir_ipv6(endereco_str):
    """Comprime um endereço IPv6 para sua forma mais curta."""
    if not validar_ipv6(endereco_str):
        return
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        print(f"\nEndereço '{endereco_str}' comprimido: {ipv6_obj.compressed} ✅")
    except Exception as e:
        print(f"\nErro ao comprimir: {e} ❌")

def expandir_ipv6(endereco_str):
    """Expande um endereço IPv6 para sua forma completa."""
    if not validar_ipv6(endereco_str):
        return
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        print(f"\nEndereço '{endereco_str}' expandido: {ipv6_obj.exploded} ✅")
    except Exception as e:
        print(f"\nErro ao expandir: {e} ❌")

def exibir_menu():
    """Exibe o menu de opções para o usuário."""
    print("\n--- Ferramenta de Manipulação IPv6 ---")
    print("1. Validar Endereço IPv6")
    print("2. Incrementar Endereço IPv6")
    print("3. Decrementar Endereço IPv6")
    print("4. Verificar Pertencimento à Sub-rede")
    print("5. Obter Informações da Sub-rede IPv6")
    print("6. Comprimir Endereço IPv6")
    print("7. Expandir Endereço IPv6")
    print("0. Sair")
    print("--------------------------------------")

# --- Loop Principal da Aplicação ---
if __name__ == "__main__":
    while True:
        exibir_menu()
        escolha = input("Escolha uma opção: ")

        if escolha == '1':
            endereco = input("Digite o endereço IPv6 para validar (ex: 2001:db8::1): ")
            validar_ipv6(endereco)
        elif escolha == '2':
            endereco = input("Digite o endereço IPv6 para incrementar (ex: 2001:db8::A): ")
            incrementar_ipv6(endereco)
        elif escolha == '3':
            endereco = input("Digite o endereço IPv6 para decrementar (ex: 2001:db8::10): ")
            decrementar_ipv6(endereco)
        elif escolha == '4':
            endereco_ip = input("Digite o endereço IPv6 (ex: 2001:db8::1): ")
            rede = input("Digite a sub-rede IPv6 (ex: 2001:db8::/64): ")
            verificar_pertencimento_subrede(endereco_ip, rede)
        elif escolha == '5':
            rede = input("Digite a sub-rede IPv6 para obter informações (ex: 2001:db8:abcd::/48): ")
            informacoes_subrede_ipv6(rede)
        elif escolha == '6':
            endereco = input("Digite o endereço IPv6 para comprimir (ex: 2001:0db8:0000:0000:0000:0000:0000:0001 ou 2001:db8::1): ")
            comprimir_ipv6(endereco)
        elif escolha == '7':
            endereco = input("Digite o endereço IPv6 para expandir (ex: ::1 ou 2001:db8::1): ")
            expandir_ipv6(endereco)
        elif escolha == '0':
            print("Saindo da ferramenta IPv6. Até mais! 👋")
            break
        else:
            print("\nOpção inválida. Por favor, tente novamente. 🤔")

        input("\nPressione Enter para continuar...") # Pausa para o usuário ler a saída