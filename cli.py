import argparse
from bot.orders import place_order

parser = argparse.ArgumentParser(
    description="Binance Futures Demo Trading Bot"
)

parser.add_argument(
    "--symbol",
    required=True,
    help="Trading pair e.g. BTCUSDT"
)

parser.add_argument(
    "--side",
    required=True,
    choices=["BUY", "SELL"]
)

parser.add_argument(
    "--type",
    required=True,
    choices=["MARKET", "LIMIT"]
)

parser.add_argument(
    "--quantity",
    required=True,
    type=float
)

parser.add_argument(
    "--price",
    type=float
)

args = parser.parse_args()

if args.type == "LIMIT" and args.price is None:
    parser.error("LIMIT orders require --price")

response = place_order(
    symbol=args.symbol,
    side=args.side,
    order_type=args.type,
    quantity=args.quantity,
    price=args.price
)

print("\n===== ORDER REQUEST =====")
print(f"Symbol: {args.symbol}")
print(f"Side: {args.side}")
print(f"Order Type: {args.type}")
print(f"Quantity: {args.quantity}")

if args.price:
    print(f"Price: {args.price}")

print("\n===== ORDER RESPONSE =====")
print(f"Order ID: {response.get('orderId')}")
print(f"Status: {response.get('status')}")
print(f"Executed Quantity: {response.get('executedQty')}")
print(f"Price: {response.get('price')}")

print("\n✅ Order placed successfully!")