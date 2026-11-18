import functools

def sum_of_digits(n):
    return sum(int(digit) for digit in str(abs(n)))

def count_nums(arr):
    return sum(1 for num in arr if sum_of_digits(num) > 0)
