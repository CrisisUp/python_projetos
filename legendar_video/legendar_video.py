import os
import ffmpeg
import whisper
from googletrans import Translator
import time

def formatar_timestamp_srt(segundos):
    """Converte segundos para o formato de timestamp do SRT (HH:MM:SS,ms)."""
    assert segundos >= 0, "Não pode haver timestamps negativos"
    millisegundos = round(segundos * 1000.0)

    horas = millisegundos // 3600000
    millisegundos %= 3600000

    minutos = millisegundos // 60000
    millisegundos %= 60000

    segundos = millisegundos // 1000
    millisegundos %= 1000

    return f"{horas:02d}:{minutos:02d}:{segundos:02d},{millisegundos:03d}"

def gerar_arquivo_srt(nome_arquivo, segmentos):
    """Gera um arquivo .srt a partir dos segmentos de transcrição do Whisper."""
    with open(nome_arquivo, "w", encoding="utf-8") as f:
        for i, segmento in enumerate(segmentos):
            f.write(f"{i + 1}\n")
            f.write(f"{formatar_timestamp_srt(segmento['start'])} --> {formatar_timestamp_srt(segmento['end'])}\n")
            f.write(f"{segmento['text'].strip()}\n\n")

def traduzir_srt(arquivo_srt_entrada, arquivo_srt_saida, idioma_destino='pt'):
    """Lê um arquivo SRT, traduz o texto e salva em um novo arquivo."""
    translator = Translator()
    
    with open(arquivo_srt_entrada, "r", encoding="utf-8") as f_in, \
         open(arquivo_srt_saida, "w", encoding="utf-8") as f_out:
        
        linhas = f_in.readlines()
        bloco_texto = ""
        
        for i, linha in enumerate(linhas):
            # Tenta identificar se a linha é um texto de legenda (não é número nem timestamp)
            if '-->' not in linha and linha.strip().isdigit() is False and linha.strip() != "":
                bloco_texto += linha
                # Se a próxima linha for um espaço em branco ou o final do arquivo, traduz o bloco
                if i + 1 >= len(linhas) or linhas[i+1].strip() == "":
                    try:
                        traducao = translator.translate(bloco_texto, dest=idioma_destino)
                        f_out.write(f"{traducao.text}\n")
                        print(f"Traduzido: {bloco_texto.strip()} -> {traducao.text}")
                    except Exception as e:
                        print(f"Erro ao traduzir bloco: {bloco_texto}. Erro: {e}")
                        f_out.write(bloco_texto) # Mantém o original se a tradução falhar
                    bloco_texto = ""
                else:
                    # Se não for o fim do bloco de texto, não adiciona nova linha ainda
                    pass
            else:
                f_out.write(linha)
        
        print(f"\nTradução concluída. Arquivo salvo em: {arquivo_srt_saida}")


def main():
    # --- CONFIGURAÇÕES ---
    video_entrada = "Fibonacci Pythagoras help save a beautiful discovery from oblivion.mp4" # <--- COLOQUE O NOME DO SEU VÍDEO AQUI
    arquivo_audio = "audio.mp3"
    legenda_en_srt = "legenda_en.srt"
    legenda_pt_srt = "legenda_pt.srt"
    video_saida = "video_final.mp4"

    # --- ETAPA 1: EXTRAIR ÁUDIO ---
    print("Etapa 1: Extraindo o áudio do vídeo...")
    if not os.path.exists(video_entrada):
        print(f"Erro: O arquivo '{video_entrada}' não foi encontrado. Verifique o nome e o local do arquivo.")
        return
        
    try:
        ffmpeg.input(video_entrada).output(arquivo_audio, acodec='libmp3lame', audio_bitrate='192k').run(overwrite_output=True)
        print("Áudio extraído com sucesso!")
    except ffmpeg.Error as e:
        print("Erro ao extrair o áudio. Verifique se o ffmpeg está instalado e acessível no PATH do sistema.")
        print(e.stderr)
        return

    # --- ETAPA 2: TRANSCREVER ÁUDIO (INGLÊS) ---
    print("\nEtapa 2: Transcrevendo o áudio para legenda em inglês (pode demorar)...")
    # Modelos disponíveis: "tiny", "base", "small", "medium", "large". 
    # "base" é um bom equilíbrio entre velocidade e precisão.
    modelo = whisper.load_model("base")
    transcricao = modelo.transcribe(arquivo_audio)
    
    gerar_arquivo_srt(legenda_en_srt, transcricao['segments'])
    print(f"Legenda em inglês gerada: {legenda_en_srt}")

    # --- ETAPA 3: TRADUZIR LEGENDA (PORTUGUÊS) ---
    print(f"\nEtapa 3: Traduzindo a legenda para português...")
    traduzir_srt(legenda_en_srt, legenda_pt_srt)

    # --- ETAPA 4: JUNTAR VÍDEO E LEGENDAS ---
    print("\nEtapa 4: Juntando o vídeo original com as legendas...")
    input_video = ffmpeg.input(video_entrada)
    input_legenda_en = ffmpeg.input(legenda_en_srt)
    input_legenda_pt = ffmpeg.input(legenda_pt_srt)

    ffmpeg.output(
        input_video, input_legenda_en, input_legenda_pt, video_saida,
        vcodec='copy', acodec='copy',
        scodec='mov_text',
        **{'metadata:s:s:0': 'language=eng', 'metadata:s:s:1': 'language=por'}
    ).run(overwrite_output=True)

    print(f"\nProcesso concluído! Seu vídeo final está salvo como: {video_saida}")
    print("Você poderá escolher entre a legenda em inglês e português no seu player de vídeo.")
    
    # Opcional: Limpar arquivos intermediários
    # os.remove(arquivo_audio)
    # os.remove(legenda_en_srt)
    # os.remove(legenda_pt_srt)


if __name__ == "__main__":
    main()