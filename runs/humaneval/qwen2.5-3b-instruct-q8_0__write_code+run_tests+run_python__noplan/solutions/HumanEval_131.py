def digits(n):
    odds_product = 1
    has_odd = False
    while n > 0:
        digit = n % 10
        if digit % 2 != 0:
            odds_product *= digit
            has_odd = True
        n //= 10
    return odds_product if has_odd else 0