#!/usr/bin/env python3
"""Озвучка ролика через ElevenLabs и вставка голоса в видео одной командой.

Нужно: переменная окружения ELEVENLABS_API_KEY и доступ к api.elevenlabs.io.

Пример:
  python3 tools/voice.py elektrichka/audio/tekst.txt elektrichka/video/Elektrichka_chast_1.mp4 \
      --out elektrichka/video/Elektrichka_chast_1_golos.mp4
"""
import argparse, json, os, subprocess, sys, urllib.request

VOICES = {
    "prince": "gJEfHTTiifXEDmO687lC",   # Prince Nur — глубокий, бархатный
    "dmitri": "1kJq5TttIwshdF3yCqgN",   # Dmitri — низкий, размеренный
}


def tts(text, voice, model, out_mp3):
    key = os.environ.get("ELEVENLABS_API_KEY")
    if not key:
        sys.exit("Нет ELEVENLABS_API_KEY в окружении")
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{VOICES.get(voice, voice)}?output_format=mp3_44100_128",
        data=json.dumps({"text": text, "model_id": model}).encode(),
        headers={"xi-api-key": key, "Content-Type": "application/json", "Accept": "audio/mpeg"},
    )
    with urllib.request.urlopen(req) as r, open(out_mp3, "wb") as f:
        f.write(r.read())


def mux(video, mp3, out):
    # голос + тихий гул поезда
    subprocess.run([
        "ffmpeg", "-v", "error", "-y", "-i", video, "-i", mp3, "-filter_complex",
        "anoisesrc=color=brown:amplitude=0.25,lowpass=f=180,volume=0.35[r];[1:a]volume=1.6[v];"
        "[v][r]amix=inputs=2:duration=first:normalize=0[a]",
        "-map", "0:v", "-map", "[a]", "-shortest", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", out,
    ], check=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("text_file")
    ap.add_argument("video")
    ap.add_argument("--out", required=True)
    ap.add_argument("--voice", default="prince")
    ap.add_argument("--model", default="eleven_v3")
    a = ap.parse_args()
    mp3 = os.path.splitext(a.out)[0] + ".mp3"
    tts(open(a.text_file, encoding="utf-8").read(), a.voice, a.model, mp3)
    mux(a.video, mp3, a.out)
    print("готово:", a.out)
