"""Экспорт чата Claude Code (jsonl) в читаемый Markdown: только реплики пользователя и ответы, без служебного.
python chat_export.py session.jsonl out.md"""
import json, re, sys
src, out = sys.argv[1], sys.argv[2]
EMAIL = re.compile(r'[\w.+-]+@[\w-]+\.[\w.-]+')
def clean(t):
    t = re.sub(r'<system-reminder>.*?</system-reminder>', '', t, flags=re.S)
    t = re.sub(r'<command-[a-z-]+>.*?</command-[a-z-]+>', '', t, flags=re.S)
    return EMAIL.sub('[почта скрыта]', t).strip()
rows = []
for line in open(src, encoding='utf-8'):
    try: o = json.loads(line)
    except Exception: continue
    if o.get('type') not in ('user', 'assistant') or o.get('isSidechain'): continue
    msg = o.get('message') or {}
    content = msg.get('content')
    parts = []
    if isinstance(content, str):
        parts.append(content)
    elif isinstance(content, list):
        for b in content:
            if b.get('type') == 'text': parts.append(b.get('text', ''))
            elif b.get('type') == 'image' and o['type'] == 'user': parts.append('[картинка]')
    text = clean('\n'.join(parts))
    if not text or (o['type'] == 'user' and o.get('isMeta')): continue
    rows.append((o['type'], o.get('timestamp', '')[:16].replace('T', ' '), text))
# склеить подряд идущие ответы ассистента
merged = []
for r in rows:
    if merged and merged[-1][0] == r[0] == 'assistant':
        merged[-1] = (r[0], merged[-1][1], merged[-1][2] + '\n\n' + r[2])
    else:
        merged.append(r)
with open(out, 'w', encoding='utf-8') as f:
    f.write('# Чат: обложки рилсов (27–28.11.2026)\n\nЭкспорт из сессии Claude Code. Только реплики, без служебных данных и вывода команд.\n\n')
    for who, ts, text in merged:
        f.write(f"---\n\n### {'🧑 Пользователь' if who == 'user' else '🤖 Claude'} · {ts} UTC\n\n{text}\n\n")
print(len(merged), 'реплик')
