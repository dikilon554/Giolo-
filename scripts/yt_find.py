#!/usr/bin/env python3
"""Поиск молодых русских каналов под вставки: python3 scripts/yt_find.py 2026-08-01 "тема 1" "тема 2" …
Берёт каналы до 80 видео, моложе ~1,5 лет, в среднем от 50 тыс. просмотров на ролик. Лимит: 100 поисков в день (1 тема = 1 поиск).
Сходство стиля с Forge Vision потом смотреть глазами: yt_channel.py <id> -> сетка.jpg"""
import sys
import json,subprocess,collections
from urllib.parse import urlencode
A="https://youtube.googleapis.com/youtube/v3/"
def api(m,**p): return json.loads(subprocess.run(["curl","-s","-m","20",A+m+"?"+urlencode(p)],capture_output=True).stdout)
since,qs=sys.argv[1],sys.argv[2:]
ch=collections.Counter()
for q in qs:
    r=api("search",part="snippet",q=q,type="video",relevanceLanguage="ru",regionCode="RU",order="viewCount",publishedAfter=since+"T00:00:00Z",maxResults=50)
    if "error" in r: print(r["error"]["message"][:200]);break
    for i in r["items"]: ch[i["snippet"]["channelId"]]+=1
ids=list(ch);out=[]
for k in range(0,len(ids),50):
    for c in api("channels",part="snippet,statistics",id=",".join(ids[k:k+50])).get("items",[]):
        s=c["statistics"];sub=int(s.get("subscriberCount",0));v=int(s["videoCount"]);w=int(s.get("viewCount",0))
        t=c["snippet"]["title"]+c["snippet"]["description"]
        if v<=80 and w/max(v,1)>50000 and any("а"<=x<="я" for x in t.lower()) and c["snippet"]["publishedAt"]>"2025-06": out.append((w//max(v,1),c["snippet"]["title"],sub,v,c["snippet"]["publishedAt"][:10],c["snippet"].get("customUrl"),c["id"]))
print(len(ids),"каналов;",len(out),"подходят")
for o in sorted(out,reverse=True)[:22]: print(*o,sep=" | ")
