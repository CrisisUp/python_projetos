📌 Exemplos de Uso Prático
Esses exemplos demonstram como utilizar o ipv6_tool para diferentes 
funcionalidades envolvendo endereços IPv6, incluindo operações de ping, 
validação, compressão, expansão, resolução DNS e muito mais.


🔧 1. Enviar pacotes ICMPv6 com Scapy
python -m ipv6_tool scapy_ping 2001:4860:4860::8888 -c 4

Saída:
- Enviando 4 pacotes ICMPv6 Echo Request...
- Respostas recebidas com tempos: 6ms, 19ms, 10ms, 9ms ✅
- Resumo: Pacotes enviados: 4, recebidos: 4, perdidos: 0


🧮 2. Gerar Máscara Inversa
python -m ipv6_tool wildcard 2001:db8::/64

Saída:
- Máscara Inversa (IPv6): ::ffff:ffff:ffff:ffff


🧷 3. Supernetar duas redes IPv6
python -m ipv6_tool supernetar "2001:db8:0::/64" "2001:db8:2::/64"

Saída:
- Redes combinadas em múltiplas super-redes (não contíguas)


🔢 4. Converter para binário
python -m ipv6_tool binario 2001:db8::1

Saída:
- Binário (128 bits):
0010000000000001000011011011100000000000000000000000000000000000...


📡 5. Capturar pacotes (Scapy)
python -m ipv6_tool scapy_capture -c 2

Saída:
- Captura concluída com pacotes detalhados (IPv4 e IPv6)


🔢 6. Converter IPv6 para inteiro
python -m ipv6_tool inteiro ::1

Saída:
- Valor inteiro: 1 ✅


🖥️ 7. Ping via sistema operacional
python -m ipv6_tool ping_so 2001:4860:4860::8888

Saída: 
- Resultados do ping tradicional com estatísticas de latência


➕ 8. Expandir IPv6 abreviado
python -m ipv6_tool expandir ::1

Saída:
- Endereço expandido: 0000:0000:0000:0000:0000:0000:0000:0001


➖ 9. Comprimir IPv6 expandido
python -m ipv6_tool comprimir 2001:0db8:0000:0000:0000:0000:0000:0001

Saída:
- Endereço comprimido: 2001:db8::1 ✅


⬅️ 10. Decrementar endereço IPv6
python -m ipv6_tool decrementar 2001:db8::ff

Saída:
- Endereço anterior: 2001:db8::fe


🧠 11. Obter informações de sub-rede
python -m ipv6_tool info --network 2001:db8:abcd::/48

Saída:
- Sub-rede com prefixo /48 e intervalo utilizável de endereços


🧮 12. Verificar pertencimento à sub-rede
python -m ipv6_tool pertence 2001:db8::10 2001:db8::/64

Saída:
- O endereço pertence à sub-rede ✅


✅ 13. Validar endereço IPv6
python -m ipv6_tool validar 2001:db8::1

Saída:
- Endereço é válido ✅


➕ 14. Incrementar endereço IPv6
python -m ipv6_tool incrementar fe80::100

Saída:
- Próximo endereço: fe80::101 ✅


🌐 15. Resolver DNS
python -m ipv6_tool dns google.com

Saída:
- IPv6: 2800:3f0:4001:80f::200e
- IPv4: 142.251.133.78


- ✅ Cabeçalho com ícones e badges
- 📚 Índice interativo
- 💡 Seções bem organizadas com emojis
- 🖼️ Sugestão de imagem de capa para destacar visualmente o projeto

# 🛠️ ipv6_tool &nbsp;&nbsp;&nbsp;
![Python](https://img.shields.io/badge/python-3.8%2B-blue) 
![Licença](https://img.shields.io/badge/license-MIT-green) 
![Status](https://img.shields.io/badge/status-ativo-brightgreen)

> Ferramentas práticas em Python para manipulação, diagnóstico e visualização de endereços IPv6 — voltado para redes, testes e aprendizado.

---

## 📚 Índice

- [📦 Instalação](#-instalação)
- [🚀 Como usar](#-como-usar)
- [🧪 Funcionalidades](#-funcionalidades)
- [📌 Exemplos de Uso Prático](#-exemplos-de-uso-prático)
- [🏷️ Requisitos](#-requisitos)
- [🎓 Créditos](#-créditos)
- [📃 Licença](#-licença)
- [🌐 Internacionalização](#-internacionalização)

---

## 📦 Instalação

```bash
git clone https://github.com/seu-usuario/ipv6_tool.git
cd ipv6_tool
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt



🚀 Como usar
Execute diretamente pelo terminal:
python -m ipv6_tool <comando> [argumentos]


Alguns comandos disponíveis:
- validar <endereço>
- expandir <endereço>
- comprimir <endereço>
- ping_so <endereço>
- scapy_ping <endereço> -c <quantidade>
- dns <hostname>
- info --network <sub-rede>
- … e muitos outros!

🧪 Funcionalidades
- 🔍 Validação de endereços IPv6
- 🧮 Conversão entre binário, inteiro e texto
- 📡 Diagnóstico via ping (SO ou Scapy)
- 🔗 Supernetting e máscara inversa
- 🌐 Resolução DNS
- 📊 Estatísticas de sub-redes
- 🕵️ Verificação de pertencimento a redes

📌 Exemplos de Uso Prático
✅ Inclui comandos reais com saída esperada
➡️ Ver exemplos completos aqui

(Se quiser que eu adicione em blocos interativos details para expandir cada exemplo, posso fazer isso também.)

🏷️ Requisitos
- Python 3.8 ou superior
- Bibliotecas: scapy, socket, argparse, ipaddress…

🎓 Créditos
Criado com 💡 e dedicação por Cristiano.
Ideal para fins educacionais e técnicos em redes IPv6.
Contribuições, sugestões e melhorias são bem-vindas!

📃 Licença
Distribuído sob a MIT License.
Use, modifique e compartilhe à vontade 🚀

🌐 Internacionalização
O projeto pode ser traduzido facilmente para outros idiomas.
Se quiser o README em inglês, espanhol ou outro idioma, só avisar! 🌍

Se quiser, posso criar a imagem de capa para você com elementos de rede e IPv6 estilizados. Quer que eu gere? 😄🖼️
