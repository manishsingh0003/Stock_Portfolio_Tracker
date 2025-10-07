# Stock Portfolio Tracker

# Hardcoded stock prices (dictionary)
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130,
    "MSFT": 300
}

def stock_portfolio_tracker():
    portfolio = {}
    total_value = 0

    print("📈 Welcome to Stock Portfolio Tracker!")
    print("Available stocks and prices (USD):")
    for stock, price in stock_prices.items():
        print(f"{stock} : ${price}")
    print("\nType 'done' when finished.\n")

    while True:
        stock = input("Enter stock symbol (e.g., AAPL, TSLA): ").upper()

        if stock == "DONE":
            break

        if stock not in stock_prices:
            print("❌ Stock not available. Try again.")
            continue

        try:
            quantity = int(input(f"Enter quantity of {stock}: "))
            if quantity <= 0:
                print("❌ Quantity must be positive.")
                continue
        except ValueError:
            print("❌ Please enter a valid number.")
            continue

        # Add to portfolio
        portfolio[stock] = portfolio.get(stock, 0) + quantity

    # Calculate total value
    print("\n--- Portfolio Summary ---")
    for stock, qty in portfolio.items():
        value = stock_prices[stock] * qty
        total_value += value
        print(f"{stock} | Quantity: {qty} | Value: ${value}")

    print("\n💰 Total Investment Value: $", total_value)

    # Optional: Save result in file
    save_choice = input("\nDo you want to save the result in a file? (yes/no): ").lower()
    if save_choice == "yes":
        with open("portfolio_summary.txt", "w") as f:
            f.write("--- Portfolio Summary ---\n")
            for stock, qty in portfolio.items():
                f.write(f"{stock} | Quantity: {qty} | Value: ${stock_prices[stock] * qty}\n")
            f.write(f"\nTotal Investment Value: ${total_value}\n")
        print("📂 Portfolio saved in 'portfolio_summary.txt'.")

# Run program
if __name__ == "__main__":
    stock_portfolio_tracker()
