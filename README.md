# Binance Futures Demo Trading Bot

A Python-based CLI trading bot that interacts with the Binance Futures Demo Trading API. The bot supports placing MARKET and LIMIT orders, validates user input, and logs order activity.

## Features

* Place MARKET orders
* Place LIMIT orders
* BUY and SELL support
* Command-line interface (CLI)
* Input validation
* Logging and error handling
* Binance Futures Demo API integration

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd trading-bot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

```bash
venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Create a .env file

```env
API_KEY=your_api_key
API_SECRET=your_api_secret
```

## Usage

### Place a Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Place a Limit Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```

## Project Structure

```text
bot/
├── client.py
├── orders.py
├── validators.py
├── logging_config.py
├── __init__.py

cli.py
README.md
requirements.txt
.env
```

## Technologies Used

* Python
* Binance Futures Demo API
* python-binance
* python-dotenv
* Logging Module

## Author

Harshali Nikumbh
