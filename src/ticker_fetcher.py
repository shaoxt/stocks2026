"""
Fetch S&P 500 and Nasdaq 100 tickers
"""
import pandas as pd
import requests
from typing import List
from io import StringIO

# Headers to avoid 403 errors from Wikipedia
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}


def get_sp500_tickers() -> List[str]:
    """
    Fetch S&P 500 tickers from Wikipedia
    """
    url = 'https://en.wikipedia.org/wiki/List_of_S%26P_500_companies'
    try:
        # Fetch HTML with proper headers
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()

        # Parse tables from HTML using StringIO
        tables = pd.read_html(StringIO(response.text))
        sp500_table = tables[0]
        tickers = sp500_table['Symbol'].tolist()

        # Clean up tickers (some may have special characters)
        tickers = [ticker.replace('.', '-') for ticker in tickers]
        return tickers
    except Exception as e:
        print(f"Error fetching S&P 500 tickers: {e}")
        return []


def get_nasdaq100_tickers() -> List[str]:
    """
    Fetch Nasdaq 100 tickers from Wikipedia
    """
    url = 'https://en.wikipedia.org/wiki/Nasdaq-100'
    try:
        # Fetch HTML with proper headers
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()

        # Parse tables from HTML using StringIO
        tables = pd.read_html(StringIO(response.text))
        nasdaq_table = tables[4]  # The 5th table contains the ticker list
        tickers = nasdaq_table['Ticker'].tolist()

        # Clean up tickers
        tickers = [ticker.replace('.', '-') for ticker in tickers]
        return tickers
    except Exception as e:
        print(f"Error fetching Nasdaq 100 tickers: {e}")
        return []


def get_all_tickers() -> List[str]:
    """
    Get combined list of S&P 500 and Nasdaq 100 tickers (remove duplicates)
    """
    sp500 = get_sp500_tickers()
    nasdaq100 = get_nasdaq100_tickers()

    # Combine and remove duplicates
    all_tickers = list(set(sp500 + nasdaq100))
    all_tickers.sort()

    print(f"Total S&P 500 tickers: {len(sp500)}")
    print(f"Total Nasdaq 100 tickers: {len(nasdaq100)}")
    print(f"Combined unique tickers: {len(all_tickers)}")

    return all_tickers
