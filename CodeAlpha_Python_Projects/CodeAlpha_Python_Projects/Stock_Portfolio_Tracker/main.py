# ============================================================
#  Stock Portfolio Tracker — CodeAlpha Python Internship
#  Task: Track stock holdings, calculate total portfolio value,
#        and display profit / loss against purchase price.
# ============================================================

# ── Built-in imports ────────────────────────────────────────
import os
import csv
import datetime


# ── Hardcoded "live" market prices (simulated) ───────────────
# In a real app these would come from an API (e.g. yfinance).
# For this internship project we use a fixed dictionary.
MARKET_PRICES = {
    "AAPL":  192.50,   # Apple Inc.
    "TSLA":  248.00,   # Tesla Inc.
    "GOOGL": 175.30,   # Alphabet Inc.
    "AMZN":  185.40,   # Amazon.com Inc.
    "MSFT":  415.20,   # Microsoft Corp.
    "META":  510.00,   # Meta Platforms
    "NVDA":  875.00,   # NVIDIA Corp.
    "NFLX":  620.75,   # Netflix Inc.
    "AMD":   165.90,   # Advanced Micro Devices
    "INTC":   38.20,   # Intel Corp.
}


# ── Helper: clear the terminal screen ───────────────────────
def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


# ── Display the app banner ───────────────────────────────────
def print_banner():
    print("=" * 60)
    print("       📈  STOCK PORTFOLIO TRACKER — CodeAlpha")
    print("=" * 60)


# ── Show all available ticker symbols ───────────────────────
def show_available_stocks():
    """Print the list of supported stock tickers and their current prices."""
    print("\n── Available Stocks ─────────────────────────────────────")
    print(f"  {'Symbol':<8} {'Company':<25} {'Current Price':>12}")
    print("  " + "-" * 48)

    names = {
        "AAPL": "Apple Inc.",        "TSLA": "Tesla Inc.",
        "GOOGL": "Alphabet Inc.",    "AMZN": "Amazon.com Inc.",
        "MSFT": "Microsoft Corp.",   "META": "Meta Platforms",
        "NVDA": "NVIDIA Corp.",      "NFLX": "Netflix Inc.",
        "AMD":  "AMD Inc.",          "INTC": "Intel Corp.",
    }

    for symbol, price in MARKET_PRICES.items():
        print(f"  {symbol:<8} {names[symbol]:<25} ${price:>10.2f}")


# ── Add a stock holding ──────────────────────────────────────
def add_stock(portfolio: dict) -> dict:
    """
    Prompt the user for:
    • Stock ticker symbol
    • Number of shares owned
    • Purchase price per share

    The holding is stored in the portfolio dict as:
    {
        symbol: {
            "shares":         int,
            "purchase_price": float
        }
    }
    """
    show_available_stocks()
    print("\n── Add / Update Holding ─────────────────────────────────")

    # ── Symbol ──────────────────────────────────────────────
    symbol = input("  Enter stock symbol (e.g. AAPL) : ").strip().upper()

    if symbol not in MARKET_PRICES:
        print(f"  ⚠  '{symbol}' is not in our supported list. Skipping.")
        return portfolio

    # ── Shares ──────────────────────────────────────────────
    try:
        shares = int(input("  Number of shares             : ").strip())
        if shares <= 0:
            raise ValueError
    except ValueError:
        print("  ⚠  Shares must be a positive integer. Skipping.")
        return portfolio

    # ── Purchase price ───────────────────────────────────────
    try:
        buy_price = float(input("  Purchase price per share ($) : ").strip())
        if buy_price <= 0:
            raise ValueError
    except ValueError:
        print("  ⚠  Purchase price must be a positive number. Skipping.")
        return portfolio

    # ── Save ─────────────────────────────────────────────────
    if symbol in portfolio:
        # Average down / up if the symbol already exists
        existing = portfolio[symbol]
        total_shares = existing["shares"] + shares
        avg_price = (
            (existing["shares"] * existing["purchase_price"]) + (shares * buy_price)
        ) / total_shares
        portfolio[symbol]["shares"] = total_shares
        portfolio[symbol]["purchase_price"] = round(avg_price, 4)
        print(f"  ✅ Updated {symbol}: {total_shares} shares @ avg ${avg_price:.2f}")
    else:
        portfolio[symbol] = {
            "shares": shares,
            "purchase_price": buy_price,
        }
        print(f"  ✅ Added {symbol}: {shares} shares @ ${buy_price:.2f}")

    return portfolio


# ── Remove a stock holding ───────────────────────────────────
def remove_stock(portfolio: dict) -> dict:
    """Delete a holding from the portfolio by ticker symbol."""

    if not portfolio:
        print("\n  ⚠  Portfolio is empty.")
        return portfolio

    symbol = input("\n  Enter stock symbol to remove : ").strip().upper()

    if symbol in portfolio:
        del portfolio[symbol]
        print(f"  ✅ '{symbol}' removed from portfolio.")
    else:
        print(f"  ⚠  '{symbol}' not found in portfolio.")

    return portfolio


# ── Calculate per-stock and portfolio-wide statistics ────────
def calculate_stats(portfolio: dict) -> list:
    """
    For each holding compute:
    • Current value  = shares × current market price
    • Cost basis     = shares × purchase price
    • Profit / Loss  = current value − cost basis
    • Return %       = (P/L / cost basis) × 100

    Returns a list of stat dictionaries, sorted by current value (desc).
    """
    stats = []

    for symbol, data in portfolio.items():
        shares     = data["shares"]
        buy_price  = data["purchase_price"]
        mkt_price  = MARKET_PRICES[symbol]

        cost_basis     = shares * buy_price
        current_value  = shares * mkt_price
        profit_loss    = current_value - cost_basis
        return_pct     = (profit_loss / cost_basis) * 100

        stats.append({
            "symbol":        symbol,
            "shares":        shares,
            "buy_price":     buy_price,
            "mkt_price":     mkt_price,
            "cost_basis":    cost_basis,
            "current_value": current_value,
            "profit_loss":   profit_loss,
            "return_pct":    return_pct,
        })

    # Sort by current value, highest first
    stats.sort(key=lambda x: x["current_value"], reverse=True)
    return stats


# ── Display portfolio report ─────────────────────────────────
def display_portfolio(portfolio: dict):
    """Print a full formatted portfolio report with P/L indicators."""

    if not portfolio:
        print("\n  ⚠  Portfolio is empty. Add stocks first.")
        return

    stats = calculate_stats(portfolio)

    # ── Totals ───────────────────────────────────────────────
    total_cost    = sum(s["cost_basis"]    for s in stats)
    total_value   = sum(s["current_value"] for s in stats)
    total_pl      = total_value - total_cost
    total_ret_pct = (total_pl / total_cost) * 100 if total_cost else 0

    print("\n" + "=" * 70)
    print("                    📊  PORTFOLIO REPORT")
    print("=" * 70)
    print(f"  {'Symbol':<7} {'Shares':>6} {'Buy $':>8} {'Now $':>8} "
          f"{'Cost':>11} {'Value':>11} {'P/L':>10} {'%':>7}")
    print("  " + "-" * 66)

    for s in stats:
        # Show ▲ for profit, ▼ for loss
        arrow = "▲" if s["profit_loss"] >= 0 else "▼"
        pl_str = f"{arrow} {abs(s['profit_loss']):>8.2f}"
        ret_str = f"{s['return_pct']:>+6.1f}%"

        print(
            f"  {s['symbol']:<7} {s['shares']:>6} "
            f"${s['buy_price']:>7.2f} ${s['mkt_price']:>7.2f} "
            f"${s['cost_basis']:>10.2f} ${s['current_value']:>10.2f} "
            f"  {pl_str} {ret_str}"
        )

    # ── Summary row ──────────────────────────────────────────
    arrow = "▲" if total_pl >= 0 else "▼"
    print("  " + "=" * 66)
    print(f"  {'TOTAL':<7} {'':<6} {'':<9} {'':<9} "
          f"${total_cost:>10.2f} ${total_value:>10.2f} "
          f"  {arrow} {abs(total_pl):>8.2f} {total_ret_pct:>+6.1f}%")
    print("=" * 70)

    # ── Highlights ───────────────────────────────────────────
    best  = max(stats, key=lambda x: x["return_pct"])
    worst = min(stats, key=lambda x: x["return_pct"])

    print(f"\n  🏆 Best Performer  : {best['symbol']}  "
          f"({best['return_pct']:+.1f}%)")
    print(f"  📉 Worst Performer : {worst['symbol']}  "
          f"({worst['return_pct']:+.1f}%)")
    print()


# ── Export portfolio to CSV ──────────────────────────────────
def export_to_csv(portfolio: dict):
    """Save the portfolio report as a timestamped CSV file."""

    if not portfolio:
        print("\n  ⚠  Portfolio is empty. Nothing to export.")
        return

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename  = f"portfolio_{timestamp}.csv"

    stats = calculate_stats(portfolio)

    with open(filename, "w", newline="") as csvfile:
        fieldnames = [
            "Symbol", "Shares", "Purchase Price",
            "Market Price", "Cost Basis",
            "Current Value", "Profit/Loss", "Return %"
        ]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        for s in stats:
            writer.writerow({
                "Symbol":         s["symbol"],
                "Shares":         s["shares"],
                "Purchase Price": f"{s['buy_price']:.2f}",
                "Market Price":   f"{s['mkt_price']:.2f}",
                "Cost Basis":     f"{s['cost_basis']:.2f}",
                "Current Value":  f"{s['current_value']:.2f}",
                "Profit/Loss":    f"{s['profit_loss']:.2f}",
                "Return %":       f"{s['return_pct']:.2f}",
            })

    print(f"\n  ✅ Portfolio exported to: {filename}")


# ── Main menu ────────────────────────────────────────────────
def main():
    """Entry point — runs the interactive menu loop."""

    # Seed the portfolio with sample data
    portfolio = {
        "AAPL":  {"shares": 10, "purchase_price": 155.00},
        "TSLA":  {"shares":  5, "purchase_price": 220.00},
        "MSFT":  {"shares":  8, "purchase_price": 380.00},
        "NVDA":  {"shares":  3, "purchase_price": 610.00},
    }

    while True:
        clear_screen()
        print_banner()
        print("\n  1.  View Portfolio Report")
        print("  2.  Add / Update a Stock")
        print("  3.  Remove a Stock")
        print("  4.  Show Available Stocks")
        print("  5.  Export Portfolio to CSV")
        print("  6.  Exit")
        print()

        choice = input("  Select an option (1-6) : ").strip()

        if choice == "1":
            display_portfolio(portfolio)
            input("  Press ENTER to continue...")

        elif choice == "2":
            portfolio = add_stock(portfolio)
            input("\n  Press ENTER to continue...")

        elif choice == "3":
            portfolio = remove_stock(portfolio)
            input("\n  Press ENTER to continue...")

        elif choice == "4":
            show_available_stocks()
            input("\n  Press ENTER to continue...")

        elif choice == "5":
            export_to_csv(portfolio)
            input("\n  Press ENTER to continue...")

        elif choice == "6":
            print("\n  👋 Goodbye! Happy investing!")
            print()
            break

        else:
            print("\n  ⚠  Invalid option. Please enter a number 1–6.")
            input("  Press ENTER to continue...")


# ── Run ──────────────────────────────────────────────────────
if __name__ == "__main__":
    main()
