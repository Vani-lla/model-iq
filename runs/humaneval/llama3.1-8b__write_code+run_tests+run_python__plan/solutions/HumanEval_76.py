import math

def is_simple_power(x, n):
    if n == 0 or n == 1:
        return x == 1
    if n < 0:
        return False
    while x % n == 0:
        x = x // n
    return x == 1