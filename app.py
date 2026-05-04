from flask import Flask, request
import requests

app = Flask(__name__)

TOKEN = "8789504155:AAFdL5pBDX1ToXEDsXHu_jL67-p0ZkYP_Xk"
CHAT_ID = "1590678709"

@app.route("/")
def home():
    return "Bot läuft!"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_data(as_text=True)

    if not data:
        data = "⚠️ Leeres Signal"

    send_telegram(f"📊 Signal:\n{data}")
    return "ok"

def send_telegram(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = {
        "chat_id": CHAT_ID,
        "text": message
    }
    requests.post(url, data=data)
