import os
import telebot
from flask import Flask
from threading import Thread
from dotenv import load_dotenv

# Загружаем переменные из файла .env
load_dotenv()

# ===== ПЕРЕМЕННЫЕ =====
# Теперь мы берем их из окружения, а не пишем прямо в коде!
TOKEN = os.getenv("BOT_TOKEN")
ADMIN_GROUP_ID = os.getenv("ADMIN_GROUP_ID")
GROUP_LINK = os.getenv("GROUP_LINK")
# ======================

# Проверка на случай, если токен не загрузился
if not TOKEN:
    raise ValueError("Токен бота не найден! Проверь файл .env")

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@app.route('/')
def home():
    return "Бот работает ✅"

def run_flask():
    app.run(host="0.0.0.0", port=8080)

@bot.message_handler(commands=['start'])
def start(message):
    text = (
        "Привет! 👋\n\n"
        "Вступай в нашу группу:\n"
        f"➡️ {GROUP_LINK}"
    )
    bot.send_message(message.chat.id, text)

if __name__ == "__main__":
    Thread(target=run_flask).start()
    print("Бот запущен...")
    bot.infinity_polling()
