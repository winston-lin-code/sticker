from http.client import HTTPException

from fastapi import APIRouter, Depends

from app.services.massive_service import get_previous_close, get_stock_history
router = APIRouter(
    prefix="/api/stocks",
    tags=["stocks"],
)


@router.get("/{ticker}")
def get_stock(ticker: str):
    stock = get_previous_close(ticker)

    if stock is None:
        raise HTTPException(
            status_code=404,
            detail="Stock ticker not found"
        )

    return stock

@router.get("{ticker}/history")
def stock_history(
    ticker: str,
    start :str,
    end: str,
    ): 
    
    stock_history = get_stock_history(
        ticker, 
        start, 
        end
    )
    return {
        "ticker": ticker.upper(),
        "start": start,
        "end": end,
        "prices": stock_history
    }
     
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