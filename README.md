# Binance Futures Testnet Trading Bot

## Overview

This project is a Python-based CLI trading bot designed for Binance Futures Testnet (USDT-M). It supports placing MARKET and LIMIT orders with proper validation, logging, error handling, and a modular code structure.

---

## Features

- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- Command Line Interface (CLI)
- Input validation
- Logging of requests and responses
- Exception handling
- Modular and reusable code structure

---

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
│   └── trading.log
│
├── cli.py
├── test_connection.py
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

---

## Requirements

- Python 3.10+
- Binance Account / Binance Futures Testnet Account
- API Key and Secret Key

---

## Installation

### Clone Repository

```bash
git clone https://github.com/Ananyanaik24/trading_bot.git
cd trading_bot
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Git Bash:

```bash
source venv/Scripts/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file:

```env
API_KEY=YOUR_API_KEY
API_SECRET=YOUR_API_SECRET
```

Do not commit real API credentials to GitHub.

---

## Usage

### MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 100000
```

---

## Input Validation

The application validates:

- Symbol input
- BUY / SELL side
- MARKET / LIMIT order types
- Positive quantity values
- Positive price values
- Price requirement for LIMIT orders

---

## Logging

Logs are stored in:

```
logs/trading.log
```

The following information is logged:

- Order requests
- Order responses
- Errors and exceptions

---

## Error Handling

The application handles:

- Invalid order types
- Invalid order sides
- Missing required parameters
- Invalid quantities
- Invalid prices
- API failures
- Network-related exceptions

---

## Example Output

### MARKET Order

```
==========
ORDER REQUEST
==========
Symbol: BTCUSDT
Side: BUY
Type: MARKET
Quantity: 0.001

SUCCESS
Order ID: TEST123
Status: FILLED
Executed Qty: 0.001
```

### LIMIT Order

```
==========
ORDER REQUEST
==========
Symbol: BTCUSDT
Side: SELL
Type: LIMIT
Quantity: 0.001
Price: 100000

SUCCESS
Order ID: TEST456
Status: NEW
Executed Qty: 0
```

---

## Assumptions

- Binance Futures Testnet credentials are available.
- Users provide valid trading symbols.
- Internet connectivity is available for API communication.

---

## Future Improvements

- Stop-Limit Orders
- OCO Orders
- Interactive CLI Menus
- Web Dashboard
- Advanced Order Management
- Automated Testing Suite

---

## Author

Ananya Naik

Python Developer Assignment – Primetrade.ai
