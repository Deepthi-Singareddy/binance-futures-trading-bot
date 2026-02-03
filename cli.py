import argparse
from bot.client import get_authenticated_client
from bot.validators import validate_order
from bot.orders import place_futures_order

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")
    parser.add_argument("--symbol", required=True, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", type=float, required=True, help="Order quantity")
    parser.add_argument("--price", type=float, help="Price (required for LIMIT orders)")

    args = parser.parse_args()

    try:
        validate_order(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )
        client = get_authenticated_client()

        result = place_futures_order(
            client,
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        if result:
            print("✅ Order request sent successfully")
            print("Order ID:", result.get("orderId"))
            print("Status:", result.get("status"))
        else:
            print("❌ Order failed (check trading.log for details)")

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
