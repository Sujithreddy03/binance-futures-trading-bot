# Binance Futures Testnet Trading Bot

## Overview

This project is a simplified Python-based trading bot developed for Binance Futures Testnet (USDT-M). The application supports MARKET and LIMIT order execution with proper logging, validation, modular architecture, and exception handling.

---

## Features

- MARKET order support
- LIMIT order support
- BUY and SELL support
- Binance Futures Testnet integration
- CLI-based user input
- Input validation
- Structured modular architecture
- Logging for API activity and errors
- Exception handling

---

## Project Structure

```bash
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│   └── cli.py
│
├── logs/
├── .env
├── main.py
├── README.md
└── requirements.txt
```

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create `.env` file:

```env
BINANCE_API_KEY=your_api_key
BINANCE_SECRET_KEY=your_secret_key
```

---

## Run MARKET Order

```bash
python main.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.001
```

---

## Run LIMIT Order

```bash
python main.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.001 --price 95000
```

---

## Logging

Logs are stored inside:

```bash
logs/trading_bot.log
```

---

## Assumptions

- User has valid Binance Futures Testnet credentials
- Internet connection is available
- Futures trading is enabled on testnet account