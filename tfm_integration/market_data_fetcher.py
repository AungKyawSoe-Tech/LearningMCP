import requests
import pandas as pd

FINNHUB_API_KEY = "d5kqa51r01qt47merf7gd5kqa51r01qt47merf80"

# Fetch daily historical prices from Finnhub
def fetch_finnhub_daily(symbol, start, end):
    url = f"https://finnhub.io/api/v1/stock/candle?symbol={symbol}&resolution=D&from={start}&to={end}&token={FINNHUB_API_KEY}"
    resp = requests.get(url)
    data = resp.json()
    if data.get('s') != 'ok':
        raise Exception(f"Finnhub error: {data.get('s')}")
    df = pd.DataFrame({
        'date': pd.to_datetime(data['t'], unit='s'),
        'open': data['o'],
        'high': data['h'],
        'low': data['l'],
        'close': data['c'],
        'volume': data['v']
    })
    return df

# Example usage:
if __name__ == "__main__":
    import time
    # Finnhub expects UNIX timestamps for start/end
    # Example: last 30 days for AAPL

    import requests
    import pandas as pd
    import json
    import os
    from io import StringIO

    # Load API keys from apikeys.json
    with open(os.path.join(os.path.dirname(__file__), '..', 'apikeys.json')) as f:
        keys = json.load(f)
    FINNHUB_API_KEY = keys.get("FINNHUB_API_KEY", "")
    ALPHAVANTAGE_API_KEY = keys.get("ALPHAVANTAGE_API_KEY", "")

    def fetch_finnhub_daily(symbol, start, end):
        url = f"https://finnhub.io/api/v1/stock/candle?symbol={symbol}&resolution=D&from={start}&to={end}&token={FINNHUB_API_KEY}"
        resp = requests.get(url)
        data = resp.json()
        if data.get('s') != 'ok':
            raise Exception(f"Finnhub error: {data.get('s')}")
        df = pd.DataFrame({
            'date': pd.to_datetime(data['t'], unit='s'),
            'open': data['o'],
            'high': data['h'],
            'low': data['l'],
            'close': data['c'],
            'volume': data['v']
        })
        return df

    def fetch_alphavantage_daily(symbol):
        url = f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={ALPHAVANTAGE_API_KEY}&datatype=csv"
        resp = requests.get(url)
        if resp.status_code != 200:
            raise Exception(f"Alpha Vantage error: {resp.status_code}")
        df = pd.read_csv(StringIO(resp.text))
        return df

    if __name__ == "__main__":
        import time
        end = int(time.time())
        start = end - 30*24*60*60
        symbol = "AAPL"
        # Finnhub
        try:
            df_finnhub = fetch_finnhub_daily(symbol, start, end)
            print("Finnhub data:")
            print(df_finnhub.head())
            df_finnhub.to_csv(f"{symbol}_finnhub.csv", index=False)
        except Exception as e:
            print("Finnhub failed:", e)
        # Alpha Vantage
        try:
            df_av = fetch_alphavantage_daily(symbol)
            print("Alpha Vantage data:")
            print(df_av.head())
            df_av.to_csv(f"{symbol}_alphavantage.csv", index=False)
        except Exception as e:
            print("Alpha Vantage failed:", e)
