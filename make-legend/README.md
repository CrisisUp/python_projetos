# Gerador de Legendas Bilíngues com IA

Este script automatiza o processo de criação de legendas bilíngues (Inglês/Português) para vídeos. Ele utiliza a tecnologia de transcrição de áudio da OpenAI (Whisper) e serviços de tradução para gerar um vídeo final com legendas estilizadas e personalizáveis.

O resultado final é um único arquivo de vídeo com duas faixas de legenda embutidas: o texto original em inglês no topo da tela e a tradução em português no rodapé, ambas com cores customizáveis.

![Exemplo de como a legenda pode ficar no vídeo](https://i.imgur.com/8x2pZ7o.png)
*(Imagem ilustrativa)*

## Funcionalidades

- **Transcrição Automática**: Converte o áudio em inglês do vídeo para texto com alta precisão usando o `OpenAI Whisper`.
- **Tradução Automática**: Traduz o texto transcrito para o português.
- **Legendas Estilizadas**: Gera legendas no formato `.ass` (Advanced SubStation Alpha), permitindo controle total sobre o estilo.
- **Visualização Bilíngue**: Exibe simultaneamente a legenda em inglês no topo e a em português na parte inferior do vídeo.
- **Cores Personalizáveis**: Permite ao usuário escolher as cores de ambas as legendas via linha de comando.
- **Flexibilidade de Modelo**: O usuário pode escolher diferentes tamanhos do modelo Whisper para balancear velocidade e precisão.
- **Processo Automatizado**: Executa extração de áudio, transcrição, tradução e renderização do vídeo final com um único comando.

## Pré-requisitos

Antes de executar o script, certifique-se de que você tem os seguintes programas instalados:

1. **Python 3.8+**: [python.org](https://www.python.org/downloads/)
2. **FFmpeg**: Ferramenta essencial para manipulação de áudio e vídeo.
    - **Instalação**: Siga as instruções em [ffmpeg.org](https://ffmpeg.org/download.html).
    - **Importante**: O `ffmpeg` precisa estar adicionado ao PATH do seu sistema para que o script possa encontrá-lo. Para verificar, abra um terminal e digite `ffmpeg -version`.

## Instalação

Siga estes passos para configurar o ambiente do projeto:

1. **Clone ou baixe o código-fonte:**
    Coloque o arquivo `.py` em uma pasta de sua preferência.

2. **Crie um ambiente virtual:**
    É uma boa prática isolar as dependências do projeto. Abra um terminal na pasta do projeto e execute:

    ```bash
    # Usando venv (padrão do Python)
    python -m venv venv
    ```

3. **Ative o ambiente virtual:**
    - **Windows (PowerShell):**

    ```powershell
    .\venv\Scripts\Activate.ps1
    ```

    - **macOS/Linux:**

    ```bash
    source venv/bin/activate
    ```

4. **Instale as dependências:**
    Crie um arquivo chamado `requirements.txt` na mesma pasta com o seguinte conteúdo:

    ```plaintxt
    moviepy
    openai-whisper
    deep-translator
    ```

5. **Em seguida, instale todas de uma vez com o comando:**

    ```bash
    pip install -r requirements.txt
    ```

## Uso

O script é executado através da linha de comando. A estrutura básica do comando é:

```bash
python <nome_do_script>.py <caminho_para_o_video> [opções]
```

### Exemplos de Uso

* **Comando Básico** (usa cores e modelo padrão):

    ```bash
    python legender.py "meu_video.mp4"
    ```

* **Personalizando as Cores** (legenda do topo vermelha e do rodapé branca):

    ```bash
    python legender.py "meu_video.mp4" --cor-topo FF0000 --cor-rodape FFFFFF
    ```

* **Usando um Modelo Whisper Maior** (para maior precisão, mas mais lento):

    ```bash
    python legender.py "meu_video.mp4" --model medium
    ```

* **Mantendo os Arquivos Intermediários** (não apaga o `.wav` e o `.ass` no final):

    ```bash
    python legender.py "meu_video.mp4" --keep_files
    ```

* **Comando Completo** (combinando todas as opções):

    ```bash
    python legender.py "C:\videos\meu_projeto.mp4" --model base --cor-topo 00FF00 --cor-rodape FFA500 --keep_files
    ```

### Descrição dos Argumentos

| Argumento        | Descrição                                                                                                                | Padrão                                |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------ | ------------------------------------- |
| `video_path`     | **(Obrigatório)** O caminho para o arquivo de vídeo que será processado.                                                     | -                                     |
| `--model`        | O tamanho do modelo Whisper a ser usado. Opções: `tiny`, `base`, `small`, `medium`, `large`.                               | `small`                               |
| `--cor-topo`     | A cor da legenda do topo (inglês) no formato hexadecimal RRGGBB.                                                           | `FFFF00` (Amarelo)                    |
| `--cor-rodape`   | A cor da legenda do rodapé (português) no formato hexadecimal RRGGBB.                                                      | `FFFFFF` (Branco)                     |
| `--keep_files`   | Se presente, o script não apagará os arquivos intermediários (`.wav`, `.ass`) após a conclusão.                               | Não mantém os arquivos                |
| `-h`, `--help`   | Mostra a mensagem de ajuda com a descrição de todos os argumentos.                                                         | -                                     |

## Estrutura de Arquivos de Saída

Para um vídeo de entrada chamado `meu_video.mp4`, o script gerará os seguintes arquivos no mesmo diretório:

- `meu_video_legendado.mp4`: O vídeo final com as legendas embutidas.
- `meu_video_legenda.ass`: O arquivo de legenda estilizada (será apagado, a menos que `--keep_files` seja usado).
- `meu_video_audio.wav`: O arquivo de áudio extraído (será apagado, a menos que `--keep_files` seja usado).

## Solução de Problemas (Troubleshooting)

- **`ffmpeg: command not found`**: O FFmpeg não está instalado ou não foi adicionado ao PATH do sistema. Siga as instruções de instalação e verifique se o comando `ffmpeg -version` funciona no seu terminal.
- **`ModuleNotFoundError`**: Você esqueceu de instalar as dependências ou de ativar o ambiente virtual. Rode `pip install -r requirements.txt` dentro do ambiente ativado.
- **Qualidade da Legenda**: A qualidade da transcrição e da tradução depende da clareza do áudio original e das limitações das ferramentas de IA. Para maior precisão na transcrição, considere usar um modelo maior (`--model medium` ou `large`), mas esteja ciente de que isso exigirá mais tempo e recursos computacionais.

## Licença

Este projeto é de código aberto e está licenciado sob a [Licença MIT](https://opensource.org/licenses/MIT).