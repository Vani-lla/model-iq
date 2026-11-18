def starts_one_ends(n):
    if n == 1:
        return 1
    count = 2 * 9**(n-1)
    return count