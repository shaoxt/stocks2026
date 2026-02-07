"""
Fetch S&P 500 and Nasdaq 100 tickers
"""
import pandas as pd
import requests
from typing import List, Optional
from io import StringIO
import os
from datetime import datetime, timedelta

# Headers to avoid 403 errors from Wikipedia
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

# Cache settings
CACHE_DIR = os.path.join(os.path.dirname(__file__), '..', 'cache')
TICKERS_CACHE_FILE = os.path.join(CACHE_DIR, 'tickers_cache.csv')
CACHE_DAYS = 30  # Refresh tickers every 30 days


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


def save_tickers_to_cache(tickers: List[str], sp500_count: int, nasdaq100_count: int) -> None:
    """
    Save tickers to cache file with metadata
    """
    # Create cache directory if it doesn't exist
    os.makedirs(CACHE_DIR, exist_ok=True)

    # Create DataFrame with metadata
    df = pd.DataFrame({
        'Ticker': tickers,
    })

    # Add metadata as comment in the file
    current_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    metadata = f"# Cached on: {current_date}\n"
    metadata += f"# S&P 500 count: {sp500_count}\n"
    metadata += f"# Nasdaq 100 count: {nasdaq100_count}\n"
    metadata += f"# Total unique tickers: {len(tickers)}\n"

    # Save to CSV
    with open(TICKERS_CACHE_FILE, 'w') as f:
        f.write(metadata)
        df.to_csv(f, index=False)

    print(f"✅ Tickers cached to: {TICKERS_CACHE_FILE}")


def load_tickers_from_cache() -> Optional[List[str]]:
    """
    Load tickers from cache if it exists and is recent enough
    Returns None if cache doesn't exist or is too old
    """
    if not os.path.exists(TICKERS_CACHE_FILE):
        return None

    # Check file modification time
    file_time = datetime.fromtimestamp(os.path.getmtime(TICKERS_CACHE_FILE))
    age_days = (datetime.now() - file_time).days

    if age_days > CACHE_DAYS:
        print(f"⚠️  Cache is {age_days} days old (limit: {CACHE_DAYS} days). Refreshing...")
        return None

    # Load tickers from cache
    try:
        df = pd.read_csv(TICKERS_CACHE_FILE, comment='#')
        tickers = df['Ticker'].tolist()
        print(f"✅ Loaded {len(tickers)} tickers from cache (age: {age_days} days)")
        return tickers
    except Exception as e:
        print(f"⚠️  Error loading cache: {e}. Fetching fresh data...")
        return None


def get_all_tickers(force_refresh: bool = False) -> List[str]:
    """
    Get combined list of S&P 500 and Nasdaq 100 tickers (remove duplicates)

    Args:
        force_refresh: If True, bypass cache and fetch fresh data

    Returns:
        List of ticker symbols
    """
    # Try to load from cache first (unless force refresh)
    if not force_refresh:
        cached_tickers = load_tickers_from_cache()
        if cached_tickers:
            return cached_tickers

    # Cache miss or force refresh - fetch from Wikipedia
    print("Fetching tickers from Wikipedia...")
    sp500 = get_sp500_tickers()
    nasdaq100 = get_nasdaq100_tickers()

    # Combine and remove duplicates
    all_tickers = list(set(sp500 + nasdaq100))
    all_tickers.sort()

    print(f"Total S&P 500 tickers: {len(sp500)}")
    print(f"Total Nasdaq 100 tickers: {len(nasdaq100)}")
    print(f"Combined unique tickers: {len(all_tickers)}")

    # Save to cache
    if all_tickers:
        save_tickers_to_cache(all_tickers, len(sp500), len(nasdaq100))

    return all_tickers
