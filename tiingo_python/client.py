import httpx
from typing import Optional
from .config import Config, DEFAULT_TIMEOUT
from .rest import EOD, IEX, News, Crypto, FX, Fundamentals


class TiingoClient:
    """
    Main client for the Tiingo API.

    Usage:
        client = TiingoClient(api_key="your_key")
        prices = client.eod.get_prices("AAPL")
    """

    def __init__(self, api_key: Optional[str] = None, timeout: int = DEFAULT_TIMEOUT):
        self._config = Config(api_key, timeout)
        self._session = httpx.Client()

        self.eod = EOD(self._session, self._config)
        self.iex = IEX(self._session, self._config)
        self.news = News(self._session, self._config)
        self.crypto = Crypto(self._session, self._config)
        self.fx = FX(self._session, self._config)
        self.fundamentals = Fundamentals(self._session, self._config)

    @property
    def has_api_key(self) -> bool:
        return self._config.has_api_key

    def close(self):
        """Close the underlying session."""
        self._session.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()
