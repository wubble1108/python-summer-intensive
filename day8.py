# def greet():
#     print("Hello World!")
# greet()    

# def profit(buy,current):
#     print(buy - current)

# profit(1500,1800)    

# def portfolio_stats(buy,current):
#     profit = current - buy
#     return_rate = profit/buy*100
#     return profit,return_rate

# print(type(portfolio_stats(30,20)))

# def greet(name = "My friend"):
#     print("Hello", name)
#     return 

# greet("Hrushikesh")
# greet()
# greet(("Sid", "Meow","Cow"))

# def total_profit(*profits):

#     total = 0

#     for x in profits:
#         total += x

#     return total

# print(total_profit(20,30,40))

# def stock_info(**data):

#     print(data)

# stock_info(
#     company="TCS",
#     buy=3500,
#     current=3800
# )

# def test(**x):

#     print(type(x))
#     print(x)

# test(a=10,b=20,c=30)

# def stats(*stock,**info):
#     print(stock)
#     print(info)
#     return
# stats('TCS','Infosys','ITC',Owner = "Hrushikesh", Capital = "1B$")

# def greet():
#     print("Hello")
#     return
 
# x = greet
# def greet():
#     print("NO")
# x()
# print(type(x))
# greet()

# def get_profit(buy,current):
#     return current - buy
# def get_return_percent(buy,current):
#     return (current-buy)/buy*100
# def stock_summary(company,buy,current):
#     print(f"""{company}
# Profit = {get_profit(buy,current)}
# Profit Percent = {get_return_percent(buy,current)} """)
#     return
    
# stocks = (
#     ("TCS",3500,3800),
#     ("INFY",1500,1400),
#     ("RELIANCE",2000,2400)
# )

# for company,buy,current in stocks:
#     stock_summary(company,buy,current)



# def buy_detail(stocks):
#     buy_total = 0
#     for stock,buy,current in stocks:
#         buy_total += buy
#     return buy_total

# def current_detail(stocks):
#     current_total = 0
#     for stock,buy,current in stocks:
#         current_total += current
#     return current_total  

# def profit_function(total_buy,total_current):
#     return total_current - total_buy  

# def portfolio_summary(stocks):
#     buy = buy_detail(stocks)
#     print("Total Investment = ", buy)
#     print("Current Value = ", current_detail(stocks))
#     profit = profit_function(buy_detail(stocks),current_detail(stocks))
#     print("Profit = ", profit)
#     print("Return % = ", profit/buy*100 )
    
# stocks = (
#     ("TCS",3500,3800),
#     ("INFY",1500,1400),
#     ("RELIANCE",2000,2400),
#     ("HDFC",1800,1750)
# )
# (portfolio_summary(stocks))




# def find_stock(stocks, company):

#     for stock in stocks:
#         if company == stock[0]:
#             return stock[1], stock[2]
            
#     return -1


# def profit_of_stock(stocks,company):
#     result = find_stock(stocks,company)
#     if result != -1:
#         cp,sp = result
#         return sp - cp

# def best_stock(stocks):
#     profit_dictionary = {}
#     for stock in stocks:
#         profit_dictionary[stock[0]] = profit_of_stock(stocks,stock[0])
#     highest_profit = -9999999
#     highest_profit_company = ""
#     for stock in profit_dictionary:
#         if highest_profit < profit_dictionary[stock]:
#             highest_profit = profit_dictionary[stock]
#             highest_profit_company = stock
#     return(highest_profit_company)


# stocks = (
#     ("TCS",3500,3800),
#     ("INFY",1500,1400),
#     ("RELIANCE",2000,2400),
#     ("HDFC",1800,1750)
# )
# company = input("Enter the company u want to find: ")
# found = find_stock(stocks,company.upper())
# if found != -1:
#     print("Buy and Sell: ", found)
#     print("Its profit: ", profit_of_stock(stocks,company.upper())) 
# else: 
#     print("Company Not Found")
 
# print("The best stock is ", best_stock(stocks))