def special_factorial(n):
    import math
    result = math.factorial(n)
    for i in range(n - 1, 0, -1):
        result *= math.factorial(i)
    return result