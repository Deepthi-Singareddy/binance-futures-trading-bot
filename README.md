Binance Futures Trading Bot (CLI-based)
📌 Project Overview

This project is a command-line based Binance Futures Trading Bot developed in Python.
It allows users to place BUY / SELL orders on Binance Futures using a CLI interface with proper validation, logging, and modular structure.

The project is designed to demonstrate:

Clean Python architecture

API client handling

Input validation

Logging and error handling

CLI-based execution

🛠️ Tech Stack

Python 3

python-binance

CLI (argparse)

Logging module

📂 Project Structure
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
├── cli.py
├── requirements.txt
├── README.md
└── trading.log

⚙️ Installation Steps
1️⃣ Clone the repository
git clone https://github.com/Deepthi-Singareddy/binance-futures-trading-bot.git
cd binance-futures-trading-bot

2️⃣ Create virtual environment (optional but recommended)
python -m venv venv
venv\Scripts\activate   # Windows

3️⃣ Install dependencies
pip install -r requirements.txt

▶️ How to Run the Bot
Market Order Example
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

Limit Order Example
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 45000

✅ Features Implemented

CLI-based order execution

Market & Limit order support

Input validation

Modular code structure

Centralized logging

Error handling for invalid inputs and API failures

📝 Logging

All activities and errors are logged in:

trading.log


Includes timestamp, log level, and error messages.

⚠️ Important Note (API Keys)

Due to Binance Testnet account creation issues, API authentication could not be completed.

However:

API client logic is fully implemented

Error handling for missing API keys is included

Code is ready to work immediately once valid API credentials are provided

This project focuses on structure, validation, CLI handling, and logging, as required.

📌 Assumptions

User has Python 3 installed

Binance Futures API keys will be provided via environment variables

Orders are placed on Binance Futures (Testnet / Live)

👤 Author

Deepthi Singareddy

GitHub:
https://github.com/Deepthi-Singareddy

📄 License

This project is for educational and assessment purposes only.

This project is ready for evaluation. Binance API authentication depends on user-provided API keys.

