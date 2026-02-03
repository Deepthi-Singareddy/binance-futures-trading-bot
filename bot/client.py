import os
from binance.client import Client
from bot.logging_config import setup_logger

logger = setup_logger()

def get_authenticated_client():
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        logger.error("Authentication failed: API keys not available")
        raise RuntimeError("API keys not available")

    client = Client(api_key, api_secret, testnet=True)
    return client
