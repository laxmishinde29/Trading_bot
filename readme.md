# Trading Bot (Binance Futures Testnet)

## Setup

1. Install dependencies:
   pip install -r requirements.txt

2. Add API keys in `.env` file:
   API_KEY=your_api_key
   API_SECRET=your_secret_key

## Run

### Market Order

python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### Limit Order

python -m bot.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 80000

## Features

* Market and Limit orders
* CLI input handling
* Logging system
* Error handling

## Notes

* Uses Binance Futures Testnet
* No real money involved
