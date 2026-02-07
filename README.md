# stocks2026

A Python 3.12 project to fetch and track S&P 500 and Nasdaq 100 stock financial metrics.

## Overview

This project fetches the following financial data for all S&P 500 and Nasdaq 100 stocks:
- Revenue YoY (Year over Year growth %)
- EPS YoY (Earnings Per Share Year over Year growth %)
- Current PE Ratio (Price to Earnings)
- Forward PE Ratio

The data is saved to a CSV file with a date stamp for monthly tracking.

## Setup

1. Activate the virtual environment:
   ```bash
   source venv/bin/activate
   ```

2. Install dependencies (if not already installed):
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Test the Setup (Recommended First)

Before running the full data fetch, test with a small sample:

```bash
source venv/bin/activate
python src/test_run.py
```

This will fetch data for 5 sample stocks (AAPL, MSFT, GOOGL, AMZN, TSLA) to verify everything works.

### Run the Stock Data Fetcher

**Option 1: Using the shell script**
```bash
./run.sh
```

**Option 2: Manually**
```bash
source venv/bin/activate
python src/main.py
```

The script will:
1. Fetch all S&P 500 tickers from Wikipedia
2. Fetch all Nasdaq 100 tickers from Wikipedia
3. Retrieve financial metrics for each stock using yfinance
4. Save the data to `output/stock_data_YYYY-MM-DD.csv`

### Output

CSV files are saved in the `output/` directory with the format:
```
output/stock_data_2026-02-06.csv
```

Each CSV contains:
- Ticker symbol
- Company name
- Revenue YoY (%)
- EPS YoY (%)
- Current PE Ratio
- Forward PE Ratio

## Monthly Automation

### Using cron (macOS/Linux)

To run this script automatically on the 1st of every month:

1. Open crontab editor:
   ```bash
   crontab -e
   ```

2. Add this line (adjust path to your project):
   ```
   0 9 1 * * cd /Users/sheldon/projects/stocks2026 && ./run.sh >> logs/cron.log 2>&1
   ```

This runs at 9:00 AM on the 1st of every month.

### Manual Monthly Run

Simply run `./run.sh` once a month and the CSV will be generated with the current date.

## Project Structure

```
stocks2026/
├── src/
│   ├── __init__.py
│   ├── main.py           # Main entry point
│   ├── ticker_fetcher.py # Fetch S&P 500 & Nasdaq 100 tickers
│   └── stock_data.py     # Fetch financial metrics
├── output/               # Generated CSV files
├── tests/                # Test files
├── venv/                 # Virtual environment
├── requirements.txt      # Python dependencies
├── run.sh               # Convenience script to run the program
└── README.md            # This file
```

## Notes

- The script includes delays between API calls to respect rate limits
- Some stocks may not have all metrics available
- Data is fetched from Yahoo Finance via yfinance library
- Expect the full run to take 15-30 minutes for all stocks
