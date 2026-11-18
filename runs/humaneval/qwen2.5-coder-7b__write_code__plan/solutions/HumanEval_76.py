def is_simple_power(x, n):
    if x == 1:
        return True
    if n == 1 and x != 1:
        return False
    k = 0
    while n**k <= x:
        if n**k == x:
            return True
        k += 1
    return False