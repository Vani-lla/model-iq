import math

def factorial(i):
    return math.factorial(i)

def sum_of_numbers(i):
    return sum(range(1, i + 1))

def f(n):
    return [factorial(i) if i % 2 == 0 else sum_of_numbers(i) for i in range(1, n + 1)]