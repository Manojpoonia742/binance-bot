
"""src/limit_orders.py
CLI wrapper to place LIMIT orders using src.common.BasicBot
Usage example:
python src/limit_orders.py BTCUSDT SELL 0.001 60000 --api-key KEY --api-secret SECRET
"""
import argparse, os, sys
from common import BasicBot

def parse():
    p = argparse.ArgumentParser()
    p.add_argument('symbol')
    p.add_argument('side', choices=['BUY','SELL'])
    p.add_argument('quantity', type=float)
    p.add_argument('price', type=float)
    p.add_argument('--api-key')
    p.add_argument('--api-secret')
    return p.parse_args()

def main():
    args = parse()
    key = args.api_key or os.getenv('BINANCE_API_KEY')
    secret = args.api_secret or os.getenv('BINANCE_API_SECRET')
    if not key or not secret:
        print('Provide API credentials via args or env vars.')
        sys.exit(1)
    bot = BasicBot(key, secret)
    res = bot.place_limit(args.symbol, args.side, args.quantity, args.price)
    print(res)

if __name__ == '__main__':
    main()
