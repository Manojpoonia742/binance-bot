
"""src/advanced/twap.py
Simple TWAP implementation that splits total quantity into slices and places market orders.
Usage:
python src/advanced/twap.py BTCUSDT BUY 0.01 --slices 4 --interval 5
"""
import argparse, os, sys, time
from common import BasicBot

def parse():
    p = argparse.ArgumentParser()
    p.add_argument('symbol')
    p.add_argument('side', choices=['BUY','SELL'])
    p.add_argument('quantity', type=float)
    p.add_argument('--slices', type=int, default=4)
    p.add_argument('--interval', type=float, default=5.0)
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
    per = args.quantity / args.slices
    results = []
    for i in range(args.slices):
        print(f'Placing slice {i+1}/{args.slices} qty={per}')
        try:
            r = bot.place_market(args.symbol, args.side, per)
            results.append(r)
        except Exception as e:
            print('Slice failed', e)
            results.append({'error': str(e)})
        if i < args.slices-1:
            time.sleep(args.interval)
    print(results)

if __name__ == '__main__':
    main()
