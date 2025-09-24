
# manoj-binance-bot - Binance Futures Order Bot (Testnet)

This repository contains a CLI-based trading bot skeleton for Binance USDT-M Futures Testnet.
It demonstrates MARKET, LIMIT, TWAP and a conceptual OCO flow.

## Structure
```
manoj-binance-bot/
├── src/
│   ├── common.py           # BasicBot and signed requests
│   ├── market_orders.py    # CLI for market orders
│   ├── limit_orders.py     # CLI for limit orders
│   └── advanced/
│       ├── twap.py         # TWAP implementation
│       └── oco.py          # Conceptual OCO implementation
├── bot.log                 # Generated log file (sample)
├── report.md               # Report (convert to PDF if desired)
└── README.md
```

## Requirements
- Python 3.8+
- `requests` library

Install:
```
pip install -r requirements.txt
```

## Usage examples
Export testnet API credentials (or pass via CLI flags):
```
export BINANCE_API_KEY="<key>"
export BINANCE_API_SECRET="<secret>"
```

Market order:
```
python src/market_orders.py BTCUSDT BUY 0.001
```

Limit order:
```
python src/limit_orders.py BTCUSDT SELL 0.001 60000
```

TWAP:
```
python src/advanced/twap.py BTCUSDT BUY 0.004 --slices 4 --interval 5
```

OCO (conceptual):
```
python src/advanced/oco.py BTCUSDT BUY 0.001 --tp-price 65000 --sl-price 59000
```