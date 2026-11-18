def sum_squares(lst):
    result = []
    for i, x in enumerate(lst):
        if i % 3 == 0:
            result.append(x ** 2)
        elif i % 4 == 0:
            result.append(x ** 3)
    return sum(result)