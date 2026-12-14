# Portfolio Tracker

A terminal program that tracks stock holdings, fetches current prices with yfinance, calculates gains or losses, and saves a summary to a CSV file.

## Features

- Enter a stock ticker, buying price, and number of shares
- Fetches the latest closing price using yfinance
- Calculates the amount invested, current value, gain or loss, and percentage return
- Checks the ticker against the S&P 500 list in `constituents.csv`
- Writes each holding as a row in `portfolio_summary.csv`
- Repeats until you type `DONE`

## Requirements

- Python 3
- yfinance

Install yfinance with:

```
pip install yfinance
```

## Files

- `portfolio.py`: the main program
- `constituents.csv`: the S&P 500 list, with the ticker in the `Symbol` column and the company name in `Security`
- `portfolio_summary.csv`: created by the program when it runs

Keep `portfolio.py` and `constituents.csv` in the same folder.

## How to run

1. Open a terminal in the project folder.
2. Run:

   ```
   python portfolio.py
   ```

3. Enter a ticker, buying price, and number of shares when asked.
4. Repeat for more holdings, then type `DONE` to finish.

Example:

```
Enter ticker (type DONE when finished): AAPL
Enter buying price: 300
Enter number of shares: 5
```

## Notes

- Prices come from yfinance, so they depend on an internet connection and may be delayed.
- If a ticker isn't found, the program prints a message and moves on.
- Each run overwrites `portfolio_summary.csv`, so copy the file if you want to keep an earlier summary.

## What I learned

- Reading and searching a CSV file with `csv.DictReader`
- Fetching live data with yfinance
- Using loops and `break` and `continue` to control input
- Writing results to a CSV file with `csv.writer`
