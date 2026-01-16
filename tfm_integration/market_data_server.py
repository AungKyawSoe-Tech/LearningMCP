from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import List, Optional
import pandas as pd
import time
import json
import os
import requests
from io import StringIO

app = FastAPI(title="Market Data MCP Server")

# Load API keys from apikeys.json
with open(os.path.join(os.path.dirname(__file__), '..', 'apikeys.json')) as f:
    keys = json.load(f)
FINNHUB_API_KEY = keys.get("FINNHUB_API_KEY", "")
ALPHAVANTAGE_API_KEY = keys.get("ALPHAVANTAGE_API_KEY", "")

# Helper: Fetch from Alpha Vantage
def fetch_alphavantage_daily(symbol):
    url = f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={ALPHAVANTAGE_API_KEY}&datatype=csv"
    resp = requests.get(url)
    if resp.status_code != 200:
        raise Exception(f"Alpha Vantage error: {resp.status_code}")
    df = pd.read_csv(StringIO(resp.text))
    return df

# Helper: Fetch from Finnhub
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

class PriceHistoryResponse(BaseModel):
    provider: str
    data: List[dict]

@app.get("/get_history", response_model=PriceHistoryResponse)
def get_history(symbol: str = Query(...), provider: str = Query("alphavantage"), days: int = Query(30)):
    try:
        if provider == "alphavantage":
            df = fetch_alphavantage_daily(symbol)
            # Only keep last N days
            df = df.head(days)
            return PriceHistoryResponse(provider="alphavantage", data=df.to_dict(orient="records"))
        elif provider == "finnhub":
            end = int(time.time())
            start = end - days*24*60*60
            df = fetch_finnhub_daily(symbol, start, end)
            return PriceHistoryResponse(provider="finnhub", data=df.to_dict(orient="records"))
        else:
            raise HTTPException(status_code=400, detail="Unknown provider")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# To run: uvicorn market_data_server:app --reload
