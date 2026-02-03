from bot.logging_config import setup_logger

logger = setup_logger()

def place_futures_order(client, symbol, side, order_type, quantity, price=None):
    params = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity
    }

    if order_type == "LIMIT":
        params["price"] = price
        params["timeInForce"] = "GTC"

    # Log request before API call
    logger.info(f"Request: {params}")

    try:
        response = client.futures_create_order(**params)

        # Log response after API call
        logger.info(
            f"Response: orderId={response.get('orderId')}, "
            f"status={response.get('status')}, "
            f"executedQty={response.get('executedQty')}, "
            f"avgPrice={response.get('avgPrice')}"
        )

        return response

    except Exception as e:
        logger.error(f"API Error: {e}")
        return None
