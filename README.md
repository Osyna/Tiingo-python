# Tiingo-python

A clean, structured, and strictly typed Python client for the Tiingo Financial Data API.

## Features

- **Comprehensive**: Supports EOD, IEX/Intraday, News, Crypto, Forex, and Fundamentals.
- **Structured**: Modular design with clear separation of concerns.
- **Typed**: Full type hinting for better developer experience.
- **Pythonic**: Uses `requests` and follows Google-style docstrings.

## Structure

```
tiingo-python/
├── docs/                 # Documentation (endpoints, etc.)
├── examples/             # Usage examples
├── src/                  # Source code
│   └── tiingo_python/    # Main package
└── tests/                # Tests
```

## Installation

This project uses `uv`.

```bash
uv sync
```

Or install the package (if published):

```bash
pip install tiingo-python
```

## Usage

See [examples/usage.py](examples/usage.py) for a complete runnable example.

```python
from tiingo_python import TiingoClient

# Initialize client (looks for TIINGO_API_KEY env var if not provided)
client = TiingoClient(api_key="YOUR_API_KEY")

# Get End-of-Day Prices
eod_prices = client.eod.get_prices("AAPL", start_date="2023-01-01")
```

## Documentation

See [docs/endpoints.md](docs/endpoints.md) for a complete list of supported endpoints.
