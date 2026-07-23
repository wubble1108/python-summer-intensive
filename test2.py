
def romanToInt(s: str):
    roman_to_int = {"I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}
    roman = []
    number = 0
    number_next = 1
    sum = 0
    for i in range(len(s)):
        roman.append(s[i])
    print(roman)
    print("Range = ", len(s) - 1)   
    while number in range(len(s)):  

        if number_next >= len(s):
            break
 
        elif (roman[number] == 'I' and ((roman[number_next] == 'V') or (roman[number_next] == 'X')) or (roman[number] == 'X' and ((roman[number_next] == 'L' ) or (roman[number_next] == 'C'))) or (roman[number] == 'C' and ((roman[number_next] == 'D') or (roman[number_next] == 'M')))):
            sum += roman_to_int[roman[number_next]] - roman_to_int[roman[number]]
            print("Ran the if statement.Sum = ", sum, "Number = ", number, "Number_next = ", number_next)
            number += 2
            number_next += 2   

        else:
            sum += roman_to_int[roman[number]]
            print("Ran the else statement.Sum = ", sum, "Number = ", number, "Number_next = ", number_next)
            number += 1
            number_next += 1   
    if number_next ==  len(s):
        sum += roman_to_int[roman[number]]
        print("Ran the special statement.Sum = ", sum)
    print(sum)         
# romanToInt()  

#TWO SUM
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        diff = {}
        for i in range(0,len(nums)):
            if nums[i] in diff:
                return [diff[nums[i]],i]
            else:
                diff[target-nums[i]] = i

def mySqrt( x: int) -> int:
        low = 0
        high = x
        mid = (low + high)/2
        print(low,mid,high)
        error = 0.001
        while round(mid*mid,5) != x:
            if mid*mid > x:
                high = mid - 1
                mid = (low + high)/2
                print(low,mid,high,"ran 1st")
            else:
                low = mid + 1
                mid = (low + high)/2    
                print(low,mid,high,"ran 2nd")
        if int(mid + error) == int(mid) + 1:
            mid = mid + 1        
        return int(mid)
# print(mySqrt(2147395599))


