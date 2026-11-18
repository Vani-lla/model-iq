def sum_squares(lst):
    import math
    return sum(math.ceil(i) ** 2 for i in lst)