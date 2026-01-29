import os
from typing import Optional

DEFAULT_TIMEOUT = 30
BASE_URL = "https://api.tiingo.com"


class Config:
    """Configuration for Tiingo Client."""

    def __init__(self, api_key: Optional[str] = None, timeout: int = DEFAULT_TIMEOUT):
        self.api_key = api_key or os.environ.get("TIINGO_API_KEY")
        self.timeout = timeout

        if not self.api_key:
            # We don't raise error here, to allow instantiation without key if user sets it later
            # But in usage it will fail.
            pass

    @property
    def has_api_key(self) -> bool:
        return bool(self.api_key)
