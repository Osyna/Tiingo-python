# Tiingo API Endpoints

This document lists the endpoints available in the Tiingo API and supported by this library.

## 1. End-of-Day (EOD) Stock Prices

**Base URL:** `/tiingo/daily`

* **Get Historical Prices:** `GET /tiingo/daily/<ticker>/prices`
  * Returns historical EOD prices (open, high, low, close, volume, adj*).
* **Get Ticker Metadata:** `GET /tiingo/daily/<ticker>`
  * Returns metadata about the ticker (description, start/end dates, exchange).

## 2. Real-Time (IEX) & Intraday Stock Prices

**Base URL:** `/iex`

* **Get Top-of-Book & Last Price:** `GET /iex/<ticker>`
  * Returns the latest trade and quote data.
* **Get Historical Intraday Prices:** `GET /iex/<ticker>/prices`
  * Returns intraday aggregates (OHLCV) for a given time range and frequency.

## 3. News Feeds

**Base URL:** `/tiingo/news`

* **Get News:** `GET /tiingo/news`
  * Returns curated news articles. Supports filtering by tickers, tags, and sources.

## 4. Crypto Data

**Base URL:** `/tiingo/crypto`

* **Get Top-of-Book:** `GET /tiingo/crypto/top`
  * Returns top-of-book quotes for crypto pairs.
* **Get Historical Prices:** `GET /tiingo/crypto/prices`
  * Returns historical intraday or daily data for crypto pairs.
* **Get Metadata:** `GET /tiingo/crypto`
  * Returns available crypto tickers and metadata.

## 5. Forex (FX) Data

**Base URL:** `/tiingo/fx`

* **Get Top-of-Book:** `GET /tiingo/fx/top`
  * Returns top-of-book quotes for forex pairs.
* **Get Historical Prices:** `GET /tiingo/fx/prices`
  * Returns historical intraday or daily data for forex pairs.
* **Get Metadata:** `GET /tiingo/fx`
  * Returns available forex tickers and metadata.

## 6. Fundamentals

**Base URL:** `/tiingo/fundamentals`

* **Get Daily Metrics:** `GET /tiingo/fundamentals/<ticker>/daily`
  * Returns daily fundamental metrics (e.g., PE ratio, market cap).
* **Get Financial Statements:** `GET /tiingo/fundamentals/<ticker>/statements`
  * Returns standardized financial statements (Income Statement, Balance Sheet, Cash Flow).
* **Get Definitions:** `GET /tiingo/fundamentals/definitions`
  * Returns definitions of fundamental fields.
* **Get Metadata:** `GET /tiingo/fundamentals/meta`
  * Returns metadata for supported tickers.

## 7. Dividends

**Base URL:** `/tiingo/financials/dividends` (Beta)

* **Get Dividends:**
  * Retrieve dividend history.

## 8. Stock Splits

**Base URL:** `/tiingo/financials/splits` (Beta)

* **Get Splits:**
  * Retrieve stock split history.

## 9. Search

**Base URL:** `/tiingo/utilities/search`

* **Search Tickers:** `GET /tiingo/utilities/search`
  * Search for tickers by name or symbol.
