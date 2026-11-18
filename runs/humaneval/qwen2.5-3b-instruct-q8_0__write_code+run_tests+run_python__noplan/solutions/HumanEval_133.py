def sum_squares(lst):
    squared_lst = [int(round(num)) for num in lst]
    return sum(num ** 2 for num in squared_lst)