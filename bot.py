from flask import Flask, request
import requests

app = Flask(__name__)

TOKEN = "PUT_YOUR_TOKEN_HERE"
API = f"https://tapi.bale.ai/bot{TOKEN}"

@app.route("/", methods=["GET"])
def home():
    return "Bot is running!"

@app.route("/", methods=["POST"])
def webhook():
    data = request.get_json()

    if "message" in data:
        chat_id = data["message"]["chat"]["id"]
        text = data["message"].get("text", "")

        requests.post(f"{API}/sendMessage", json={
            "chat_id": chat_id,
            "text": f"پیام شما دریافت شد: {text}"
        })

    return "ok"

if __name__ == "__main__":
    app.run()
