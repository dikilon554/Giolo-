# Поиск западных рилсов через ViralHunt (подключено 28.11.2026)

- Токен сохранён в окружении (сетевой секрет для viralhunt.io) — прокси подставляет сам, в запросах ключ не указывать.
- Тариф Free: 24 запроса в день (сброс 00:00 UTC), тренды с задержкой 72 ч, цифры (просмотры/лайки) скрыты. Creator $29/мес — свежие данные и цифры.
- Запрос: `curl -s -H "X-VH-Client: skill/1.6.43" --get https://viralhunt.io/tool/api/v1/trending.php --data-urlencode source=instagram --data-urlencode sort=viral --data-urlencode time_range=30d --data-urlencode "keyword=..." --data-urlencode per_page=15`
- Поля поста Instagram: username, caption, post_url, shortcode, image_url, metrics (на Free = null).
- Новое ключевое слово, которого нет в базе, ставится в очередь (`searching.status=queued`, ~24 ч). Проверка: `GET search-requests.php?keyword=...`.
- Ключевые слова ниши: faceless youtube, youtube automation, faceless channel, side hustle, ai video, chatgpt (в очередь поставлены 28.11).
- Отбор: только западные авторы, формат «говорящая голова / экран + ИИ-инструмент → заработок на роликах»; отсеивать повторы уже разобранного (`сценарии/соответствие_роликов_и_сценариев.md`).
- Видео с Instagram скачать нельзя — пользователь присылает выбранный рилс файлом.
- Поле `is_video` (true/false) есть у каждого поста — **фильтровать по нему**; `metrics`/`video_views` на Free = null. Остальные правила — `selection.md`.
