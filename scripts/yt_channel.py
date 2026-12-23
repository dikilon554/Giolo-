#!/usr/bin/env python3
"""Канал YouTube -> данные и обложки для моушна.
  python3 scripts/yt_channel.py @astrawayhello [сколько=50] [папка]
Ключ подставляет окружение giolo-drive (Network secrets), в коде его нет.
Результат: <папка>/данные.json (ролики по убыванию просмотров), обложки NN_<id>.jpg, аватар.jpg, сетка.jpg"""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlencode
from PIL import Image, ImageDraw, ImageFont
API = "https://youtube.googleapis.com/youtube/v3/"

def get(url, out=None):
    r = subprocess.run(["curl", "-sS", "-m", "20", "--fail-with-body", url] + (["-o", out] if out else []), capture_output=True)
    if r.returncode:
        if out: return False
        sys.exit("Ошибка YouTube: " + (r.stdout or r.stderr).decode()[:400])
    return True if out else json.loads(r.stdout)

def api(m, **p): return get(API + m + "?" + urlencode(p))

def short(n):
    if n >= 1e6: return f"{n/1e6:.1f}".replace(".0", "").replace(".", ",") + " млн"
    return f"{n//1000} тыс." if n >= 1000 else str(n)

def subs(n):
    if n < 1000: return str(n)
    a, u = (n/1e6, " млн") if n >= 1e6 else (n/1e3, " тыс.")
    return f"{a:.3g}".replace(".", ",") + u

def main():
    h = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 50
    d = sys.argv[3] if len(sys.argv) > 3 else "исходники/каналы/" + h.strip("@")
    os.makedirs(d, exist_ok=True)
    key = {"id": h} if h.startswith("UC") else {"forHandle": h}
    it = api("channels", part="snippet,statistics,contentDetails", hl="ru", **key).get("items")
    if not it: sys.exit("Канал не найден: " + h)
    c = it[0]; ids = []; tok = ""
    while len(ids) < n:
        p = api("playlistItems", part="contentDetails", maxResults=50, playlistId=c["contentDetails"]["relatedPlaylists"]["uploads"], **({"pageToken": tok} if tok else {}))
        ids += [i["contentDetails"]["videoId"] for i in p["items"]]; tok = p.get("nextPageToken")
        if not tok: break
    ids = ids[:n]; vs = []
    for k in range(0, len(ids), 50):
        for v in api("videos", part="snippet,statistics,contentDetails", hl="ru", id=",".join(ids[k:k+50]))["items"]:
            s = v["statistics"]; q = int(s.get("viewCount", 0))
            vs.append(dict(id=v["id"], название=v["snippet"]["localized"]["title"], просмотры=q, коротко=short(q), лайки=int(s.get("likeCount", 0)),
                           комментарии=int(s.get("commentCount", 0)), дата=v["snippet"]["publishedAt"][:10], длительность=v["contentDetails"]["duration"]))
    vs.sort(key=lambda v: -v["просмотры"])
    def cover(a):
        k, v = a; f = f"{d}/{k:02d}_{v['id']}.jpg"
        v["обложка"] = f if any(get(f"https://i.ytimg.com/vi/{v['id']}/{q}.jpg", f) for q in ("maxresdefault", "hqdefault")) else None
    with ThreadPoolExecutor(8) as e: list(e.map(cover, enumerate(vs[:24], 1)))
    get(c["snippet"]["thumbnails"]["high"]["url"], f"{d}/аватар.jpg")
    s = c["statistics"]
    json.dump(dict(канал=c["snippet"]["title"], id=c["id"], подписчики=int(s.get("subscriberCount", 0)), подписчики_коротко=subs(int(s.get("subscriberCount", 0))), видео=int(s["videoCount"]), ролики=vs),
              open(f"{d}/данные.json", "w"), ensure_ascii=False, indent=1)
    im = Image.new("RGB", (1960, 1330), "#0f0f0f"); g = ImageDraw.Draw(im)
    F = lambda z: ImageFont.truetype("DejaVuSans.ttf", z)
    if os.path.exists(f"{d}/аватар.jpg"):
        a = Image.open(f"{d}/аватар.jpg").convert("RGB").resize((60, 60)); m = Image.new("L", (240, 240)); ImageDraw.Draw(m).ellipse((0, 0, 239, 239), fill=255); im.paste(a, (20, 10), m.resize((60, 60)))
    g.text((96, 20), f"{c['snippet']['title']} · {subs(int(s.get('subscriberCount', 0)))} подписчиков · {s['videoCount']} видео", "white", F(34))
    for k, v in enumerate(vs[:12]):
        x, y = 20 + k % 4 * 485, 80 + k // 4 * 415
        if v.get("обложка"):
            t = Image.open(v["обложка"]).convert("RGB")
            w, hh = t.size; ch = min(hh, w * 9 // 16); t = t.crop((0, (hh-ch)//2, w, (hh+ch)//2)); im.paste(t.resize((465, 262)), (x, y))
        a = v["название"]
        while g.textlength(a, F(22)) > 460: a = a[:-2].rstrip("… ") + "…"
        g.text((x, y+272), a, "white", F(22)); g.text((x, y+304), f"{v['коротко']} · {v['дата']}", "#aaaaaa", F(22))
    im.save(f"{d}/сетка.jpg", quality=90)
    print(c["snippet"]["title"], s.get("subscriberCount"), "подп.; роликов", len(vs), "->", d)
    for v in vs[:5]: print(v["коротко"], v["дата"], v["название"][:80])
main()
