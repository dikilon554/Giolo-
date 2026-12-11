# Материалы для моушна (собрано 11.12.2026)

Всё, что пользователь присылал как образцы и исходники для вставок. Собрано из `исходники/` (там в git ничего нет), картинки сжаты до 1400 px по длинной стороне, видео уменьшены. Использовать как **образец интерфейса и источник картинок**, а не как готовую вставку.

## Правила (из CLAUDE.md и обратной связи пользователя)
- Интерфейс (YouTube, ChatGPT, Forge Vision, Telegram) **перерисовываю и анимирую сам**, по образцу этих записей и скриншотов. Скриншот целиком в ролик не вставляю. Делаю максимально реалистично: шрифты, иконки, отступы, состояния кнопок, плавный курсор, выделение синим. Дешёвые круги и значки не годятся.
- Картинки и цифры (просмотры, доход) беру **только со скриншотов пользователя**, выдуманных не рисую.
- `income_demo.png` — демонстрационные данные, не выдавать за реальный результат без пометки. У скриншотов с одинаковым временем и экраном при разных суммах тоже есть признаки подделки: сообщаю об этом.
- Моушн не копирую один в один из прошлого рилса: каждый новый рилс чуть лучше и разнообразнее (новые приёмы: курсор, печать, ползунки, листание ленты внутри окна). Минимализм и анимации: `знания/референс_минимализм/` (6 скриншотов-образцов).
- Звуки интерфейса: мягкие, «АСМР/релакс», не резкие щелчки.

## Что где
- `записи_экрана/` — 8 коротких записей экрана (ChatGPT пустое поле, ответ; YouTube главная, поиск, страница ролика, чистый поиск) и 2 картинки курсора. Эталон для перерисовки интерфейса.
- `демо/` — `рилс_шукура_Forge_Vision_540p.mp4` (интеграция Forge Vision из рилса Шукура: логотип, «Полная студия», интерфейс; используем кусок 12,6–16,2 с, вшитые субтитры блюрим) и `СТА_ПОД_РИЛСЫ_540p.mp4` (демо-призыв, 4 с).
- `скриншоты/<папка исходников>/` — все скриншоты по рилсам (`рилс19` — YouTube, ChatGPT, Telegram, payout, style_grid; `рилс35` — доход; `хук_1210b` — shot1/shot2 канала Casual Finance и т.д.).
- Эталон монтажа целиком: `эталон/рилс35_v4_эталон.mp4`.

## Готовый код моушна (брать как основу, улучшать)
- `scripts/reel22.py` — карточки, заголовки, плашки (`title2`, `tcard`, `_panel`, `svc_card`).
- `scripts/hf_reel35.py`, `scripts/hf_reel2x.py`–`hf_reel34.py` — HyperFrames-сцены (объёмные карточки, счётчики, таймеры).
- `scripts/reel19.py`–`reel21.py` — курсор macOS, моушн по скриншотам.
- `scripts/hook_swap_reel26.py` — перерисованный интерфейс YouTube и ChatGPT/Forge Vision (хук рилса 26 v2, принят 09.12).
- `scripts/hook_swap_channel.py` — лента роликов листается внутри окна (Casual Finance, принят 10.12).

## Индекс скриншотов
### записи_экрана_0912 (2 файлов)
`курсор_стрелка_1.jpg`, `курсор_стрелка_2.jpg`

### корень (2 файлов)
`IMG_20261118_221512_290.jpg`, `chatgpt_logo.jpg`

### рилс10 (3 файлов)
`IMG_20261126_175427_940.jpg`, `IMG_20261126_175428_114.jpg`, `IMG_20261126_175436_405.jpg`

### рилс12 (3 файлов)
`IMG_20261126_192243_152.jpg`, `IMG_20261126_192251_087.jpg`, `IMG_20261126_192251_221.jpg`

### рилс14 (2 файлов)
`IMG_20261127_051040_677.jpg`, `IMG_20261127_160756_662.jpg`

### рилс15 (15 файлов)
`IMG_20261127_164627_748.jpg`, `IMG_20261127_164627_759.jpg`, `IMG_20261127_164627_786.jpg`, `IMG_20261127_164627_824.jpg`, `IMG_20261127_164627_894.jpg`, `IMG_20261127_164628_445.jpg`, `IMG_20261127_164628_451.jpg`, `IMG_20261127_164628_555.jpg`, `IMG_20261127_164628_655.jpg`, `IMG_20261127_164631_600.jpg`, `IMG_20261127_164631_748.jpg`, `IMG_20261127_164631_822.jpg`, `IMG_20261127_164632_054.jpg`, `IMG_20261127_164632_126.jpg`, `IMG_20261127_164632_480.jpg`

### рилс16 (1 файлов)
`IMG_20261127_160756_662.jpg`

### рилс17 (3 файлов)
`IMG_20261127_160756_662.jpg`, `IMG_20261127_173803_665.jpg`, `IMG_20261127_173817_509.jpg`

### рилс19 (8 файлов)
`IMG_20261127_160756_662.jpg`, `Screenshot_20261129_195651_com.google.android.youtube.jpg`, `Screenshot_20261129_195801_com.openai.chatgpt.jpg`, `Screenshot_20261129_200025_org.telegram.messenger.jpg`, `Screenshot_20261129_200047_org.telegram.messenger.jpg`, `file_0000000068108210922338a6a987a773.jpg`, `payout.jpg`, `style_grid.jpg`

### рилс20 (14 файлов)
`Screenshot_20261129_195651_com.google.android.youtube.jpg`, `Screenshot_20261129_195801_com.openai.chatgpt.jpg`, `Screenshot_20261129_200025_org.telegram.messenger.jpg`, `Screenshot_20261129_200047_org.telegram.messenger.jpg`, `Screenshot_20261201_154723.jpg`, `Screenshot_20261201_154727_com.google.android.youtube.jpg`, `Screenshot_20261201_154739.jpg`, `file_0000000068108210922338a6a987a773.jpg`, `file_00000000be848210bc8ddf85233bb4d1_edit_22083626446249.jpg`, `income_demo.jpg`, `style_grid.jpg`, `th_hades.jpg`, `th_medusa.jpg`, `th_zeus.jpg`

### рилс21 (17 файлов)
`Screenshot_20261129_195651_com.google.android.youtube.jpg`, `Screenshot_20261129_195801_com.openai.chatgpt.jpg`, `Screenshot_20261129_200025_org.telegram.messenger.jpg`, `Screenshot_20261129_200047_org.telegram.messenger.jpg`, `Screenshot_20261201_154723.jpg`, `Screenshot_20261201_154727_com.google.android.youtube.jpg`, `Screenshot_20261201_154739.jpg`, `chatgpt_logo.jpg`, `file_0000000068108210922338a6a987a773.jpg`, `file_00000000be848210bc8ddf85233bb4d1_edit_22083626446249.jpg`, `income_demo.jpg`, `income_demo_old.jpg`, `income_phone.jpg`, `style_grid.jpg`, `th_hades.jpg`, `th_medusa.jpg`, `th_zeus.jpg`

### рилс22 (26 файлов)
`IMG_20261202_120706.jpg`, `Screenshot_20261129_195651_com.google.android.youtube.jpg`, `Screenshot_20261129_195801_com.openai.chatgpt.jpg`, `Screenshot_20261129_200025_org.telegram.messenger.jpg`, `Screenshot_20261129_200047_org.telegram.messenger.jpg`, `Screenshot_20261201_154723.jpg`, `Screenshot_20261201_154727_com.google.android.youtube.jpg`, `Screenshot_20261201_154739.jpg`, `chatgpt_logo.jpg`, `file_0000000068108210922338a6a987a773.jpg`, `file_00000000be848210bc8ddf85233bb4d1_edit_22083626446249.jpg`, `grid`, `income_demo.jpg`, `income_demo_old.jpg`, `income_phone.jpg`, `income_real.jpg`, `logos`, `style_grid.jpg`, `th_hades.jpg`, `th_medusa.jpg`, `th_zeus.jpg`, `yt_114242.jpg`, `yt_114422.jpg`, `yt_114713.jpg`, `yt_114758.jpg`, `yt_115440.jpg`

### рилс24 (5 файлов)
`scr_114242.jpg`, `scr_114422.jpg`, `scr_114713.jpg`, `scr_114758.jpg`, `scr_115440.jpg`

### рилс27 (7 файлов)
`scr_162044.jpg`, `scr_162049.jpg`, `scr_162056.jpg`, `scr_162105.jpg`, `scr_162110.jpg`, `scr_162115.jpg`, `scr_162218.jpg`

### рилс29 (7 файлов)
`IMG_190611_778.jpg`, `IMG_190611_998.jpg`, `IMG_190612_139.jpg`, `IMG_194058_991.jpg`, `IMG_194059_226.jpg`, `IMG_194059_377.jpg`, `income29.jpg`

### рилс3 (1 файлов)
`IMG_20261121_143230_904.jpg`

### рилс33 (2 файлов)
`dohod.jpg`, `kanal.jpg`

### рилс34 (2 файлов)
`img1.jpg`, `img2.jpg`

### рилс35 (1 файлов)
`доход.jpg`

### рилс7 (2 файлов)
`logo_forgevision.png`, `logo_youtube.jpg`

### хук_1209б (1 файлов)
`shot.jpg`

### хук_1209в (3 файлов)
`shotA.jpg`, `shotB.jpg`, `shotC.jpg`

### хук_1210b (2 файлов)
`shot1.jpg`, `shot2.jpg`
