def starts_one_ends(n):
    if n == 1:
        return 1
    count = 18 * (10 ** (n - 2))
    return count