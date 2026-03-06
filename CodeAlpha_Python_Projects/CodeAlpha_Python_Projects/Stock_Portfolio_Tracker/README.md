# 📈 Stock Portfolio Tracker

**CodeAlpha Python Programming Internship — Project 2**

---

## 📌 Project Overview

A console-based stock portfolio management tool. Add your holdings (symbol,
shares, and purchase price), then instantly see your current portfolio value,
individual profit/loss per stock, and overall return percentage — all neatly
formatted in a table.

---

## ✨ Features

| Feature | Description |
|---|---|
| View Portfolio Report | Full table with buy price, market price, P/L, return % |
| Add / Update Holding | Enter symbol, shares & purchase price |
| Remove Holding | Delete a stock from your portfolio |
| Best / Worst Performer | Automatically highlighted in the report |
| Export to CSV | Save portfolio snapshot with timestamp |
| 10 Supported Stocks | AAPL, TSLA, GOOGL, AMZN, MSFT, META, NVDA, NFLX, AMD, INTC |
| Sample Data | Pre-loaded with 4 holdings so it works immediately |

---

## 🧠 Python Concepts Used

- **Dictionaries** — nested `{symbol: {shares, purchase_price}}`
- **Functions** — modular logic (add, remove, calculate, display, export)
- **List of dicts** — stats aggregation and sorting
- **`csv` module** — export portfolio to `.csv`
- **`datetime` module** — timestamped export filenames
- **`f-strings`** — formatted tabular output
- **`sorted()` / `max()` / `min()`** — ranking performers
- **Input validation** — `try/except` for all numeric inputs

---

## 📊 Supported Tickers

| Symbol | Company | Simulated Price |
|---|---|---|
| AAPL | Apple Inc. | $192.50 |
| TSLA | Tesla Inc. | $248.00 |
| GOOGL | Alphabet Inc. | $175.30 |
| AMZN | Amazon.com Inc. | $185.40 |
| MSFT | Microsoft Corp. | $415.20 |
| META | Meta Platforms | $510.00 |
| NVDA | NVIDIA Corp. | $875.00 |
| NFLX | Netflix Inc. | $620.75 |
| AMD | AMD Inc. | $165.90 |
| INTC | Intel Corp. | $38.20 |

> Prices are hardcoded for this project. In production you would fetch them via
> the `yfinance` or Alpha Vantage API.

---

## 🚀 How to Run

### Prerequisites
- Python 3.x installed ([python.org](https://www.python.org/downloads/))

### Steps

```bash
# 1. Navigate to the project folder
cd Stock_Portfolio_Tracker

# 2. Run the program
python main.py
```

> ✅ No external libraries required — uses Python standard library only.

---

## 🖥 Menu Options

```
1. View Portfolio Report   → Full P/L table
2. Add / Update a Stock    → Add new or average an existing holding
3. Remove a Stock          → Delete a holding
4. Show Available Stocks   → View all supported tickers + prices
5. Export Portfolio to CSV → Save a timestamped snapshot
6. Exit                    → Quit the program
```

---

## 📁 File Structure

```
Stock_Portfolio_Tracker/
├── main.py               ← Main program
├── README.md             ← This file
└── portfolio_YYYYMMDD_HHMMSS.csv  ← Generated on export
```

---

## 👤 Author

**CodeAlpha Python Internship**
www.codealpha.tech
