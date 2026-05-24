no_of_stock = int(input("Enter the number of stocks: "))
portfolio = {}

for number in range(no_of_stock):
    company = input("Enter the company name: ")
    buy = float(input("Enter the buy price: "))
    current = float(input("Enter the current price: "))
    data = {"buy":buy, "current":current}
    portfolio[company] = data

total_invested_amount = 0
current_portfolio_value = 0


for company ,data in portfolio.items():
    total_invested_amount += data["buy"]
    current_portfolio_value += data["current"]

gross_transaction = current_portfolio_value - total_invested_amount
gross_percent = gross_transaction*100/total_invested_amount

print("Portfolio Summary: ")
print("Total Invested Amount = ", total_invested_amount)
print("Current Portfolio Value = ", current_portfolio_value)
print("Profit = ", gross_transaction) if total_invested_amount <= current_portfolio_value else print("Loss = ", -gross_transaction)  
print("Return % = ", gross_percent)