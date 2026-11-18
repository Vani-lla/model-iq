def sum_squares(lst):
    rounded_lst = [int(-x) // -x + 1 for x in lst]
    squared_lst = [x ** 2 for x in rounded_lst]
    return sum(squared_lst)