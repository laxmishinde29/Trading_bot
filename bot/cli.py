import argparse
import logging
from bot.orders import place_market_order, place_limit_order
from bot.validators import validate_order
from bot.logging_config import setup_logger

setup_logger()

parser = argparse.ArgumentParser(description="Trading Bot CLI")

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True)
parser.add_argument("--price", required=False)

args = parser.parse_args()

try:
    validate_order(args.symbol, args.side, args.type, args.quantity, args.price)

    print("\n📊 Order Summary")
    print(f"Symbol: {args.symbol}")
    print(f"Side: {args.side}")
    print(f"Type: {args.type}")
    print(f"Quantity: {args.quantity}")
    if args.price:
        print(f"Price: {args.price}")

    if args.type == "MARKET":
        response = place_market_order(args.symbol, args.side, args.quantity)
    else:
        response = place_limit_order(args.symbol, args.side, args.quantity, args.price)

    print("\n✅ Order Executed Successfully!")
    print("━━━━━━━━━━━━━━━━━━━━━━")
    print(f"Order ID     : {response.get('orderId')}")
    print(f"Status       : {response.get('status')}")
    print(f"Executed Qty : {response.get('executedQty')}")
    print(f"Avg Price    : {response.get('avgPrice', 'N/A')}")
    print("━━━━━━━━━━━━━━━━━━━━━━")

    logging.info(f"""
Order Request:
Symbol={args.symbol}, Side={args.side}, Type={args.type}, Qty={args.quantity}, Price={args.price}

Response:
{response}
""")

except Exception as e:
    print("\n❌ Error:", str(e))
    logging.error(str(e))