def factorial(i):
    if i == 0 or i == 1:
        return 1
    else:
        return i * factorial(i - 1)

def sum_to_i(i):
    return sum(range(1, i + 1))

def f(n):
    result = []
    for i in range(1, n + 1):
        if i % 2 == 0:
            result.append(factorial(i))
        else:
            result.append(sum_to_i(i))
    return result

# Example usage
print(f(5))  # Output: [1, 2, 6, 24, 15]