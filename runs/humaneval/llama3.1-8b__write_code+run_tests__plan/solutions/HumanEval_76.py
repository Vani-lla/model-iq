import math

def is_simple_power(x, n):
    if n == 0 or n == 1:
        return x == 1
    power = math.log(x, n)
    return power == int(power) and power > 0