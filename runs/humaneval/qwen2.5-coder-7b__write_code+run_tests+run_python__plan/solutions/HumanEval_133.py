import math

def sum_squares(lst):
    total = 0
    for num in lst:
        rounded_num = math.ceil(num)
        squared_num = rounded_num ** 2
        total += squared_num
    return total
