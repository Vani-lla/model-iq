def double_the_difference(lst):
    if not lst:
        return 0
    total = 0
    for num in lst:
        if isinstance(num, int) and num > 0 and num % 2 != 0:
            total += num ** 2
    return total