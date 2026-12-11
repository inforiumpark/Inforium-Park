
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field, field_validator, model_validator


class MarketCandle(BaseModel):
    symbol: str
    exchange: Literal["NSE", "BSE"]
    timeframe: str

    timestamp: datetime

    open: float = Field(gt=0)
    high: float = Field(gt=0)
    low: float = Field(gt=0)
    close: float = Field(gt=0)
    volume: int = Field(ge=0)

    source: str
    is_delayed: bool = True

    @field_validator("timestamp")
    @classmethod
    def timestamp_must_have_timezone(cls, value):
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("Timestamp must include timezone information")
        return value

    @model_validator(mode="after")
    def validate_ohlc(self):
        if self.high < max(self.open, self.close, self.low):
            raise ValueError("Invalid candle high")

        if self.low > min(self.open, self.close, self.high):
            raise ValueError("Invalid candle low")

        return self


class MarketFeedStatus(BaseModel):
    exchange: Literal["NSE", "BSE"]
    provider: str
    status: Literal[
        "connected",
        "disconnected",
        "delayed",
        "not_configured"
    ]
    last_updated: datetime | None = None
    is_live: bool = False
    message: str
