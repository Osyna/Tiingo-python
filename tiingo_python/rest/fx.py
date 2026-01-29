from typing import Any, Dict, List, Optional, Union
from .base import TiingoRestBase


class FX(TiingoRestBase):
    """
    Forex (FX) Endpoints.

    See: https://www.tiingo.com/documentation/forex
    """

    def get_metadata(
        self, tickers: Optional[Union[str, List[str]]] = None
    ) -> List[Dict[str, Any]]:
        """
        Get metadata for available forex tickers.

        Args:
           tickers (Optional[Union[str, List[str]]]): Filter by specific tickers.

        Returns:
            List[Dict[str, Any]]: List of metadata objects.
        """
        params: Dict[str, Any] = {}
        if tickers:
            params["tickers"] = (
                ",".join(tickers) if isinstance(tickers, list) else tickers
            )

        return self._get("/tiingo/fx", params=params)

    def get_top_of_book(self, tickers: Union[str, List[str]]) -> List[Dict[str, Any]]:
        """
        Get Top-of-Book quotes for forex pairs.

        Args:
            tickers (Union[str, List[str]]): Ticker or list of tickers (e.g. 'eurusd').

        Returns:
             List[Dict[str, Any]]: List of quote objects.
        """
        params: Dict[str, Any] = {}
        params["tickers"] = ",".join(tickers) if isinstance(tickers, list) else tickers

        return self._get("/tiingo/fx/top", params=params)

    def get_prices(
        self,
        tickers: Union[str, List[str]],
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        resample_freq: Optional[str] = None,
    ) -> List[Dict[str, Any]]:
        """
        Get historical prices for forex pairs.

        Args:
            tickers (Union[str, List[str]]): Ticker or list of tickers.
            start_date (Optional[str]): Start date 'YYYY-MM-DD'.
            end_date (Optional[str]): End date 'YYYY-MM-DD'.
            resample_freq (Optional[str]): Resample frequency (e.g. '5min', '1hour', '1day').

        Returns:
            List[Dict[str, Any]]: List of price objects.
        """
        params: Dict[str, Any] = {}
        params["tickers"] = ",".join(tickers) if isinstance(tickers, list) else tickers

        if start_date:
            params["startDate"] = start_date
        if end_date:
            params["endDate"] = end_date
        if resample_freq:
            params["resampleFreq"] = resample_freq

        return self._get("/tiingo/fx/prices", params=params)
