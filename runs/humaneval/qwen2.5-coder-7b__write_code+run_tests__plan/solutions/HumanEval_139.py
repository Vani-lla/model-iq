import math

def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)

def special_factorial(n):
    brazilian_factorial = 1
    for i in range(1, n + 1):
        brazilian_factorial *= factorial(i)
    return brazilian_factorial

# Example usage
print(special_factorial(4))  # Output should be 288