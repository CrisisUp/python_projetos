import os
import subprocess
from moviepy.editor import VideoFileClip
import whisper
from deep_translator import GoogleTranslator, MyMemoryTranslator

def format_time_ass(seconds: float) -> str:
    """Formata tempo para padrão ASS: H:MM:SS.cs (centésimos)"""
    total_cs = int(seconds * 100)
    h = total_cs // 360000
    m = (total_cs % 360000) // 6000
    s = (total_cs % 6000) // 100
    cs = total_cs % 100
    return f"{h}:{m:02}:{s:02}.{cs:02}"

VIDEO_INPUT = "Fibonacci Pythagoras Help save a beautiful discovery from oblivion.mp4"
AUDIO_FILE = "audio_extracted.wav"
ASS_FILE = "legenda_bilingue.ass"
VIDEO_OUTPUT = "video_legendado_bilingue_ass.mp4"
WHISPER_MODEL = "small"

print("[1/5] Extraindo áudio do vídeo...")
clip = VideoFileClip(VIDEO_INPUT)
clip.audio.write_audiofile(AUDIO_FILE, verbose=False, logger=None)

print("[2/5] Carregando modelo Whisper:", WHISPER_MODEL)
model = whisper.load_model(WHISPER_MODEL)

print("[3/5] Transcrevendo áudio (Whisper)...")
result = model.transcribe(AUDIO_FILE, language="en", task="transcribe", verbose=False)

print("[4/5] Traduzindo segmentos para PT-BR e gerando legenda ASS bilíngue estilizada...")

def traduzir_texto(texto):
    try:
        return GoogleTranslator(source='en', target='pt').translate(texto)
    except Exception:
        try:
            return MyMemoryTranslator(source='en', target='pt').translate(texto)
        except Exception:
            return texto

# Header básico do arquivo ASS
ass_header = """[Script Info]
Title: Legenda Bilíngue
ScriptType: v4.00+
Collisions: Normal
PlayResX: 1280
PlayResY: 720
Timer: 100.0000

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: English,Arial,36,&HFF0000FF,&HFF0000FF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,2,0,8,10,10,10,1
Style: Portuguese,Arial,36,&HFFFFFF00,&HFFFFFF00,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,2,0,2,10,10,40,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

with open(ASS_FILE, "w", encoding="utf-8") as f:
    f.write(ass_header)
    for seg in result.get("segments", []):
        start = format_time_ass(seg["start"])
        end = format_time_ass(seg["end"])
        texto_en = seg.get("text", "").strip()
        texto_pt = traduzir_texto(texto_en).strip()

        # Linha em inglês (estilo English, alinhada topo centro = Alignment 8)
        f.write(f"Dialogue: 0,{start},{end},English,,0,0,0,,{texto_en}\n")
        # Linha em português (estilo Portuguese, alinhada rodapé centro = Alignment 2)
        f.write(f"Dialogue: 0,{start},{end},Portuguese,,0,0,0,,{texto_pt}\n")

print(f"Legenda ASS salva em: {ASS_FILE}")

print("[5/5] Embutindo legenda ASS no vídeo com ffmpeg...")

cmd = [
    "ffmpeg", "-y",
    "-i", VIDEO_INPUT,
    "-vf", f"ass={ASS_FILE}",
    "-c:a", "copy",
    VIDEO_OUTPUT
]

try:
    subprocess.run(cmd, check=True)
    print(f"Vídeo final com legendas bilíngues estilizadas salvo em: {VIDEO_OUTPUT}")
except subprocess.CalledProcessError as e:
    print("❌ Falha ao embutir legenda ASS com ffmpeg. Você pode embutir manualmente com:")
    print(f"ffmpeg -i \"{VIDEO_INPUT}\" -vf ass={ASS_FILE} -c:a copy \"{VIDEO_OUTPUT}\"")
    print("Erro:", e)

print("Processo concluído ✅")
