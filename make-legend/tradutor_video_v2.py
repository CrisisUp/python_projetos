"""
tradutor_video_v2.py
Protótipo:
- Extrai áudio do vídeo
- Transcreve com whisper
- Traduz segmento a segmento com Google Translator (deep-translator)
- Cria legenda .srt
- Embute legenda no vídeo com ffmpeg (opcional)
- (Opcional) Função esboço para dublagem (ver instruções no final)
"""

import os
import subprocess
from moviepy.editor import VideoFileClip
import whisper
from deep_translator import GoogleTranslator
from tqdm import tqdm
import tempfile

# -------- utilitários --------
def format_time(seconds: float) -> str:
    """Formata segundos para padrão SRT: HH:MM:SS,mmm"""
    millis = int((seconds - int(seconds)) * 1000)
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = int(seconds % 60)
    return f"{h:02}:{m:02}:{s:02},{millis:03}"

# -------- parâmetros (edite conforme necessário) --------
VIDEO_INPUT = "Fibonacci  Pythagoras Help save a beautiful discovery from oblivion.mp4"         # caminho do vídeo de entrada
AUDIO_FILE = "audio_extracted.wav"
SRT_FILE = "legenda_pt.srt"
VIDEO_OUTPUT = "video_legendado.mp4"  # arquivo final com legendas embutidas
WHISPER_MODEL = "small"  # 'tiny','base','small','medium','large' (trade-off velocidade/qualidade)

# -------- 1) extrair áudio --------
print("[1/5] Extraindo áudio do vídeo...")
clip = VideoFileClip(VIDEO_INPUT)
# salvar WAV (16k/24k/44.1k) - keep defaults
clip.audio.write_audiofile(AUDIO_FILE, verbose=False, logger=None)

# -------- 2) carregar modelo whisper e transcrever --------
print("[2/5] Carregando modelo Whisper:", WHISPER_MODEL)
model = whisper.load_model(WHISPER_MODEL)

print("[3/5] Transcrevendo áudio (Whisper)...")
# transcreve e produz 'segments' com start/end/text
result = model.transcribe(AUDIO_FILE, language="en", task="transcribe", verbose=False)

# -------- 3) traduzir e montar SRT --------
print("[4/5] Traduzindo segmentos para PT-BR e gerando SRT...")
translator = GoogleTranslator(source='en', target='pt')

with open(SRT_FILE, "w", encoding="utf-8") as f:
    for i, seg in enumerate(result.get("segments", []), start=1):
        start_time = format_time(seg["start"])
        end_time = format_time(seg["end"])
        original_text = seg.get("text", "").strip()
        # traduz por segmento para manter sincronização
        try:
            translated_text = translator.translate(original_text)
        except Exception as e:
            print("⚠️ Erro na tradução do segmento, mantendo texto original:", e)
            translated_text = original_text
        # escrita SRT
        f.write(f"{i}\n{start_time} --> {end_time}\n{translated_text}\n\n")

print(f"Legenda salva em: {SRT_FILE}")

# -------- 4) embutir legenda no vídeo usando ffmpeg --------
print("[5/5] Embutindo legenda no vídeo com ffmpeg...")
# usando filtro subtitles (pode falhar se caminho tiver caracteres especiais; nesse caso escape ou use caminho relativo)
cmd = [
    "ffmpeg", "-y",
    "-i", VIDEO_INPUT,
    "-vf", f"subtitles={SRT_FILE}",
    "-c:a", "copy",  # preserva áudio original
    VIDEO_OUTPUT
]
try:
    subprocess.run(cmd, check=True)
    print(f"Vídeo final com legendas salvo em: {VIDEO_OUTPUT}")
except subprocess.CalledProcessError as e:
    print("❌ Falha ao embutir legenda com ffmpeg. Você pode embutir manualmente com:")
    print(f"ffmpeg -i \"{VIDEO_INPUT}\" -vf subtitles={SRT_FILE} -c:a copy \"{VIDEO_OUTPUT}\"")
    print("Erro:", e)

# -------- limpeza opcional --------
# os.remove(AUDIO_FILE)  # descomente se quiser remover o wav extraído
print("Processo concluído ✅")
