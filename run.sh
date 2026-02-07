#!/bin/bash
# Script to run the stock data fetcher

# Activate virtual environment
source venv/bin/activate

# Run the main script
python src/main.py

echo ""
echo "Done! Check the output directory for the CSV file."
