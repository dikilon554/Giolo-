"""Генератор рилсов №39, №40, №42 (v3, 19.12.2026, по материалам пользователя).
Шаги:  python scripts/gen_reel.py NN html   → hf_ui_test/compositions/{cardsNN,gptNN,fvNN,introNN}.html
       рендер: cd hf_ui_test && bash mkidx.sh <id> <длит> && node ../.agents/skills/hyperframes/scripts/plugin-cli.mjs render --output out/<id>.mp4
       OUT_NAME=рилсNN_v3 python scripts/gen_reel.py NN build  → монтаж_2026-12-19/рилсNN/<OUT_NAME>.mp4
Канал — по скринам пользователя (обложки и цифры со скринов), «про что ролик» — вариант Б,
сетка стилей Forge Vision — все 59 стилей по записи программы (assets/thumbs/fv/sNN.png),
рост просмотров — скрин Studio пользователя (40, 42) или линия без цифр (39).
Звук: apad перед каждым loudnorm (правило 18.12, иначе обрезается CTA).
"""
import json, os, re, sys, subprocess, wave, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = "/home/user/Giolo-"; S = f"{ROOT}/исходники"; HFD = f"{ROOT}/hf_ui_test"; HF = f"{HFD}/out"; CMP = f"{HFD}/compositions"
FM = f"{ROOT}/assets/fonts/Montserrat_800ExtraBold.ttf"; MX = f"{ROOT}/assets/fonts/Manrope_800ExtraBold.ttf"; MS = f"{ROOT}/assets/fonts/Manrope_600SemiBold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SR = 48000; N = "fps=30,format=yuv420p,setsar=1"

# все стили Forge Vision в порядке приложения (запись fv_checklist.mp4, 19.12)
STYLES = ["Свой стиль", "Фотореализм", "Документальный", "Ретро фото: 1900–40-е ч/б", "Ретро фото: 60-е", "Ретро фото: 70-е",
          "Ретро фото: 80-е", "Ретро фото: 90-е", "Ретро фото: эпоха по датам", "Кино", "3D-мультфильм", "Аниме",
          "Акварель", "Комикс", "Живопись", "Карандаш", "Минималистичные человечки", "Классический мультфильм",
          "Научпоп (флэт)", "Что, если… (мульт)", "Бизнес-мульт", "Дудл-мультик", "2D-мультсериал", "Пластилин",
          "Бумажная диорама", "Ретро-мульт 1930-х", "Сатирический мульт", "Low-poly 3D", "2.5D комикс-анимация", "Белая доска",
          "Коллаж", "Аниме 90-х", "Мрачный комикс", "Ротоскоп", "Манга", "Нуар", "Тёмное фэнтези", "Аниме-сказка", "Чиби",
          "Киберпанк", "Пиксель-арт", "Вебтун", "Ретро-комикс", "Стикмен мрачный", "Стикмен мелом", "Старое фото", "Гуашь (книжка)",
          "Мрачная история", "Витраж", "Тушь (Восток)", "Японская гравюра", "Старинная гравюра", "Человечки-история", "Стикмен цветной",
          "Стикмен-экшен", "Стикмен в тетради", "Стикмен 3D", "Фасолька", "Зомби-выживание"]
GTOP, PITCH, CY = 1370, 273, 117          # сетка в fv: верх, шаг ряда, центр карточки от верха ряда
COLX = [205, 540, 875]
def style_xy(i, scroll):                   # точка клика по стилю на экране при прокрутке scroll
    r, c = divmod(i, 3); return COLX[c], 320 + GTOP + r * PITCH + CY - scroll
def scroll_for(i, y=980):                  # прокрутка, при которой стиль i стоит на экране на высоте y
    return 320 + GTOP + (i // 3) * PITCH + CY - y

CFG = {
 "39": dict(
    dur=59.09, theme="light", avdark=True, subs="phrase", music=(f"{S}/рилс39/drive/музыка_напряг.mp4", 0.0, -27),
    topic="Как пережить зомби-апокалипсис", style=58,
    q1=None, q2="Напиши сценарий для минутного ролика: как пережить зомби-апокалипсис",
    text="Пять правил, которые помогут пережить зомби-апокалипсис. Выживает не самый сильный, а самый внимательный. Номер один. Никогда не шуми. Зомби могут не видеть тебя, но любой громкий звук выдаст твое местоположение. Номер два. Не выходи ночью: в темноте ты не заметишь их первым. Номер три. Запасай воду, а не только еду: без воды не протянешь и трёх дней. Номер четыре. Всегда знай, куда бежать: в каждом укрытии должен быть второй выход. Номер пять. Не оставайся один. Вдвоём проще и спать по очереди, и отбиться.",
    feat=dict(t0=5.8, t1=9.6, label="Только нейросеть", head="Без лица и камеры", rows=[("Без лица", 6.1, "face"), ("Без камеры", 6.9, "cam"), ("Без своего голоса", 7.9, "mic")]),
    av=[(0, 5.8), (9.6, 16.1), (49.8, 53.0)], pills=[("Сохрани видео", 9.7, 13.6, 300)],
    ch=dict(name="Записки выжившего", meta="55,7 тыс. подписчиков · 27 видео", click=0, vids=[
        ("Как пережить зомби-апокалипсис? Пособие для выживания", 2.3, "млн"), ("Как пережить ядерный апокалипсис? Двенадцать лет в бункере", 1, "млн"),
        ("Жизнь после конца света – зомби-апокалипсис. ФИНАЛ", 709, "тыс."), ("Как восстановить цивилизацию после зомби-апокалипсиса?", 406, "тыс."),
        ("Как выжить после зомби-апокалипсиса и восстановить цивилизацию?", 314, "тыс."), ("Как пережить ЧУМУ? Средневековая чума – ты бы выжил", 257, "тыс.")]),
    c=(16.1, 20.2), hiT=18.7, pl=(20.2, 22.9), c2=(22.9, 26.3), c2rows=(23.6, 25.0), clickT=26.0,
    ab=(26.3, 28.9), abcap=["Зомби-апокалипсис", "Как выжить в первый день", "Пособие по шагам"], abmark="зомби-апокалипсис", abT=27.6,
    gp=(28.9, 34.0), gq2=1.0, gcopy=4.3,
    fv=(34.0, 43.0), intro=dict(dur=4.25, tag="Машина по производству контента", tagT=1.8, chips=[]),
    fvt=dict(field=4.35, paste=4.55, s1=4.9, fmt=6.2, scroll=[(6.35, 7.75, "end")], sty=7.9, cre=8.35),
    tm=(43.0, 44.0), rd=(44.0, 46.4), rss=3.4, up=(46.4, 48.3), gr=(48.3, 49.8), dy=None, pr=(53.0, 56.7), cta=56.7),
 "40": dict(
    dur=66.76, theme="light", subs="phrase", music=(f"{S}/рилс40/drive/видео_583.mp4", 35.5, -28),
    topic="Как проходил день древнего человека", style=52,
    q1="Придумай 5 идей роликов в духе этого канала", q2="Сценарий по второй идее: как проходил день древнего человека",
    ideas=["Как древние люди спасались от холода", "Как проходил день древнего человека", "Почему древние люди боялись темноты", "Как люди научились добывать огонь", "Что ели люди каменного века"],
    text="Как на самом деле проходил день древнего человека? Мы привыкли думать, что люди каменного века целыми днями сидели в пещерах. Но самое интересное: большую часть времени занимал не отдых, а поиск еды. Нужно было добыть воду, развести огонь, изготовить орудия и защититься от хищников. А когда наступала ночь, вся группа собиралась у костра. Там делили еду, чинили одежду и рассказывали истории. Так, день за днём, из этих простых забот и сложилась жизнь, какой мы её знаем.",
    feat=None, inc=(1.0, 3.05), av=[(0, 1.0), (3.05, 15.4), (57.3, 60.5)], pills=[("Сохрани видео", 9.5, 14.2, 300)],
    ch=dict(name="Тук", meta="7,26 тыс. подписчиков · 51 видео", click=0, vids=[
        ("Как древние люди спали в ледниковый период и не замерзали", 1.2, "млн"), ("Почему люди 300 000 лет жили в каменном веке", 379, "тыс."),
        ("Зачем мужчинам борода, если люди потеряли почти всю шерсть?", 278, "тыс."), ("Как древние люди выживали в лютые морозы", 181, "тыс."),
        ("Что делали люди, когда дождь не прекращался неделями", 155, "тыс."), ("Почему хищники не нападают на спящих людей", 89, "тыс."),
        ("Чем древние люди занимались по ночам?", 58, "тыс."), ("Как люди поняли, что пищу нужно готовить", 40, "тыс."),
        ("Почему древние люди покинули Африку и едва не исчезли", 34, "тыс.")]),
    c=(15.4, 20.5), hiT=19.9, clickT=None, pl=(20.5, 22.6), c2=None,
    ab=(22.6, 24.2), abcap=["Каменный век", "Как спали древние люди", "Мороз −25° в пещере"], abmark="в ледниковый период", abT=23.0,
    gp=(24.2, 33.7), gq1=1.2, gq2=4.6, gcopy=8.8,
    fv=(33.7, 43.7), intro=dict(dur=5.4, tag="ОДНА ПРОГРАММА", tagT=4.35, chips=[("Картинка", 2.7, "img"), ("Озвучка", 3.4, "mic"), ("Монтаж", 3.9, "cut")]),
    fvt=dict(field=5.5, paste=5.65, s1=6.0, fmt=6.8, scroll=[(6.95, 8.3, "end")], sty=8.45, cre=8.85),
    tm=(43.7, 44.6), rd=(44.6, 47.1), rss=9.0, hold=(46.85, 2.0), up=(47.1, 48.6),
    dy=dict(t0=48.6, t1=52.7, head="По 2 ролика в день", ht=49.3, rows=[("Без лимитов", 51.6), ("Без токенов", 52.2)]),
    gr=(52.7, 57.3), grlab="Просмотры и доход", pr=(60.5, 64.3), cta=64.3),
 "42": dict(
    dur=73.41, theme="light", subs="phrase", music=None,
    topic="Технологии древних, которые удивляют учёных", style=1,
    q1="Предложи 5 тем для роликов, похожих на этот канал", q2="Сценарий по второй теме: технологии древних, которые удивляют учёных",
    ideas=["Как на самом деле строили пирамиды", "Технологии древних, которые удивляют учёных", "Затерянные города в джунглях", "Что скрывает легенда об Атлантиде", "Как жили люди в Помпеях"],
    text="Древние цивилизации умели то, что до сих пор удивляет учёных. Египтяне поднимали многотонные каменные блоки без современной техники. А древние греки создали Антикитерский механизм — сложнейшее устройство для расчёта движения небесных тел. Его называют древнейшим аналогом компьютера. Римляне варили бетон, который от морской воды становится только крепче. А в Индии стоит железная колонна, которая не ржавеет уже полторы тысячи лет. Похоже, древние знали гораздо больше, чем мы привыкли думать.",
    feat=dict(t0=15.6, t1=19.9, label="Подработка", head="Без продаж", rows=[("Ничего не продаёшь", 15.7, "no"), ("20–45 минут в день", 16.4, "clock")]),
    inc=(6.2, 9.45), av=[(0, 6.2), (9.45, 15.6), (19.9, 26.0), (64.0, 67.2)], pills=[("Сохрани видео", 22.2, 25.9, 300)],
    ch=dict(name="Astraway", meta="1,7 млн подписчиков · 480 видео", click=2, vids=[
        ("УНИЧТОЖЕНИЕ ПОМПЕЙ: Самое страшное извержение Античности", 11, "млн"), ("Древние сооружения, которые мы не можем объяснить", 10, "млн"),
        ("УТЕРЯННЫЕ ТЕХНОЛОГИИ: Тайны исчезнувших цивилизаций", 10, "млн"), ("Атлантида и другие легендарные города", 9, "млн"),
        ("КАТАКЛИЗМИЧЕСКИЕ СОБЫТИЯ | Катастрофы, которые сформировали человечество", 8, "млн"), ("Звездное путешествие: Чудеса Солнечной системы", 7.9, "млн")]),
    c=(26.0, 30.5), hiT=29.3, clickT=None, pl=(30.5, 32.8), c2=None,
    ab=(32.8, 34.3), abcap=["Древние цивилизации", "Утерянные технологии", "Загадки истории"], abmark="УТЕРЯННЫЕ ТЕХНОЛОГИИ", abT=33.1,
    gp=(34.3, 44.0), gq1=1.0, gq2=5.0, gcopy=8.9,
    fv=(44.0, 52.7), intro=dict(dur=3.6, tag="РОЛИК СОБИРАЕТСЯ САМ", tagT=2.6, chips=[("Картинка", 2.7, "img"), ("Озвучка", 2.95, "mic"), ("Монтаж", 3.2, "cut")]),
    fvt=dict(field=3.75, paste=4.3, s1=4.6, s1v=700, fmt=6.1, scroll=[], sty=6.75, cre=7.75),
    tm=None, rd=(52.7, 55.5), rss=0.0, hold=(55.38, 2.0), holdmute=True, up=(55.5, 57.5),
    dy=dict(t0=57.5, t1=61.4, head="Выкладывай регулярно", ht=57.6, rows=[("Без лимитов", 58.3), ("Ролики каждый день", 59.8)]),
    gr=(61.4, 64.0), grlab="Просмотры и выплаты", pr=(67.2, 71.0), cta=71.0),
 "25": dict(
    dur=47.10, theme="light", subs="phrase", music=None,
    topic="Как лечили болезни 5000 лет назад", style=1,
    q1=None, q2="Напиши сценарий для минутного ролика: как лечили болезни 5000 лет назад",
    text='Представь, что ты заболел 5000 лет назад. У тебя высокая температура, сильная боль и слабость. Но больниц, таблеток и врачей в привычном понимании еще не существует. Как же люди пытались вылечиться? В древности болезни часто считали наказанием богов или воздействием злых духов. Поэтому первым делом люди обращались к шаманам и жрецам. Те проводили странные ритуалы, читали заклинания и пытались изгнать болезни с тела.',
    av=[(0, 2.0), (37.75, 40.3)], pills=[],
    ch=dict(name="Incognito files", meta="15,8 тыс. подписчиков · 18 видео", click=0, vids=[('Как Эскимосы Выживали Среди Белых Медведей', 4.2, 'млн'), ('Как В Средневековом Замке Было +22°C', 3.5, 'млн'), ('6 замков, которые невозможно взять штурмом', 2.1, 'млн'), ('Как Римляне Перехитрили Армии в 10 Раз Больше', 1.8, 'млн'), ('Как древние римляне грелись зимой', 695, 'тыс.'), ('Как Спящие Римляне Разбивали Армии', 687, 'тыс.'), ('6 Древних Кораблей, Которые Невозможно Потопить', 416, 'тыс.'), ('6 Древних Мостов надёжнее современных', 230, 'тыс.'), ('9 римских изобретений', 150, 'тыс.'), ('Почему железо стоило дороже золота', 89, 'тыс.'), ('8 жутких находок на дне океана', 73, 'тыс.'), ('Что скрывают самые опасные острова', 42, 'тыс.')]),
    c=(2.0, 8.05), hiT=4.6, clickT=None, c2=None, tight=True, nonote=True,
    pl=(8.05, 11.15), gp=(11.15, 18.8), gq2=0.6, gcopy=6.85,
    fv=(18.8, 26.95), intro=dict(dur=2.0, tag="Ролик из текста", tagT=0.9, chips=[]),
    fvt=dict(field=2.1, paste=2.2, s1=2.6, s1v=700, fmt=3.8, scroll=[], sty=5.0, cre=6.2),
    tm=None, rd=(26.95, 31.55), rss=20.0, up=(31.55, 33.2),
    globe=(33.2, 35.65), countries=["США", "Германия", "Бразилия", "Индия", "Япония", "Мексика"],
    pins=[[39, -98, .35], [51, 10, .6], [-10, -52, .85], [21, 78, 1.1], [36, 138, 1.35], [23, -102, 1.6], [55, 37, 1.8], [-25, 134, 2.0]],
    inc2=(35.65, 37.75), pr=(40.3, 44.0), cta=44.0),
 "5k": dict(
    dur=57.60, theme="light", subs="phrase", music=None,
    topic="Каждый ранг в Римской империи", style=52,
    text='Как живет человек на каждом ранге в Римской империи? Раб. Ты просыпаешься еще до рассвета, работаешь на хозяина с утра до ночи и мечтаешь хотя бы об одном выходном. У тебя нет ни свободы, ни собственных прав. Бедняк. Ты живешь в тесной многоэтажке, ешь хлеб с кашей и каждый день борешься за выживание. Один неудачный месяц, и ты можешь остаться без еды. Ремесленник. У тебя есть собственная мастерская, постоянные клиенты и небольшой заработок. Жизнь уже не такая тяжелая, но разбогатеть почти невозможно. Богатый торговец. Ты владеешь магазинами, рабами и большими складами. У тебя просторный дом, дорогая одежда и возможность путешествовать. Сенатор. Ты входишь в число самых влиятельных людей империи. Огромные поместья, перы, слуги и власть, о которой остальные могут только мечтать. Но есть один ранг, на котором ты можешь управлять судьбой миллионов.',
    inc=(1.95, 4.0), av=[(0, 1.95), (4.0, 7.0), (47.6, 50.4)], pills=[("≈ 15 минут на ролик", 39.75, 42.95, 300)],
    ch=dict(name="POVrank", meta="76,2 тыс. подписчиков · 68 видео", click=8, vids=[
        ("Your Life as Every Rank in Pablo Escobar's Medellín Cartel", 1, "млн"), ("Your Life as Every Rank in North Korea's Army", 950, "тыс."),
        ("Your Life as Every Rank in the Mafia", 644, "тыс."), ("Your Life as Every Rank in the Yakuza", 552, "тыс."),
        ("Your Life as Every SWAT Rank", 505, "тыс."), ("Your Life as Every Rank in the Hells Angels", 504, "тыс."),
        ("Your Life as a SWAT Operator", 501, "тыс."), ("Every Rank in a Mexican Cartel", 451, "тыс."),
        ("Every Rank in the Roman Empire", 379, "тыс."), ("Your Life as Every Rank in Ancient Egypt", 371, "тыс."),
        ("Your Life as Every Rank in the Chinese Communist Party", 365, "тыс."), ("Your Life as Every Rank in the KGB", 342, "тыс.")]),
    c=(7.0, 15.4), hiT=12.2, clickT=None, c2=None,
    feats=[dict(t0=15.4, t1=19.1, label="Главное", head="Рисовать не нужно", rows=[("Без художника", 17.45, "img"), ("Без аниматора", 18.2, "cut")]),
           dict(t0=29.3, t1=34.4, label="Три шага", head="Как сделать ролик", rows=[("Вставь текст", 29.7, "img"), ("Выбери формат и стиль", 31.3, "cut"), ("Нажми кнопку", 33.2, "clock")])],
    fv=(19.1, 29.3), intro=dict(dur=3.8, tag="Машина по производству контента", tagT=1.7, chips=[]),
    fvt=dict(field=3.95, paste=4.1, s1=4.45, fmt=4.9, scroll=[(5.1, 7.9, "end")], sty=8.5, cre=9.75),
    tm=None, rd=(39.6, 43.0), rss=0.3, up=None,
    dy=dict(t0=34.4, t1=39.6, label="Остальное — сам софт", head="Делает за тебя", ht=34.6, rows=[("Картинка", 36.5, "img"), ("Анимация", 37.3, "cut"), ("Озвучка", 38.3, "mic"), ("Монтаж", 39.0, "cut")]),
    ideas_cards=dict(t0=43.0, t1=45.5, label="Тот же формат", head="Новые темы", items=[("Каждый ранг в армии Наполеона", "Солдат", "Император", 43.15), ("Каждый ранг у викингов", "Раб", "Ярл", 43.55), ("Каждый ранг на пиратском корабле", "Юнга", "Капитан", 43.95)]),
    inc2=(45.5, 47.6), pr=(50.4, 54.4), cta=54.4),
 "dn": dict(
    dur=51.03, theme="light", subs="phrase", music=None,
    topic="Последний день Помпей", style=1,
    text='Представь, ты просыпаешься обычным утром, выходишь на улицу, а через несколько часов твой город перестает существовать. В нескольких километрах находится вулкан Везувий. Внезапно он начинает извергаться. В небо взлетает гигантский столб пепла, а затем на город обрушиваются раскаленные камни и вулканический пепел. Улицы погружаются во тьму. Люди пытаются бежать, но выбраться удается далеко не всем.',
    av=[(0, 6.96)], pills=[],
    zeros=dict(t0=6.96, t1=12.17, label="Первые ролики", head="Почти ноль", head2="Это нормально", t2=9.75, views=[12, 27, 10, 18, 30, 14], img=True),
    gr=(12.17, 16.30), grlab="Просмотры · 2 недели",
    dy=dict(t0=16.30, t1=22.20, label="Что важно", head="2 ролика в день", ht=16.6, rows=[("Ролик утром", 16.75, "clock"), ("Ролик вечером", 18.9, "clock"), ("Без твоего участия", 21.0, "no")]),
    feats=[dict(t0=22.20, t1=25.95, label="Раньше", head="Один ролик — это", rows=[("Неделя работы", 22.55, "clock"), ("Целая команда", 25.0, "face")])],
    fv=(25.95, 32.96), intro=dict(dur=2.0, tag="Нужен только сценарий", tagT=0.9, chips=[]),
    fvt=dict(field=2.75, paste=3.05, s1=3.6, s1v=700, fmt=4.1, scroll=[], sty=4.75, cre=5.5),
    tm=None, rd=(32.96, 39.86), rss=13.65, up=None,
    dark_inc=True, inc2=(39.86, 42.50), pr=(42.50, 46.70), cta=46.70),
 "op": dict(
    dur=39.30, theme="light", subs="phrase", music=None,
    topic="Как эскимосы выживали в −40", style=1,
    q1=None, q2="Напиши сценарий для Shorts: как эскимосы выживали среди белых медведей в −40",
    text='Минус сорок. Вокруг только снег и белые медведи. Как эскимосы здесь выживали? Дом они строили из снежных блоков. Вход делали ниже пола, чтобы холод не поднимался внутрь. Горела лампа на тюленьем жире, и в иглу становилось тепло. Одежду шили из оленьих шкур в два слоя. А о медведе первыми предупреждали собаки. Они лаяли, и охотники хватали копья.',
    av=[(0, 6.68)], pills=[],
    ch=dict(name="Incognito files", meta="15,8 тыс. подписчиков · 18 видео", click=0, vids=[('Как Эскимосы Выживали Среди Белых Медведей', 4.2, 'млн'), ('Как В Средневековом Замке Было +22°C', 3.5, 'млн'), ('6 замков, которые невозможно взять штурмом', 2.1, 'млн'), ('Как Римляне Перехитрили Армии в 10 Раз Больше', 1.8, 'млн'), ('Как древние римляне грелись зимой', 695, 'тыс.'), ('Как Спящие Римляне Разбивали Армии', 687, 'тыс.'), ('6 Древних Кораблей, Которые Невозможно Потопить', 416, 'тыс.'), ('6 Древних Мостов надёжнее современных', 230, 'тыс.'), ('9 римских изобретений', 150, 'тыс.'), ('Почему железо стоило дороже золота', 89, 'тыс.'), ('8 жутких находок на дне океана', 73, 'тыс.'), ('Что скрывают самые опасные острова', 42, 'тыс.')]),
    c=(6.68, 10.75), hiT=9.2, clickT=None, c2=None,
    gp=(10.75, 15.55), gq2=0.2, gcopy=3.95,
    fv=(15.55, 23.10), intro=dict(dur=4.0, tag="Дальше всё делает сам", tagT=1.9, chips=[]),
    fvt=dict(field=4.15, paste=4.4, s1=5.05, s1v=700, fmt=5.5, scroll=[], sty=6.05, cre=6.75),
    dark_inc=True,
    tight=True, nonote=True, rdsubs=True,
    tm=(23.10, 24.50), rd=(24.50, 27.90), rss=4.6, up=(27.90, 29.15),
    inc2=(29.15, 30.66), pr=(30.66, 35.00), cta=35.00),
 "dA": dict(
    dur=49.46, theme="light", subs="phrase", music=None,
    topic="Кяриз: вода в пустыне", style=1, rdsubs=True, dark_inc=False,
    text='Посреди иранской пустыни вода выходит из песка, из гор, которых вы даже не видите. Она течет уже 27 веков. Без насосов, без двигателей, без электричества.',
    av=[(0, 5.2)], pills=[], inc2=(5.2, 6.9),
    clips=[(6.9, 17.9, '/home/user/Giolo-/исходники/досмотрел/кяриз_крупнее.mp4', 0.0)],
    feats=[dict(t0=17.9, t1=22.3, kind="watch", img="water.jpg", label="Досмотрел?", head="Ты всё ещё тут", rows=[("До этого места", 18.9, "clock"), ("Такой формат", 20.4, "img"), ("Набирает миллионы", 21.4, "face")]),
           dict(t0=24.8, t1=28.6, kind="cross", label="Сделал сам", head="Без съёмок", rows=[("Без камеры", 26.5, "cam"), ("Без микрофона", 27.2, "mic"), ("Без монтажа", 28.2, "cut")])],
    vcard=dict(t0=22.3, t1=24.8, img="cover.jpg", channel="Astraway", views=2018167, likes="6,4 тыс.", date="28 авг.", year="2026", title="Утраченная технология Древнего Египта"),
    fv=(28.6, 32.4), intro=dict(dur=1.2, tag="Вставь текст", tagT=0.5, chips=[]),
    fvt=dict(field=1.25, paste=1.35, s1=2.45, s1v=700, fmt=2.85, scroll=[], sty=3.2, cre=3.55),
    tm=(32.4, 34.6),
    dy=dict(t0=34.6, t1=38.0, label="Всё делает софт", head="Сам собирает", ht=34.8, rows=[("Картинка", 35.0, "img"), ("Анимация", 35.7, "cut"), ("Озвучка", 36.5, "mic"), ("Монтаж", 37.2, "cut")]),
    rd=(38.0, 39.0), rss=6.5, up=(39.0, 41.0), pr=(41.0, 45.8), cta=45.8),
 "dA2": dict(
    dur=49.46, theme="light", subs="phrase", music=None,
    topic="Кяриз: вода в пустыне", style=1, rdsubs=True, dark_inc=False,
    text='Посреди иранской пустыни вода выходит из песка, из гор, которых вы даже не видите. Она течет уже 27 веков. Без насосов, без двигателей, без электричества.',
    av=[(11.27, 13.36), (13.36, 18.56)], nosub=(11.02, 13.36), inc2=(18.56, 20.24),
    pills=[("Картинка", 35.0, 35.7, 420), ("Анимация", 35.7, 36.5, 420), ("Озвучка", 36.5, 37.2, 420), ("Монтаж", 37.2, 39.0, 420)],
    clips=[(0, 11.27, '/home/user/Giolo-/исходники/досмотрел/кяриз_A.mp4', 0.0), (34.6, 38.0, '/home/user/Giolo-/исходники/досмотрел/кяриз_крупнее.mp4', 3.0)],
    feats=[dict(t0=20.24, t1=24.8, kind="shot", label="", head="", rows=[("Набирают миллионы", 21.4, "img"), ("Сколько просмотров", 23.9, "face")]),
           dict(t0=24.8, t1=28.6, kind="cross", label="Сделал сам", head="Без съёмок", rows=[("Без камеры", 26.5, "cam"), ("Без микрофона", 27.2, "mic"), ("Без монтажа", 28.2, "cut")])],
    fv=(28.6, 32.4), intro=dict(dur=1.2, tag="Вставь текст", tagT=0.5, chips=[]),
    fvt=dict(field=1.25, paste=1.35, s1=2.45, s1v=700, fmt=2.85, scroll=[], sty=3.2, cre=3.55),
    tm=(32.4, 34.6),
    rd=(38.0, 39.0), rss=6.4, up=(39.0, 41.0), pr=(41.0, 45.8), cta=45.8),
 "tB": dict(
    dur=46.51, theme="light", subs="phrase", music=None,
    topic="Если упасть в чёрную дыру", style=1,
    q1=None, q2="Напиши сценарий для короткого ролика: что будет, если упасть в чёрную дыру",
    text='Что будет, если ты упадёшь в чёрную дыру? Сначала ты даже ничего не почувствуешь. Потом ноги начнёт тянуть сильнее, чем голову. Твоё тело вытянется, как макаронина. Свет звёзд позади сожмётся в одну яркую точку. Друг на корабле увидит, что ты застыл на краю и медленно гаснешь. А для тебя время будет идти как обычно. Назад дороги уже нет. И что там в самом центре, не знает никто.',
    av=[(0, 6.24)], pills=[("Без лимитов", 24.4, 25.9, 1660), ("Без токенов", 25.0, 26.4, 1765)],
    feats=[dict(t0=6.24, t1=13.3, kind="slider", label="YouTube", head="Без съёмок", rows=[("Ролики на YouTube", 7.2, "img"), ("Не нужно монтировать", 9.0, "cut"), ("Не нужно снимать", 9.7, "cam"), ("Почти без участия", 12.0, "no")])],
    gp=(13.3, 18.6), gq2=1.2, gcopy=4.3,
    fv=(18.6, 28.6), intro=dict(dur=5.0, tag="Машина по производству контента", tagT=2.4, chips=[]),
    fvt=dict(field=5.3, paste=5.6, s1=6.3, s1v=700, fmt=7.0, scroll=[], sty=7.9, cre=9.3),
    tm=(28.6, 30.1), rd=(30.1, 32.3), rss=0.0, hold=(32.03, 2.95), up=(32.3, 34.0), pr=(34.0, 42.5), cta=42.5),
 "tr": dict(
    dur=28.83, theme="light", subs="phrase", music=None,
    topic="Тайна старого книжного магазина", style=1,
    q1=None, q2="Напиши сценарий для минутного ролика в духе этого видео: драма с неожиданной развязкой",
    text='Тайна старого книжного магазина. Мона работала в маленьком книжном на углу улицы. В дождливый вечер к ней зашёл незнакомец и спросил книгу, которой не было ни в одном каталоге. «Меня зовут Томас, — сказал он. — Мой дед оставил здесь кое-что важное». Вместе они обошли все полки, и за последним стеллажом нашли узкую дверь. За ней в пыльном сундуке лежали старые письма, перевязанные бечёвкой. Весь следующий час они читали их и узнали историю, которую магазин хранил почти сто лет. А потом Мона перевернула табличку на двери на «Открыто».',
    av=[(0, 1.0), (7.55, 9.40)], pills=[("Сохрани видео", 24.5, 26.2, 1250)],
    clips=[(1.0, 2.2, "/home/user/Giolo-/исходники/такие_ролики/тр_вирусный.mp4", 0.3)],
    vcard=dict(t0=2.2, t1=4.0, img="cover.jpg", channel="Hearthside Drama", views=7047208, likes="32 тыс.", date="6 дек.", year="2026",
               title="A Homeless Man Told a Billionaire Her Son Wasn’t Hers — 10 Minutes Later, a Young Cook Saved Her Life"),
    inc=(4.0, 5.6), inc2=(5.6, 7.55),
    gp=(9.40, 15.5), gq2=0.3, gcopy=4.58,
    fv=(15.5, 22.3), intro=dict(dur=1.4, tag="Ролик из текста", tagT=0.6, chips=[]),
    fvt=dict(field=1.5, paste=1.62, s1=1.95, s1v=700, fmt=3.28, scroll=[], sty=4.32, cre=6.1),
    tm=None, rd=(22.3, 24.5), rss=140.0, up=None,
    pr=(24.5, 27.3), cta=27.3)
}

INK = "#3a3631"
ICON = {"face": '<circle cx="12" cy="9" r="4" stroke="INK" stroke-width="1.7" fill="none"/><path d="M4.5 20c1.2-3.6 4-5.2 7.5-5.2s6.3 1.6 7.5 5.2" stroke="INK" stroke-width="1.7" fill="none" stroke-linecap="round"/>',
        "cam": '<rect x="3" y="7" width="13" height="10" rx="2.5" stroke="INK" stroke-width="1.7" fill="none"/><path d="M16 11l5-3v8l-5-3" stroke="INK" stroke-width="1.7" fill="none" stroke-linejoin="round"/>',
        "mic": '<rect x="9" y="3" width="6" height="11" rx="3" stroke="INK" stroke-width="1.7" fill="none"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21" stroke="INK" stroke-width="1.7" fill="none"/>',
        "clock": '<circle cx="12" cy="12" r="8" stroke="INK" stroke-width="1.7" fill="none"/><path d="M12 8v4l3 2" stroke="INK" stroke-width="1.7" fill="none" stroke-linecap="round"/>',
        "no": '<circle cx="12" cy="12" r="8" stroke="INK" stroke-width="1.7" fill="none"/><path d="M6.5 6.5l11 11" stroke="INK" stroke-width="1.7"/>',
        "img": '<rect x="3" y="4" width="18" height="16" rx="3" stroke="INK" stroke-width="1.7" fill="none"/><circle cx="9" cy="10" r="2" stroke="INK" stroke-width="1.7" fill="none"/><path d="M4 18l5-5 4 4 3-3 4 4" stroke="INK" stroke-width="1.7" fill="none" stroke-linejoin="round"/>',
        "cut": '<circle cx="6" cy="6.5" r="2.6" stroke="INK" stroke-width="1.7" fill="none"/><circle cx="6" cy="17.5" r="2.6" stroke="INK" stroke-width="1.7" fill="none"/><path d="M8.2 8L20 18M8.2 16L20 6" stroke="INK" stroke-width="1.7" stroke-linecap="round"/>'}
def svg(k, ink=INK): return f'<svg viewBox="0 0 24 24">{ICON[k].replace("INK", ink)}</svg>'

DARK_CSS = """
    /* тёмная графитовая тема (№39, как у конкурента: приглушённо, не чёрное) */
    #root { background: #232427; color: #f1efe9; }
    #root .dots { background-image: radial-gradient(rgba(255,255,255,.07) 1.6px, transparent 1.7px); }
    #root .vign { background: radial-gradient(ellipse at 50% 40%, rgba(255,240,215,.07) 0%, rgba(0,0,0,0) 62%), radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,.45) 100%); }
    #root .pill { background: rgba(255,255,255,.08); color: #c9c5bc; box-shadow: none; }
    #root .card { background: #313236; box-shadow: 0 40px 80px rgba(0,0,0,.45), 0 10px 24px rgba(0,0,0,.3), inset 0 0 0 1px rgba(255,255,255,.05); }
    #root .row .ic { background: #3d3e43; }
    #root .row .ok { background: rgba(47,158,98,.2); color: #7fd8a4; }
    #root .chip2 { background: rgba(255,255,255,.08) !important; color: #d6d2c8 !important; }
    #root .yv .vt { color: #f1efe9; } #root .yv .vm { color: #a8a399; }
    #root .chh .m { color: #a8a399; }
    #root .abc .t { color: #f1efe9; } #root .cap { background: #3a3b40; color: #f1efe9; }
    #root .sw .tm { color: #f1efe9; }
"""
EXTRA_CSS = """
    #root .vcd { position: absolute; left: 60px; right: 60px; top: 470px; padding: 22px; }
    #root .vcd .im { height: 540px; border-radius: 26px; overflow: hidden; } #root .vcd .im img { width: 100%; height: 100%; object-fit: cover; }
    #root .vcd .tt { margin-top: 22px; font-weight: 800; font-size: 40px; line-height: 1.18; color: #2a2723; }
    #root .vcd .st { margin-top: 22px; display: flex; gap: 16px; }
    #root .vcd .st > div { background: #f3eee5; border-radius: 22px; padding: 16px 24px; display: flex; flex-direction: column; }
    #root .vcd .st b { font-weight: 800; font-size: 44px; color: #2a2723; font-variant-numeric: tabular-nums; } #root .vcd .st span { font-size: 26px; color: #8a8378; }
    #root .vcd .st .big { flex: 1; } #root .vcd .st .big b { font-size: 64px; color: #d33f2e; }
    #root .glb { position: absolute; left: 160px; top: 520px; width: 760px; height: 760px; border-radius: 50%; padding: 0; background: transparent; box-shadow: 0 40px 90px rgba(60,50,30,.16); }
    #root .ctr { position: absolute; left: 70px; right: 70px; top: 1340px; display: flex; flex-wrap: wrap; gap: 18px; justify-content: center; }
    #root .cn { opacity: 0; font-weight: 800; font-size: 40px; padding: 14px 28px; border-radius: 40px; background: #fffdf9; box-shadow: 0 10px 30px rgba(60,50,30,.12); color: #2a2723; }
    #root .idc { position: absolute; left: 140px; right: 140px; height: 320px; padding: 16px; }
    #root .idc .th { height: 196px; border-radius: 22px; display: flex; align-items: center; justify-content: space-around; color: #fff; font-weight: 800; font-size: 44px; text-shadow: 0 3px 12px rgba(0,0,0,.35); }
    #root .idc .ar { font-size: 56px; }
    #root .idc .tt { margin-top: 18px; font-weight: 800; font-size: 40px; color: #2a2723; line-height: 1.15; }
    /* канал (по скринам пользователя) */
    #root .chh { left: 70px; right: 70px; top: 330px; height: 170px; }
    #root .chh img { position: absolute; left: 26px; top: 20px; width: 130px; height: 130px; border-radius: 50%; object-fit: cover; }
    #root .chh .n { position: absolute; left: 186px; top: 30px; right: 220px; font-weight: 800; font-size: 50px; letter-spacing: -1.5px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    #root .chh .m { position: absolute; left: 186px; top: 98px; font-weight: 600; font-size: 28px; color: #6f695f; }
    #root .chh .tab { position: absolute; right: 30px; top: 36px; background: #24221f; color: #fff; font-weight: 600; font-size: 24px; padding: 8px 18px 10px; border-radius: 14px; }
    #root .yv { position: absolute; overflow: hidden; border-radius: 26px; }
    #root .yv img { display: block; width: 100%; object-fit: cover; }
    #root .yv .vt { padding: 12px 16px 0; font-weight: 800; color: #24221f; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; letter-spacing: -.5px; }
    #root .yv .vm { padding: 4px 16px 0; font-weight: 800; color: #6f695f; font-variant-numeric: tabular-nums; white-space: nowrap; }
    #root .yv .vm b { color: #d4522a; }
    #root .yv .ring { position: absolute; inset: 0; border-radius: 26px; box-shadow: inset 0 0 0 6px #e0402a; opacity: 0; }
    /* про что ролик (вариант Б) */
    #root .abc { left: 90px; right: 90px; top: 330px; height: 640px; overflow: hidden; }
    #root .abc .im { position: absolute; left: 0; right: 0; top: 0; height: 506px; overflow: hidden; border-radius: 38px 38px 0 0; }
    #root .abc .im img { width: 100%; height: 100%; object-fit: cover; transform-origin: 50% 45%; }
    #root .abc .t { position: absolute; left: 34px; right: 34px; top: 530px; font-weight: 800; font-size: 40px; letter-spacing: -1px; line-height: 1.12; color: #24221f;
      display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
    #root .abc mark { background: rgba(255,216,77,0); color: inherit; padding: 0 6px; margin: 0 -2px; border-radius: 6px; }
    #root .abr { left: 140px; right: 140px; height: 120px; }
    #root .abr .num { position: absolute; left: 26px; top: 25px; width: 70px; height: 70px; border-radius: 22px; background: #24221f; color: #fff; font-weight: 800; font-size: 36px; display: flex; align-items: center; justify-content: center; }
    #root .abr .t { left: 120px !important; font-size: 40px !important; }
    #root .fr { position: absolute; top: 1010px; width: 240px; height: 426px; border-radius: 26px; overflow: hidden; box-shadow: 0 30px 60px rgba(0,0,0,.3); opacity: 0; }
    #root .fr img { width: 100%; height: 100%; object-fit: cover; }
    #root .cap { position: absolute; top: 1460px; width: 280px; white-space: nowrap; text-align: center; background: #fffdf9; color: #24221f; font-weight: 800; font-size: 26px; padding: 12px 0 14px; border-radius: 22px; box-shadow: 0 10px 24px rgba(70,55,30,.12); opacity: 0; }
    /* рост просмотров */
    #root .grc { left: 60px; right: 60px; top: 520px; height: 600px; overflow: hidden; }
    #root .grc .gi { position: absolute; left: 0; top: 0; width: 960px; transform-origin: 0 0; }
    #root .grc .gi img { width: 960px; display: block; }
    #root .grc .mask { position: absolute; background: #fff; }
    #root .grc .ul { position: absolute; height: 7px; border-radius: 4px; background: #e0402a; width: 0; }
    #root .gl { left: 90px; right: 90px; top: 560px; height: 700px; }
    #root .gl svg { position: absolute; left: 50px; top: 160px; width: 800px; height: 460px; overflow: visible; }
    #root .gl .gt { position: absolute; left: 56px; top: 50px; font-weight: 800; font-size: 46px; letter-spacing: -1px; }
    #root .gl .up { position: absolute; right: 50px; top: 52px; background: #dff2e6; color: #1f7a47; font-weight: 800; font-size: 32px; padding: 10px 22px 12px; border-radius: 24px; opacity: 0; }
"""

def placeholder_img(path, w, h, lines, big=64):
    im = Image.new("RGB", (w, h), (20, 20, 22)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((int(w * .08), int(h * .3), int(w * .92), int(h * .7)), 40, outline=(214, 178, 84), width=5)
    y = int(h * .38)
    for i, t in enumerate(lines):
        f = ImageFont.truetype(MX if i == 0 else MS, big if i == 0 else int(big * .62))
        d.text((w / 2 - f.getlength(t) / 2, y), t, font=f, fill=(243, 217, 138) if i == 0 else (200, 200, 195)); y += int(big * 1.3)
    im.save(path)

# ---------------------------------------------------------------- HTML
def gen_html(n, c):
    dark = c["theme"] == "dark"; ink = "#e8e4da" if dark else INK
    s38 = open(f"{CMP}/cards38.html", encoding="utf-8").read()
    head = s38[:s38.index('  <div id="root"')].replace("cards38", f"cards{n}")
    head = head.replace("</style>", EXTRA_CSS + (DARK_CSS if dark else "") + "</style>", 1); assert ".chh" in head
    ys = s38[s38.index('      <div class="ys" id="ys">'):s38.index('      <div class="toast"')]
    ys = re.sub(r'<b>[^<]*</b><span>⋮', f'<b>{c["topic"]}</b><span>⋮', ys, count=1).replace("assets/r38/thumb.jpg", f"assets/r{n}/thumb.jpg").replace("древние_люди.mp4", f"rolik_{n}.mp4")
    P = s38[s38.index('<div class="card row" id="p1"'):s38.index('    </div>', s38.index('<div class="card row" id="p3"'))]
    if dark: P = P.replace("#3a3631", ink)
    D = c["dur"]
    b = [f'  <div id="root" data-composition-id="cards{n}" data-width="1080" data-height="1920">',
         '    <div class="dots" id="dots"></div><div class="vign"></div>',
         '    <svg class="cur" id="cur" viewBox="0 0 28 40"><path d="M2 2 L2 31 L9 24.5 L13.6 35.5 L18 33.6 L13.5 22.8 L22.6 22.8 Z" fill="#111" stroke="#fff" stroke-width="2.2" stroke-linejoin="round"/></svg>']
    js = []
    for fi, f in enumerate(c.get("feats") or ([c["feat"]] if c.get("feat") else [])):
        if f.get("kind"):
            t0_, t1_ = f["t0"], f["t1"]; rt = [r[0] for r in f["rows"]]
            hd_ = "" if f["kind"] == "shot" else f'<div class="lbl"><span class="pill">{f["label"]}</span></div><div class="h" id="hF{fi}">{f["head"]}<i></i></div>'
            b.append(f'    <div class="sc" id="sF{fi}">{hd_}')
            js.append(f'scene("#sF{fi}", {t0_}, {t1_});' + ("" if f["kind"] == "shot" else f' inHead("#hF{fi}", {t0_ + .05});'))
            def pill_(id_, txt, top, color=INK):
                return f'<div id="{id_}" style="position:absolute;left:0;right:0;top:{top}px;text-align:center;opacity:0"><span class="card" style="position:relative;white-space:nowrap;display:inline-block;padding:24px 44px;font-weight:800;font-size:46px;color:{color}">{txt}</span></div>'
            def show(id_, t): js.append(f'tl.fromTo("#{id_}", {{ opacity: 0, y: 34, scale: .94 }}, {{ opacity: 1, y: 0, scale: 1, duration: .4, ease: "back.out(1.6)" }}, {t:.2f});')
            cur_ = (f'<svg id="sc{fi}" viewBox="0 0 28 40" width="56" height="80" style="position:absolute;left:0;top:0;opacity:0;z-index:5"><path d="M2 2 L2 31 L9 24.5 L13.6 35.5 L18 33.6 L13.5 22.8 L22.6 22.8 Z" fill="#111" stroke="#fff" stroke-width="2.2" stroke-linejoin="round"/></svg>')
            def toggle(id_, cap, top):
                return (f'<div id="{id_}" class="card" style="position:absolute;left:150px;top:{top}px;width:780px;height:160px;opacity:0">'
                        f'<div id="{id_}t" style="position:absolute;left:50px;top:50px;font-weight:800;font-size:46px;color:#3a3631">{cap}</div>'
                        f'<div id="{id_}w" style="position:absolute;right:50px;top:42px;width:140px;height:76px;border-radius:38px;background:#d4522a">'
                        f'<div id="{id_}k" style="position:absolute;left:68px;top:6px;width:64px;height:64px;border-radius:32px;background:#fff;box-shadow:0 4px 12px rgba(0,0,0,.25)"></div></div></div>')
            def off(id_, top, t):
                js.append(f'tl.to("#sc{fi}", {{ opacity: 1, x: 820, y: {top + 80}, duration: .38, ease: "power3.inOut" }}, {t - .42:.2f}); tl.to("#sc{fi}", {{ scale: .84, duration: .08, yoyo: true, repeat: 1 }}, {t - .04:.2f});')
                js.append(f'tl.to("#{id_}k", {{ x: -62, duration: .24, ease: "power3.out" }}, {t:.2f}); tl.to("#{id_}w", {{ backgroundColor: "#d9d4ca", duration: .24 }}, {t:.2f}); tl.to("#{id_}t", {{ color: "#aaa398", duration: .24 }}, {t:.2f});')
            if f["kind"] == "watch":
                b.append(f'''      <div class="card" id="pl{fi}" style="position:absolute;left:180px;top:500px;width:720px;height:730px;padding:24px">
        <div style="position:relative;height:560px;border-radius:28px;overflow:hidden"><div id="pi{fi}" style="position:absolute;inset:0;background:url(assets/r{n}/{f["img"]}) center/cover"></div></div>
        <div style="position:absolute;left:48px;right:48px;top:632px;height:14px;border-radius:7px;background:#e4dfd5"><div id="pb{fi}" style="width:0;height:14px;border-radius:7px;background:#d4522a"></div>
          <div id="pk{fi}" style="position:absolute;left:0;top:-13px;width:40px;height:40px;margin-left:-20px;border-radius:20px;background:#d4522a;border:5px solid #fff;box-sizing:border-box;box-shadow:0 4px 12px rgba(0,0,0,.2)"></div></div>
        <div style="position:absolute;left:48px;right:48px;top:668px;display:flex;justify-content:space-between;font-weight:800;font-size:30px;color:#8a847a"><span id="pc{fi}">0 %</span><span>досмотрено</span></div></div>''')
                b.append(pill_(f"w1_{fi}", rt[0] + " ✓", 1275, "#2f8f5b"))
                b.append(pill_(f"w2_{fi}", rt[2] + " просмотров", 1275))
                js.append(f'inCard("#pl{fi}", {t0_ + .1:.2f}); tl.fromTo("#pi{fi}", {{ scale: 1 }}, {{ scale: 1.18, duration: {t1_ - t0_:.2f}, ease: "none" }}, {t0_:.2f});')
                d_ = f["rows"][0][1] - t0_ - .2
                js.append(f'{{ const o = {{ x: 0 }}; tl.to(o, {{ x: 100, duration: {d_:.2f}, ease: "power2.inOut", onUpdate: () => {{ document.getElementById("pb{fi}").style.width = o.x + "%"; document.getElementById("pk{fi}").style.left = o.x + "%"; document.getElementById("pc{fi}").textContent = Math.round(o.x) + " %"; }} }}, {t0_ + .25:.2f}); }}')
                show(f"w1_{fi}", f["rows"][0][1]); js.append(f'tl.to("#w1_{fi}", {{ opacity: 0, y: -26, duration: .2 }}, {f["rows"][2][1] - .2:.2f});'); show(f"w2_{fi}", f["rows"][2][1])
                js.append(f'tl.to("#pl{fi}", {{ scale: 1.04, duration: .3, yoyo: true, repeat: 1, ease: "power2.inOut" }}, {f["rows"][1][1]:.2f});')
            elif f["kind"] == "cross":
                for i_, (cap, t_, ic) in enumerate(f["rows"]):
                    top_ = 640 + i_ * 195; nm = cap.replace("Без камеры", "Камера").replace("Без микрофона", "Микрофон").replace("Без монтажа", "Монтаж")
                    b.append(toggle(f"k{fi}_{i_}", nm, top_)); show(f"k{fi}_{i_}", t0_ + .15 + i_ * .14); off(f"k{fi}_{i_}", top_, min(t_, t1_ - .4))
                b.append(cur_)
            elif f["kind"] == "shot":  # моушн по скриншотам: настоящие обложки и цифры, своя вёрстка
                t_m, t_h = f["rows"][0][1], f["rows"][1][1] - 1.45
                vids = [("v1", 2, "2", "Технология Египта"), ("v2", 10, "10", "Древние сооружения"), ("v3", 1.1, "1,1", "Мегацунами")]
                rows_ = "".join(f'<div id="yr{fi}_{k}" style="position:absolute;left:40px;top:{470 + k * 330}px;width:1000px;height:300px;border-radius:40px;background:#1b1b1d;box-shadow:0 30px 70px rgba(0,0,0,.6);opacity:0">'
                                f'<img src="assets/r{n}/{v}.jpg" style="position:absolute;left:18px;top:18px;width:473px;height:264px;border-radius:28px;object-fit:cover">'
                                f'<div style="position:absolute;left:525px;top:40px;font-weight:800;font-size:{112 if len(tx) < 3 else 104}px;line-height:1;color:#fff;white-space:nowrap"><span id="yn{fi}_{k}">0</span> <span style="font-size:58px">млн</span></div>'
                                f'<div style="position:absolute;left:528px;top:165px;font-weight:700;font-size:36px;color:#ff5a5a">просмотров</div>'
                                f'<div style="position:absolute;left:528px;top:222px;font-weight:600;font-size:32px;color:#9b9ba0;white-space:nowrap">{cap}</div></div>' for k, (v, num, tx, cap) in enumerate(vids))
                b.append(f'''      <div style="position:absolute;inset:0;background:#0c0c0e;overflow:hidden">
        <div id="yg{fi}" style="position:absolute;left:-260px;top:120px;width:1600px;height:1600px;border-radius:800px;background:radial-gradient(circle,rgba(255,40,40,.34),rgba(255,40,40,0) 62%)"></div>
        <div id="yw{fi}" style="position:absolute;inset:0;perspective:1600px">
          <div id="yh{fi}" style="position:absolute;left:0;right:0;top:210px;display:flex;align-items:center;justify-content:center;gap:28px;opacity:0"><img src="assets/r{n}/ava.jpg" style="width:150px;height:150px;border-radius:75px">
            <div><div style="font-weight:800;font-size:66px;color:#fff">Astraway <span style="font-size:40px;color:#aaa">✓</span></div><div style="font-weight:600;font-size:34px;color:#9b9ba0">1,7 млн подписчиков</div></div></div>
          {rows_}
          <div id="yx{fi}" style="position:absolute;left:40px;top:410px;width:1000px;opacity:0">
            <div style="position:relative;width:1000px;height:560px;border-radius:44px;overflow:hidden;box-shadow:0 40px 90px rgba(0,0,0,.7)"><img id="yi{fi}" src="assets/r{n}/v1.jpg" style="width:100%;height:100%;object-fit:cover">
              <div id="yp{fi}" style="position:absolute;left:430px;top:210px;width:140px;height:140px;border-radius:70px;background:rgba(0,0,0,.55)"><svg width="140" height="140" viewBox="0 0 24 24"><path d="M9.5 7.5l7 4.5-7 4.5z" fill="#fff"/></svg></div></div>
            <div style="padding:34px 10px 0;font-weight:800;font-size:48px;color:#fff;white-space:nowrap">Утраченная технология Египта</div>
            <div style="padding:30px 10px 0;font-weight:800;font-size:158px;line-height:1;color:#fff;white-space:nowrap;text-align:center" id="yc{fi}">0</div>
            <div style="text-align:center;font-weight:700;font-size:46px;color:#ff5a5a">просмотров</div>
            <div style="display:flex;justify-content:center;gap:24px;padding-top:34px"><span id="yl{fi}_0" style="padding:18px 36px;border-radius:50px;background:#232326;color:#fff;font-weight:700;font-size:36px;opacity:0">👍 6,4 тыс.</span><span id="yl{fi}_1" style="padding:18px 36px;border-radius:50px;background:#232326;color:#fff;font-weight:700;font-size:36px;opacity:0">28 авг. 2026</span></div>
          </div>
        </div></div>''')
                js.append(f'tl.fromTo("#yg{fi}", {{ scale: .7, x: -160 }}, {{ scale: 1.2, x: 160, duration: {t1_ - t0_:.2f}, ease: "sine.inOut" }}, {t0_:.2f});')
                js.append(f'tl.fromTo("#yw{fi}", {{ scale: 1 }}, {{ scale: 1.045, duration: {t_h - t0_:.2f}, ease: "none" }}, {t0_:.2f}); tl.to("#yw{fi}", {{ scale: 1, duration: .5 }}, {t_h:.2f});')
                js.append(f'tl.fromTo("#yh{fi}", {{ opacity: 0, y: -90 }}, {{ opacity: 1, y: 0, duration: .5, ease: "back.out(1.5)" }}, {t0_ + .05:.2f});')
                for k, (v, num, tx, cap) in enumerate(vids):
                    ta = t0_ + .2 + k * .3
                    js.append(f'tl.fromTo("#yr{fi}_{k}", {{ opacity: 0, x: 700, rotationY: -55, z: -300 }}, {{ opacity: 1, x: 0, rotationY: -7 + {k * 7}, z: 0, duration: .65, ease: "power4.out" }}, {ta:.2f});')
                    js.append(f'{{ const o = {{ x: 0 }}; tl.to(o, {{ x: {num}, duration: .9, ease: "power2.out", onUpdate: () => {{ document.getElementById("yn{fi}_{k}").textContent = ({num} % 1 ? o.x.toFixed(1).replace(".", ",") : Math.round(o.x)); }} }}, {ta + .1:.2f}); }}')
                js.append(f'tl.to("#yr{fi}_1", {{ scale: 1.07, boxShadow: "0 0 90px rgba(255,50,50,.75)", duration: .35, ease: "back.out(2)" }}, {t_m + .15:.2f}); tl.to(["#yr{fi}_0", "#yr{fi}_2"], {{ opacity: .45, scale: .95, duration: .35 }}, {t_m + .15:.2f});')
                js.append(f'tl.to(["#yr{fi}_1", "#yr{fi}_2", "#yh{fi}"], {{ x: -1200, rotationY: 45, opacity: 0, duration: .45, stagger: .05, ease: "power3.in" }}, {t_h:.2f}); tl.to("#yr{fi}_0", {{ y: -60, scale: 1.1, opacity: 0, duration: .45, ease: "power3.in" }}, {t_h + .1:.2f});')
                js.append(f'tl.fromTo("#yx{fi}", {{ opacity: 0, y: 130, scale: .62, rotationX: 28 }}, {{ opacity: 1, y: 0, scale: 1, rotationX: 0, duration: .65, ease: "power4.out" }}, {t_h + .45:.2f}); tl.fromTo("#yi{fi}", {{ scale: 1.3 }}, {{ scale: 1.02, duration: {t1_ - t_h - .45:.2f}, ease: "sine.out" }}, {t_h + .45:.2f});')
                js.append(f'tl.fromTo("#yp{fi}", {{ scale: .6 }}, {{ scale: 1, duration: .35, ease: "back.out(3)" }}, {t_h + .9:.2f});')
                js.append(f'{{ const o = {{ x: 0 }}; tl.to(o, {{ x: 2018167, duration: 1.15, ease: "power3.out", onUpdate: () => {{ document.getElementById("yc{fi}").textContent = Math.round(o.x).toLocaleString("ru-RU"); }} }}, {t_h + .6:.2f}); }}')
                js.append(f'tl.to("#yc{fi}", {{ scale: 1.08, duration: .18, yoyo: true, repeat: 1 }}, {t_h + 1.75:.2f});')
                for k in (0, 1): js.append(f'tl.fromTo("#yl{fi}_{k}", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: .3 }}, {t_h + 1.5 + k * .14:.2f});')
            else:  # "slider": ролики на YouTube → не монтировать, не снимать → участие на минимум
                t_v, t_c1, t_c2, t_s = [r[1] for r in f["rows"]]
                b.append(f'''      <div class="card" id="yv{fi}" style="position:absolute;left:250px;top:480px;width:580px;height:250px;opacity:0"><div style="position:absolute;left:215px;top:45px;width:150px;height:106px;border-radius:30px;background:#e33;display:flex;align-items:center;justify-content:center"><svg width="56" height="56" viewBox="0 0 24 24"><path d="M7 4l13 8-13 8z" fill="#fff"/></svg></div>
        <div style="position:absolute;left:0;right:0;bottom:30px;text-align:center;font-weight:800;font-size:40px;color:#3a3631">Ролики на YouTube</div></div>''')
                b.append(toggle(f"k{fi}_0", "Монтаж", 770)); b.append(toggle(f"k{fi}_1", "Съёмка", 955))
                b.append(f'''      <div class="card" id="sl{fi}" style="position:absolute;left:150px;top:1150px;width:780px;height:240px;opacity:0">
        <div style="position:absolute;left:50px;right:50px;top:40px;display:flex;justify-content:space-between;font-weight:800;font-size:42px;color:#3a3631"><span>Твоё участие</span><span id="sv{fi}" style="color:#d4522a">100 %</span></div>
        <div style="position:absolute;left:60px;width:660px;top:148px;height:18px;border-radius:9px;background:#e4dfd5"><div id="sb{fi}" style="width:100%;height:18px;border-radius:9px;background:#d4522a"></div>
          <div id="sk{fi}" style="position:absolute;left:100%;top:-21px;width:60px;height:60px;margin-left:-30px;border-radius:30px;background:#fff;box-shadow:0 6px 18px rgba(0,0,0,.25)"></div></div></div>
      <svg id="sc{fi}" viewBox="0 0 28 40" width="56" height="80" style="position:absolute;left:0;top:0;opacity:0"><path d="M2 2 L2 31 L9 24.5 L13.6 35.5 L18 33.6 L13.5 22.8 L22.6 22.8 Z" fill="#111" stroke="#fff" stroke-width="2.2" stroke-linejoin="round"/></svg>''')
                show(f"yv{fi}", t_v - .1); show(f"k{fi}_0", t_c1 - .6); show(f"k{fi}_1", t_c1 - .48); off(f"k{fi}_0", 770, t_c1 + .1); off(f"k{fi}_1", 955, t_c2)
                show(f"sl{fi}", t_s - 1.2)
                js.append(f'tl.to("#sc{fi}", {{ x: 868, y: 1305, duration: .5, ease: "power3.inOut" }}, {t_s - .75:.2f});')
                js.append(f'{{ const o = {{ x: 100 }}; tl.to(o, {{ x: 5, duration: .9, ease: "power3.inOut", onUpdate: () => {{ document.getElementById("sb{fi}").style.width = o.x + "%"; document.getElementById("sk{fi}").style.left = o.x + "%"; document.getElementById("sv{fi}").textContent = Math.round(o.x) + " %"; }} }}, {t_s - .2:.2f}); }}')
                js.append(f'tl.to("#sc{fi}", {{ x: {868 - .95 * 660:.0f}, duration: .9, ease: "power3.inOut" }}, {t_s - .2:.2f});')
            b.append('    </div>')
            continue
        b.append(f'    <div class="sc" id="sF{fi}"><div class="lbl"><span class="pill">{f["label"]}</span></div><div class="h" id="hF{fi}">{f["head"]}<i></i></div>')
        for i, (t, tt, ic) in enumerate(f["rows"]):
            b.append(f'      <div class="card row" id="fr{fi}_{i}" style="top:{620 + i * 230}px"><div class="ic">{svg(ic, ink)}</div><div class="t">{t}</div></div>')
        b.append('    </div>')
        js.append(f'scene("#sF{fi}", {f["t0"]}, {f["t1"]}); inHead("#hF{fi}", {f["t0"] + .05});')
        for i, (t, tt, ic) in enumerate(f["rows"]): js.append(f'inCard("#fr{fi}_{i}", {tt - .15});')

    if c.get("zeros"):
        # ---- первые ролики: нарисованные обложки-значки, просмотров почти нет
        z = c["zeros"]; z0, z1 = z["t0"], z["t1"]
        cl = [("#8fa7c9", "#c9d6ea"), ("#c9a58f", "#ead6c9"), ("#9fbf9a", "#d3e6cf"), ("#b7a0c9", "#ded1ea"), ("#c9bd8f", "#eae3c4"), ("#8fc0c4", "#cbe5e7")]
        cards_ = "".join(f'<div class="card" id="z{i}" style="position:absolute;left:{80 + (i % 2) * 480}px;top:{540 + (i // 2) * 320}px;width:440px;height:295px;padding:14px">'
                         f'<div style="height:200px;border-radius:24px;background:{f"url(assets/r{n}/z{i}.jpg) center/cover" if z.get("img") else f"linear-gradient(135deg,{cl[i % 6][0]},{cl[i % 6][1]})"};display:flex;align-items:center;justify-content:center"><svg width="86" height="86" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="rgba(255,255,255,.85)"/><path d="M10 8l6 4-6 4z" fill="#3a3631"/></svg></div>'
                         f'<div style="padding:16px 8px 0;font-weight:800;font-size:36px;color:#6f695f"><b id="zn{i}" style="color:#d4522a">0</b> просмотров</div></div>' for i in range(len(z["views"])))
        b.append(f'    <div class="sc" id="sZ"><div class="lbl"><span class="pill">{z["label"]}</span></div><div class="h" id="hZ">{z["head"]}<i></i></div><div class="h" id="hZ2" style="opacity:0">{z["head2"]}<i></i></div>{cards_}</div>')
        js.append(f'scene("#sZ", {z0}, {z1}); inHead("#hZ", {z0 + .02}); tl.to("#hZ", {{ opacity: 0, y: -20, duration: .2 }}, {z["t2"] - .15}); inHead("#hZ2", {z["t2"]});')
        for i, v in enumerate(z["views"]):
            t_ = z0 + .15 + i * .18
            js.append(f'inCard("#z{i}", {t_:.2f}); {{ const o = {{ x: 0 }}; tl.to(o, {{ x: {v}, duration: 1.4, ease: "power1.out", onUpdate: () => {{ document.getElementById("zn{i}").textContent = Math.round(o.x); }} }}, {t_ + .1:.2f}); }}')

    for sx_, ky_, img_ in (("", "inc", "income.png"), ("2", "inc2", "income2.png")):
      if c.get(ky_) and ky_ == "inc2" and c.get("dark_inc"):
          # тёмный скрин Studio с телефона (правка 22.12: $7 003 не повторять): файл 1440x1570, карточка 900x981
          i0, i1 = c[ky_]; zs = 1.35; q = 900 / 720
          b.append(f'''    <div class="sc" id="sI{sx_}"><div class="lbl"><span class="pill">YouTube Studio · с телефона</span></div><div class="h" id="hI{sx_}" style="font-size:70px">Расчётный доход<i></i></div>
        <div class="card grc" id="inc{sx_}" style="left:90px;right:90px;top:520px;height:981px;background:#0f0f0f"><div class="gi" id="ii{sx_}" style="width:900px"><img src="assets/r{n}/income_dark.png" style="width:900px">
          <div class="ul" id="iul{sx_}" style="left:{136 * q:.0f}px;top:{430 * q:.0f}px"></div></div></div></div>''')
          t_ = i0 + min(.55, (i1 - i0) * .3)
          js.append(f'scene("#sI{sx_}", {i0}, {i1}); inHead("#hI{sx_}", {i0 + .02}); inCard("#inc{sx_}", {i0 + .05});')
          js.append(f'tl.to("#ii{sx_}", {{ scale: {zs}, x: 0, y: {-(430 * q * zs) + 430:.0f}, duration: .5, ease: "power3.inOut" }}, {t_:.2f});')
          js.append(f'tl.to("#iul{sx_}", {{ width: {262 * q:.0f}, duration: .3, ease: "power2.out" }}, {t_ + .42:.2f});')
      elif c.get(ky_):
          i0, i1 = c[ky_]; q = 980 / 1000
          rx, ry, rw = 457 * q, 428 * q, 135 * q
          b.append(f'''    <div class="sc" id="sI{sx_}"><div class="lbl"><span class="pill">YouTube Studio · мой канал</span></div><div class="h" id="hI{sx_}" style="font-size:70px">Мой доход за 28 дней<i></i></div>
        <div class="card grc" id="inc{sx_}" style="left:50px;right:50px;top:560px;height:470px"><div class="gi" id="ii{sx_}" style="width:980px"><img src="assets/r{n}/{img_}" style="width:980px">
          <div class="ul" id="iul{sx_}" style="left:{rx:.0f}px;top:{ry:.0f}px"></div></div></div></div>''')
          zs = 1.9
          js.append(f'scene("#sI{sx_}", {i0}, {i1}); inHead("#hI{sx_}", {i0 + .02}); inCard("#inc{sx_}", {i0 + .05});')
          js.append(f'tl.to("#ii{sx_}", {{ scale: {zs}, x: {-(rx * zs) + 160:.0f}, y: {-(ry * zs) + 330:.0f}, duration: .6, ease: "power3.inOut" }}, {i0 + min(.9, (i1 - i0) * .4):.2f});')
          js.append(f'tl.to("#iul{sx_}", {{ width: {rw:.0f}, duration: .3, ease: "power2.out" }}, {i0 + min(.9, (i1 - i0) * .4) + .55:.2f});')

    if c.get("c"):
        # ---- канал по скринам: шапка + обложки по одной, просмотры считаются
        ch = c["ch"]; V = ch["vids"]; nv = len(V); cols = 3 if nv > 6 else 2
        if cols == 2: W_, G_, L_, IH, TF, VF, CH = 420, 30, 105, 220, 30, 32, 340
        else: W_, G_, L_, IH, TF, VF, CH = 300, 20, 60, 169, 23, 23, 270
        if nv > 9 and c.get("tight"): CH = 248
        def vxy(i): return L_ + (i % cols) * (W_ + G_), (520 + (i // cols) * (CH + 14)) if c.get("tight") else (530 + (i // cols) * (CH + 20))
        vids = []
        for i, (t, v, u) in enumerate(V):
            x, y = vxy(i)
            vids.append(f'<div class="card yv" id="v{i}" style="left:{x}px;top:{y}px;width:{W_}px;height:{CH}px"><img src="assets/r{n}/v{i}.jpg" style="height:{IH}px">'
                        f'<div class="vt" style="font-size:{TF}px">{t}</div><div class="vm" style="font-size:{VF}px"><b id="vn{i}">0</b> просмотров</div><div class="ring" id="vr{i}"></div></div>')
        k = ch["click"]; kx, ky = vxy(k)
        b.append(f'''    <div class="sc" id="sC">
          <div class="lbl"><span class="pill">YouTube · популярный канал</span></div>
          <div class="card chh" id="chh"><img src="assets/r{n}/ch_av.jpg"><div class="n">{ch["name"]}</div><div class="m">{ch["meta"]}</div><div class="tab">Популярные</div></div>
          {"".join(vids)}
          <div class="note" id="nC" style="{"display:none;" if c.get("nonote") else ""}left:{kx + W_ + 24 if k % cols == 0 else kx - 330}px;top:{ky + 70}px;transform:rotate(-4deg)">{"самое вирусное!" if k == 0 else "вот этот!"}</div>
        </div>''')
        c0 = c["c"][0]; c1 = (c["c2"] or c["c"])[1]
        others = ",".join(f'"#v{i}"' for i in range(nv) if i != k); allv = ",".join(f'"#v{i}"' for i in range(nv))
        js.append(f'scene("#sC", {c0}, {c1}); inCard("#chh", {c0 + .05});')
        js.append(f'const VV = {json.dumps([[v, u] for _, v, u in V], ensure_ascii=False)};')
        js.append(f'''VV.forEach(([v, u], i) => {{ const t = {c0 + .35} + i * {min(.22, 2.2 / nv):.3f}; inCard("#v" + i, t);
          const o = {{ x: 0 }}; tl.to(o, {{ x: v, duration: .8, ease: "power2.out", onUpdate: () => {{ document.getElementById("vn" + i).textContent = u === "млн" ? (o.x >= v - .001 ? String(v).replace(".", ",") : o.x.toFixed(1).replace(".", ",")) + " млн" : Math.round(o.x) + " тыс."; }} }}, t + .15); }});''')
        hi = c["hiT"]
        js.append(f'tl.to("#vr{k}", {{ opacity: 1, duration: .25 }}, {hi}); tl.to("#v{k}", {{ scale: 1.04, duration: .3, ease: "back.out(2)" }}, {hi}); note("#nC", {hi + .1});')
        js.append(f'tl.to([{others}], {{ opacity: .35, duration: .3 }}, {hi + .05});')
        if c["c2"]:  # №39: «такие же выплаты с похожих роликов» → все карточки снова яркие, подсвечиваются по очереди; клик на вирусное
            a2, b2 = c["c2"]; r0, r1 = c["c2rows"]
            js.append(f'tl.set([{allv}], {{ opacity: 1, scale: 1 }}, {a2}); tl.set(["#vr{k}", "#nC"], {{ opacity: 0 }}, {a2});')
            js.append(f'[...Array({nv}).keys()].forEach(i => {{ const t = {r0} + i * {(r1 - r0) / nv:.3f}; tl.to("#vr" + i, {{ opacity: .9, duration: .15 }}, t); tl.to("#vr" + i, {{ opacity: 0, duration: .3 }}, t + .35); }});')
            ck = c["clickT"]
        else:
            ck = c["c"][1] - .45
        js.append(f'tl.fromTo("#cur", {{ x: 760, y: 1600, opacity: 0 }}, {{ opacity: 1, duration: .1 }}, {ck - .6}); move({kx + W_ // 2}, {ky + IH // 2}, {ck - .5}, .42); click({ck});')
        js.append(f'tl.to("#vr{k}", {{ opacity: 1, duration: .1 }}, {ck + .03}); tl.to("#v{k}", {{ scale: 1.06, duration: .2 }}, {ck + .03}); tl.to("#cur", {{ opacity: 0, duration: .12 }}, {ck + .28});')

    if c.get("ab"):
        # ---- «про что ролик» (Б): наезд на обложку, выезжают 3 кадра-сюжета с подписями
        a0, a1 = c["ab"]; at = c["abT"]; ttl = V[k][0]
        tt_ = ttl.replace(c["abmark"], f'<mark id="abm">{c["abmark"]}</mark>', 1)
        rows = "".join(f'<div class="card row abr" id="ar{i}" style="top:{1010 + i * 150}px"><div class="num">{i + 1}</div><div class="t">{t}</div></div>' for i, t in enumerate(c["abcap"]))
        b.append(f'''    <div class="sc" id="sB"><div class="lbl"><span class="pill">Про что ролик</span></div>
          <div class="card abc" id="abc"><div class="im"><img id="abi" src="assets/r{n}/v{k}.jpg"></div><div class="t">{tt_}</div></div>
          {rows}
        </div>''')
        js.append(f'scene("#sB", {a0}, {a1}); tl.fromTo("#abc", {{ scale: .72, y: 120, opacity: 0 }}, {{ scale: 1, y: 0, opacity: 1, duration: .45, ease: "expo.out" }}, {a0});')
        js.append(f'tl.fromTo("#abi", {{ scale: 1 }}, {{ scale: 1.12, duration: {a1 - a0:.2f}, ease: "sine.inOut" }}, {a0});')
        js.append(f'tl.to("#abm", {{ backgroundColor: "rgba(255,216,77,1)", duration: .35, ease: "power2.out" }}, {a0 + .35});')
        st = max(.12, min(.3, (a1 - at - .6) / 3))
        js.append(f'[0, 1, 2].forEach(i => inCard("#ar" + i, {at} + i * {st:.3f}));')

    # ---- таймер
    if c.get("tm"):
        t0 = c["tm"][0]; td = c["tm"][1] - t0
        b.append('''    <div class="sc" id="sT"><div class="lbl"><span class="pill">Forge Vision</span></div><div class="h" id="hT">Ролик готов через<i></i></div>
          <div class="card sw" id="sw"><div class="tm" id="tm">00:00</div><div class="pb"><div id="pbar"></div></div>
            <div class="stg"><div class="chip2 good" id="c1">Озвучка ✓</div><div class="chip2 good" id="c2">Картинки ✓</div><div class="chip2 good" id="c3">Монтаж ✓</div></div></div>
          <div class="note" id="nT" style="left:330px;top:1100px">готово!</div></div>''')
        js.append(f'scene("#sT", {t0}, {c["tm"][1]}); inHead("#hT", {t0 + .02}); inCard("#sw", {t0 + .05});')
        cnt = max(.6, td - .35)
        js.append(f'const TM = {{ s: 0 }}; tl.to(TM, {{ s: 900, duration: {cnt:.2f}, ease: "power1.in", onUpdate: () => {{ const m = Math.floor(TM.s / 60), s = Math.floor(TM.s % 60); document.getElementById("tm").textContent = String(m).padStart(2, "0") + ":" + String(s).padStart(2, "0"); }} }}, {t0 + .1});')
        js.append(f'tl.to("#pbar", {{ width: "100%", duration: {cnt:.2f}, ease: "power1.in" }}, {t0 + .1}); ["#c1","#c2","#c3"].forEach((x, i) => tl.to(x, {{ opacity: 1, duration: .1 }}, {t0 + .2} + i * {cnt / 3:.2f}));')
        js.append(f'tl.to("#pbar", {{ backgroundColor: "#2f9e62", duration: .2 }}, {t0 + .1 + cnt}); note("#nT", {t0 + .1 + cnt - .05});')
    if c.get("up"):
        # ---- загрузка
        u = c["up"][0]
        b.append(f'    <div class="sc" id="sU"><div class="lbl"><span class="pill">YouTube Studio</span></div>\n{ys}      <div class="toast" id="toast"><i><svg width="22" height="22" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" stroke="#fff" stroke-width="3" fill="none"/></svg></i>Видео опубликовано</div></div>')
        js.append(f'scene("#sU", {u}, {c["up"][1]}); inCard("#ys", {u});')
        js.append(f'const UP = {{ v: 60 }}; tl.to(UP, {{ v: 100, duration: .6, ease: "power1.inOut", onUpdate: () => {{ document.getElementById("up1").textContent = UP.v >= 99.5 ? "Загрузка завершена · проверки пройдены" : "Загрузка… " + Math.round(UP.v) + "%"; }} }}, {u + .1});')
        js.append(f'tl.fromTo("#ubar", {{ width: "60%" }}, {{ width: "100%", duration: .6, ease: "power1.inOut" }}, {u + .1}); tl.to("#ubar", {{ backgroundColor: "#2ba640", duration: .1 }}, {u + .7});')
        js.append(f'tl.set("#cur", {{ x: 760, y: 1500 }}, {u}); tl.to("#cur", {{ opacity: 1, duration: .1 }}, {u + .05}); move(168, 912, {u + .08}, .3); click({u + .4});')
        js.append(f'tl.to("#r4", {{ borderColor: "#065fd4", duration: .1 }}, {u + .44}); tl.to("#r4b", {{ scale: 1, duration: .18, ease: "back.out(3)" }}, {u + .44});')
        js.append(f'move(850, 1150, {u + .52}, .3); click({u + .86}); tl.to("#pubb", {{ scale: .94, backgroundColor: "#0b4fb0", duration: .07 }}, {u + .86}); tl.to("#pubb", {{ scale: 1, duration: .15 }}, {u + .94});')
        js.append(f'tl.to("#cur", {{ opacity: 0, duration: .15 }}, {u + 1.05}); tl.fromTo("#toast", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: .22, ease: "power3.out" }}, {u + .96});')
    # ---- «по 2 ролика в день»
    if c.get("dy"):
        dd = c["dy"]
        b.append(f'    <div class="sc" id="sD"><div class="lbl"><span class="pill">{dd.get("label", "Без ограничений")}</span></div><div class="h" id="hD">{dd["head"]}<i></i></div>')
        for i, (t, tt, *ic_) in enumerate(dd["rows"]):
            b.append(f'      <div class="card row" id="d{i}" style="top:{620 + i * (230 if len(dd["rows"]) < 4 else 200)}px"><div class="ic">{svg(ic_[0] if ic_ else ("clock" if i == 1 else "cam"), ink)}</div><div class="t" style="font-size:{44 if len(t) > 16 else 52}px">{t}</div><div class="tag ok" id="dt{i}">✓</div></div>')
        b.append('    </div>')
        js.append(f'scene("#sD", {dd["t0"]}, {dd["t1"]}); inHead("#hD", {dd["ht"] - .2});')
        for i, (t, tt, *_x) in enumerate(dd["rows"]): js.append(f'inCard("#d{i}", {tt - .2}); pop("#dt{i}", {tt + .15});')
    if c.get("gr"):
        # ---- рост просмотров
        g0, g1 = c["gr"]
        if c.get("grT"):   # скрин Studio пользователя: график открывается слева направо, потом наезд на доход
            gv, gm = c["grT"]["views"], c["grT"]["money"]
            q = 960 / 655  # 1000-шкала скрина → px в сцене (кроп x 0..655, y 45..440)
            mx, my, mw, mh = 22 * q, (112 - 45) * q, 595 * q, (290 - 112) * q
            rx, ry, rw = 457 * q, (428 - 45) * q, 135 * q
            b.append(f'''    <div class="sc" id="sG"><div class="lbl"><span class="pill">YouTube Studio · 28 дней</span></div><div class="h" id="hG" style="top:330px;font-size:70px">Просмотры растут<i></i></div>
          <div class="card grc" id="grc"><div class="gi" id="gi"><img src="assets/r{n}/studio.png">
            <div class="mask" id="gmask" style="left:{mx:.0f}px;top:{my:.0f}px;width:{mw:.0f}px;height:{mh:.0f}px"></div>
            <div class="ul" id="gul" style="left:{rx:.0f}px;top:{ry:.0f}px"></div></div></div>
          <div class="note" id="nG" style="left:380px;top:1150px">доход канала</div></div>''')
            js.append(f'scene("#sG", {g0}, {g1}); inHead("#hG", {g0 + .02}); inCard("#grc", {g0 + .05});')
            js.append(f'tl.fromTo("#gmask", {{ left: {mx:.0f}, width: {mw:.0f} }}, {{ left: {mx + mw:.0f}, width: 0, duration: {max(.9, gv - g0):.2f}, ease: "power1.inOut" }}, {g0 + .3});')
            zs = 1.8
            js.append(f'tl.to("#gi", {{ scale: {zs}, x: {-(rx * zs) + 140:.0f}, y: {-(ry * zs) + 360:.0f}, duration: .6, ease: "power3.inOut" }}, {gm - .45});')
            js.append(f'tl.to("#gul", {{ width: {rw:.0f}, duration: .35, ease: "power2.out" }}, {gm + .2}); note("#nG", {gm + .25});')
        else:              # линия без цифр (скрина Studio нет)
            b.append(f'''    <div class="sc" id="sG"><div class="lbl"><span class="pill">YouTube Studio</span></div>
          <div class="card gl" id="gl"><div class="gt">{c.get("grlab", "Просмотры")}</div><div class="up" id="gup">↑ растут</div>
            <svg viewBox="0 0 800 460"><path d="M0 440 H800" stroke="{"rgba(255,255,255,.12)" if dark else "#ece6da"}" stroke-width="3"/>
            <defs><linearGradient id="gfill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f9e62" stop-opacity=".22"/><stop offset="1" stop-color="#2f9e62" stop-opacity="0"/></linearGradient>
            <clipPath id="gclip"><rect id="gcr" x="-20" y="-40" width="0" height="540"/></clipPath></defs>
            <g clip-path="url(#gclip)"><path d="M0 420 C 120 410, 170 380, 250 360 S 380 330, 450 270 S 560 230, 620 150 S 720 60, 800 20 L 800 440 L 0 440 Z" fill="url(#gfill)"/>
            <path id="gline" d="M0 420 C 120 410, 170 380, 250 360 S 380 330, 450 270 S 560 230, 620 150 S 720 60, 800 20" stroke="#2f9e62" stroke-width="10" fill="none" stroke-linecap="round"/></g>
            <circle id="gdot" cx="0" cy="420" r="16" fill="#2f9e62" stroke="#fff" stroke-width="6" opacity="0"/></svg></div></div>''')
            gd_ = max(1.2, g1 - g0 - .55)
            js.append(f'scene("#sG", {g0}, {g1}); inCard("#gl", {g0 + .02}); tl.to("#gdot", {{ opacity: 1, duration: .15 }}, {g0 + .3});')
            js.append(f'const GP = document.getElementById("gline"), GL = GP.getTotalLength(), GO = {{ p: 0 }};')
            js.append(f'tl.to(GO, {{ p: 1, duration: {gd_:.2f}, ease: "power1.inOut", onUpdate: () => {{ let lo = 0, hi = GL, x = GO.p * 800, pt; for (let k = 0; k < 22; k++) {{ const m = (lo + hi) / 2; pt = GP.getPointAtLength(m); if (pt.x < x) lo = m; else hi = m; }} '
                      f'document.getElementById("gcr").setAttribute("width", x + 20); const d = document.getElementById("gdot"); d.setAttribute("cx", pt.x); d.setAttribute("cy", pt.y); }} }}, {g0 + .3});')
            js.append(f'pop("#gup", {g0 + .3 + gd_ * .7:.2f});')
    # ---- карточка одного ролика: обложка, название, счётчик просмотров (Такие ролики)
    if c.get("vcard"):
        v = c["vcard"]; v0, v1 = v["t0"], v["t1"]
        b.append(f'''    <div class="sc" id="sV"><div class="lbl"><span class="pill">YouTube · {v["channel"]}</span></div>
      <div class="card vcd" id="vcd"><div class="im"><img id="vci" src="assets/r{n}/{v["img"]}"></div><div class="tt">{v["title"]}</div>
        <div class="st"><div class="big"><b id="vcn">0</b><span>просмотров</span></div><div class="sm"><b>{v["likes"]}</b><span>лайков</span></div><div class="sm"><b>{v["date"]}</b><span>{v.get("year", "")}</span></div></div></div></div>''')
        js.append(f'scene("#sV", {v0}, {v1}); tl.fromTo("#vcd", {{ scale: .8, y: 90, opacity: 0 }}, {{ scale: 1, y: 0, opacity: 1, duration: .45, ease: "expo.out" }}, {v0});')
        js.append(f'tl.fromTo("#vci", {{ scale: 1.12 }}, {{ scale: 1, duration: {v1 - v0:.2f}, ease: "sine.out" }}, {v0});')
        js.append(f'const VC = {{ x: 0 }}; tl.to(VC, {{ x: {v["views"]}, duration: {max(.8, v1 - v0 - .7):.2f}, ease: "power2.out", onUpdate: () => {{ document.getElementById("vcn").textContent = Math.round(VC.x).toString().replace(/\\B(?=(\\d{{3}})+(?!\\d))/g, " "); }} }}, {v0 + .25});')

    # ---- глобус: зрители из разных стран (№25 перезапуск)
    if c.get("globe"):
        q0, q1 = c["globe"]
        cn_ = "".join(f'<span class="cn" id="cn{i}">{t}</span>' for i, t in enumerate(c["countries"]))
        b.append(f'''    <div class="sc" id="sW"><div class="lbl"><span class="pill">Зрители по всему миру</span></div><div class="h" id="hW">Смотрят в разных странах<i></i></div>
      <div class="card glb" id="glb"><canvas id="gcv" width="760" height="760"></canvas></div>
      <div class="ctr" id="ctr">{cn_}</div></div>''')
        js.append(f'scene("#sW", {q0}, {q1}); inHead("#hW", {q0 + .02}); inCard("#glb", {q0 + .05});')
        cst = min(.3, (q1 - q0 - .9) / max(1, len(c["countries"])))
        js.append('''const LAND = [[60,75,-165,-60],[45,60,-130,-55],[25,45,-125,-75],[15,25,-105,-85],[-5,12,-80,-50],[-20,-5,-75,-35],[-35,-20,-70,-45],[-55,-35,-75,-62],[60,72,-50,-20],[50,60,-10,2],[43,55,-5,30],[36,43,-9,28],[55,70,5,40],[45,70,30,140],[35,45,40,135],[20,35,35,60],[25,35,60,90],[8,25,68,90],[10,30,95,120],[20,40,100,122],[30,45,125,145],[-10,5,95,140],[15,35,-15,35],[0,15,-15,45],[-15,0,10,40],[-35,-15,15,35],[-38,-12,115,153],[-45,-38,145,150],[-25,-12,44,50]];
    const isLand = (la, lo) => LAND.some(([a, b, c, d]) => la >= a && la <= b && lo >= c && lo <= d);
    const GD = []; for (let la = -60; la <= 78; la += 3.2) { const st = 3.2 / Math.max(.25, Math.cos(la * Math.PI / 180)); for (let lo = -180; lo < 180; lo += st) GD.push([la, lo, isLand(la, lo)]); }
    const GW = { r: 0, on: 0 }; const gcv = document.getElementById("gcv"), gx = gcv.getContext("2d");''')
        js.append(f'const PINS = {json.dumps(c["pins"], ensure_ascii=False)};')
        js.append('''function drawGlobe() { gx.clearRect(0, 0, 760, 760); const R = 330, cx = 380, cy = 380, tilt = 18 * Math.PI / 180;
      gx.fillStyle = "#f4efe6"; gx.beginPath(); gx.arc(cx, cy, R, 0, 7); gx.fill(); gx.strokeStyle = "#e6dfd2"; gx.lineWidth = 3; gx.stroke();
      const P = (la, lo) => { const f = la * Math.PI / 180, l = (lo + GW.r) * Math.PI / 180; const x = Math.cos(f) * Math.sin(l), y = Math.sin(f), z = Math.cos(f) * Math.cos(l);
        const y2 = y * Math.cos(tilt) - z * Math.sin(tilt), z2 = y * Math.sin(tilt) + z * Math.cos(tilt); return [cx + R * x, cy - R * y2, z2]; };
      for (const [la, lo, ld] of GD) { const [x, y, z] = P(la, lo); if (z <= 0) continue; gx.fillStyle = ld ? `rgba(58,54,49,${.25 + .6 * z})` : `rgba(58,54,49,${.05 + .05 * z})`; gx.beginPath(); gx.arc(x, y, ld ? 3.4 : 2, 0, 7); gx.fill(); }
      PINS.forEach(([la, lo, t0]) => { const k = Math.max(0, Math.min(1, (GW.on - t0) / .3)); if (!k) return; const [x, y, z] = P(la, lo); if (z <= .05) return;
        const pr = ((GW.on - t0) % 1.2) / 1.2; gx.strokeStyle = `rgba(47,158,98,${(1 - pr) * .6 * z})`; gx.lineWidth = 4; gx.beginPath(); gx.arc(x, y, 10 + 34 * pr, 0, 7); gx.stroke();
        gx.fillStyle = `rgba(47,158,98,${k * z})`; gx.beginPath(); gx.arc(x, y, 11 * k, 0, 7); gx.fill(); gx.fillStyle = "#fff"; gx.beginPath(); gx.arc(x, y, 4.5 * k, 0, 7); gx.fill(); }); }''')
        js.append(f'tl.to(GW, {{ r: {c.get("globe_rot", 110)}, on: {q1 - q0:.2f}, duration: {q1 - q0:.2f}, ease: "none", onUpdate: drawGlobe }}, {q0});')
        js.append(f'{json.dumps(list(range(len(c["countries"]))))}.forEach(i => pop("#cn" + i, {q0 + .45} + i * {cst:.3f}));')
    # ---- обложки новых тем по формуле канала (Форматы перезапуск)
    if c.get("ideas_cards"):
        ic = c["ideas_cards"]; ICOL = [("#3c5a8a", "#c9a24a"), ("#5a6b4a", "#b5652e"), ("#2f6f7a", "#8a3a2f")]
        cards_ = "".join(f'<div class="card idc" id="id{i}" style="top:{470 + i * 350}px"><div class="th" style="background:linear-gradient(100deg,{ICOL[i % 3][0]} 0 49.6%,{ICOL[i % 3][1]} 50.4% 100%)"><span class="lo">{lo}</span><span class="ar">→</span><span class="hi">{hi}</span></div><div class="tt">{t}</div></div>' for i, (t, lo, hi, tt) in enumerate(ic["items"]))
        b.append(f'    <div class="sc" id="sN"><div class="lbl"><span class="pill">{ic["label"]}</span></div><div class="h" id="hN">{ic["head"]}<i></i></div>{cards_}</div>')
        js.append(f'scene("#sN", {ic["t0"]}, {ic["t1"]}); inHead("#hN", {ic["t0"] + .02});')
        for i, (t, lo, hi, tt) in enumerate(ic["items"]): js.append(f'inCard("#id{i}", {tt});')

    # ---- промокоды
    p0 = c["pr"][0]
    b.append(f'    <div class="sc" id="sP"><div class="lbl"><span class="pill">Первым пользователям</span></div><div class="h" id="hP">Сейчас раздают<i></i></div>\n      {P}\n    </div>')
    js.append(f'scene("#sP", {p0}, {c["pr"][1] + .3}); inHead("#hP", {p0 + .05});')
    js.append(f'[["#p1", "#q1p", .5], ["#p2", "#q2p", 1.1], ["#p3", "#q3p", 2.0]].forEach(([p, q, t]) => {{ inCard(p, {p0} + t - .2); tl.fromTo(q, {{ opacity: 0, scale: .6 }}, {{ opacity: 1, scale: 1, duration: .4, ease: "back.out(2.6)" }}, {p0} + t + .35); }});')
    b.append('  </div>')
    script = f'''  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#dots", {{ x: 0, y: 0 }}, {{ x: -50, y: -80, duration: {D}, ease: "none" }}, 0);
    function inCard(sel, t) {{ tl.fromTo(sel, {{ y: 70, scale: .95, rotationX: 8, opacity: 0 }}, {{ y: 0, scale: 1, rotationX: 0, opacity: 1, duration: .75, ease: "expo.out" }}, t); }}
    function inHead(sel, t) {{ tl.fromTo(sel, {{ y: 24, opacity: 0, filter: "blur(8px)" }}, {{ y: 0, opacity: 1, filter: "blur(0px)", duration: .5, ease: "power3.out" }}, t); }}
    function scene(id, t0, t1) {{ tl.set(id, {{ opacity: 1 }}, t0); tl.to(id, {{ opacity: 0, scale: .96, filter: "blur(6px)", duration: .25, ease: "power2.in" }}, t1 - .25); }}
    function note(sel, t) {{ tl.fromTo(sel, {{ opacity: 0, clipPath: "inset(0 100% 0 0)" }}, {{ opacity: 1, clipPath: "inset(0 0% 0 0)", duration: .45, ease: "power2.out" }}, t); }}
    function pop(sel, t) {{ tl.fromTo(sel, {{ opacity: 0, scale: .6 }}, {{ opacity: 1, scale: 1, duration: .35, ease: "back.out(2.6)" }}, t); }}
    function move(x, y, t, d) {{ tl.to("#cur", {{ x: x, duration: d, ease: "power3.inOut" }}, t); tl.to("#cur", {{ y: y, duration: d, ease: "back.out(1.2)" }}, t); }}
    function click(t) {{ tl.to("#cur", {{ scale: .86, duration: .07, transformOrigin: "0 0" }}, t); tl.to("#cur", {{ scale: 1, duration: .1 }}, t + .08); }}
    {chr(10).join("    " + x for x in js)}
    window.__timelines["cards{n}"] = tl;
  </script>
</template>
'''
    open(f"{CMP}/cards{n}.html", "w", encoding="utf-8").write(head + "\n".join(b) + "\n" + script)

    if c.get("gp"):
        # ---- ChatGPT: локальное время 0 = начало сцены
        g = open(f"{CMP}/gpt38.html", encoding="utf-8").read().replace("gpt38", f"gpt{n}")
        sents = re.split(r'(?<=[.!?])\s+', c["text"]); k4 = max(1, len(sents) // 4)
        paras = [" ".join(sents[i:i + k4]) for i in range(0, len(sents), k4)]
        g = re.sub(r'    const L = \[.*?\];', '    const L = ' + json.dumps(paras, ensure_ascii=False) + ';', g, count=1, flags=re.S)
        g = g.replace("Сценарий · Древние люди", f"Сценарий · {c['topic']}")
        gd = c["gp"][1] - c["gp"][0]
        g = g.replace('duration: 9.4, ease: "sine.inOut"', f'duration: {gd:.2f}, ease: "sine.inOut"')
        if c.get("q1"):
            ideas = "".join(f'<div class="ln">{i + 1}. {t}</div>' for i, t in enumerate(c["ideas"]))
            g = re.sub(r'(<div class="card" id="card1"[^>]*><div class="hd">)[^<]*(</div>).*?(</div>\s*<div class="bubble" id="bubble2")', lambda m: m.group(1) + "Ответ ChatGPT · 5 идей" + m.group(2) + ideas + m.group(3), g, count=1, flags=re.S)
            g = g.replace("Придумай 5 идей роликов в стиле этого канала", c["q1"])
            g = re.sub(r'(<div class="bubble" id="bubble2"[^>]*>)[^<]*', lambda m: m.group(1) + c["q2"], g, count=1)
            body = f'''    tl.to("#hello", {{ opacity: 0, y: -20, duration: 0.2 }}, {c["gq1"] + 1.2});
        const TS1 = typeMsg({json.dumps(c["q1"], ensure_ascii=False)}, {c["gq1"]});
        tl.fromTo("#bubble", {{ y: 40, opacity: 0, scale: 0.96 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.45, ease: "expo.out" }}, TS1 + 0.08);
        thinking(TS1 + 0.3);
        tl.fromTo("#card1", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power2.out" }}, TS1 + 0.6);
        tl.to("#cur", {{ x: 700, y: 1380, duration: 0.5, ease: "power2.inOut" }}, {c["gq2"] - .4});
        const TS2 = typeMsg({json.dumps(c["q2"], ensure_ascii=False)}, {c["gq2"]});
        tl.to("#chat", {{ y: -300, duration: 0.4, ease: "power2.inOut" }}, TS2 + 0.2);
        tl.fromTo("#bubble2", {{ y: 40, opacity: 0, scale: 0.96 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.45, ease: "expo.out" }}, TS2 + 0.08);
        thinking(TS2 + 0.3);
        const W0 = TS2 + 0.85;
    '''
        else:
            g = g.replace("Придумай 5 идей роликов в стиле этого канала", c["q2"])
            g = re.sub(r'<div class="card" id="card1".*?</div></div>\s*<div class="bubble" id="bubble2"[^>]*>[^<]*</div>\s*', '', g, count=1, flags=re.S)
            g = g.replace('<div class="card" id="card" style="top:730px">', '<div class="card" id="card" style="top:200px">')
            body = f'''    tl.to("#hello", {{ opacity: 0, y: -20, duration: 0.2 }}, {c["gq2"] + .8});
        const TS2 = typeMsg({json.dumps(c["q2"], ensure_ascii=False)}, {c["gq2"]});
        tl.fromTo("#bubble", {{ y: 40, opacity: 0, scale: 0.96 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.45, ease: "expo.out" }}, TS2 + 0.08);
        thinking(TS2 + 0.3);
        const W0 = TS2 + 0.6;
    '''
        body += f'''    const Wn = words.length, span = Math.max(0.6, Math.min(1.3, {c["gcopy"]} - 0.7 - W0));
        const CT = parseFloat(document.getElementById("card").style.top);
        tl.fromTo("#card", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power2.out" }}, W0 - 0.1);
        tl.fromTo("#card", {{ clipPath: "inset(0px 0px 92% 0px round 34px)" }}, {{ clipPath: "inset(0px 0px 0% 0px round 34px)", duration: span, ease: "none" }}, W0);
        words.forEach((w, i) => {{ tl.to(w, {{ opacity: 1, duration: 0.08 }}, W0 + span * i / Wn); }});
        tl.to("#chat", {{ y: -(CT - 16), duration: Math.min(1.0, span), ease: "power2.inOut" }}, W0);
        tl.to({json.dumps(["#bubble", "#bubble2", "#card1"] if c.get("q1") else ["#bubble"])}, {{ opacity: 0, duration: .35 }}, W0 + .2);
        const TC = {c["gcopy"]};
        tl.to("#cur", {{ x: 120, y: 760, duration: 0.25, ease: "power2.inOut" }}, TC - 0.3);
        words.forEach((w, i) => {{ tl.set(w, {{ className: "w sel" }}, TC + 0.32 * i / Wn); }});
        tl.to("#cur", {{ x: 900, y: 1000, duration: 0.32, ease: "none" }}, TC);
        tl.fromTo("#toast", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.2, ease: "power2.out" }}, TC + 0.38);
    '''
        g = g.replace("acc += 0.024 + ((i * 53) % 7) * 0.005 + (c === \" \" ? 0.035 : 0);", "acc += (0.024 + ((i * 53) % 7) * 0.005 + (c === \" \" ? 0.035 : 0)) * 0.5;")
        assert "* 0.5;" in g
        a = g.index("    // Запрос 1"); z = g.index('    window.__timelines')
        g = g[:a] + body + g[z:]
        open(f"{CMP}/gpt{n}.html", "w", encoding="utf-8").write(g)

    # ---- заставка Forge Vision (своя для каждого рилса)
    it = c["intro"]; s = open(f"{CMP}/intro37.html", encoding="utf-8").read().replace("intro37", f"intro{n}")
    chips = "".join(f'    <div class="chip" id="k{i}" style="left:300px;width:480px;top:{780 + i * 140}px"><div class="i">{svg(ic, "#e3c266")}</div><div class="t">{t}</div><div class="ok"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" stroke="#1b1406" stroke-width="3" fill="none"/></svg></div></div>\n' for i, (t, _, ic) in enumerate(it["chips"]))
    s = re.sub(r'    <div class="chip" id="k0".*?(    <div class="brand")', lambda m: chips + m.group(1), s, count=1, flags=re.S)
    if it["chips"]:
        s = re.sub(r'<div class="tag" id="tag"[^>]*>[^<]*</div>', f'<div class="tag" id="tag" style="top:1250px">{it["tag"]}</div>', s)
        tj = f'''    {json.dumps([t for _, t, _ in it["chips"]])}.forEach((t, i) => {{
      tl.fromTo("#k" + i, {{ opacity: 0, x: 60, filter: "blur(6px)" }}, {{ opacity: 1, x: 0, filter: "blur(0px)", duration: .4, ease: "power3.out" }}, t - .12);
      tl.to("#k" + i + " .ok", {{ scale: 1, duration: .3, ease: "back.out(3)" }}, t + .2);
    }});
    tl.fromTo("#tag", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: .5, ease: "power3.out" }}, {it["tagT"]});
'''
        s = re.sub(r'    tl\.to\("#brand".*?ease: "power3\.out" \}, 5\.0\);\n', lambda m: '    tl.to("#brand", { y: -520, scale: .5, duration: .7, ease: "power3.inOut" }, 1.6);\n' + tj, s, count=1, flags=re.S)
    else:  # №39: большая подпись под логотипом
        words_ = it["tag"].split()
        s = s.replace("  </style>", '''    #root .cap2 { position: absolute; left: 60px; right: 60px; top: 1010px; text-align: center; font-weight: 800; font-size: 84px; line-height: 1.08; letter-spacing: -2.5px; color: #f4ecd6; }
    #root .cap2 span { display: inline-block; opacity: 0; }
    #root .cap2 em { font-style: normal; background: linear-gradient(180deg, #fbe7a8 0%, #d6b254 60%, #9c7a2c 100%); -webkit-background-clip: text; background-clip: text; color: transparent; }
  </style>''', 1)
        caps_ = "".join(f'<span>{w}</span> ' for w in words_[:-1]) + f'<span><em>{words_[-1]}</em></span>'
        s = re.sub(r'<div class="tag" id="tag"[^>]*>[^<]*</div>', f'<div class="cap2" id="cap2">{caps_}</div>', s)
        tj = f'''    tl.fromTo("#cap2 span", {{ opacity: 0, y: 40, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: .55, stagger: .16, ease: "power3.out" }}, {it["tagT"]});
'''
        s = re.sub(r'    tl\.to\("#brand".*?ease: "power3\.out" \}, 5\.0\);\n', lambda m: f'    tl.to("#brand", {{ y: -330, scale: .72, duration: .7, ease: "power3.inOut" }}, {it["tagT"] - .45:.2f});\n' + tj, s, count=1, flags=re.S)
    assert "intro37" not in s and ("#k0" not in s or it["chips"]), "заставка не собралась"
    open(f"{CMP}/intro{n}.html", "w", encoding="utf-8").write(s)

    # ---- Forge Vision: локальное 0 = начало заставки (0..intro — заставка, дальше приложение)
    f = open(f"{CMP}/fv38.html", encoding="utf-8").read().replace("fv38", f"fv{n}")
    f = re.sub(r'(<div class="tx" id="tx" style="opacity:0">).*?(</div>)', lambda m: m.group(1) + c["text"] + m.group(2), f, count=1, flags=re.S)
    items = [f'            <div class="st"{" id=\"sPhoto\"" if i == c["style"] else ""}><img src="assets/thumbs/fv/s{i:02d}.png"><span>{t}</span>{"<div class=\"ring\" id=\"sRing\"></div>" if i == c["style"] else ""}</div>' for i, t in enumerate(STYLES)]
    g0 = f.index('          <div class="grid">') + len('          <div class="grid">\n'); g1 = f.index('          </div>\n        </div>\n      </div>\n      <div class="fade">')
    f = f[:g0] + "\n".join(items) + "\n" + f[g1:]
    T = c["fvt"]; fd = c["fv"][1] - c["fv"][0]; S1 = T.get("s1v", 620)
    sj = []; last = S1
    for a_, b_, to in T["scroll"]:
        to = scroll_for(c["style"]) if to == "end" else to
        sj.append(f'    tl.to("#content", {{ y: -{to}, duration: {b_ - a_:.2f}, ease: "power1.inOut" }}, {a_});'); last = to
    sx, sy_ = style_xy(c["style"], last)
    fmt_scroll = S1 if (not T["scroll"] or T["fmt"] < T["scroll"][0][0]) else last
    s0 = f.index("    tl.fromTo(\"#cam\""); s1 = f.index("    window.__timelines")
    fj = f'''    tl.fromTo("#cam", {{ scale: 1.0 }}, {{ scale: 1.03, duration: {fd:.2f}, ease: "sine.inOut" }}, 0);
    gsap.set("#kVideo", {{ boxShadow: GOLD, color: "#e3c16e", backgroundColor: "#111313" }}); gsap.set("#kPhoto", {{ boxShadow: NONE, color: "#e5e5de", backgroundColor: "#1e1f22" }});
    tl.fromTo("#cur", {{ x: 600, y: 1000, opacity: 0 }}, {{ opacity: 1, duration: 0.08 }}, {T["field"] - .35});
    move(470, sy(500, 0), {T["field"] - .3}, 0.28); click({T["field"]});
    tl.to("#ta", {{ boxShadow: "inset 0 0 0 2px #5b5c5f", duration: 0.1 }}, {T["field"] + .02});
    tl.to("#ph", {{ opacity: 0, duration: 0.06 }}, {T["paste"] - .05});
    tl.fromTo("#tx", {{ opacity: 0, y: 6 }}, {{ opacity: 1, y: 0, duration: 0.15, ease: "power2.out" }}, {T["paste"]});
    const C = {{ v: 0 }};
    tl.to(C, {{ v: {len(c["text"])}, duration: 0.25, ease: "power2.out", onUpdate: () => {{ document.getElementById("cnt").textContent = Math.round(C.v) + " / 150000"; }} }}, {T["paste"]});
    tl.to("#ta", {{ boxShadow: "inset 0 0 0 2px #26272a", duration: 0.2 }}, {T["paste"] + .3});
    tl.to("#content", {{ y: -{S1}, duration: 0.35, ease: "power3.inOut" }}, {T["s1"]});
    // пролистывание всей сетки стилей (59 стилей, как в приложении)
{chr(10).join(sj)}
    move(440, sy(832, {fmt_scroll}), {T["fmt"] - .3}, 0.25);
    click({T["fmt"]}); press("#f916", {T["fmt"]});
    tl.to("#f169", {{ boxShadow: NONE, color: "#e5e5de", backgroundColor: "#1e1f22", duration: 0.15 }}, {T["fmt"] + .04});
    tl.to("#f916", {{ boxShadow: GOLD, color: "#e3c16e", backgroundColor: "#111313", duration: 0.15 }}, {T["fmt"] + .04});
    move({sx}, {sy_}, {T["sty"] - .2}, 0.17);
    click({T["sty"]}); press("#sPhoto", {T["sty"]});
    tl.to("#sRing", {{ opacity: 1, duration: 0.12 }}, {T["sty"] + .04});
    move(600, 1410, {T["cre"] - .3}, 0.22);
    click({T["cre"]}); press("#btn", {T["cre"]});
    tl.to("#bt", {{ opacity: 0, duration: 0.1 }}, {T["cre"] + .05});
    tl.to("#track", {{ opacity: 1, duration: 0.1 }}, {T["cre"] + .05});
    tl.fromTo("#fill", {{ scaleX: 0 }}, {{ scaleX: 0.03, duration: 0.01 }}, {T["cre"] + .05});
    tl.to("#pl1", {{ opacity: 1, duration: 0.12 }}, {T["cre"] + .1});
    tl.to("#cur", {{ opacity: 0, duration: 0.15 }}, {T["cre"] + .2});
    tl.fromTo("#note", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power2.out" }}, {T["cre"] + .2});
'''
    f = f[:s0] + fj + f[s1:]
    open(f"{CMP}/fv{n}.html", "w", encoding="utf-8").write(f)
    gd_ = (c["gp"][1] - c["gp"][0]) if c.get("gp") else 0
    print("html ok", n, "| cards", D, "| gpt", f"{gd_:.2f}", "| fv", f"{fd:.2f}", "| intro", it["dur"], "| style", STYLES[c["style"]], "scroll", last, "click", (sx, sy_))

# ---------------------------------------------------------------- сборка
def build(n, c):
    OUT = f"{ROOT}/{os.environ.get('OUT_DIR', 'монтаж_2026-12-19')}/рилс{n}"; os.makedirs(OUT, exist_ok=True)
    TMP = f"/tmp/claude-0/s/528700751458/scratchpad/r{n}build"; os.makedirs(TMP, exist_ok=True)
    for p in glob.glob(f"{TMP}/sub*.png"): os.remove(p)
    NAME = os.environ["OUT_NAME"]  # обязателен (правило 18.12: не перезаписывать старые версии)
    READY = os.environ.get("READY"); RSS = float(os.environ.get("READY_SS", c.get("rss", 0)))
    D = c["dur"]; AV = f"{S}/рилс{n}/{n}_аватар.mp4"; it = c["intro"]["dur"]
    PH = f"{TMP}/ready_ph.png"; placeholder_img(PH, 1080, 1920, ["ГОТОВЫЙ РОЛИК", c["topic"][:24]], 64)
    INP = [AV, f"{HF}/cards{n}.mp4", (f"{HF}/gpt{n}.mp4" if c.get("gp") else f"{HF}/cards{n}.mp4"), f"{HF}/fv{n}.mp4", f"{S}/общие/СКОЛЬКО_ПЛАТИТ_ЮТУБ.mp4", READY or PH, f"{S}/общие/СТА_ПОД_РИЛСЫ.mp4", f"{HF}/intro{n}.mp4"]
    def cs(i, a, b): return (i, f"trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,{N}")
    FIT = ("trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,split[rb{k}][rf{k}];[rb{k}]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=24:6,eq=brightness=-0.06[rbb{k}];"
           "[rf{k}]scale=1080:-2:flags=lanczos[rff{k}];[rbb{k}][rff{k}]overlay=0:(H-h)/2," + N)
    plan = []
    AVF = ",eq=brightness=-0.09:contrast=1.06:saturation=0.82,vignette=angle=0.75" if c.get("avdark") else ""
    for a, b in c["av"]: plan.append((a, b, (0, f"trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS{AVF},{N}")))
    for f_ in (c.get("feats") or ([c["feat"]] if c.get("feat") else [])): plan.append((f_["t0"], f_["t1"], cs(1, f_["t0"], f_["t1"])))
    if c.get("globe"): plan.append((*c["globe"], cs(1, *c["globe"])))
    if c.get("zeros"): plan.append((c["zeros"]["t0"], c["zeros"]["t1"], cs(1, c["zeros"]["t0"], c["zeros"]["t1"])))
    if c.get("vcard"): plan.append((c["vcard"]["t0"], c["vcard"]["t1"], cs(1, c["vcard"]["t0"], c["vcard"]["t1"])))
    for ci_, (ca_, cb_, cp_, css_) in enumerate(c.get("clips", [])): INP.append(cp_); plan.append((ca_, cb_, (len(INP) - 1, "FIT0", css_, css_ + cb_ - ca_)))
    if c.get("ideas_cards"): plan.append((c["ideas_cards"]["t0"], c["ideas_cards"]["t1"], cs(1, c["ideas_cards"]["t0"], c["ideas_cards"]["t1"])))
    if c.get("inc"): plan.append((*c["inc"], cs(1, *c["inc"])))
    if c.get("inc2"): plan.append((*c["inc2"], cs(1, *c["inc2"])))
    if c.get("c"): plan.append((*c["c"], cs(1, *c["c"])))
    if c.get("pl"): plan.append((c["pl"][0], c["pl"][1], (4, "FIT0", 0, c["pl"][1] - c["pl"][0])))
    if c.get("c2"): plan.append((*c["c2"], cs(1, *c["c2"])))
    if c.get("ab"): plan.append((*c["ab"], cs(1, *c["ab"])))
    if c.get("gp"): plan.append((c["gp"][0], c["gp"][1], cs(2, 0, c["gp"][1] - c["gp"][0])))
    plan.append((c["fv"][0], c["fv"][0] + it, (7, f"trim=0:{it:.3f},setpts=PTS-STARTPTS,{N}")))
    plan.append((c["fv"][0] + it, c["fv"][1], cs(3, it, c["fv"][1] - c["fv"][0])))
    if c.get("tm"): plan.append((*c["tm"], cs(1, *c["tm"])))
    rlen = c["rd"][1] - c["rd"][0]
    HOLD = c.get("hold") if READY else None
    def rseg(a, b, src):
        return (5, "FIT0", src, src + b - a) if w > h else (5, f"trim={src:.3f}:{src + b - a:.3f},setpts=PTS-STARTPTS,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,{N}")
    if READY:
        w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", READY], capture_output=True, text=True).stdout.strip().split(","))
        if HOLD:
            H, hd = HOLD; r0, r1 = c["rd"]
            plan.append((r0, H, rseg(r0, H, RSS))); plan.append((H, r1, rseg(H, r1, RSS + (H - r0) + hd)))
        else:
            plan.append((c["rd"][0], c["rd"][1], rseg(*c["rd"], RSS)))
    else:
        plan.append((c["rd"][0], c["rd"][1], (5, f"trim=0:{rlen:.3f},setpts=PTS-STARTPTS,{N}")))
    if c.get("up"): plan.append((*c["up"], cs(1, *c["up"])))
    if c.get("dy"): plan.append((c["dy"]["t0"], c["dy"]["t1"], cs(1, c["dy"]["t0"], c["dy"]["t1"])))
    if c.get("gr"): plan.append((*c["gr"], cs(1, *c["gr"])))
    plan.append((*c["pr"], cs(1, *c["pr"])))
    plan.append((c["cta"], D, (6, f"select='not(between(t,2.21,2.74))',setpts=N/FRAME_RATE/TB,setpts=PTS*{max(1.0, (D - c['cta']) / 3.54):.4f},fps=60,scale=-2:1920:flags=lanczos,crop=1080:1920,trim=0:{D - c['cta']:.3f},setpts=PTS-STARTPTS,{N}")))
    plan.sort(key=lambda x: x[0])
    t = 0
    for a, b, _ in plan:
        assert abs(a - t) < 0.02, f"дыра/наложение на {t:.2f} → {a:.2f}"; t = b
    assert abs(t - D) < 0.02, (t, D)
    segs = []
    for k, (a, b, sg) in enumerate(plan):
        if sg[1] == "FIT0": segs.append((sg[0], FIT.format(a=sg[2], b=sg[3], k=k)))
        else: segs.append(sg)
    # субтитры
    W = [w for w in json.load(open(f"{ROOT}/монтаж_слова/{n}_аватар.words.json", encoding="utf-8"))["words"] if w["start"] < D - 0.25]
    KEY = {"ютуб", "youtube", "миллион", "миллионы", "миллионов", "gpt", "forge", "vision", "forgevision", "15", "минут", "лимитов", "токенов", "промокоды", "бесплатный",
           "шапке", "профиля", "сохрани", "лица", "камеры", "голоса", "нейросеть", "просмотров", "просмотры", "копируешь", "2", "20", "45", "лайк", "готов", "ролик"}
    AVON = c["av"]; NOSUB = c["rd"] if (READY and not c.get("rdsubs")) else (0, 0)
    def clean(s): return s.replace("ForgeVision", "Forge Vision").replace("-настоящему", "по-настоящему").strip()
    subs = []
    # субтитры фразами (правка 19.12: не по слову и не зелёным — читаемые фразы на тёмной плашке)
    fnt = ImageFont.truetype(MX, 58); grp = []
    def flush():
        if not grp: return
        txt = " ".join(clean(w["word"]) for w in grp).strip(" ,—")
        if txt and txt[-1] in ".": txt = txt[:-1]
        txt = txt[0].upper() + txt[1:] if txt else txt
        a = grp[0]["start"]; b = grp[-1]["end"] + 0.2
        tw = fnt.getlength(txt); w_ = int(tw + 64); im = Image.new("RGBA", (1080, 140), (0, 0, 0, 0)); x0 = int(540 - w_ / 2)
        dr = ImageDraw.Draw(im); dr.rounded_rectangle((x0, 18, x0 + w_, 122), 28, fill=(16, 16, 18, 200))
        dr.text((540 - tw / 2, 34), txt, font=fnt, fill=(255, 255, 255, 255))
        p = f"{TMP}/sub{len(subs):03d}.png"; im.save(p); subs.append([p, a, b, 1500 if any(x0_ <= a < x1_ for x0_, x1_ in AVON) else 1600])
        grp.clear()
    for i, w in enumerate(W):
        if NOSUB[0] - 0.05 <= w["start"] < NOSUB[1] - 0.05 or (c.get("nosub") and c["nosub"][0] - 0.05 <= w["start"] < c["nosub"][1] - 0.05): flush(); continue
        cur = " ".join(clean(x["word"]) for x in grp + [w])
        if grp and fnt.getlength(cur) > 900: flush()
        grp.append(w)
        nxt_gap = W[i + 1]["start"] - w["end"] if i + 1 < len(W) else 9
        if w["word"].strip()[-1:] in ".?!" or (w["word"].strip()[-1:] == "," and len(grp) >= 2) or nxt_gap > 0.35 or (len(grp) >= 5 and w["word"].strip().lower() not in ("не", "и", "в", "на")) or len(grp) >= 6: flush()
    flush()
    for i in range(len(subs) - 1): subs[i][2] = min(subs[i][2], subs[i + 1][1] - 0.02)
    for s_ in subs:
        if s_[1] < NOSUB[0] < s_[2]: s_[2] = NOSUB[0]
    subs = [tuple(s_) for s_ in subs]
    def pill(txt, path):
        f = ImageFont.truetype(MX, 44); w = int(f.getlength(txt)) + 170
        im = Image.new("RGBA", (w + 40, 150), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((20, 30, w + 20, 130), 50, fill=(0, 0, 0, 110)); im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(12)))
        dr = ImageDraw.Draw(im); dr.rounded_rectangle((20, 20, w + 20, 120), 50, fill=(255, 253, 249, 255))
        dr.ellipse((44, 40, 104, 100), fill=(47, 158, 98)); dr.line((60, 71, 71, 82, 90, 58), fill=(255, 255, 255), width=7, joint="curve")
        dr.text((124, 42), txt, font=f, fill=(36, 34, 31)); im.save(path); return im.size[0]
    PW = [pill(t, f"{TMP}/p{i}.png") for i, (t, *_) in enumerate(c["pills"])]
    # звуки
    def rd(p):
        w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768; w.close(); return a
    KEYS = [rd(p) for p in sorted(glob.glob(f"{S}/звуки/клавиши/*.wav"))]
    rng = np.random.default_rng(int(n) if n.isdigit() else 55)
    def tock(f=520, dur=0.12):
        t = np.arange(int(SR * dur)) / SR; e = np.exp(-t * 45) * (1 - np.exp(-t * 900))
        return (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t)) * e
    def whoosh(dur, hi=900):
        n_ = int(SR * dur); X = np.fft.rfft(rng.standard_normal(n_)); fr = np.fft.rfftfreq(n_, 1 / SR)
        X *= 1 / (1 + (fr / hi) ** 4) / (1 + (200 / np.maximum(fr, 1)) ** 4); x = np.fft.irfft(X, n_); tt = np.linspace(0, 1, n_)
        return x * np.sin(np.pi * tt) ** 2 / np.max(np.abs(x))
    sfx = np.zeros(int(SR * D) + SR)
    def add(t, x, g):
        i = int(t * SR); m = min(len(x), len(sfx) - i); sfx[i:i + m] += g * x[:m]
    last = [-1]
    def key(t, g=0.5):
        k = rng.integers(len(KEYS))
        while k == last[0]: k = rng.integers(len(KEYS))
        last[0] = k; add(t, KEYS[k], g * rng.uniform(0.75, 1.1))
    def typeTimes(m):
        out, acc = [], 0
        for i, ch in enumerate(m): acc += (0.024 + ((i * 53) % 7) * 0.005 + (0.035 if ch == " " else 0)) * 0.5; out.append(acc)
        return out
    CL = 0.22
    for a, b, _ in plan:
        if not (HOLD and abs(a - HOLD[0]) < .01): add(a, whoosh(0.45), 0.07)
    for t_ in [p[1] for p in c["pills"]]: add(t_, tock(760, 0.07), 0.12)
    for f_ in (c.get("feats") or ([c["feat"]] if c.get("feat") else [])):
        for _, tt, _ in f_["rows"]: add(tt, tock(760, 0.07), 0.11)
    if c.get("zeros"):
        for i in range(len(c["zeros"]["views"])): add(c["zeros"]["t0"] + .15 + i * .18, tock(760, 0.07), 0.09)
    if c.get("globe"):
        q0, q1 = c["globe"]; add(q0, whoosh(0.6, 900), 0.07)
        for i in range(len(c["countries"])): add(q0 + .45 + i * min(.3, (q1 - q0 - .9) / max(1, len(c["countries"]))), tock(820, 0.06), 0.09)
    if c.get("ideas_cards"):
        for *_, tt in c["ideas_cards"]["items"]: add(tt + .1, tock(760, 0.07), 0.11)
    if c.get("c"):
        nv = len(c["ch"]["vids"])
        for i in range(nv): add(c["c"][0] + .35 + i * min(.22, 2.2 / nv), tock(900, 0.05), 0.05)
        add(c["hiT"], tock(760, 0.07), 0.10)
        add(c["clickT"] if c.get("clickT") else c["c"][1] - .45, tock(520), CL)
        if c.get("ab"):
            for i in range(3): add(c["abT"] + i * 0.15, whoosh(0.3, 1400), 0.05)
    if c.get("gp"):
        g0 = c["gp"][0]
        if c.get("q1"):
            for x in typeTimes(c["q1"]): key(g0 + c["gq1"] + x - 0.012)
        for x in typeTimes(c["q2"]): key(g0 + c["gq2"] + x - 0.012)
        add(g0 + c["gcopy"], tock(700, 0.06), 0.10)
    f0 = c["fv"][0]; T = c["fvt"]; it_ = c["intro"]
    add(f0 + 0.2, whoosh(1.0, 600), 0.12); add(f0 + 0.3, tock(110, 0.5), 0.16)
    for _, tt, _ in it_["chips"]: add(f0 + tt + .2, tock(880, 0.07), 0.08)
    add(f0 + it_["tagT"], whoosh(0.6, 700), 0.07)
    add(f0 + T["field"], tock(480), CL); key(f0 + T["paste"]); key(f0 + T["paste"] + .07)
    add(f0 + T["fmt"], tock(520), CL)
    for a_, b_, _ in T["scroll"]: add(f0 + a_, whoosh(b_ - a_ + .2, 1500), 0.06)
    add(f0 + T["sty"], tock(560), CL); add(f0 + T["cre"], tock(620, 0.1), CL + 0.04)
    if c.get("tm"):
        t0, t1 = c["tm"]
        for k in range(16): add(t0 + 0.1 + (t1 - t0 - .4) * (k / 16) ** 0.6, tock(1500, 0.02), 0.03)
        add(t1 - .3, tock(880, 0.12), 0.13)
    if c.get("up"): u = c["up"][0]; add(u + 0.4, tock(480), CL); add(u + 0.86, tock(520), CL); add(u + 0.96, tock(880, 0.08), 0.10)
    if c.get("dy"):
        for _, tt, *_x in c["dy"]["rows"]: add(tt + .15, tock(760, 0.07), 0.12)
    if c.get("grT"): add(c["grT"]["money"] + .2, tock(880, 0.1), 0.12)
    for tt in (.85, 1.45, 2.35): add(c["pr"][0] + tt, tock(760, 0.07), 0.12)
    w = wave.open(f"{TMP}/sfx.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(sfx, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    inp = []
    for k, p in enumerate(INP):
        inp += (["-loop", "1", "-framerate", "30", "-t", f"{rlen + .5:.2f}", "-i", p] if (k == 5 and not READY) else ["-i", p])
    IP = len(INP)
    for i in range(len(c["pills"])): inp += ["-loop", "1", "-t", f"{D:.3f}", "-i", f"{TMP}/p{i}.png"]
    ISFX = IP + len(c["pills"]); inp += ["-i", f"{TMP}/sfx.wav"]
    IMU = None
    if c.get("music") and not HOLD:
        IMU = ISFX + 1; inp += ["-ss", f"{c['music'][1]}", "-i", c["music"][0]]
    ISUB = ISFX + 1 + (1 if IMU else 0)
    for p, *_ in subs: inp += ["-i", p]
    fc = [f"[{i}:v]{flt}[g{k}]" for k, (i, flt) in enumerate(segs)]
    fc.append("".join(f"[g{k}]" for k in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0[b0]"); last_ = "b0"
    for i, ((t_, a, b, yy), pw) in enumerate(zip(c["pills"], PW)):
        fc.append(f"[{IP + i}:v]format=rgba,fade=in:st={a}:d=0.2:alpha=1[pi{i}];[{last_}][pi{i}]overlay=(W-{pw})/2:'{yy}+30*max(0,1-(t-{a})/0.3)':enable='between(t,{a},{b})'[pp{i}]"); last_ = f"pp{i}"
    for j, (p, a, b, yy) in enumerate(subs):
        fc.append(f"[{last_}][{ISUB + j}:v]overlay=0:{yy - 30}:enable='between(t,{a:.3f},{b:.3f})'[t{j}]"); last_ = f"t{j}"
    fc.append(f"[{last_}]format=yuv420p[v]")
    AF = f"aresample={SR},aformat=channel_layouts=stereo"
    fc.append(f"[0:a]atrim=0:{D},asetpts=PTS-STARTPTS,{AF},apad=pad_dur=4,loudnorm=I=-16:TP=-2[va]")
    mix = "[va][fx]"; ni = 2
    if IMU:
        fc.append(f"[{IMU}:a]atrim=0:{D},asetpts=PTS-STARTPTS,{AF},afade=in:st=0:d=0.6,afade=out:st={D - 1.8:.2f}:d=1.8,apad=pad_dur=4,loudnorm=I={c['music'][2]}:TP=-6[mu]")
        mix += "[mu]"; ni = 3
    fc.append(f"[{ISFX}:a]{AF}[fx];{mix}amix=inputs={ni}:duration=first:normalize=0,apad=pad_dur=4,loudnorm=I=-14:TP=-2.0:LRA=11[a]")
    res = f"{OUT}/{NAME}.mp4"
    assert not os.path.exists(res), f"уже есть {res} — новое имя OUT_NAME"
    final = res
    if HOLD: res = f"{TMP}/A.mp4"
    cmd = ["ffmpeg", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-t", f"{D:.3f}",
           "-c:v", "libx264", "-b:v", "5M", "-maxrate", "5M", "-bufsize", "10M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart", res]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-3000:]); raise SystemExit(1)
    if HOLD:  # пауза аватара: готовый ролик идёт ещё hd секунд со своим звуком
        H, hd = HOLD; src = RSS + (H - c["rd"][0]); D2 = D + hd
        vf = (f"[1:v]trim={src:.3f}:{src + hd:.3f},setpts=PTS-STARTPTS,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,{N}[v2]")
        fc2 = [f"[0:v]trim=0:{H:.3f},setpts=PTS-STARTPTS[v1]", vf, f"[0:v]trim={H:.3f},setpts=PTS-STARTPTS[v3]", "[v1][v2][v3]concat=n=3:v=1:a=0[v]",
               f"[0:a]atrim=0:{H:.3f},asetpts=PTS-STARTPTS[a1]",
               (f"anullsrc=r={SR}:cl=stereo,atrim=0:{hd:.3f}[a2]" if c.get("holdmute") else
                f"[1:a]atrim={src:.3f}:{src + hd:.3f},asetpts=PTS-STARTPTS,{AF},apad=pad_dur=3,loudnorm=I=-19:TP=-4,atrim=0:{hd:.3f},afade=in:d=0.12,afade=out:st={hd - .25:.2f}:d=0.25[a2]"),
               f"[0:a]atrim={H:.3f},asetpts=PTS-STARTPTS[a3]", "[a1][a2][a3]concat=n=3:v=0:a=1[ac]"]
        ins = ["-i", res, "-i", READY]
        if c.get("music"):
            ins += ["-ss", f"{c['music'][1]}", "-i", c["music"][0]]
            fc2.append(f"[2:a]atrim=0:{D2:.3f},asetpts=PTS-STARTPTS,{AF},afade=in:st=0:d=0.6,afade=out:st={D2 - 1.8:.2f}:d=1.8,apad=pad_dur=4,loudnorm=I={c['music'][2]}:TP=-6[mu];[ac][mu]amix=inputs=2:duration=first:normalize=0[am]")
        else: fc2.append("[ac]anull[am]")
        fc2.append("[am]apad=pad_dur=4,loudnorm=I=-14:TP=-2.0:LRA=11[a]")
        r = subprocess.run(["ffmpeg", "-y", *ins, "-filter_complex", ";".join(fc2), "-map", "[v]", "-map", "[a]", "-t", f"{D2:.3f}", "-c:v", "libx264", "-b:v", "5M", "-maxrate", "5M", "-bufsize", "10M",
                            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart", final], capture_output=True, text=True)
        if r.returncode: print(r.stderr[-3000:]); raise SystemExit(1)
        res = final; D = D2
    print(res, D)

if __name__ == "__main__":
    n, what = sys.argv[1], sys.argv[2]
    (gen_html if what == "html" else build)(n, CFG[n])
