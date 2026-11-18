def sum_squares(lst):
    squared_and_ceil = [(int(i) + (1 if i % 1 != 0 else 0))**2 for i in lst]
    return sum(squared_and_ceil)