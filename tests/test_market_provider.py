
import asyncio
import pytest

from market_data.providers.base import MarketDataProvider
from market_data.schemas import MarketFeedStatus


class IncompleteProvider(MarketDataProvider):
    pass


class DummyProvider(MarketDataProvider):

    @property
    def name(self) -> str:
        return "Test Provider"

    async def get_candles(self, symbol, timeframe, start, end):
        return []

    async def get_status(self):
        return MarketFeedStatus(
            exchange="NSE",
            provider=self.name,
            status="not_configured",
            is_live=False,
            message="Test provider is not connected"
        )


def test_incomplete_provider_cannot_be_instantiated():
    with pytest.raises(TypeError):
        IncompleteProvider()


def test_complete_provider_can_be_instantiated():
    provider = DummyProvider()
    assert provider.name == "Test Provider"


def test_provider_returns_feed_status():
    provider = DummyProvider()
    status = asyncio.run(provider.get_status())

    assert status.exchange == "NSE"
    assert status.status == "not_configured"
    assert status.is_live is False


def test_provider_returns_candle_list():
    provider = DummyProvider()
    candles = asyncio.run(
        provider.get_candles(
            "RELIANCE",
            "5m",
            None,
            None
        )
    )

    assert candles == []
