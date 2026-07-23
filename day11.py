# add = lambda a,b: a+b
# print(add(2,3))

# numbers = [1,2,3,4,5]
# result = list(map(lambda x: x*x,numbers))
# print(result)

# prices = [120, 250, 400, 800]
# new_prices = list(map(lambda x:x*1.18,prices))
# print(new_prices)

# stocks = {
#     "TCS": 3500,
#     "INFY": 1500,
#     "ITC": 450,
#     "MRF": 145000,
#     "HDFC": 1800
# }
# try:
#     expensive = list(filter(lambda x: x > 2000, stocks.keys()))
#     print(expensive)
# except TypeError:
#     print("bitch")    4


import functools
numbers = [1,2,3,4,5,6,7,8,9,10]
largest = functools.reduce(lambda x,y:x if x>y else y,numbers)
print(largest)
profits = [1200, -500, 700, 3000, -200]
profit = functools.reduce(lambda x,y:x+y, profits)
print(profit)
print(sum(profits))