
"""src/common.py
Reusable BasicBot class for Binance Futures Testnet (USDT-M).
Provides signed REST helpers and simple order placement functions.
"""
import os, time, hmac, hashlib, logging
from urllib.parse import urlencode
import requests

TESTNET_BASE = os.getenv('BINANCE_TESTNET_BASE', 'https://testnet.binancefuture.com')
ORDER_ENDPOINT = '/fapi/v1/order'
TIMEOUT = 10

logger = logging.getLogger('bot')
if not logger.handlers:
    hfh = logging.FileHandler('bot.log')
    hfh.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(message)s"))
    logger.addHandler(hfh)

def _timestamp_ms():
    return int(time.time() * 1000)

def _sign(query_string: str, secret: str) -> str:
    return hmac.new(secret.encode(), query_string.encode(), hashlib.sha256).hexdigest()

class BasicBot:
    def __init__(self, api_key: str, api_secret: str, base_url: str = TESTNET_BASE):
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        self.session.headers.update({'X-MBX-APIKEY': self.api_key})
        logger.info('Initialized BasicBot base=%s', self.base_url)

    def _signed_request(self, method: str, path: str, params: dict):
        params = params.copy() if params else {}
        params.setdefault('timestamp', _timestamp_ms())
        qs = urlencode(params, doseq=True)
        sig = _sign(qs, self.api_secret)
        qs = f"{qs}&signature={sig}"
        url = f"{self.base_url}{path}?{qs}"
        logger.debug('HTTP %s %s', method.upper(), url)
        try:
            if method.lower() == 'post':
                r = self.session.post(url, timeout=TIMEOUT)
            else:
                r = self.session.get(url, timeout=TIMEOUT)
        except requests.RequestException as e:
            logger.exception('Network error')
            raise
        logger.debug('Response: %s %s', r.status_code, r.text)
        r.raise_for_status()
        return r.json()

    def place_market(self, symbol: str, side: str, quantity: float, **kwargs):
        params = {'symbol': symbol.upper(), 'side': side.upper(), 'type': 'MARKET', 'quantity': float(quantity)}
        return self._signed_request('post', ORDER_ENDPOINT, params)

    def place_limit(self, symbol: str, side: str, quantity: float, price: float, timeInForce: str = 'GTC'):
        params = {'symbol': symbol.upper(), 'side': side.upper(), 'type': 'LIMIT', 'quantity': float(quantity), 'price': float(price), 'timeInForce': timeInForce}
        return self._signed_request('post', ORDER_ENDPOINT, params)

    def get_order(self, symbol: str, orderId: int = None, origClientOrderId: str = None):
        params = {'symbol': symbol.upper()}
        if orderId is not None:
            params['orderId'] = int(orderId)
        if origClientOrderId is not None:
            params['origClientOrderId'] = origClientOrderId
        return self._signed_request('get', '/fapi/v1/order', params)
