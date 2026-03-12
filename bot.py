import ccxt
from telegram import Bot

TOKEN = "PUT_TELEGRAM_TOKEN"
CHAT_ID = "PUT_CHAT_ID"

bot = Bot(token=TOKEN)

exchange = ccxt.binance()

ticker = exchange.fetch_ticker("BTC/USDT")

price = ticker["last"]

bot.send_message(chat_id=CHAT_ID, text=f"BTC price now: {price}")
