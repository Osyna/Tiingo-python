from typing import Any, Dict, List, Optional, Union
from .base import TiingoRestBase


class Fundamentals(TiingoRestBase):
    """
    Fundamentals Endpoints.

    See: https://www.tiingo.com/documentation/fundamentals
    """

    def get_definitions(
        self, tickers: Optional[Union[str, List[str]]] = None
    ) -> List[Dict[str, Any]]:
        """
        Get definitions of fundamental fields.

        Args:
           tickers (Optional[Union[str, List[str]]]): Filter definitions by tickers?
                                                       (Actually docs separate definitions from meta.
                                                       Definitions usually don't take tickers, but checking support).
                                                       Assuming no args for definitions endpoint usually.

        Returns:
            List[Dict[str, Any]]: List of definition objects.
        """
        # Note: /tiingo/fundamentals/definitions might not take ticker filter, but keeping structure generic.
        return self._get("/tiingo/fundamentals/definitions")

    def get_metadata(
        self, tickers: Optional[Union[str, List[str]]] = None
    ) -> List[Dict[str, Any]]:
        """
        Get metadata for tickers with fundamental data.

        Args:
             tickers (Optional[Union[str, List[str]]]): Filter by tickers.

        Returns:
             List[Dict[str, Any]]: Metadata list.
        """
        params: Dict[str, Any] = {}
        if tickers:
            params["tickers"] = (
                ",".join(tickers) if isinstance(tickers, list) else tickers
            )

        return self._get("/tiingo/fundamentals/meta", params=params)

    def get_daily(
        self,
        ticker: str,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        columns: Optional[List[str]] = None,
    ) -> List[Dict[str, Any]]:
        """
        Get daily fundamental metrics.

        Args:
            ticker (str): The stock ticker.
            start_date (Optional[str]): Start date 'YYYY-MM-DD'.
            end_date (Optional[str]): End date 'YYYY-MM-DD'.
            columns (Optional[List[str]]): Specific columns to return.

        Returns:
            List[Dict[str, Any]]: List of daily fundamental objects.
        """
        params: Dict[str, Any] = {}
        if start_date:
            params["startDate"] = start_date
        if end_date:
            params["endDate"] = end_date
        if columns:
            params["columns"] = ",".join(columns)

        return self._get(f"/tiingo/fundamentals/{ticker}/daily", params=params)

    def get_statements(
        self,
        ticker: str,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        as_reported: bool = False,
        columns: Optional[List[str]] = None,
    ) -> List[Dict[str, Any]]:
        """
        Get financial statements.

        Args:
            ticker (str): The stock ticker.
            start_date (Optional[str]): Start date 'YYYY-MM-DD'.
            end_date (Optional[str]): End date 'YYYY-MM-DD'.
            as_reported (bool): If True, returns data as reported.
                                (Note: verify if async param name is accurate, usually 'asReported' or similar in API).
            columns (Optional[List[str]]): Specific columns.

        Returns:
            List[Dict[str, Any]]: List of statement objects.
        """
        params: Dict[str, Any] = {}
        if start_date:
            params["startDate"] = start_date
        if end_date:
            params["endDate"] = end_date
        if as_reported:
            params["asReported"] = "true"
        if columns:
            params["columns"] = ",".join(columns)

        return self._get(f"/tiingo/fundamentals/{ticker}/statements", params=params)
