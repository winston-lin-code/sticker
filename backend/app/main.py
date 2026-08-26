from fastapi import FastAPI
from app.routes.stocks import router as stocks_router
app = FastAPI(
    title="Stock API",
    version="1.0.0",
)
app.include_router(stocks_router)

@app.get("/")
def root():
    return {"message": "MASSIVE API is running!"}
