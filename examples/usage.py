import os
from dotenv import load_dotenv
from tiingo_python import TiingoClient
from tiingo_python.exceptions import TiingoAPIError

# Load environment variables from .env file
load_dotenv()


def main():
    api_key = os.getenv("TIINGO_API_KEY")

    if not api_key:
        print("Error: TIINGO_API_KEY not found in .env file.")
        print("Please create a .env file with TIINGO_API_KEY=your_key_here")
        return

    print(f"Initializing client with API Key starting with: {api_key[:4]}...")

    # Initialize Client
    client = TiingoClient(api_key=api_key)

    try:
        # 1. Test EOD Metadata
        print("\n[1] Testing Ticker Metadata (AAPL)...")
        try:
            metadata = client.eod.get_ticker_metadata("AAPL")
            print(
                f"Success! Name: {metadata.get('name')}, Exchange: {metadata.get('exchangeCode')}"
            )
        except TiingoAPIError as e:
            print(f"EOD Metadata failed: {e}")

        # 2. Test EOD Prices
        print("\n[2] Testing EOD Prices (AAPL, from 2024-01-01)...")
        try:
            prices = client.eod.get_prices("AAPL", start_date="2024-01-01")
            print(f"Success! Retrieved {len(prices)} days of data.")
            if prices:
                print(
                    f"Last close: {prices[-1].get('close')} on {prices[-1].get('date')}"
                )
        except TiingoAPIError as e:
            print(f"EOD Prices failed: {e}")

        # 3. Test IEX Top of Book
        print("\n[3] Testing IEX Top of Book (SPY)...")
        try:
            tops = client.iex.get_tops(["SPY"])
            print(f"Success! Data: {tops}")
        except TiingoAPIError as e:
            print(f"IEX Tops failed: {e}")

        # 4. Test Crypto Prices
        print("\n[4] Testing Crypto Prices (btcusd, daily)...")
        try:
            crypto_prices = client.crypto.get_prices(
                "btcusd", resample_freq="1day", start_date="2024-01-01"
            )
            print(f"Success! Retrieved {len(crypto_prices)} records.")
            if crypto_prices:
                print(f"Last price data: {crypto_prices[-1]}")
        except TiingoAPIError as e:
            print(f"Crypto Prices failed: {e}")

        # 5. Test News
        print("\n[5] Testing News (General)...")
        try:
            news = client.news.get_news(limit=2)
            print(f"Success! Retrieved {len(news)} articles.")
            for article in news:
                print(f" - {article.get('title')}")
        except TiingoAPIError as e:
            print(f"News failed: {e}")

    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    finally:
        client.close()
        print("\nClient closed.")


if __name__ == "__main__":
    main()
