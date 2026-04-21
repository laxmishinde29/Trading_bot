from binance.client import Client
import os
from dotenv import load_dotenv

load_dotenv()

client = Client(
    os.getenv("API_KEY"),
    os.getenv("API_SECRET"),
    testnet=True
)

try:
    order = client.futures_create_order(
        symbol="BTCUSDT",
        side="BUY",
        type="MARKET",
        quantity=0.001
    )

    print("✅ Order placed successfully")
    print(order)

except Exception as e:
    print("❌ Error:", e)