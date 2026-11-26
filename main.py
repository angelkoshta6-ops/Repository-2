# Stock prices are sample hardcoded values, not live market prices.
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}
total_investment = 0

print("=== STOCK PORTFOLIO TRACKER ===")
print("Available stocks:", ", ".join(stock_prices))

while True:
    stock = input("\nEnter stock symbol (or DONE to finish): ").upper().strip()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not found. Please choose from the available stocks.")
        continue

    try:
        quantity = int(input("Enter quantity: "))
        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue
    except ValueError:
        print("Please enter a whole number for quantity.")
        continue

    portfolio[stock] = portfolio.get(stock, 0) + quantity

print("\n=== YOUR PORTFOLIO ===")
for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    total_investment += value
    print(f"{stock}: {quantity} shares x ${stock_prices[stock]} = ${value:.2f}")

print(f"\nTotal investment value: ${total_investment:.2f}")

save = input("Save result to portfolio.txt? (yes/no): ").lower().strip()
if save == "yes":
    with open("portfolio.txt", "w", encoding="utf-8") as file:
        file.write("STOCK PORTFOLIO TRACKER\n")
        for stock, quantity in portfolio.items():
            value = stock_prices[stock] * quantity
            file.write(f"{stock}: {quantity} shares = ${value:.2f}\n")
        file.write(f"Total investment value: ${total_investment:.2f}\n")
    print("Portfolio saved to portfolio.txt")
