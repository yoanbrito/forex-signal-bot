import yfinance as yf
import time

print("Bot de Forex iniciado...")

while True:
    data = yf.download("EURUSD=X", period="1d", interval="1m")
    precio = float(data['Close'].iloc[-1, 0])
    media = float(data['Close'].rolling(20).mean().iloc[-1, 0])
    if precio > media:
        print(f"SENAL: COMPRA EUR/USD a {precio}")
    else:
        print(f"SENAL: VENTA EUR/USD a {precio}")
    time.sleep(300)
