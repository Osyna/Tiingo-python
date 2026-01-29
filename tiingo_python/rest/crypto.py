from typing import Any, Dict, List, Optional, Union
from .base import TiingoRestBase


class Crypto(TiingoRestBase):
    """
    Cryptocurrency Endpoints.

    See: https://www.tiingo.com/documentation/crypto
    """

    def get_metadata(
        self, tickers: Optional[Union[str, List[str]]] = None
    ) -> List[Dict[str, Any]]:
        """
        Get metadata for available crypto tickers.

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

        return self._get("/tiingo/crypto", params=params)

    def get_top_of_book(
        self, tickers: Union[str, List[str]], include_raw_exchange_data: bool = False
    ) -> List[Dict[str, Any]]:
        """
        Get Top-of-Book quotes for crypto pairs.

        Args:
            tickers (Union[str, List[str]]): Ticker or list of tickers.
            include_raw_exchange_data (bool): If True, returns data from all exchanges.

        Returns:
             List[Dict[str, Any]]: List of quote objects.
        """
        params: Dict[str, Any] = {}
        params["tickers"] = ",".join(tickers) if isinstance(tickers, list) else tickers
        if include_raw_exchange_data:
            params["includeRawExchangeData"] = "true"

        return self._get("/tiingo/crypto/top", params=params)

    def get_prices(
        self,
        tickers: Union[str, List[str]],
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        resample_freq: Optional[str] = None,
        base_currency: Optional[str] = None,
        convert_currency: Optional[str] = None,
        include_raw_exchange_data: bool = False,
    ) -> List[Dict[str, Any]]:
        """
        Get historical prices for crypto pairs.

        Args:
            tickers (Union[str, List[str]]): Ticker or list of tickers.
            start_date (Optional[str]): Start date 'YYYY-MM-DD'.
            end_date (Optional[str]): End date 'YYYY-MM-DD'.
            resample_freq (Optional[str]): Resample frequency (e.g. '5min', '1hour', '1day').
            base_currency (Optional[str]): Base currency can be used if tickers is not provided?
                                           Usually tickers is 'btcusd'.
            convert_currency (Optional[str]): Currency to convert to.
            include_raw_exchange_data (bool): Return raw exchange data.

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
        if convert_currency:
            params["convertCurrency"] = convert_currency
        if include_raw_exchange_data:
            params["includeRawExchangeData"] = "true"

        return self._get("/tiingo/crypto/prices", params=params)
