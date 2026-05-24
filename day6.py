# portfolio = {"TCS":3500,"INFY":1500,"RELIANCE":2000}
# print(portfolio)
# print(portfolio["TCS"])
# portfolio["HDFC"] = 1800
# print(portfolio)
# portfolio["INFY"] = 2300
# print(portfolio)
# del portfolio["TCS"]
# print(portfolio)

# portfolio = {
#     "TCS":3500,
#     "INFY":1500,
#     "RELIANCE":2000
# }

# for stock,price in portfolio.items():
#     print(stock, price)

# portfolio = {
#     "TCS":3500,
#     "INFY":1500,
#     "RELIANCE":2000
# }

# print(portfolio.keys())

# print(portfolio.values())

# print(portfolio.items())


# portfolio = {

#     "TCS":{"buy":3500,"current":3800},
#     "INFY":{"buy":1500,"current":1400},
#     "RELIANCE":{"buy":2000,"current":2400},
#     "HDFC":{"buy":1800,"current":1750}

# }
# total_profit = 0
# highest_profit_company = ''
# highest_profit = -999999999999
# for company, data in portfolio.items():
#     print(f"{company}-->{data["current"]-data["buy"]}")
#     total_profit += data["current"] - data["buy"]
#     if data["current"] - data["buy"] > highest_profit:
#         highest_profit_company = company
#         highest_profit = data['current'] - data['buy']
# print(f'''Total Profit = {total_profit}
# Most Profitable company = {highest_profit_company}''')        



# portfolio = {
#     "TCS":3500,
#     "INFY":1500,
#     "RELIANCE":2000
# }

# stock = input("Enter stock name: ")
# if portfolio.get(stock):
#     portfolio[stock] = 3500
#     print(portfolio)
# else:
#     print("Not found")
