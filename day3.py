# name = (input("Enter your name: "))
# print(name)
# print(len(name))
# print(name[-7])

# string = input("Enter a string: ")
# print("First character = ", string[0])
# print("Last character = ",string[-1])
# if len(string) % 2 == 0:
#     print("Middle characters = ", string[(len(string) - 1) // 2 ],string[(len(string) -1 ) // 2 + 1])
# else:
#     print("Middle character = ", string[(len(string) - 1) // 2])

# name = input("Enter a string: ")
# vowel = 0
# consonant = 0
# for ch in name:
#     if ch in "aeiou":
#         vowel = vowel + 1
#     elif ch in "bcdfghjklmnpqrstvwxyz":
#         consonant = consonant + 1
#     else:
#         continue

# print("vowels = ", vowel)
# print("Consonant = ", consonant)  
#   

# word = "FinancialMarkets"
# print(word[:9])
# print(word[9:])
# print(word[::2])
# print(word[::-1])
# print(word[-5:])
# print(word[:4])



# name = "Hrushikesh Tayade"
# print(len(name))
# print(name.upper())
# print(name)
# print(name.lower())
# print(name)
# print(name.replace("Tayade", "Hrushi"))
# print(name)
# print(name.count("a"))
# print(name.find("Tayade"))
# print(name.find("Tayd"))
# print(name.split())
# print(name)


# string = input("Enter a string: ")
# upper_case = 0
# lowe_case = 0
# digits = 0

# for ch in string:
#     if ch.isupper():
#         upper_case = upper_case + 1
#     elif ch.islower():
#         lowe_case = lowe_case + 1
#     elif ch.isdigit():
#         digits = digits + 1
#     else: continue

# print("Upper case = ", upper_case)
# print("Lower case = ", lowe_case)
# print("Digits = ", digits)


# string = input("Enter a string: ")
# uppercase = 0
# lowercase = 0
# digits = 0
# special_character = 0
# for ch in string:
#     if ord(ch) in range(ord('A'),ord('Z')+1):
#         uppercase = uppercase + 1
#     elif ord(ch) in range(ord('a'),ord('z')+1):
#         lowercase = lowercase + 1
#     elif ord(ch) in range(ord('0'),ord('9')+1):
#         digits = digits + 1
#     else: special_character = special_character + 1

# print("Upper case = ", uppercase)
# print("lower case = ", lowercase)
# print("digits = ", digits)
# print("Special Character = ", special_character)
    


# string = "I love python SAMA"
# list = string.spl
# it()
# rev_list = list[::-1]
# for words in rev_list:
#     print(words)


# word = input("Enter word: ")
# count = 0
# for letter in word:
    
#     for ch in word:
#         if ch == letter:
#             count = count + 1
    
#     print(letter, " = ", count)
#     count = 0        



# string = input("Enter a string: ")
# rev_string = string[::-1]
# palindrome = True
# for i in range(0,len(string)):
#     if string[i] != rev_string[i]:
#         palindrome = False
# if palindrome:
#     print("Yes a palindrome!!")
# else:
#     print("not a palindrome :(")        



# string = input("Enter a transaction string: ")
# buys = 0
# sells = 0

# for ch in string:
#     if ch == 'B' or ch == 'b':
#         buys = buys + 1
#     elif ch == 'S' or ch == 's':
#         sells = sells + 1
#     else: continue

# print("BUYS = ", buys)
# print("SELLS = ", sells) 
# if buys > sells:
#     print("Net buyer")
# elif sells > buys:
#     print("Net seller")
# else:
#     print("Balanced")

# name = "YOLLO"
# print(name)
# name = "Not yollo"

# print(name)
import datetime
now = datetime.datetime.now()
print(now)