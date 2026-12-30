# Stock Portfolio Tracker

print("=" * 40)
print("       STOCK PORTFOLIO TRACKER")
print("=" * 40)

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 190,
    "MSFT": 420
}

portfolio = {}
total_investment = 0

print("\nAvailable Stocks:")

for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

print("\nEnter your stock investments.")

while True:

    stock_name = input("\nEnter stock name (or 'done' to finish): ").upper().strip()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not available!")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            continue

        portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

    except ValueError:
        print("Please enter a valid whole number!")

# Calculate investment
print("\n" + "=" * 40)
print("       PORTFOLIO SUMMARY")
print("=" * 40)

for stock, quantity in portfolio.items():

    price = stock_prices[stock]
    investment = price * quantity

    total_investment += investment

    print(f"{stock}: {quantity} shares x ${price} = ${investment}")

print("-" * 40)
print(f"Total Investment: ${total_investment}")

# Save results
with open("portfolio.txt", "w") as file:

    file.write("STOCK PORTFOLIO SUMMARY\n")

    for stock, quantity in portfolio.items():
        investment = stock_prices[stock] * quantity
        file.write(f"{stock}: {quantity} shares = ${investment}\n")

    file.write(f"\nTotal Investment: ${total_investment}")

print("\nPortfolio saved successfully in portfolio.txt")
print("=" * 40)