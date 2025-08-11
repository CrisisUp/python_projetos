import os
import subprocess
import argparse
import shutil
import re
from moviepy.editor import VideoFileClip
import whisper
from deep_translator import GoogleTranslator, MyMemoryTranslator

def format_time_ass(seconds: float) -> str:
    """Formata tempo para o padrão ASS: H:MM:SS.cs (centésimos de segundo)."""
    total_cs = int(seconds * 100)
    h = total_cs // 360000
    m = (total_cs % 360000) // 6000
    s = (total_cs % 6000) // 100
    cs = total_cs % 100
    return f"{h}:{m:02}:{s:02}.{cs:02}"

def hex_to_ass_color(hex_color: str) -> str:
    """Converte uma cor hexadecimal no formato web (RRGGBB) para o formato &HBBGGRR& do ASS."""
    hex_color = hex_color.lstrip('#')
    if not re.match(r'^[0-9a-fA-F]{6}$', hex_color):
        raise ValueError(f"Formato de cor hexadecimal inválido: '{hex_color}'. Use o formato RRGGBB, como 'FFFF00' para amarelo.")
    
    r = hex_color[0:2]
    g = hex_color[2:4]
    b = hex_color[4:6]
    
    # Formato ASS é &H + Alpha(00) + Azul + Verde + Vermelho
    return f"&H00{b.upper()}{g.upper()}{r.upper()}"

def traduzir_texto(texto: str) -> str:
    """Tenta traduzir um texto de EN para PT, usando Google Translator com fallback para MyMemory."""
    try:
        return GoogleTranslator(source='en', target='pt').translate(texto)
    except Exception:
        try:
            return MyMemoryTranslator(source='en', target='pt').translate(texto)
        except Exception:
            print(f"AVISO: Falha ao traduzir o segmento: '{texto}'")
            return texto

def main(args):
    """Função principal que orquestra todo o processo."""
    if not shutil.which("ffmpeg"):
        print("❌ ERRO: O ffmpeg não foi encontrado. Por favor, instale-o e garanta que ele esteja no PATH do sistema.")
        return

    video_input = args.video_path
    if not os.path.exists(video_input):
        print(f"❌ ERRO: O arquivo de vídeo '{video_input}' não foi encontrado.")
        return

    try:
        cor_topo_ass = hex_to_ass_color(args.cor_topo)
        cor_rodape_ass = hex_to_ass_color(args.cor_rodape)
    except ValueError as e:
        print(f"❌ ERRO: {e}")
        return
        
    base_name = os.path.splitext(video_input)[0]
    audio_file = f"{base_name}_audio.wav"
    ass_file = f"{base_name}_legenda.ass"
    video_output = f"{base_name}_legendado.mp4"

    print("[1/5] Extraindo áudio do vídeo...")
    try:
        with VideoFileClip(video_input) as clip:
            clip.audio.write_audiofile(audio_file, verbose=False, logger=None)
            video_width = clip.w
            video_height = clip.h
    except Exception as e:
        print(f"❌ ERRO ao extrair o áudio ou ler o vídeo: {e}")
        return

    print(f"[2/5] Carregando modelo Whisper: {args.model}")
    model = whisper.load_model(args.model)

    print("[3/5] Transcrevendo áudio (isso pode levar um tempo)...")
    result = model.transcribe(audio_file, language="en", task="transcribe", verbose=False)

    print("[4/5] Traduzindo e gerando legenda ASS bilíngue...")
    tamanho_fonte = int(video_height * 0.04)
    
    ass_header = f"""[Script Info]
Title: {os.path.basename(base_name)}
ScriptType: v4.00+
PlayResX: {video_width}
PlayResY: {video_height}

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: English,Arial,{tamanho_fonte},{cor_topo_ass},{cor_topo_ass},&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,2,0,8,10,10,15,1
Style: Portuguese,Arial,{tamanho_fonte},{cor_rodape_ass},{cor_rodape_ass},&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,2,0,2,10,10,15,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    with open(ass_file, "w", encoding="utf-8") as f:
        f.write(ass_header)
        for seg in result.get("segments", []):
            start = format_time_ass(seg["start"])
            end = format_time_ass(seg["end"])
            texto_en = seg.get("text", "").strip().replace('\n', ' ')
            texto_pt = traduzir_texto(texto_en).strip().replace('\n', ' ')
            f.write(f"Dialogue: 0,{start},{end},English,,0,0,0,,{texto_en}\n")
            f.write(f"Dialogue: 0,{start},{end},Portuguese,,0,0,0,,{texto_pt}\n")
    print(f"Legenda ASS salva em: {ass_file}")

    # =================================================================================
    # ETAPA 5: EMBUTIR LEGENDA NO VÍDEO (SOLUÇÃO DEFINITIVA)
    # =================================================================================
    print("[5/5] Embutindo legenda no vídeo com ffmpeg...")
    
    # Nome simples para o arquivo de legenda temporário
    temp_ass_filename = "temp_subtitles_for_ffmpeg.ass"
    
    try:
        # Copia o arquivo .ass para um local simples e temporário
        shutil.copy(ass_file, temp_ass_filename)
        
        # O comando ffmpeg agora usa o nome de arquivo simples e seguro
        cmd = [
            "ffmpeg", "-y", "-i", video_input,
            "-vf", f"ass={temp_ass_filename}",
            "-c:a", "copy", video_output
        ]
        
        subprocess.run(cmd, check=True, capture_output=True, text=True, timeout=3600)
        print(f"✅ Vídeo final salvo em: {video_output}")
        
    except subprocess.CalledProcessError as e:
        print("❌ Falha ao embutir legenda com ffmpeg.")
        print(f"Comando executado: {' '.join(e.cmd)}")
        print(f"Erro do ffmpeg:\n{e.stderr}")
        return
    except subprocess.TimeoutExpired:
        print("❌ O processo do ffmpeg demorou mais que 1 hora e foi interrompido.")
        return
    finally:
        # Garante que o arquivo temporário seja sempre removido, mesmo se houver erro
        if os.path.exists(temp_ass_filename):
            os.remove(temp_ass_filename)

    # --- ETAPA FINAL: LIMPEZA ---
    if not args.keep_files:
        print("Limpando arquivos...")
        os.remove(audio_file)
        os.remove(ass_file) # Remove também o .ass original

    print("Processo concluído com sucesso! 🎉")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Cria legendas bilíngues estilizadas (EN/PT) para um vídeo.",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument("video_path", type=str, help="Caminho para o arquivo de vídeo de entrada.")
    parser.add_argument("--model", type=str, default="small", choices=["tiny", "base", "small", "medium", "large"], help="Modelo do Whisper a ser utilizado. (Padrão: small)")
    
    parser.add_argument(
        "--cor-topo", 
        type=str, 
        default="FFFF00", 
        help="Cor da legenda em inglês (topo) em formato hexadecimal RRGGBB.\nExemplos: FF0000 para vermelho, 00FF00 para verde.\n(Padrão: FFFF00 - Amarelo)"
    )
    parser.add_argument(
        "--cor-rodape", 
        type=str, 
        default="FFFFFF", 
        help="Cor da legenda em português (rodapé) em formato hexadecimal RRGGBB.\n(Padrão: FFFFFFF - Branco)"
    )
    
    parser.add_argument("--keep_files", action="store_true", help="Mantém os arquivos de áudio (.wav) e legenda (.ass) após a conclusão.")
    
    args = parser.parse_args()
    main(args)