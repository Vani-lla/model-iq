def digits(n):
    if n == 0:
        return 0
    odd_product = 1
    while n > 0:
        digit = n % 10
        if digit % 2 != 0:
            odd_product *= digit
        n //= 10
    return 0 if odd_product == 1 else odd_product