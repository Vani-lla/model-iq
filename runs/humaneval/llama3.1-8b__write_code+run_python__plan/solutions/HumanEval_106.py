import math

def factorial(i):
    if i == 0:
        return 1
    else:
        return i * factorial(i-1)

def sum_of_numbers(i):
    return sum(range(1, i+1))

def f(n):
    result = []
    for i in range(1, n+1):
        if i % 2 == 0:
            result.append(factorial(i))
        else:
            result.append(sum_of_numbers(i))
    return result
