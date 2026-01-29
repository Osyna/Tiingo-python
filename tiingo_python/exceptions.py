class TiingoError(Exception):
    """Base exception for Tiingo API errors."""

    pass


class TiingoAPIError(TiingoError):
    """Exception raised when the API returns an error."""

    def __init__(self, status_code: int, message: str):
        self.status_code = status_code
        self.message = message
        super().__init__(f"Tiingo API returned {status_code}: {message}")


class TiingoConnectionError(TiingoError):
    """Exception raised for network related errors."""

    pass


class TiingoConfigError(TiingoError):
    """Exception raised for configuration errors."""

    pass
