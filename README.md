# Binance Futures Demo Trading Bot

## Features

- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- CLI-based input
- Logging
- Input validation
- Error handling

## Setup

1. Clone repository

2. Create virtual environment

```bash
python -m venv venv
```

3. Activate environment

```bash
venv\Scripts\Activate.ps1
```

4. Install dependencies

```bash
pip install -r requirements.txt
```

5. Create .env file

```env
API_KEY=your_api_key
API_SECRET=your_api_secret
```

## Usage

### Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Limit Order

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

cli.py
.env
README.md
requirements.txt
```