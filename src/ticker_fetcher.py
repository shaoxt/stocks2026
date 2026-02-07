"""
Fetch S&P 500 and Nasdaq 100 tickers
"""
import pandas as pd
import requests
from typing import List


def get_sp500_tickers() -> List[str]:
    """
    Fetch S&P 500 tickers from Wikipedia
    """
    url = 'https://en.wikipedia.org/wiki/List_of_S%26P_500_companies'
    try:
        tables = pd.read_html(url)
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
        tables = pd.read_html(url)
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
