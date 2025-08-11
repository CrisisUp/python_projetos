import ipaddress
import os
import subprocess # Novo módulo para executar comandos do sistema
import platform   # Novo módulo para identificar o SO
import socket     # Novo módulo para consultas DNS

# Função auxiliar para limpar a tela
def clear_screen():
    # Detecta o sistema operacional para usar o comando correto
    os.system('cls' if os.name == 'nt' else 'clear')

# Função auxiliar para obter input validado (endereço IPv6)
def get_valid_ipv6_address(prompt="Digite o endereço IPv6 (ex: 2001:db8::1): "):
    while True:
        endereco = input(prompt)
        try:
            ipaddress.IPv6Address(endereco)
            return endereco
        except ipaddress.AddressValueError:
            print("Formato de endereço IPv6 inválido. Tente novamente.")

# Função auxiliar para obter input de rede validado (sub-rede IPv6)
def get_valid_ipv6_network(prompt="Digite a sub-rede IPv6 (ex: 2001:db8::/64): "):
    while True:
        rede = input(prompt)
        try:
            ipaddress.IPv6Network(rede, strict=False)
            return rede
        except ipaddress.AddressValueError:
            print("Formato de sub-rede IPv6 inválido. Tente novamente.")

def validar_ipv6(endereco_str):
    """Valida se uma string é um endereço IPv6 válido."""
    try:
        ipaddress.IPv6Address(endereco_str)
        print(f"\n'{endereco_str}' é um endereço IPv6 válido. ✅")
        return True
    except ipaddress.AddressValueError:
        print(f"\nErro: '{endereco_str}' NÃO é um endereço IPv6 válido. ❌")
        return False

def incrementar_ipv6(): # Não precisa mais de argumento, pois a validação é interna
    """Incrementa um endereço IPv6 em 1."""
    endereco_str = get_valid_ipv6_address("Digite o endereço IPv6 para incrementar (ex: 2001:db8::A): ")
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        proximo_ipv6 = ipv6_obj + 1
        print(f"\nO próximo endereço IPv6 após '{endereco_str}' é: {proximo_ipv6} ✅")
    except Exception as e:
        print(f"\nErro ao incrementar: {e} ❌")

def decrementar_ipv6(): # Não precisa mais de argumento
    """Decrementa um endereço IPv6 em 1."""
    endereco_str = get_valid_ipv6_address("Digite o endereço IPv6 para decrementar (ex: 2001:db8::10): ")
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        anterior_ipv6 = ipv6_obj - 1
        print(f"\nO endereço IPv6 anterior a '{endereco_str}' é: {anterior_ipv6} ✅")
    except Exception as e:
        print(f"\nErro ao decrementar: {e} ❌")

def verificar_pertencimento_subrede(): # Não precisa mais de argumentos
    """Verifica se um endereço IPv6 pertence a uma sub-rede."""
    endereco_ip_str = get_valid_ipv6_address("Digite o endereço IPv6 a verificar (ex: 2001:db8::1): ")
    rede_str = get_valid_ipv6_network("Digite a sub-rede IPv6 (ex: 2001:db8::/64): ")
    
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_ip_str)
        rede_obj = ipaddress.IPv6Network(rede_str, strict=False)
        
        if ipv6_obj in rede_obj:
            print(f"\nO endereço '{endereco_ip_str}' PERTENCE à sub-rede '{rede_str}'. ✅")
        else:
            print(f"\nO endereço '{endereco_ip_str}' NÃO PERTENCE à sub-rede '{rede_str}'. ❌")
    except Exception as e: # Captura erros gerais que podem ocorrer na comparação
        print(f"\nOcorreu um erro inesperado: {e} ❌")


def informacoes_subrede_ipv6(): # Não precisa mais de argumento
    """Exibe informações sobre uma sub-rede IPv6."""
    rede_str = get_valid_ipv6_network("Digite a sub-rede IPv6 para obter informações (ex: 2001:db8:abcd::/48): ")
    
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

    except Exception as e:
        print(f"\nOcorreu um erro inesperado: {e} ❌")

def comprimir_ipv6(): # Não precisa mais de argumento
    """Comprime um endereço IPv6 para sua forma mais curta."""
    endereco_str = get_valid_ipv6_address("Digite o endereço IPv6 para comprimir (ex: 2001:0db8:0000:0000:0000:0000:0000:0001 ou 2001:db8::1): ")
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        print(f"\nEndereço '{endereco_str}' comprimido: {ipv6_obj.compressed} ✅")
    except Exception as e:
        print(f"\nErro ao comprimir: {e} ❌")

def expandir_ipv6(): # Não precisa mais de argumento
    """Expande um endereço IPv6 para sua forma completa."""
    endereco_str = get_valid_ipv6_address("Digite o endereço IPv6 para expandir (ex: ::1 ou 2001:db8::1): ")
    try:
        ipv6_obj = ipaddress.IPv6Address(endereco_str)
        print(f"\nEndereço '{endereco_str}' expandido: {ipv6_obj.exploded} ✅")
    except Exception as e:
        print(f"\nErro ao expandir: {e} ❌")

def realizar_ping_ipv6():
    """Realiza um ping (ICMPv6) para um endereço IPv6."""
    endereco_destino = input("Digite o endereço IPv6 ou hostname para o ping (ex: google.com, 2001:4860:4860::8888): ")
    
    # Determina o comando ping apropriado para IPv6
    sistema_operacional = platform.system()
    comando_ping = []

    if sistema_operacional == "Windows":
        comando_ping = ["ping", "-6", endereco_destino]
    elif sistema_operacional in ["Linux", "Darwin"]: # Darwin é macOS
        comando_ping = ["ping6", "-c", "4", endereco_destino] # -c 4 para 4 pacotes no Linux/macOS
    else:
        print(f"\nSistema operacional '{sistema_operacional}' não suportado para ping. ❌")
        return

    print(f"\nRealizando ping para {endereco_destino}...")
    try:
        # Executa o comando e captura a saída
        resultado = subprocess.run(comando_ping, capture_output=True, text=True, check=False)
        print(resultado.stdout)
        if resultado.stderr:
            print(f"Erro no ping: {resultado.stderr}")
    except FileNotFoundError:
        print("\nComando ping não encontrado. Certifique-se de que o ping está instalado e no PATH do sistema. ❌")
    except Exception as e:
        print(f"\nOcorreu um erro ao executar o ping: {e} ❌")

def consultar_dns_ipv6():
    """Consulta registros AAAA (IPv6) e A (IPv4) para um hostname."""
    hostname = input("Digite o hostname para consultar (ex: google.com, ipv6.google.com): ")
    
    print(f"\nConsultando registros DNS para '{hostname}'...")
    try:
        # Consulta por registros AAAA (IPv6)
        try:
            ipv6_records = socket.getaddrinfo(hostname, None, socket.AF_INET6)
            if ipv6_records:
                print("--- Endereços IPv6 (AAAA Records) --- ✅")
                for record in ipv6_records:
                    print(f"  {record[4][0]}") # O endereço IP está no índice 4, posição 0
            else:
                print("Nenhum registro IPv6 (AAAA) encontrado. ℹ️")
        except socket.gaierror:
            print("Nenhum registro IPv6 (AAAA) encontrado ou hostname inválido. ℹ️")

        # Consulta por registros A (IPv4) para complementar
        try:
            ipv4_records = socket.getaddrinfo(hostname, None, socket.AF_INET)
            if ipv4_records:
                print("\n--- Endereços IPv4 (A Records) --- ℹ️")
                for record in ipv4_records:
                    print(f"  {record[4][0]}")
            else:
                print("Nenhum registro IPv4 (A) encontrado. ℹ️")
        except socket.gaierror:
            print("Nenhum registro IPv4 (A) encontrado ou hostname inválido. ℹ️")

    except Exception as e:
        print(f"\nOcorreu um erro ao consultar DNS: {e} ❌")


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
    print("8. Realizar Ping (ICMPv6)")
    print("9. Consultar DNS (A/AAAA Records)")
    print("0. Sair")
    print("--------------------------------------")

# --- Loop Principal da Aplicação ---
if __name__ == "__main__":
    while True:
        clear_screen() # Limpa a tela antes de exibir o menu
        exibir_menu()
        escolha = input("Escolha uma opção: ")

        if escolha == '1':
            endereco = get_valid_ipv6_address("Digite o endereço IPv6 para validar (ex: 2001:db8::1): ")
            # A validação já aconteceu na função get_valid_ipv6_address,
            # então só confirmamos que o endereço é válido (não é None)
            if endereco:
                print(f"\n'{endereco}' é um endereço IPv6 válido. ✅")
        elif escolha == '2':
            incrementar_ipv6()
        elif escolha == '3':
            decrementar_ipv6()
        elif escolha == '4':
            verificar_pertencimento_subrede()
        elif escolha == '5':
            informacoes_subrede_ipv6()
        elif escolha == '6':
            comprimir_ipv6()
        elif escolha == '7':
            expandir_ipv6()
        elif escolha == '8':
            realizar_ping_ipv6()
        elif escolha == '9':
            consultar_dns_ipv6()
        elif escolha == '0':
            print("Saindo da ferramenta IPv6. Até mais! 👋")
            break
        else:
            print("\nOpção inválida. Por favor, tente novamente. 🤔")

        input("\nPressione Enter para continuar...") # Pausa antes de limpar e exibir o próximo menu