# main.py

# def profit():
#     print("Main profit")

# from portfolio import profit

# profit()

# import portfolio
# transactions = [700000]
# portfolio.is_suspicious(transactions)

# try:
#     shares = int(input("Enter number of shares:"))
#     print(shares)
# except:
#     print("Please enter Integer shares")    

# try:
#     x = int("abc")

# except ValueError:
#     print("Division error")

# print("Done")

# try:
#     x = 10 / 0

# except ZeroDivisionError:
#     print("Error")

# finally:
#     print("Cleanup")

# print("Done")
# try:
#     age = int(input("Enter age: "))
#     assert age > 0
#     assert age < 120
#     print(age)
# except AssertionError:
#     print("Age is always positive")
# except ValueError:
#     print("Age maybe an positive integer")

class NegativePriceError(Exception):
    pass
try:
    buy = float(input("Enter buy price: "))
    if buy < 0:
        raise NegativePriceError("Cant vuy negative shares")
except NegativePriceError as e:
    print(e)

