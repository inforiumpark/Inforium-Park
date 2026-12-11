
from abc import ABC, abstractmethod
from datetime import datetime

from market_data.schemas import MarketCandle, MarketFeedStatus


class MarketDataProvider(ABC):
    """Common interface for authorised market-data providers.

    Provider implementations must return validated market-data schemas.
    This interface does not connect to an exchange or provide live data by itself.
    """

    @property
    @abstractmethod
    def name(self) -> str:
        """Human-readable provider name."""
        raise NotImplementedError

    @abstractmethod
    async def get_candles(
        self,
        symbol: str,
        timeframe: str,
        start: datetime,
        end: datetime,
    ) -> list[MarketCandle]:
        """Return candles for a symbol and time range.

        Timestamps supplied by callers must be timezone-aware. Implementations
        must preserve the source and delay status in every returned candle.
        """
        raise NotImplementedError

    @abstractmethod
    async def get_status(self) -> MarketFeedStatus:
        """Return the provider's current connection and data-status details."""
        raise NotImplementedError
