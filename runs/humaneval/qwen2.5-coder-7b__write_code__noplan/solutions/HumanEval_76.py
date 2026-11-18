def is_simple_power(x, n):
    return n ** int(n ** (1 / n)) == x