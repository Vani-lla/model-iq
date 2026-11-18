def sum_squares(lst):
    squared_sum = 0
    for num in lst:
        rounded_num = round(num)  # Round to the nearest upper integer
        squared_sum += rounded_num ** 2
    return squared_sum