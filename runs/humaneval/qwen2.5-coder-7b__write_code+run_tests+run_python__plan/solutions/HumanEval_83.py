def starts_one_ends(n):
    if n == 1:
        return 1
    start_with_1 = 10 ** (n - 1)
    end_with_1 = 10 ** (n - 1)
    both_start_and_end_with_1 = 10 ** (n - 2)
    total = start_with_1 + end_with_1 - both_start_and_end_with_1
    return total