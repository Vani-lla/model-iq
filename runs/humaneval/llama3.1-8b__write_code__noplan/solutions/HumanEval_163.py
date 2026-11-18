def generate_integers(a, b):
    even_digits = [i for i in range(a, b + 1) if i % 2 == 0]
    return sorted(even_digits)

# Test cases
print(generate_integers(2, 8))  # [2, 4, 6, 8]
print(generate_integers(8, 2))  # [2, 4, 6, 8]
print(generate_integers(10, 14))  # []