import itertools

def generate_integers(a, b):
    # Check if inputs are valid
    if not (isinstance(a, int) and isinstance(b, int) and a > 0 and b > 0):
        raise ValueError("Inputs must be positive integers")

    # Find even digits in range
    even_digits = [int(digit) for num in range(a, b + 1) for digit in str(num) if int(digit) % 2 == 0]

    # Sort the list
    even_digits.sort()

    return even_digits