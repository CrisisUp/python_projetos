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
        print(f"  Número de Endereços: {rede_obj.num_addresses}") # Exibe o número total

        # Para sub-redes IPv6 grandes, listar todos os hosts é inviável.
        # Vamos mostrar apenas o primeiro e o último endereço utilizável.
        if rede_obj.num_addresses > 2: # Verifica se há pelo menos 2 endereços utilizáveis
            # O .hosts() retorna um iterador. Podemos pegar o primeiro e o último.
            # O primeiro utilizável é geralmente o network_address + 1,
            # e o último é o broadcast_address - 1 (no caso de IPv4) ou
            # o último endereço na rede para IPv6.
            # Para IPv6, geralmente o primeiro host é o endereço de rede + 1,
            # e o último é o último endereço da rede.
            
            # Nota: Em IPv6, não há "endereço de broadcast" no sentido IPv4,
            # nem o último endereço é reservado. Todos os endereços na faixa,
            # exceto o de rede (que é o primeiro), podem ser usados por hosts.
            # No entanto, por convenção, o primeiro e o último são os mais relevantes.

            # Pega o primeiro e o último host "real" na sub-rede de forma eficiente
            primeiro_host_utilizavel = rede_obj.network_address + 1
            # O último endereço da rede é o último endereço antes do final do bloco
            ultimo_host_utilizavel = rede_obj.broadcast_address -1 if rede_obj.prefixlen != 128 else rede_obj.network_address # Ajuste para /128 onde o único host é ele mesmo
            
            # Correção para o último host em IPv6 (simplesmente o último endereço no bloco)
            # Para redes /127 ou menores, o último host utilizável é o último endereço -1.
            # Para redes /128, o único host é o próprio endereço de rede.
            # Para redes maiores, o último é o broadcast_address - 1 (onde broadcast_address é o último IP do bloco)
            
            # Melhor forma de obter primeiro e último para IPv6:
            # O primeiro host utilizável é o endereço de rede + 1 (se a rede não for /128 ou maior que 2 hosts)
            # O último host utilizável é o endereço de rede + (num_addresses - 1)
            
            # ipaddress.IPv6Network.hosts() já lida com isso.
            # Vamos iterar de forma limitada para não esgotar a memória
            
            hosts_iter = rede_obj.hosts()
            primeiro = next(hosts_iter) # Pega o primeiro host

            # Se a rede for muito pequena (ex: /127), pode não ter muitos hosts
            if rede_obj.num_addresses > 1:
                # Pega o último host de forma robusta
                ultimo_da_rede = rede_obj[-1] # Obtém o último endereço do bloco
                print(f"  Primeiro Endereço Utilizável: {primeiro}")
                print(f"  Último Endereço Utilizável: {ultimo_da_rede}")
            else:
                print(f"  Esta rede tem poucos endereços para exibir uma faixa de hosts.")
            
        else:
            print(f"  Esta sub-rede tem apenas {rede_obj.num_addresses} endereço(s).")
            print(f"  Endereços: {rede_obj.network_address}") # Para /128, mostra o próprio IP

        print(f"-----------------------------------\n")

    except ipaddress.AddressValueError:
        print(f"\nErro: '{rede_str}' não é uma rede IPv6 válida (ex: 2001:db8::/64). ❌")
    except Exception as e:
        print(f"\nOcorreu um erro inesperado: {e} ❌")

def exibir_menu():
    """Exibe o menu de opções para o usuário."""
    print("\n--- Ferramenta de Manipulação IPv6 ---")
    print("1. Validar Endereço IPv6")
    print("2. Incrementar Endereço IPv6")
    print("3. Decrementar Endereço IPv6")
    print("4. Verificar Pertencimento à Sub-rede")
    print("5. Obter Informações da Sub-rede IPv6")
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
        elif escolha == '0':
            print("Saindo da ferramenta IPv6. Até mais! 👋")
            break
        else:
            print("\nOpção inválida. Por favor, tente novamente. 🤔")

        input("\nPressione Enter para continuar...") # Pausa para o usuário ler a saída