import requests
from bs4 import BeautifulSoup
import telebot

TOKEN = "8738517176:AAEgiUKwbKoJqx_mYbsFfCNuqmF1sekkjfs"
bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=["start"])
def send_welcome(message):
  bot.send_message(
      message.chat.id,
      "🎬 Kino yoki Multfilm qidirish botiga xush kelibsiz!\n\nQidirmoqchi"
      " bo'lgan kino yoki multfilmingiz nomini yozing, ssilkasini topib"
      " beraman!",
  )


@bot.message_handler(func=lambda message: True)
def search_movie_or_cartoon(message):
  query = message.text.strip()
  bot.send_message(message.chat.id, "🔍 Internetdan qidirilmoqda...")

  try:
    search_url = (
        f"https://yandex.uz/search/?text={query}+multfilm+yoki+kino+uzbek+tilida"
    )
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(search_url, headers=headers, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")

    link = None
    for a in soup.find_all("a", href=True):
      href = a["href"]
      if "http" in href and "yandex" not in href:
        link = href
        break

    if link:
      bot.send_message(
          message.chat.id,
          f"✅ Topilgan ssilka:\n\n{link}\n\nMarhamat, ko'chirib ko'rishingiz"
          " mumkin!",
      )
    else:
      bot.send_message(
          message.chat.id,
          "❌ Kechirasiz, bu nom bo'yicha hech narsa topilmadi.",
      )
  except Exception as e:
    bot.send_message(message.chat.id, f"❌ Xatolik yuz berdi: {e}")


print("Qidiruv boti ishga tushdi...")
bot.infinity_polling()
