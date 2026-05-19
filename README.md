# Binance Futures Testnet CLI Trading Bot

A Python-based CLI tool for trading on the Binance Futures Testnet (USDT-M).

## Features
- Place MARKET, LIMIT, and STOP_LIMIT orders.
- View account balance and open positions.
- Rich CLI output with tables and panels.
- Comprehensive logging to `logs/trading.log`.

## Installation
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Configure environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your Binance Testnet API keys
   ```

## Usage
### Place a Market Order
```bash
python cli.py place-order --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Place a Limit Order
```bash
python cli.py place-order --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 30000
```

### Place a Stop-Limit Order
```bash
python cli.py place-order --symbol BTCUSDT --side BUY --type STOP_LIMIT --quantity 0.01 --price 29000 --stop-price 28500
```

### View Account Information
```bash
python cli.py account
```
