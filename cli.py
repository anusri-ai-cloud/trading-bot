import argparse
import logging
import random
import time
from datetime import datetime

# Logging setup
logging.basicConfig(
    filename="trading.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

def validate_input(symbol, quantity, order_type, price):
    if not symbol.endswith("USDT"):
        raise ValueError("Symbol must end with USDT (e.g., BTCUSDT)")
    if quantity <= 0:
        raise ValueError("Quantity must be positive")
    if order_type == "LIMIT" and price is None:
        raise ValueError("LIMIT order requires price")

def simulate_order(symbol, side, order_type, quantity, price=None):
    return {
        "orderId": random.randint(1000000, 9999999),
        "status": "FILLED",
        "executedQty": quantity,
        "avgPrice": price if price else round(random.uniform(25000, 30000), 2),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

def print_box(title, content_dict):
    print("\n" + "="*40)
    print(f" {title}")
    print("="*40)
    for k, v in content_dict.items():
        print(f"{k:<15}: {v}")
    print("="*40)

def place_order(symbol, side, order_type, quantity, price=None):
    try:
        validate_input(symbol, quantity, order_type, price)

        request = {
            "Symbol": symbol,
            "Side": side,
            "Type": order_type,
            "Quantity": quantity,
            "Price": price if price else "Market Price"
        }

        print_box("ORDER REQUEST", request)
        logging.info(f"REQUEST: {request}")

        time.sleep(1)

        response = simulate_order(symbol, side, order_type, quantity, price)

        print_box("ORDER RESPONSE", response)
        logging.info(f"RESPONSE: {response}")

        print("\n✅ Order executed successfully!")

    except Exception as e:
        logging.error(str(e))
        print("\n❌ Error:", e)

def main():
    parser = argparse.ArgumentParser(description="Trading Bot CLI")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", choices=["BUY", "SELL"], required=True)
    parser.add_argument("--type", choices=["MARKET", "LIMIT"], required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    place_order(args.symbol, args.side, args.type, args.quantity, args.price)

if __name__ == "__main__":
    main()