#!/usr/bin/env bash
# Ставит всё для монтажа в НОВОМ контейнере: шрифты, venv с whisper/torch/opencv, модели, npm-пакеты.
# Запуск из корня репозитория: bash scripts/setup_env.sh   (повторный запуск безопасен: что есть — пропускает)
# Нужны хосты окружения giolo-drive: huggingface.co, download.pytorch.org, drive.google.com (уже разрешены).
set -u
cd "$(dirname "$0")/.."
VENV=/home/user/gigaam-venv

echo "== 1/5 шрифты"
mkdir -p ~/.fonts && cp -n assets/fonts/* ~/.fonts/ && (fc-cache -f >/dev/null 2>&1 || true)

echo "== 2/5 venv"
[ -x "$VENV/bin/python" ] || python3 -m venv "$VENV"

echo "== 3/5 пакеты"
if ! "$VENV/bin/python" -c "import torch, torchaudio, faster_whisper, cv2, transformers, hydra, sentencepiece, PIL, numpy, gdown" 2>/dev/null; then
  "$VENV/bin/pip" install -q torch==2.8.0 torchaudio==2.8.0 --index-url https://download.pytorch.org/whl/cpu || exit 1
  "$VENV/bin/pip" install -q faster-whisper==1.2.1 ctranslate2==4.9.0 transformers==4.57.1 huggingface_hub \
      hydra-core omegaconf sentencepiece onnxruntime opencv-python-headless pillow numpy scipy soundfile av requests gdown || exit 1
fi

echo "== 4/5 модели (whisper large-v3-turbo 1,6 ГБ, GigaAM-v3 0,45 ГБ)"
"$VENV/bin/python" - <<'PY'
import os
from huggingface_hub import snapshot_download
for repo, d in [("mobiuslabsgmbh/faster-whisper-large-v3-turbo", "/home/user/whisper-model"),
                ("ai-sage/GigaAM-v3", "/home/user/gigaam-model")]:
    ok = os.path.exists(d + "/config.json") and (os.path.exists(d + "/model.bin") or os.path.exists(d + "/pytorch_model.bin"))
    if not ok:
        print("качаю", repo); snapshot_download(repo, local_dir=d)
    else:
        print("есть", d)
PY

echo "== 5/5 npm (Remotion/HyperFrames)"
[ -d node_modules ] || npm install --silent

echo "ГОТОВО. Проверка: $VENV/bin/python scripts/words.py эталон/рилс35_v4_эталон.mp4"
