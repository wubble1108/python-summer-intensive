# stock = ["apple", 'Tesla', 'Amazon', 'meta']
# print(stock)
# stock.append("ITC")
# print(stock)
# stock.insert(2 , "INFOSYS")
# print(stock)
# stock.remove('meta')
# print(stock)
# stock.pop()
# print(stock)

# prices = [120,100,200,400]
# for price in prices:
#     print(price)

# portfolio = [1200, 3500, 800, 2200, 4500]
# sum = 0
# max = portfolio[0]
# min = portfolio[0]

# for price in portfolio:
#     sum += price
#     if price > max:
#         max = price
#     elif price < min:
#         min = price    
    
# print(f"Total investment of {sum} rupees")
# print(f"Maximum investment of {max} rupees")
# print(f"Minimum of {min} rupees")


# buy_prices = [100, 250, 400, 150]
# current_prices = [120, 200, 450, 180]

# i = 0
# Total_Profit = 0
# Number_of_Profitable_Stocks = 0
# Number_of_loss_stocks = 0
# Highest_profit = 0
# Highest_loss = 0
# while i < len(buy_prices):
#     Total_Profit += current_prices[i] - buy_prices[i]
#     if current_prices[i] > buy_prices[i]:
#         Number_of_Profitable_Stocks += 1
#         if current_prices[i] - buy_prices[i] > Highest_profit:
#             Highest_profit = current_prices[i] - buy_prices[i]

#     elif buy_prices[i] > current_prices[i]:
#         Number_of_loss_stocks += 1
#         if buy_prices[i] - current_prices[i] > Highest_loss:
#             Highest_loss = buy_prices[i] - current_prices[i]
#     i += 1

# print(f'''Total profit = {Total_Profit},
# Number of profitable Stocks = {Number_of_Profitable_Stocks} 
# Number of loss-making Stocks = {Number_of_loss_stocks}
# Highest profit from a single stock = {Highest_profit}
# Highest loss from a single stock = {Highest_loss}''')
    
    


portfolio = [1200,3500,800,2200]
portfolio.append(5000)
portfolio.insert(2,1500)
portfolio.remove(800)
print(portfolio)
print(portfolio[::-1])
if 2200 in portfolio:
    print("yessir")