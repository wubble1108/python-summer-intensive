portfolio = {
    "TCS": 10,
    "INFY": 5,
    "RELIANCE": 8
}

prices = {
    "TCS": 2400,
    "INFY": 1500,
    "RELIANCE": 1400
}

total_value = 0

for stock in portfolio:
    quantity = portfolio[stock]
    price = prices[stock]

    value = quantity * price

    print(stock, "=", value)

    total_value += value

print("\nTotal Portfolio Value =", total_value)