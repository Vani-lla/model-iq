def generate_integers(a, b):
    # Swap if a is greater than b to ensure ascending order
    if a > b:
        a, b = b, a

    # List of even digits
    even_digits = [0, 2, 4, 6, 8]

    # Collect even digits in the range [a, b]
    result = [digit for digit in range(a, b + 1) if digit in even_digits]

    return result