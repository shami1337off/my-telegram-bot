
import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("9216289328:AAFeLom5BYWQEo_wuGUIsSlpgbh4pfreBvo")

if not TOKEN:
    raise ValueError("BOT_TOKEN не найден!")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    keyboard = InlineKeyboardMarkup(row_width=2)

    keyboard.add(
        InlineKeyboardButton("📢 Telegram", url="https://t.me/linkfuckpuls"),
        InlineKeyboardButton("🎵 TikTok", url="https://www.tiktok.com/@imceoc?_r=1&_t=ZS-9BlSLGbgJdN"),
        InlineKeyboardButton("💻 GitHub", url="https://github.com/shami1337off"),
        InlineKeyboardButton("🎮 Steam", url="https://steamcommunity.com/profiles/76561199823312429/"),
        InlineKeyboardButton("💬 Discord", url="https://discord.gg/Wx6j8GeB"),
        InlineKeyboardButton("✉️ Личка", url="https://t.me/fuckpuls")
    )

    bot.send_message(
        message.chat.id,
        "👋 Добро пожаловать!\n\n"
        "MY SOCIALS\n\n"
        "Здесь собраны все мои социальные сети.\n"
        "Выбирай нужную платформу ниже 👇",
        reply_markup=keyboard
    )

print("BOT STARTED")
bot.infinity_polling()
