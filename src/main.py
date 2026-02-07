"""
Main script to fetch stock data and save to CSV
"""
import os
import sys
from datetime import datetime
from ticker_fetcher import get_all_tickers
from stock_data import fetch_all_stock_data


def main():
    """
    Main function to fetch stock data and save to CSV
    """
    print("=" * 60)
    print("Stock Data Fetcher - S&P 500 & Nasdaq 100")
    print("=" * 60)

    # Check for force refresh flag
    force_refresh = '--refresh-tickers' in sys.argv or '-r' in sys.argv

    # Get all tickers
    print("\n1. Fetching tickers...")
    if force_refresh:
        print("   Force refresh enabled - fetching fresh ticker list...")
    tickers = get_all_tickers(force_refresh=force_refresh)

    if not tickers:
        print("Error: No tickers found!")
        return

    # Fetch stock data
    print("\n2. Fetching stock data...")
    df = fetch_all_stock_data(tickers)

    # Create output directory if it doesn't exist
    output_dir = os.path.join(os.path.dirname(__file__), '..', 'output')
    os.makedirs(output_dir, exist_ok=True)

    # Generate filename with current date
    current_date = datetime.now().strftime('%Y-%m-%d')
    filename = f'stock_data_{current_date}.csv'
    filepath = os.path.join(output_dir, filename)

    # Save to CSV
    print(f"\n3. Saving data to {filepath}...")
    df.to_csv(filepath, index=False)

    # Print summary
    print("\n" + "=" * 60)
    print("Summary:")
    print(f"Total stocks processed: {len(df)}")
    print(f"Stocks with Revenue YoY data: {df['Revenue YoY (%)'].notna().sum()}")
    print(f"Stocks with EPS YoY data: {df['EPS YoY (%)'].notna().sum()}")
    print(f"Stocks with Current PE data: {df['Current PE'].notna().sum()}")
    print(f"Stocks with Forward PE data: {df['Forward PE'].notna().sum()}")
    print(f"\nData saved to: {filepath}")
    print("=" * 60)

    # Display first few rows
    print("\nFirst 10 rows:")
    print(df.head(10).to_string())


if __name__ == "__main__":
    # Print usage if help flag
    if '--help' in sys.argv or '-h' in sys.argv:
        print("Usage: python src/main.py [OPTIONS]")
        print("\nOptions:")
        print("  -r, --refresh-tickers    Force refresh ticker list from Wikipedia")
        print("  -h, --help              Show this help message")
        print("\nExamples:")
        print("  python src/main.py                    # Use cached tickers (if available)")
        print("  python src/main.py --refresh-tickers  # Force refresh ticker list")
        sys.exit(0)

    main()
