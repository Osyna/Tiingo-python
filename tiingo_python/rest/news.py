from typing import Any, Dict, List, Optional, Union
from .base import TiingoRestBase


class News(TiingoRestBase):
    """
    News Feeds Endpoints.

    See: https://www.tiingo.com/documentation/news
    """

    def get_news(
        self,
        tickers: Optional[Union[str, List[str]]] = None,
        tags: Optional[Union[str, List[str]]] = None,
        sources: Optional[Union[str, List[str]]] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> List[Dict[str, Any]]:
        """
        Get curated news articles.

        Args:
            tickers (Optional[Union[str, List[str]]]): Filter by tickers.
            tags (Optional[Union[str, List[str]]]): Filter by tags.
            sources (Optional[Union[str, List[str]]]): Filter by sources (domains).
            start_date (Optional[str]): Start date 'YYYY-MM-DD'.
            end_date (Optional[str]): End date 'YYYY-MM-DD'.
            limit (Optional[int]): Max number of articles (default might be 100).
            offset (Optional[int]): Pagination offset.

        Returns:
            List[Dict[str, Any]]: List of news articles.
        """
        params: Dict[str, Any] = {}

        if tickers:
            params["tickers"] = (
                ",".join(tickers) if isinstance(tickers, list) else tickers
            )
        if tags:
            params["tags"] = ",".join(tags) if isinstance(tags, list) else tags
        if sources:
            params["source"] = (
                ",".join(sources) if isinstance(sources, list) else sources
            )
        if start_date:
            params["startDate"] = start_date
        if end_date:
            params["endDate"] = end_date
        if limit is not None:
            params["limit"] = limit
        if offset is not None:
            params["offset"] = offset

        return self._get("/tiingo/news", params=params)
