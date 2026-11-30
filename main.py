import os
import telebot
from flask import Flask
from threading import Thread

# ===== ПЕРЕМЕННЫЕ =====
TOKEN = 9159110760:AAHqoe39n1s1FTqWSRu3z4otzSby3wld7VQ
ADMIN_GROUP_ID = -5519423485
GROUP_LINK = https://t.me/+pi5dd7EUqixmZDQy
# ======================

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
