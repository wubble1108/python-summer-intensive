# # import random
# # a = random.randint(1,100)
# # print(a)

# import random
# stocks = ["TCS", "INFY", "ITC"]
# random.shuffle(stocks)
# print(stocks)

# import random
# stocks = ["TCS","INFY","ITC","HDFC"]
# print("TOdays recommended stock: ", random.choice(stocks))

# import random
# stocks = {"TCS":3500,"INFY":3500,"ITC":2000,"HDFC":5000}
# for stock in stocks:
#     change = random.uniform(-5,5)
#     change = round(change,2)
#     stocks[stock] *= (1+change/100)
#     print(f"{stock} moved by {change}%")
#     print("New price = ", stocks[stock], "\n")  

# # print(stocks)    



# import datetime
# now = datetime.datetime.now()
# print(now.year)
# print(now.date())
# print(now.day)
# print(now.month)    


# import datetime
# print("market update:", datetime.datetime.now())

# import datetime
# print("today is ", datetime.date.today())

# import statistics
# returns = [10,20,30,40]
# tick = [1,2,3,4]
# print(statistics.mean(returns))
# print(statistics.median(returns))
# print(statistics.mode(returns))
# print(statistics.stdev(returns))
# print(statistics.linear_regression(tick,returns))
if __name__ == "__main__":
    print("WORLD")