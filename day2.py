# num = int(input("Enter a number: "))
# sum = 0
# org_num = num
# while num >= 1:
#     sum = sum +num
#     num = num - 1
# print("Sum till ", org_num, " is: ", sum)

# #User controlled loop:
# num = -1
# sum = 0
# while num != 0 :
#     num = float(input("Enter a number (0 to stop operation):"))
#     sum = sum + num
# print("The total is ", sum)    

# for i in range(10,0,-1):
#     print(i)

# for i in range(2,11,2):
#     print(i)

# num = 1
# while num <=10:
#     print(num**2)
#     num = num + 1

# for i in range(1,11,1):
#     print(i**2)

# for i in range (1,11):
#     print("7 x ",i," = ", 7*i)

# num = int(input("Enter a number: "))
# factorial = 1
# while num>0:
#     factorial = factorial*num
#     num = num - 1
# print("the factorial is ", factorial)    

# num = int(input("Enter a number to be reversed: "))
# org_num = num
# rev_num = 0
# while num > 0:
#     rev_num = rev_num*10 + num % 10
#     num = num // 10
# print("Original = ", org_num)
# print("Reversed = ", rev_num)      

# num = int(input("Enter a number:"))
# org_num = num
# rev_num = 0
# while num > 0:
#     rev_num = rev_num*10 + num % 10
#     num = num // 10
# if rev_num == org_num:
#     print("The number is palindrome")
# else: print("The number is not palindrome")
    
# num = int(input("Enter num:"))
# sum_of_cube_of_digits = 0
# org_num = num
# while num > 0:
#     digit = num % 10
#     sum_of_cube_of_digits = sum_of_cube_of_digits + digit**3
#     num = num // 10
# if sum_of_cube_of_digits == org_num:
#     print("The number is armstrong's number")
# else:
#     print("It isn't an armstrong's numeber")    

# num = int(input("Enter num: "))
# prime = True
# for i in range(2,num//2 + 1):
#     if num % i == 0:
#         prime = False
#         break


# if prime:
#     print("The number is prime")
# else:
#     print("It is not prime")

#SIP Simulator

monthly_investment = float(input("Enter your monthly SIP: "))
annual_rate_of_return = float(input("Enter your annual rate of return: "))
years = float(input("Enter the number of years of the SIP: "))

total_invested_value = monthly_investment*years*12
monthly_rate_of_return = annual_rate_of_return/12/100
months = years*12
final_portfolio_value = 0
while months >= 0:
    final_portfolio_value = final_portfolio_value + monthly_investment*((1+monthly_rate_of_return)**(months)) #assuming its the end of month:
    months = months - 1

profit = final_portfolio_value - total_invested_value
print("Total Invested Value = ", total_invested_value)
print("Final Portfolio Value = ", final_portfolio_value)
print("Profit = ", profit)    