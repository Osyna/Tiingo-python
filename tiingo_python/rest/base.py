import httpx
from typing import Any, Dict, Optional
from ..config import Config, BASE_URL
from ..exceptions import TiingoAPIError, TiingoConnectionError, TiingoConfigError


class TiingoRestBase:
    """Base class for Tiingo REST API modules."""

    def __init__(self, session: httpx.Client, config: Config):
        self._session = session
        self._config = config

    def _get_headers(self) -> Dict[str, str]:
        if not self._config.api_key:
            raise TiingoConfigError("API Key is missing.")
        return {
            "Content-Type": "application/json",
            "Authorization": f"Token {self._config.api_key}",
        }

    def _request(
        self, method: str, endpoint: str, params: Optional[Dict[str, Any]] = None
    ) -> Any:
        url = f"{BASE_URL}{endpoint}"

        try:
            response = self._session.request(
                method=method,
                url=url,
                headers=self._get_headers(),
                params=params,
                timeout=self._config.timeout,
            )
            response.raise_for_status()
            return response.json()
        except httpx.HTTPStatusError as e:
            raise TiingoAPIError(e.response.status_code, e.response.text)
        except httpx.RequestError as e:
            raise TiingoConnectionError(f"Connection error: {e}")

    def _get(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Any:
        return self._request("GET", endpoint, params)
