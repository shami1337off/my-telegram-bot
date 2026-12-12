import os
from http.server import BaseHTTPRequestHandler

import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.environ["9216289328:AAFeLom5BYWQEo_wuGUIsSlpgbh4pfreBvo"]
bot = telebot.TeleBot(TOKEN, threaded=False)


@bot.message_handler(commands=["start"])
def start(message):
    keyboard = InlineKeyboardMarkup(row_width=2)
    keyboard.add(
        InlineKeyboardButton("📢 Telegram", url="https://t.me/linkfuckpuls"),
        InlineKeyboardButton("🎵 TikTok", url="https://www.tiktok.com/@imceoc?_r=1&_t=ZS-9BlSLGbgJdN"),
        InlineKeyboardButton("💻 GitHub", url="https://github.com/shami1337off"),
        InlineKeyboardButton("🎮 Steam", url="https://steamcommunity.com/profiles/76561199823312429/"),
        InlineKeyboardButton("💬 Discord", url="https://discord.gg/Wx6j8GeB"),
        InlineKeyboardButton("✉️ Личка", url="https://t.me/fuckpuls"),
    )
    bot.send_message(
        message.chat.id,
        "👋 Добро пожаловать!\n\n"
        "MY SOCIALS\n\n"
        "Здесь собраны все мои социальные сети.\n"
        "Выбирай нужную платформу ниже 👇",
        reply_markup=keyboard,
    )


class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        try:
            length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(length).decode("utf-8")
            update = telebot.types.Update.de_json(body)
            bot.process_new_updates([update])
