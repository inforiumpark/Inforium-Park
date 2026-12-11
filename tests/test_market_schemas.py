
import pytest
from datetime import datetime, timezone
from pydantic import ValidationError

from market_data.schemas import MarketCandle, MarketFeedStatus


def valid_candle_data():
    return {
        "symbol": "RELIANCE",
        "exchange": "NSE",
        "timeframe": "5m",
        "timestamp": datetime.now(timezone.utc),
        "open": 1000.0,
        "high": 1020.0,
        "low": 990.0,
        "close": 1010.0,
        "volume": 50000,
        "source": "test_data",
        "is_delayed": True,
    }


def test_valid_market_candle():
    candle = MarketCandle(**valid_candle_data())

    assert candle.symbol == "RELIANCE"
    assert candle.exchange == "NSE"
    assert candle.close == 1010.0


def test_invalid_exchange_is_rejected():
    data = valid_candle_data()
    data["exchange"] = "UNKNOWN"

    with pytest.raises(ValidationError):
        MarketCandle(**data)


def test_negative_price_is_rejected():
    data = valid_candle_data()
    data["close"] = -10

    with pytest.raises(ValidationError):
        MarketCandle(**data)


def test_negative_volume_is_rejected():
    data = valid_candle_data()
    data["volume"] = -100

    with pytest.raises(ValidationError):
        MarketCandle(**data)


def test_invalid_high_is_rejected():
    data = valid_candle_data()
    data["high"] = 1005.0

    with pytest.raises(ValidationError):
        MarketCandle(**data)


def test_invalid_low_is_rejected():
    data = valid_candle_data()
    data["low"] = 1015.0

    with pytest.raises(ValidationError):
        MarketCandle(**data)


def test_timezone_is_required():
    data = valid_candle_data()
    data["timestamp"] = datetime(2026, 12, 12, 10, 0, 0)

    with pytest.raises(ValidationError):
        MarketCandle(**data)


def test_valid_market_feed_status():
    feed = MarketFeedStatus(
        exchange="NSE",
        provider="Test Provider",
        status="not_configured",
        is_live=False,
        message="Authorised feed not configured"
    )

    assert feed.exchange == "NSE"
    assert feed.is_live is False


def test_invalid_feed_status_is_rejected():
    with pytest.raises(ValidationError):
        MarketFeedStatus(
            exchange="NSE",
            provider="Test Provider",
            status="active",
            is_live=True,
            message="Invalid status"
        )
