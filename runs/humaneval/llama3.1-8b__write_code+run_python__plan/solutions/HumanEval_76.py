import math

def is_simple_power(x, n):
    if n == 0 or n == 1:
        return x == 1
    elif n < 0:
        return False
    else:
        while x > 1:
            if x % n != 0:
                return False
            x = x // n
        return x == 1
