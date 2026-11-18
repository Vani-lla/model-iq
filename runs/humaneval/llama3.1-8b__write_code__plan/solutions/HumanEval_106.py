import math

def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

def sum_of_numbers(n):
    return n * (n + 1) // 2

def f(n):
    return [factorial(i) if i % 2 == 0 else sum_of_numbers(i) for i in range(1, n+1)]