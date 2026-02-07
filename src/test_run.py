"""
Test script to verify the stock data fetcher with a small sample
"""
from stock_data import fetch_all_stock_data
import pandas as pd
from datetime import datetime


def test_with_sample():
    """
    Test the stock data fetcher with a small sample of tickers
    """
    print("=" * 60)
    print("Stock Data Fetcher - Test Run")
    print("=" * 60)

    # Test with a small sample of well-known stocks
    test_tickers = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA']

    print(f"\nTesting with {len(test_tickers)} sample tickers: {', '.join(test_tickers)}")
    print("\nFetching data...")

    df = fetch_all_stock_data(test_tickers, delay=0.5)

    # Print results
    print("\n" + "=" * 60)
    print("Test Results:")
    print("=" * 60)
    print(df.to_string())

    print("\n" + "=" * 60)
    print("Summary:")
    print(f"Total stocks processed: {len(df)}")
    print(f"Stocks with Revenue YoY data: {df['Revenue YoY (%)'].notna().sum()}")
    print(f"Stocks with EPS YoY data: {df['EPS YoY (%)'].notna().sum()}")
    print(f"Stocks with Current PE data: {df['Current PE'].notna().sum()}")
    print(f"Stocks with Forward PE data: {df['Forward PE'].notna().sum()}")
    print("=" * 60)


if __name__ == "__main__":
    test_with_sample()
