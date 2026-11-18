def sum_squares(lst):
    if not isinstance(lst, list):
        raise TypeError("Input must be a list")
    total = 0
    for i, num in enumerate(lst):
        if i % 3 == 0:
            total += num ** 2
        elif i % 4 == 0 and i % 3 != 0:
            total += num ** 3
    return total