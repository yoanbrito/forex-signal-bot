import yfinance as yf
import time

print("Bot de Forex iniciado...")

while True:
    data = yf.download("EURUSD=X", period="1d", interval="5m")
    precio = data['Close'].iloc[-1]
    media = data['Close'].rolling(20).mean().iloc[-1]

    if precio > media:
        print(f"SEÑAL: COMPRA EUR/USD a {precio}")
    else:
        print(f"SEÑAL: VENTA EUR/USD a {precio}")

    time.sleep(300)
