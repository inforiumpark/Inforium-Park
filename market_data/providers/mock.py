
from datetime import datetime, timezone, timedelta

from market_data.schemas import MarketCandle, MarketFeedStatus
from market_data.providers.base import MarketDataProvider


class MockMarketDataProvider(MarketDataProvider):
    """Provides sample market data for development and testing only."""

    @property
    def name(self) -> str:
        return "Mock Market Data Provider"

    async def get_candles(
        self,
        symbol: str,
        timeframe: str,
        start: datetime,
        end: datetime,
    ) -> list[MarketCandle]:

        if start.tzinfo is None or end.tzinfo is None:
            raise ValueError("Start and end must be timezone-aware")

        if start >= end:
            raise ValueError("Start time must be earlier than end time")

        now = datetime.now(timezone.utc)

        if end > now:
            raise ValueError("End time cannot be in the future")

        candle_time = end - timedelta(minutes=5)

        return [
            MarketCandle(
                symbol=symbol,
                exchange="NSE",
                timeframe=timeframe,
                timestamp=candle_time,
                open=1000.0,
                high=1020.0,
                low=990.0,
                close=1010.0,
                volume=50000,
                source="mock_data",
                is_delayed=True,
            )
        ]

    async def get_status(self) -> MarketFeedStatus:
        return MarketFeedStatus(
            exchange="NSE",
            provider=self.name,
            status="not_configured",
            is_live=False,
            message="Mock data only. No live market connection."
        )
