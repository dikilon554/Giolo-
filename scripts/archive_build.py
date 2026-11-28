"""Собрать архив проекта и таблицу сверки 1:1 (размер + SHA-256 исходника и копии)."""
import hashlib, os, shutil, glob, datetime
R = '/home/user/Giolo-'; A = f'{R}/архив_2026-11-28'; U = '/root/.claude/uploads/bce5ac5d-2383-5132-bfa0-3db1d6b34f38'
UPL = {  # файл в чате -> исходное имя от пользователя / что это
 '451a8333-image.jpg': ('IMG_20261127_181014_863.jpg', 'обложка-референс FV + ChatGPT'),
 'f905e72b-image.jpg': ('IMG_20261127_181014_571.jpg', 'логотип Forge Vision'),
 '788f2d3e-image.jpg': ('IMG_20261127_181015_479.jpg', 'обложка-референс $10 000 (оба пальца вниз)'),
 'e482016e-image.jpg': ('IMG_20261127_181015_245.jpg', 'обложка-референс $30 000 (пальцы у висков)'),
 'ca730701-image.jpg': ('IMG_20261127_181015_464.jpg', 'обложка-референс $1000 (палец вбок)'),
 '7eef1e18-image.webp': ('file_0000000084ac82109cda682e2911c775.webp', 'текст «YouTube + FV = YouTube-миллионеры 2027»'),
 '68dbcd96-image.jpg': ('IMG_6674_1.JPG', 'Gen ID 1 (хромакей, руки на столе)'),
 'ca5f7765-image.jpg': ('IMG_6606_1.JPG', 'Gen ID 2 (хромакей, взгляд вправо)'),
 'd637a66a-image.jpg': ('IMG_6529_1.JPG', 'Gen ID 3 (хромакей, взгляд влево)'),
 '6393ab2f-image.jpg': ('IMG_6582_1.JPG', 'Gen ID 4 (хромакей, ровно)'),
 '928f90ac-image.jpg': ('IMG_6495_1.JPG', 'Gen ID 5 (хромакей, руки сложены)'),
 '09b6596b-VID_20261128_143230_508.mp4': ('VID_20261128_143230_508.mp4', 'рилс про мультики (моушен)'),
 '050ff60e-VID_20261128_145212_244.mp4': ('VID_20261128_145212_244.mp4', 'рилс «Удалю через 24 часа»'),
 'a9d11d55-VID_20261128_145212_612.mp4': ('VID_20261128_145212_612.mp4', 'рилс «$30 000 в месяц»'),
 'f06cd41f-image.jpg': ('markup.jpg', 'разметка: повторы полок'),
 '4a8dd051-image.jpg': ('IMG_20261128_210547_080.jpg', 'скрин сетки канала 1'),
 '23c5d65f-image.jpg': ('IMG_20261128_210547_144.jpg', 'скрин сетки канала 2'),
 'e2121875-image.jpg': ('941x1672.jpeg', 'фон, миниатюра 100×100 (не подошла), отправка 1'),
 'b447a3e7-image.jpg': ('941x1672.jpeg', 'фон, миниатюра 100×100 (не подошла), отправка 2'),
 'ff223229-image.png': ('file_00000000254482109df2f59654c8011a.png', 'чистый фон студии от ChatGPT (используется)'),
}
pairs = []  # (раздел, исходник, копия, примечание)
for f in ['CLAUDE.md', 'правила_монтажа.md', 'промпт_новый_чат.md']:
    pairs.append(('Правила', f'{R}/{f}', f'{A}/инструкции/{f}', ''))
for f in sorted(glob.glob(f'{R}/.claude/skills/**/*', recursive=True)):
    if os.path.isfile(f):
        rel = os.path.relpath(f, f'{R}/.claude/skills')
        pairs.append(('Скиллы', f, f'{A}/инструкции/skills/{rel}', rel.split('/')[0]))
for f in sorted(glob.glob(f'{R}/scripts/*.py')):
    pairs.append(('Скрипты', f, f'{A}/скрипты/{os.path.basename(f)}', ''))
FIN = sorted(glob.glob(f'{R}/обложки_2026-11-28/рилсы_drive/*.jpg') + glob.glob(f'{R}/обложки_2026-11-28/рилсы_drive/*.json')
             + glob.glob(f'{R}/обложки_2026-11-28/рилсы_drive/*.md') + glob.glob(f'{R}/обложки_2026-11-28/обложка_*.jpg')
             + glob.glob(f'{R}/обложки_2026-11-27/обложка_*.jpg') + [f'{R}/обложки_2026-11-28/слои/фон_студия_gpt.png'])
for f in FIN:
    pairs.append(('Готовые обложки', f, f'{A}/обложки/{os.path.relpath(f, R).replace("/", "__")}', ''))
for k, (orig, note) in UPL.items():
    pairs.append(('Исходники из чата', f'{U}/{k}', f'{A}/исходники_из_чата/{k.split("-")[0]}__{orig}', note))
missing = sorted(f for f in set(os.listdir(U)) - set(UPL) if not f.startswith('.'))
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as fh:
        for b in iter(lambda: fh.read(1 << 20), b''): h.update(b)
    return h.hexdigest()
rows = []; ok_all = True
for sec, s, d, note in pairs:
    os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copy2(s, d)
    ss, ds = os.path.getsize(s), os.path.getsize(d); sh, dh = sha(s), sha(d)
    ok = ss == ds and sh == dh; ok_all &= ok
    rows.append((sec, s, d, ss, ds, sh, ok, note))
created = []
for f in sorted(glob.glob(f'{A}/чат/*') + glob.glob(f'{A}/окружение/*')):
    created.append((os.path.relpath(f, A), os.path.getsize(f), sha(f)))
def human(n):
    for u in ['Б', 'КБ', 'МБ', 'ГБ']:
        if n < 1024 or u == 'ГБ': return f'{n:.0f} {u}' if u == 'Б' else f'{n:.1f} {u}'
        n /= 1024
with open(f'{A}/СВЕРКА.md', 'w', encoding='utf-8') as o:
    o.write(f'# Сверка архива 1:1\n\nСоздано: {datetime.datetime.now(datetime.UTC):%Y-%m-%d %H:%M} UTC. Для каждого файла сравнены размер в байтах и SHA-256 исходника и копии.\n\n')
    o.write('## Итог по разделам\n\n| Раздел | Файлов | Вес исходников | Вес копий | Совпало 1:1 |\n|---|---:|---:|---:|---:|\n')
    for sec in dict.fromkeys(r[0] for r in rows):
        rs = [r for r in rows if r[0] == sec]
        o.write(f'| {sec} | {len(rs)} | {human(sum(r[3] for r in rs))} | {human(sum(r[4] for r in rs))} | {sum(r[6] for r in rs)}/{len(rs)} |\n')
    o.write(f'| **Всего скопировано** | **{len(rows)}** | **{human(sum(r[3] for r in rows))}** | **{human(sum(r[4] for r in rows))}** | **{sum(r[6] for r in rows)}/{len(rows)}** |\n')
    o.write(f'| Создано заново (чат, окружение) | {len(created)} | — | {human(sum(c[1] for c in created))} | — |\n\n')
    o.write(f'**Результат: {"✅ все файлы совпадают 1:1" if ok_all else "❌ есть расхождения"}.**')
    if missing: o.write(f' Не сопоставлены файлы чата: {", ".join(missing)}.')
    o.write('\n\n## Пофайловая таблица\n\n| # | Раздел | Исходник | Копия в архиве | Байт (исх.) | Байт (копия) | SHA-256 (первые 12) | 1:1 | Примечание |\n|---:|---|---|---|---:|---:|---|:-:|---|\n')
    for i, (sec, s, d, ss, ds, sh, ok, note) in enumerate(rows, 1):
        src = s.replace(R + '/', '').replace(U, 'чат:uploads')
        o.write(f'| {i} | {sec} | `{src}` | `{os.path.relpath(d, A)}` | {ss} | {ds} | `{sh[:12]}` | {"✅" if ok else "❌"} | {note} |\n')
    # весь проект по папкам (без .git и архива)
    o.write('\n## Весь проект: количество и вес по папкам\n\n| Папка | Файлов | Вес |\n|---|---:|---:|\n')
    tot_n = tot_s = 0
    for top in sorted(os.listdir(R)):
        if top in ('.git',): continue
        pth = f'{R}/{top}'; n = sz = 0
        for dp, dn, fn in os.walk(pth):
            dn[:] = [x for x in dn if x != '__pycache__']
            for f in fn: n += 1; sz += os.path.getsize(os.path.join(dp, f))
        if os.path.isfile(pth): n, sz = 1, os.path.getsize(pth)
        tot_n += n; tot_s += sz
        o.write(f'| `{top}` | {n} | {human(sz)} |\n')
    o.write(f'| **Итого** | **{tot_n}** | **{human(tot_s)}** |\n\n')
    o.write('Ролики из папки Drive «ОБЛОЖКИ НА РИЛС» (`обложки_2026-11-28/drive/*.mp4`, 5 шт., 82 МБ) лежат в рабочей папке, но не в git — они остаются на Drive.\n')
    o.write('\n## Созданы заново (своего исходника нет)\n\n| Файл | Байт | SHA-256 (первые 12) |\n|---|---:|---|\n')
    for f, n, h in created: o.write(f'| `{f}` | {n} | `{h[:12]}` |\n')
print('copied', len(rows), 'ok', sum(r[6] for r in rows), 'missing', missing)
