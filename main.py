import os
import time
import requests
import yfinance as yf

TOKEN = os.getenv("BOT_TOKEN")
URL = f"https://api.telegram.org/bot{TOKEN}"

def send(chat_id, text):
    requests.post(f"{URL}/sendMessage", json={"chat_id": chat_id, "text": text})

def get_signal():
    try:
        data = yf.download("EURUSD=X", period="1d", interval="15m", progress=False)
        close = data["Close"].iloc[-1].item()
        return f"EUR/USD: {close:.5f}\nSeñal de prueba: ESPERAR"
    except Exception as e:
        return f"Error leyendo precio: {e}"

def main():
    print("Bot arrancado...")
    offset = 0
    while True:
        try:
            r = requests.get(f"{URL}/getUpdates", params={"offset": offset, "timeout": 30}, timeout=35).json()
            for u in r.get("result", []):
                offset = u["update_id"] + 1
                msg = u.get("message", {})
                text = msg.get("text", "")
                chat_id = msg.get("chat", {}).get("id")
                if not chat_id:
                    continue
                if text == "/start":
                    send(chat_id, "Hola! Soy tu bot de señales forex. Escribe /signal para una señal.")
                elif text == "/signal":
                    send(chat_id, get_signal())
                else:
                    send(chat_id, "Escribe /start o /signal")
        except Exception as e:
            print("Error:", e)
            time.sleep(5)

if __name__ == "__main__":
    main()
