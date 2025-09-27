# ---------- Hardcoded stock prices ----------
stock_prices = {
    "AAPL": 180,   # Apple
    "TSLA": 250,   # Tesla
    "GOOGL": 140,  # Alphabet
    "AMZN": 135,   # Amazon
    "MSFT": 310    # Microsoft
}

# ---------- Main Program ----------
def stock_portfolio_tracker():
    portfolio = {}
    total_value = 0

    print("📊 Welcome to Stock Portfolio Tracker")
    print("Available stocks:", ", ".join(stock_prices.keys()))

    while True:
        stock = input("Enter stock symbol (or 'done' to finish): ").upper()
        if stock == "DONE":
            break
        if stock not in stock_prices:
            print("❌ Stock not found! Try again.")
            continue

        try:
            quantity = int(input(f"Enter quantity of {stock}: "))
        except ValueError:
            print("❌ Invalid number! Try again.")
            continue

        portfolio[stock] = portfolio.get(stock, 0) + quantity
        total_value += stock_prices[stock] * quantity

    # ---------- Display Results ----------
    print("\n=== Portfolio Summary ===")
    for stock, qty in portfolio.items():
        price = stock_prices[stock]
        value = price * qty
        print(f"{stock} - {qty} shares @ ${price} = ${value}")

    print(f"\n💰 Total Investment Value = ${total_value}")

    # ---------- Save to file (optional) ----------
    save_choice = input("Save result to file? (y/n): ").lower()
    if save_choice == "y":
        with open("portfolio.txt", "w") as f:
            f.write("=== Portfolio Summary ===\n")
            for stock, qty in portfolio.items():
                price = stock_prices[stock]
                value = price * qty
                f.write(f"{stock} - {qty} shares @ ${price} = ${value}\n")
            f.write(f"\nTotal Investment Value = ${total_value}")
        print("✅ Portfolio saved to portfolio.txt")


if __name__ == "__main__":
     stock_portfolio_tracker()