import math

def sum_squares(lst):
    # Round each number in the list to the upper integer using the ceil function
    rounded_list = [math.ceil(num) for num in lst]
    # Square each number in the list
    squared_list = [num ** 2 for num in rounded_list]
    # Calculate the sum of the squared numbers
    total = sum(squared_list)
    return total
