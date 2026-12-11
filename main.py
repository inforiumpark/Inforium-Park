
from fastapi import FastAPI
from datetime import datetime, timezone

app = FastAPI(
    title="INFORIUM PARK | INDIAN MARKET AI",
    description="Indian Stock Market Intelligence and Analytics API",
    version="0.1.0"
)

@app.get("/")
def home():
    return {
        "project": "INFORIUM PARK",
        "application": "INDIAN MARKET AI",
        "status": "operational",
        "message": "Market Intelligence API is running."
    }

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

@app.get("/market/status")
def market_status():
    return {
        "market_data": "not_connected",
        "nse": "awaiting_authorised_feed",
        "bse": "awaiting_authorised_feed",
        "gift_nifty": "awaiting_authorised_feed",
        "mode": "development"
    }
