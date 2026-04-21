# Trading Bot CLI (Binance Futures Simulation)

## Overview
This project is a CLI-based trading bot that simulates order execution on Binance Futures.

It is designed with:
- Clean architecture
- Structured logging
- Input validation
- Deterministic execution

## Features
- Supports MARKET and LIMIT orders
- BUY / SELL support
- CLI-based input (argparse)
- Logging of requests & responses
- Error handling for invalid inputs

## How to Run

### Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 30000

## Output Example
- Order Request Summary
- Order Response Details
- Execution Status

## Logging
All requests and responses are logged in:
trading.log

## Note
Order execution is simulated to avoid dependency on live/testnet API access, while preserving real-world structure and behavior.