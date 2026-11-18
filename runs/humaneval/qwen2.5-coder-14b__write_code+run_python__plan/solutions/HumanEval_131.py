def digits(n):
    n_str = str(n)
    product = 1
    has_odd_digit = False
    for char in n_str:
        digit = int(char)
        if digit % 2 != 0:
            product *= digit
            has_odd_digit = True
    if not has_odd_digit:
        return 0
    return product