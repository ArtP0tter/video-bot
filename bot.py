import telebot
import yt_dlp
import os

TOKEN = '8274332585:AAHsom11odg0v4lRmCN9yl3xev9430y17aA'
bot = telebot.TeleBot(TOKEN)

DOWNLOAD_FOLDER = 'downloads'
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Отправь мне ссылку на TikTok или YouTube, и я скачаю видео для тебя.")

@bot.message_handler(func=lambda message: True)
def download_video(message):
    url = message.text.strip()

    if not url.startswith("http"):
        bot.reply_to(message, "Пожалуйста, пришли ссылку на видео TikTok или YouTube.")
        return

    bot.reply_to(message, "⏬ Загружаю видео, подожди немного...")

    try:
        ydl_opts = {
            'outtmpl': os.path.join(DOWNLOAD_FOLDER, '%(title)s.%(ext)s'),
            'format': 'bestvideo[ext=mp4]+bestaudio/best',
            'noplaylist': True,
            'quiet': True,
            'merge_output_format': 'mp4',
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)

        with open(filename, 'rb') as video_file:
            bot.send_video(message.chat.id, video_file)

        os.remove(filename)

    except Exception as e:
        bot.reply_to(message, f"⚠️ Не удалось скачать видео. Ошибка: {e}")

bot.polling()
