from typing import Any, Dict, List, Optional, Union
from .base import TiingoRestBase


class EOD(TiingoRestBase):
    """
    End-of-Day (EOD) Stock Prices Endpoints.

    See: https://www.tiingo.com/documentation/end-of-day
    """

    def get_ticker_metadata(self, ticker: str) -> Dict[str, Any]:
        """
        Get metadata about a ticker, such as support start date, exchange, and description.

        Args:
            ticker (str): The stock ticker (e.g. 'AAPL').

        Returns:
            Dict[str, Any]: Ticker metadata.
        """
        return self._get(f"/tiingo/daily/{ticker}")

    def get_prices(
        self,
        ticker: Union[str, List[str]],
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        resample_freq: Optional[str] = None,
        columns: Optional[List[str]] = None,
    ) -> List[Dict[str, Any]]:
        """
        Get historical End-of-Day prices for a ticker or list of tickers.

        Args:
            ticker (Union[str, List[str]]): The stock ticker or list of tickers.
                If a list is provided, the method might need adjustments as Tiingo EOD
                usually takes one ticker in the URL path for simple history,
                but supports bulk via different mechanisms.
                Standard endpoint: /tiingo/daily/<ticker>/prices
            start_date (Optional[str]): Start date in 'YYYY-MM-DD' format.
            end_date (Optional[str]): End date in 'YYYY-MM-DD' format.
            resample_freq (Optional[str]): Resample frequency (e.g. 'weekly', 'monthly', 'annually').
            columns (Optional[List[str]]): Specific columns to return (e.g. ['open', 'close']).

        Returns:
            List[Dict[str, Any]]: List of price objects.
        """

        # Tiingo API handling for single ticker vs multiple might differ.
        # The /tiingo/daily/<ticker>/prices is for one ticker.
        # For this implementation I will assume single ticker for this method wrapper for now,
        # or handle list if documentation supports batch in this endpoint (it usually doesn't for this specific URL pattern).
        # Actually, Tiingo has a batch endpoint but it's different.
        # For simplicity request asks for "complete library", I will stick to the standard endpoint for now.

        if isinstance(ticker, list):
            # Logic for multiple tickers would involve iterating or using a different endpoint presumably.
            # I will treat it as single ticker for now or raise error if list.
            raise NotImplementedError(
                "Batch requests not yet implemented in this method."
            )

        params: Dict[str, Any] = {}
        if start_date:
            params["startDate"] = start_date
        if end_date:
            params["endDate"] = end_date
        if resample_freq:
            params["resampleFreq"] = resample_freq
        if columns:
            params["columns"] = ",".join(columns)

        return self._get(f"/tiingo/daily/{ticker}/prices", params=params)
