import os

from dotenv import load_dotenv
from massive import RESTClient

load_dotenv()
MASSIVE_API_KEY = os.getenv("MASSIVE_API_KEY")

client = RESTClient(api_key=MASSIVE_API_KEY)

def get_previous_close(ticker: str):
    ticker = ticker.upper()

    results = client.get_previous_close_agg(
        ticker,
        adjusted=True
    )

    if not results:
        return None
    return results 
def get_stock_history(
    ticker: str,
    start_date: str,
    end_date: str
):
    ticker = ticker.upper()

    bars = client.list_aggs(
        ticker,
        1,
        "day",
        start_date,
        end_date,
        adjusted=True,
        sort="asc"
    )

    history = []

    for bar in bars:
        history.append({
            "open": bar.open,
            "high": bar.high,
            "low": bar.low,
            "close": bar.close,
            "volume": bar.volume,
            "timestamp": bar.timestamp
        })

    return history