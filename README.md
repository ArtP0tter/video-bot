# TikTok & YouTube Downloader Telegram Bot

Этот бот позволяет скачивать видео из TikTok и YouTube по ссылке.

## 📦 Railway деплой

1. Сделай форк этого репозитория или залей архив в GitHub.
2. Перейди на [https://railway.app](https://railway.app) и создай новый проект.
3. Выбери "Deploy from GitHub repository".
4. Railway автоматически установит зависимости и запустит бота.

## ⚙️ Настройка

Открой `bot.py` и замени строку:

```python
TOKEN = 'PASTE_YOUR_BOT_TOKEN_HERE'
```

на токен твоего бота от @BotFather.

## ✅ Команды

- `/start` — приветствие
- Вставь любую ссылку на видео с TikTok или YouTube — и получишь файл

## 📎 Требования

- Railway автоматически установит `yt-dlp` и `pyTelegramBotAPI`
- Railway уже содержит `ffmpeg`, так что ничего дополнительно ставить не нужно
