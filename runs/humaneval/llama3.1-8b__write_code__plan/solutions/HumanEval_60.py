def sum_to_n(n: int):
    if n == 1:
        return 1
    else:
        return n + sum_to_n(n-1)

# Test cases
print(sum_to_n(30))
print(sum_to_n(100))
print(sum_to_n(5))
print(sum_to_n(10))
print(sum_to_n(1))