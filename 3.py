# Problem 3: Find the largest prime factor of 600851475143

import math

# Function to check if a number is prime
def isPrime(num):
    if num == 2:
        return True
    
    for factor in range(2, int(math.sqrt(num)) + 1):
        if num % factor == 0:
            return False
    return True

# Finding largest factor of 600851475143
num = 0

for i in range(1, int(math.sqrt(600851475143))):
    if 600851475143 % i == 0:
        if isPrime(i):
            num = i
            
print(num)
