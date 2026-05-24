# portfolio1 = {"INFY","RELIANCE"}
# portfolio2 = {"INFY","HDFC","TCS"}

# # print(portfolio1 ^ portfolio2)

# portfolio1.remove("TCS")
# print(portfolio1)    


# portfolio1 = {"TCS","INFY","RELIANCE","HDFC","ITC"}
# portfolio2 = {"TCS","SBIN","ITC","WIPRO","INFY"}

# print("Common Holding = ", list(portfolio1 & portfolio2))
# print("Total unique holdings across both portfolios = ", list(portfolio1 | portfolio2))
# print("Stocks only investor 1 has = ", list(portfolio1 - portfolio2))
# print("Stocks only investor 2 has = ", list(portfolio2 - portfolio1))
# print("Stocks owned by exactly one investor (not common) = ", list(portfolio1 ^ portfolio2))


# trades = [
# "TCS","INFY","TCS","RELIANCE",
# "INFY","TCS","HDFC","SBIN",
# "HDFC","ITC","ITC"
# ]

# print("Total trades = ", len(trades))
# print("Total Unique trades = ", len(set(trades)))
# print("Unique trades = ", set(trades))
# duplicate_list = set()
# seen = set()
# for stock in trades:
#     if stock in seen:
#         duplicate_list.add(stock)
#     else:
#         seen.add(stock)
# print("Duplicate Trades = ", duplicate_list)    
# 
#     