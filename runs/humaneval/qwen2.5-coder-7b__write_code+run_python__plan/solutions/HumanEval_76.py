def is_simple_power(x, n):
    if x == 1:
        return True
    if n == 1:
        return x == 1
    import math
    power = math.log(x, n)
    return power.is_integer()