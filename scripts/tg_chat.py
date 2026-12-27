#!/usr/bin/env python3
"""Личная связь с пользователем через отдельного Telegram-бота (токен: переменная TG_CHAT_TOKEN).
  check            проверить токен
  pair [сек=7000]  напечатать код (при перезапуске тот же) и ждать его в боте; запомнить этот чат
  wait [сек=7000]  ждать сообщение от СВОЕГО чата; напечатать его и выйти (запускать в фоне)
  send "текст" [файл…]   ответить (файл до 50 МБ)
Чужие сообщения молча отбрасываются. Номер чата хранится вне git: ~/.tg_chat.json"""
import json, os, secrets, subprocess, sys, time
from pathlib import Path
S = Path.home() / ".tg_chat.json"
st = json.loads(S.read_text()) if S.exists() else {}
T = os.environ.get("TG_CHAT_TOKEN") or sys.exit("Нет TG_CHAT_TOKEN в окружении")
B = os.environ.get("TG_API", "https://api.telegram.org")

def save(): S.write_text(json.dumps(st)); S.chmod(0o600)
def curl(url, form=(), t=70):
    # адрес с токеном идёт через stdin, чтобы не светиться в списке процессов
    cmd = ["curl", "-sS", "-m", str(t), "-K", "-"]
    for k, v, f in form: cmd += ["-F" if f else "--form-string", f"{k}={v}"]
    return subprocess.run(cmd, input=f'url = "{url}"'.encode(), capture_output=True).stdout
def api(m, form=(), t=70):
    try: r = json.loads(curl(f"{B}/bot{T}/{m}", form, t))
    except ValueError: return None
    # временный сбой Telegram (5xx, 429): слушатель ждёт и пробует снова, остальное честно падает
    if not r.get("ok") and m == "getUpdates" and (r.get("error_code", 0) >= 500 or r.get("error_code") == 429): time.sleep(10); return None
    if not r.get("ok"): sys.exit("Telegram: " + r.get("description", "ошибка"))
    return r["result"]
def updates(end):
    while (left := end - time.time()) > 0:
        w = int(max(1, min(50, left)))
        r = api("getUpdates", [("timeout", w, 0), ("offset", st.get("offset", 0), 0)], w + 15)
        if r is None: time.sleep(3); continue
        for u in r:
            st["offset"] = u["update_id"] + 1; save()
            if "message" in u: yield u["message"]
def send(text, files=()):
    for i in range(0, len(text), 4000): api("sendMessage", [("chat_id", st["chat"], 0), ("text", text[i:i+4000], 0)])
    for f in files: api("sendDocument", [("chat_id", st["chat"], 0), ("document", "@" + f, 1)], 300)
def fetch(m):
    for k in ("document", "video", "voice", "audio", "video_note", "photo"):
        if k in m:
            o = m[k][-1] if k == "photo" else m[k]
            if o.get("file_size", 0) > 20*1024*1024: return f"[{k} {o['file_size']/1048576:.1f} МБ, id {m['message_id']}: больше 20 МБ, бот скачать не может: просить через Drive]"
            p = api("getFile", [("file_id", o["file_id"], 0)])["file_path"]
            d = Path("исходники/из_телеграма"); d.mkdir(parents=True, exist_ok=True)
            out = d / f"{m['message_id']}_{Path(p).name}"; out.write_bytes(curl(f"{B}/file/bot{T}/{p}", t=300))
            return f"[{k}: {out}]"
    return ""

c = sys.argv[1] if len(sys.argv) > 1 else "check"
if c == "check": print("Бот @" + api("getMe")["username"], "| чат привязан" if "chat" in st else "| чат не привязан")
elif c == "pair":
    code = st.setdefault("code", str(secrets.randbelow(900000) + 100000)); save(); print("КОД:", code, flush=True)
    for m in updates(time.time() + float(sys.argv[2] if len(sys.argv) > 2 else 7000)):
        if m["chat"]["type"] == "private" and m.get("text", "").strip() == code:
            st["chat"] = m["chat"]["id"]; st.pop("code", None); save(); send("Готово, связь есть. Пиши сюда."); print("привязан"); break
    else: print("код не пришёл")
elif "chat" not in st: sys.exit("Сначала pair")
elif c == "send": send(sys.argv[2], sys.argv[3:]); print("отправлено")
elif c == "wait":  # ждёт первое сообщение, потом собирает всю пачку, пока не станет тихо 40 с
    end = time.time() + float(sys.argv[2] if len(sys.argv) > 2 else 7000); got = False
    while True:
        for m in updates(time.time() + 40 if got else end):
            if m["chat"]["id"] != st["chat"]: continue
            print("СООБЩЕНИЕ:", m.get("text") or m.get("caption") or "", fetch(m), flush=True); got = True; break
        else: break
    if not got: print("тихо")
