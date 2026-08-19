from fastapi import APIRouter, Depends

router = APIRouter(
    prefix="/api/stocks",
    tags=["stocks"],
)

@router.get("/{ticker}")
def get_stock(ticker: str):
    return{
"ticker": ticker,
        "price": 100.0,  # Placeholder for stock price
        "volume": 1000,  # Placeholder for stock volume
    }