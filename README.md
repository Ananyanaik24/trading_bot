# Binance Futures Testnet Trading Bot

## Features

- Market Orders
- Limit Orders
- BUY / SELL support
- CLI Interface
- Logging
- Error Handling
- Input Validation

## Installation

```bash
pip install -r requirements.txt
```

## Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

## Limit Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 100000
```

## Logs

Stored in:

logs/trading.log

## Note

Binance Futures Testnet integration can be enabled by providing valid API credentials.