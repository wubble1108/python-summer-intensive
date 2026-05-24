def fibonacci(n):
    if n > 2:
        return fibonacci(n-1)+fibonacci(n-2)
    else:
        return 1

print(fibonacci(10))    

def is_prime(n):
    is_prime = True
    if n == 1:
        is_prime =  False
        return is_prime 
    for k in range (2,n//2+1):
        if n % k == 0:
            is_prime = False
    return is_prime

print(is_prime(1)) 

def primes_upto(n):
    primes = []
    for k in range(1,n+1):
        if is_prime(k):
            primes.append(k)
    return primes

print(primes_upto(10))  