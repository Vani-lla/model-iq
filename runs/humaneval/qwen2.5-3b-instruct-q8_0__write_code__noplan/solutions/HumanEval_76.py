def is_simple_power(x, n):
    if x == 1:
        return n == 1
    while x % n == 0:
        x //= n
    return x == 1