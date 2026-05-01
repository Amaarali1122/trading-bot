from flask import Flask, request
import requests

app = Flask(__name__)

TOKEN = "8648148275:AAFjUQLLwAeCtlbV1SWyuC4k-DSTHl-w71Y"
CHAT_ID = "6412485370"

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    
    signal = data.get("signal")
    price = data.get("price")
    symbol = data.get("symbol")

    msg = f"🚨 {signal} SIGNAL\n{symbol}\nPrice: {price}"

    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": CHAT_ID, "text": msg})

    return "ok"

app.run(host="0.0.0.0", port=10000)
