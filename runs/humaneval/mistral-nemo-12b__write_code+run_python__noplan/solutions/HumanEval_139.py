def special_factorial(n):
    factorial = 1
    for i in range(1, n + 1):
        factorial *= i
    for i in range(n - 1, 0, -1):
        factorial *= i
    return factorial