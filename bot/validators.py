def validate_order(symbol, side, order_type, quantity, price):
    if side not in ["BUY", "SELL"]:
        raise ValueError("Invalid side (BUY/SELL only)")

    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Invalid type (MARKET/LIMIT only)")

    if float(quantity) <= 0:
        raise ValueError("Quantity must be positive")

    if order_type == "LIMIT":
        if price is None or float(price) <= 0:
            raise ValueError("Price required for LIMIT order")