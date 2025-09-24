
"""src/advanced/oco.py
Simplified conceptual OCO for demonstration against testnet:
- Places two orders: take-profit (LIMIT) and stop (STOP_MARKET simulated using a LIMIT with stopPrice param).
- Note: Binance Futures API uses specific params for stop orders; this script demonstrates structure.
"""
import argparse, os, sys
from common import BasicBot

def parse():
    p = argparse.ArgumentParser()
    p.add_argument('symbol')
    p.add_argument('side', choices=['BUY','SELL'])
    p.add_argument('quantity', type=float)
    p.add_argument('--tp-price', type=float, required=True, help='Take-profit price (limit)')
    p.add_argument('--sl-price', type=float, required=True, help='Stop-loss trigger price')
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

    # Place TP limit order
    tp = bot.place_limit(args.symbol, 'SELL' if args.side=='BUY' else 'BUY', args.quantity, args.tp_price)
    print('TP placed', tp)

    # Place SL market order with stopPrice param (conceptual; futures API differs)
    try:
        sl_params = {'symbol': args.symbol.upper(), 'side': 'SELL' if args.side=='BUY' else 'BUY', 'type': 'STOP_MARKET', 'stopPrice': args.sl_price, 'quantity': args.quantity}
        sl = bot._signed_request('post', '/fapi/v1/order', sl_params)
        print('SL placed', sl)
    except Exception as e:
        print('SL placement failed (note: STOP params may vary by API)', e)

if __name__ == '__main__':
    main()
