import math

def special_factorial(n):
    if n <= 0:
        raise ValueError('Input must be a positive integer')
    brazilian_fact = 1
    for i in range(1, n + 1):
        brazilian_fact *= math.factorial(i)
    return brazilian_fact
