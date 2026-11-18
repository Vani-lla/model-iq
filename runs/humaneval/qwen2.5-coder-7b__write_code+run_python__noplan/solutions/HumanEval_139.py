import math

def special_factorial(n):
    if n <= 0:
        raise ValueError('Input must be a positive integer')
    result = 1
    for i in range(1, n + 1):
        result *= math.factorial(i)
    return result
