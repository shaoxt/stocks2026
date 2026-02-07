# stocks2026

A Python 3.12 project to fetch and track S&P 500 and Nasdaq 100 stock financial metrics.

## Overview

This project fetches the following financial data for all S&P 500 and Nasdaq 100 stocks:
- Revenue YoY (Year over Year growth %)
- EPS YoY (Earnings Per Share Year over Year growth %)
- Current PE Ratio (Price to Earnings)
- Forward PE Ratio

The data is saved to a CSV file with a date stamp for monthly tracking.

## 🚀 Quick Start Guide

### First Time Setup

1. **Clone the repository** (if you haven't already):
   ```bash
   git clone https://github.com/shaoxt/stocks2026.git
   cd stocks2026
   ```

2. **Activate the virtual environment**:
   ```bash
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run a quick test** (recommended):
   ```bash
   python src/test_run.py
   ```
   This fetches data for 5 sample stocks to verify everything works.

5. **Run your first full data collection**:
   ```bash
   ./run.sh
   ```
   ⏱️ First run: Fetches ticker list from Wikipedia (~5 sec) + stock data (~15-30 min)

   ⚡ Subsequent runs: Uses cached tickers (~15-30 min for stock data only)

6. **Check your results**:
   ```bash
   ls -lh output/
   ```
   Your CSV file will be named: `stock_data_YYYY-MM-DD.csv`

### Setting Up Monthly Automation

To automatically collect data on the 1st of every month:

1. Open your crontab:
   ```bash
   crontab -e
   ```

2. Add this line (adjust the path if needed):
   ```bash
   0 9 1 * * cd /Users/sheldon/projects/stocks2026 && ./run.sh >> logs/cron.log 2>&1
   ```

3. Save and exit. The script will now run automatically at 9:00 AM on the 1st of each month.

### Expected Results

After running the script, you'll get a CSV with columns:
- **Ticker**: Stock symbol (e.g., AAPL, MSFT)
- **Company Name**: Full company name
- **Revenue YoY (%)**: Year-over-year revenue growth
- **EPS YoY (%)**: Year-over-year earnings per share growth
- **Current PE**: Trailing Price-to-Earnings ratio
- **Forward PE**: Forward Price-to-Earnings ratio

**Data Coverage:**
- ~500 S&P 500 stocks
- ~100 Nasdaq 100 stocks
- ~600 total unique stocks
- Typical data completeness: 80-95% (some stocks may not have all metrics)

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

**Option 1: Using the shell script (recommended)**
```bash
./run.sh
```

**Option 2: Manually**
```bash
source venv/bin/activate
python src/main.py
```

**Option 3: With force refresh of ticker list**
```bash
source venv/bin/activate
python src/main.py --refresh-tickers
```

The script will:
1. Load tickers from cache (or fetch from Wikipedia if cache is >30 days old)
2. Retrieve financial metrics for each stock using yfinance
3. Save the data to `output/stock_data_YYYY-MM-DD.csv`

### Ticker Caching

To improve performance, ticker lists are cached for 30 days:
- **First run**: Fetches from Wikipedia and caches to `cache/tickers_cache.csv`
- **Subsequent runs**: Uses cached tickers (saves ~5 seconds per run)
- **Auto-refresh**: Cache automatically refreshes after 30 days
- **Manual refresh**: Run `./refresh_tickers.sh` or use `--refresh-tickers` flag

**To manually refresh the ticker cache:**
```bash
./refresh_tickers.sh
```

Or:
```bash
python src/main.py --refresh-tickers
```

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
│   ├── stock_data.py     # Fetch financial metrics
│   └── test_run.py       # Test with sample stocks
├── cache/                # Cached ticker lists (auto-managed)
├── output/               # Generated CSV files
├── logs/                 # Log files for scheduled runs
├── tests/                # Test files
├── venv/                 # Virtual environment
├── requirements.txt      # Python dependencies
├── run.sh               # Main execution script
├── refresh_tickers.sh   # Manually refresh ticker cache
└── README.md            # This file
```

## Notes

- The script includes delays between API calls to respect rate limits
- Some stocks may not have all metrics available
- Data is fetched from Yahoo Finance via yfinance library
- Expect the full run to take 15-30 minutes for all stocks

## Troubleshooting

### Virtual Environment Issues
If `source venv/bin/activate` doesn't work:
```bash
# Recreate the virtual environment
python3.12 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Missing Data
Some stocks may not have all financial metrics available. This is normal and depends on:
- Whether the company reports that specific metric
- Data availability in Yahoo Finance
- Recent IPOs may have limited historical data

### Rate Limiting
If you encounter rate limiting errors:
- Increase the delay in `src/main.py` (default is 0.5 seconds)
- Run the script during off-peak hours
- Consider splitting the stock list into batches

### Cron Job Not Running
Check the cron log:
```bash
tail -f logs/cron.log
```

Verify cron service is running:
```bash
# macOS
sudo launchctl list | grep cron

# Linux
systemctl status cron
```

## Contributing

Feel free to open issues or submit pull requests for improvements!

## License

This project is open source and available for personal and commercial use.

## Disclaimer

This tool is for informational purposes only. The financial data is provided "as is" from Yahoo Finance. Always verify important financial information from official sources before making investment decisions.
