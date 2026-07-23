# file = open("notes.txt",'w')
# file.write("TCS bought at 3000")
# file.close()
# file = open("notes.txt",'a')
# file.write("\nJust kidding, bought at 20")
# file.close()
# file = open("notes.txt",'r')
# print(file.read())

# with open("notes1.txt",'w') as file:
#     file.write("HEYYY Its Ya boy\nAPPLE")
# with open("notes1.txt",'r') as file:
#        x = file.readline()
#        y = file.readline()

# print(x,end="")
# print(y,end="")




# import csv 
# with open("stocks.csv",'r') as file:
#     data = csv.reader(file)

#     for row in data:
#         print(row)


# import csv 
# with open("stocks.csv",'r') as file:
#     data = csv.DictReader(file,delimiter=',')
#     for row in data:
#         print(row)

# with open("stocks2.csv",'w') as file:
#     writer = csv.writer(file,delimiter=',')
#     data = (["stock","price"],["TCS","2500"],["INFOSYS","2300"],["ITC","2323"])
#     writer.writerows(data)

# with open("stocks3.csv",'w',newline='') as file:
#     data = ({"stock":"TCS","buy price":"2500"},{"stock":"INFOSYS","buy price":"2300"},{"stock":"ITC","buy price":"2323"})
#     writer = csv.DictWriter(file,fieldnames=["stock","buy price"])
#     writer.writeheader()
#     writer.writerows(data)

# with open ("stocks3.csv",'r') as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         print(row)


# import json
# data = {
#     "company":"TCS",
#     "price":3500,
# }
# with open("stock.json", 'w') as file:
#     json.dump(data,file)

# import json
# with open('stock.json','r') as file:
#     data = json.load(file)
# print(type(data))
# print(data)    

# import csv
# with open('students.csv','r') as file:
#     data = csv.DictReader(file)
#     for row in data:
#         if(row["marks"] >= "75"):
#             print(row)

# import csv
# data = [
#     {"name":"Alice","salary":50000},
#     {"name":"Bob","salary":70000},
#     {"name":"Charlie","salary":60000}
# ]
# with open('employees.csv','w') as file:
#     writer = csv.DictWriter(file,fieldnames=["name","salary"])
#     writer.writeheader()
#     writer.writerows(data)

# with open('employees.csv','r') as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         print (row)


import json
data = {
    "cash": 100000,
    "holdings": {
        "TCS": 10,
        "INFY": 5
    }
}

with open('stock4.json','w') as file:
    json.dump(data,file)
with open('stock4.json','r') as file:
    reader = json.load(file)
print("cash = ", reader["cash"])
print("Tcs share = ", reader['holdings']['TCS'])