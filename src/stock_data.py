"""
Fetch stock financial data using yfinance
"""
import yfinance as yf
import pandas as pd
from typing import Dict, Optional
import time


def get_stock_metrics(ticker: str) -> Dict[str, Optional[float]]:
    """
    Get financial metrics for a given ticker
    Returns: dict with Revenue YoY, EPS YoY, Current PE, Forward PE
    """
    try:
        stock = yf.Ticker(ticker)
        info = stock.info

        # Get financial data
        metrics = {
            'Ticker': ticker,
            'Company Name': info.get('longName', 'N/A'),
            'Revenue YoY (%)': None,
            'EPS YoY (%)': None,
            'Current PE': info.get('trailingPE', None),
            'Forward PE': info.get('forwardPE', None),
        }

        # Calculate Revenue YoY
        try:
            financials = stock.financials
            if financials is not None and not financials.empty:
                # Get total revenue (first row is usually Total Revenue)
                revenue_row = financials.loc['Total Revenue'] if 'Total Revenue' in financials.index else None
                if revenue_row is not None and len(revenue_row) >= 2:
                    latest_revenue = revenue_row.iloc[0]
                    previous_revenue = revenue_row.iloc[1]
                    if latest_revenue and previous_revenue and previous_revenue != 0:
                        revenue_yoy = ((latest_revenue - previous_revenue) / previous_revenue) * 100
                        metrics['Revenue YoY (%)'] = round(revenue_yoy, 2)
        except Exception as e:
            print(f"  Could not fetch revenue for {ticker}: {e}")

        # Calculate EPS YoY using income statement
        try:
            # Get income statement data
            income_stmt = stock.income_stmt
            if income_stmt is not None and not income_stmt.empty:
                # Look for Net Income and shares outstanding to calculate EPS
                if 'Net Income' in income_stmt.index and len(income_stmt.columns) >= 2:
                    net_income_latest = income_stmt.loc['Net Income'].iloc[0]
                    net_income_previous = income_stmt.loc['Net Income'].iloc[1]

                    # Try to get shares outstanding
                    shares_outstanding = info.get('sharesOutstanding', None)

                    if net_income_latest and net_income_previous and shares_outstanding and shares_outstanding > 0:
                        eps_latest = net_income_latest / shares_outstanding
                        eps_previous = net_income_previous / shares_outstanding

                        if eps_previous != 0:
                            eps_yoy = ((eps_latest - eps_previous) / eps_previous) * 100
                            metrics['EPS YoY (%)'] = round(eps_yoy, 2)
                    else:
                        # Alternative: use trailing and forward EPS if available
                        trailing_eps = info.get('trailingEps', None)
                        # For YoY we'd need historical data, so if shares calc doesn't work, leave as None
                        pass
        except Exception as e:
            print(f"  Could not fetch EPS for {ticker}: {e}")

        return metrics

    except Exception as e:
        print(f"Error fetching data for {ticker}: {e}")
        return {
            'Ticker': ticker,
            'Company Name': 'ERROR',
            'Revenue YoY (%)': None,
            'EPS YoY (%)': None,
            'Current PE': None,
            'Forward PE': None,
        }


def fetch_all_stock_data(tickers: list, delay: float = 0.5) -> pd.DataFrame:
    """
    Fetch stock data for all tickers

    Args:
        tickers: List of ticker symbols
        delay: Delay between API calls to avoid rate limiting

    Returns:
        DataFrame with all stock metrics
    """
    data = []
    total = len(tickers)

    print(f"\nFetching data for {total} tickers...")

    for i, ticker in enumerate(tickers, 1):
        print(f"[{i}/{total}] Fetching {ticker}...")
        metrics = get_stock_metrics(ticker)
        data.append(metrics)

        # Add delay to avoid rate limiting
        if i < total:
            time.sleep(delay)

    df = pd.DataFrame(data)
    return df
