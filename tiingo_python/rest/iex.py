from typing import Any, Dict, List, Optional, Union
from .base import TiingoRestBase


class IEX(TiingoRestBase):
    """
    IEX Real-Time & Intraday Prices Endpoints.

    See: https://www.tiingo.com/documentation/iex
    """

    def get_tops(
        self, tickers: Optional[Union[str, List[str]]] = None
    ) -> List[Dict[str, Any]]:
        """
        Get Top-of-Book and last price data.
        If no tickers provided, may return a subset or empty depending on API limits,
        often used with specific tickers.

        Args:
            tickers (Optional[Union[str, List[str]]]): Ticker or list of tickers.

        Returns:
            List[Dict[str, Any]]: List of quote objects.
        """
        params: Dict[str, Any] = {}
        if tickers:
            if isinstance(tickers, list):
                params["tickers"] = ",".join(tickers)
            else:
                params["tickers"] = tickers

        # Base endpoint /iex returns tops if tickers are specified or not (all?)
        # Docs say GET /iex
        return self._get("/iex", params=params)

    def get_hist_intraday(
        self,
        ticker: str,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        resample_freq: Optional[str] = None,
        columns: Optional[List[str]] = None,
    ) -> List[Dict[str, Any]]:
        """
        Get historical intraday prices.

        Args:
            ticker (str): The stock ticker.
            start_date (Optional[str]): Start date 'YYYY-MM-DD'.
            end_date (Optional[str]): End date 'YYYY-MM-DD'.
            resample_freq (Optional[str]): Resample frequency (e.g. '5min', '1hour').
            columns (Optional[List[str]]): Specific columns to return.

        Returns:
            List[Dict[str, Any]]: List of intraday price objects.
        """
        params: Dict[str, Any] = {}
        if start_date:
            params["startDate"] = start_date
        if end_date:
            params["endDate"] = end_date
        if resample_freq:
            params["resampleFreq"] = resample_freq
        if columns:
            params["columns"] = ",".join(columns)

        return self._get(f"/iex/{ticker}/prices", params=params)
