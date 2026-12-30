"""Тихий фон для №57 и №44 (свой синтез на базе music34.py, темп как у конкурентов). python scripts/music_night.py 57|44"""
import sys,re
K=sys.argv[1]
C={'69':dict(DUR=89,BPM=96,HOOK=3.72,RISE=41.0,IMPACT=42.05,tr=-2,kick=.34,arp=.09,clap=.08),'71':dict(DUR=64,BPM=108,HOOK=3.0,RISE=20.45,IMPACT=21.5,tr=2,kick=.36,arp=.10,clap=.09),'57':dict(DUR=66,BPM=92,HOOK=5.68,RISE=42.1,IMPACT=43.18,tr=-1,kick=.55,arp=.09,clap=.16),'44':dict(DUR=66,BPM=112,HOOK=10.8,RISE=29.3,IMPACT=30.38,tr=3,kick=.28,arp=.10,clap=.07)}[K]
s=open('scripts/music34.py').read()
def r(a,b):
    global s
    assert re.search(a,s),a
    s=re.sub(a,b,s,count=1)
r(r'DUR = 62\.2; BPM = 116',f"DUR = {C['DUR']}; BPM = {C['BPM']}")
r(r'HOOK, RISE, IMPACT, OUTRO = .*',f"HOOK, RISE, IMPACT, OUTRO = {C['HOOK']}, {C['RISE']}, {C['IMPACT']}, {C['DUR']-2.5}")
r(r'mf = lambda m: 440 \* 2 \*\* \(\(m - 69\)',f"mf = lambda m: 440 * 2 ** ((m + {C['tr']} - 69)")
r(r'put\(K, tq, 0\.75\)',f"put(K, tq, {C['kick']})");r(r'put\(C, tq, 0\.25, 0\.05\)',f"put(C, tq, {C['clap']}, 0.05)");r(r'put\(x, ts, 0\.12,',f"put(x, ts, {C['arp']},")
s=re.sub(r"исходники/рилс34/[^'\"]*\.wav",f"исходники/ночь_2412/музыка_{K}.wav",s)
exec(compile(s,'music','exec'))
