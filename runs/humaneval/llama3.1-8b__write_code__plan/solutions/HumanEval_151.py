import math

def double_the_difference(lst):
    # Filter out non-integer and negative numbers
    filtered_list = [num for num in lst if isinstance(num, int) and num >= 0]

    # Filter out even numbers and calculate the sum of squares
    sum_of_squares = sum([num ** 2 for num in filtered_list if num % 2 != 0])

    return sum_of_squares
