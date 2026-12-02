import os
import telebot

TOKEN = os.getenv("")

if not TOKEN:
    raise RuntimeError("HTTP API:
9272934960:AAEktDuF9dIgGESwt1teGpYwrcvNBzDjm6M")

bot = telebot.TeleBot(TOKEN)

CHANNEL = "@shax_brokinolari"

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, "Assalomu alaykum! 🎬 Kino kodini yuboring.")

bot.infinity_polling()
 9272934960:AAEktDuF9dIgGESwt1teGpYwrcvNBzDjm6M
