# prices = (1200,3500,800,2200,4500)
# total_investment = 0
# maximum_price = prices[0]
# minimun_price = prices[0]

# for price in prices:
#     total_investment += price
#     if price > maximum_price:
#         maximum_price = price
#     elif price < minimun_price:
#         minimun_price = price

# average_price = total_investment/len(prices)

# print(f"Total investment = {total_investment}")
# print(f"Maximum Price = {maximum_price}")
# print(f"Minimum Price = {minimun_price}")
# print(f"Average Price = {average_price}")                                                

# stock = ("RELIANCE", 1450, 1620)
# name , buy_price, current_price = stock
# profit = current_price - buy_price
# print(f'''Stock = {name}
# Buy Price = {buy_price}
# Current Price = {current_price}
# Profit = {profit} ''')

# stocks = (
#     ("TCS",3500,3800),
#     ("INFY",1500,1400),
#     ("RELIANCE",2000,2400)
# )
# names = []
# buy_price = []
# current_price = []
# total_profit = 0

# for name,buy,current in stocks:
#     names.append(name)
#     buy_price.append(buy)
#     current_price.append(current)

# for i in range(3):
#     print(f"{names[i]}-->{current_price[i]-buy_price[i]}")
#     total_profit += current_price[i] - buy_price[i]
# print("Total profit = ", total_profit)



stocks = (
    ("HDFCBANK", 1650, 1780),
    ("TATAMOTORS", 720, 680),
    ("ADANIPORTS", 980, 1120),
    ("ITC", 430, 410),
    ("SBIN", 790, 860),
    ("ZOMATO", 250, 235)
)
companies = []
buy_prices = []
current_prices = []
total_portfolio_profit = []
number_of_profitable_stocks = 0
company_with_maximum_profit = ''
company_with_maximum_loss = ''

for company, buy, current in stocks:
    companies.append(company)
    buy_prices.append(buy)
    current_prices.append(current)

for i in range(len(buy_prices)):
    total_portfolio_profit.append(current_prices[i] - buy_prices[i])
    if current_prices[i] > buy_prices[i]:
        number_of_profitable_stocks += 1
    
max_index = 0; min_index = 0
maximum = total_portfolio_profit[0]; minimum = total_portfolio_profit[0]
for i in range(len(buy_prices)):
    if total_portfolio_profit[i] > maximum:
        max_index = i
    elif total_portfolio_profit[i] < minimum:
        min_index = i  
    print(f"""{companies[i]}-->{current_prices[i]-buy_prices[i]} """)

print(f'''Total Profit = {sum(total_portfolio_profit)}
Profitable Stocks = {number_of_profitable_stocks}''')

if current_prices[max_index] - buy_prices[max_index] > 0:
    print("Highest Profit Company = ", {companies[max_index]})
else:
    print("No Profitable Company")

if current_prices[min_index] - buy_prices[min_index] < 0:
    print("Highest Loss Company = ", {companies[min_index]})
else:
    print("No loss making companies")


