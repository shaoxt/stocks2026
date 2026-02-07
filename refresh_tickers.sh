#!/bin/bash
# Script to manually refresh the ticker cache

echo "========================================"
echo "Refreshing Ticker Cache"
echo "========================================"
echo ""

# Activate virtual environment
source venv/bin/activate

# Run ticker refresh only
python -c "from src.ticker_fetcher import get_all_tickers; tickers = get_all_tickers(force_refresh=True); print(f'\n✅ Successfully cached {len(tickers)} tickers')"

echo ""
echo "Done! Ticker cache updated."
