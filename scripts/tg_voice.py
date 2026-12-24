"""Расшифровка голосового из Telegram: tg_voice.py файл.oga"""
import subprocess, sys, wave, numpy as np
from faster_whisper import WhisperModel
raw = subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-ar","16000","-ac","1","-f","s16le","-"],capture_output=True,check=True).stdout
a = np.frombuffer(raw, np.int16).astype(np.float32)/32768
m = WhisperModel("/home/user/whisper-model", device="cpu", compute_type="int8")
s,_ = m.transcribe(a, language="ru", initial_prompt="Forge Vision, рилс, моушн, монтаж, аватар")
print(" ".join(x.text.strip() for x in s))
