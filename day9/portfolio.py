# def profit(buy,current):
#     return current-buy

# print("HELLO")

# portfolio.py

# def profit():
#     print("Portfolio profit")



def is_suspicious(transaction):
    for amount in transaction:
        print("Transaction:" ,amount)
        if amount < 10000:
            print("Risk: Low")
            print("Suspicious: False")
        elif 10000 < amount < 50000:
            print("Risk: Medium")
            print("Suspicious: False")
        elif amount > 50000:
            print("Risk: High")
            print("Suspicious: True")