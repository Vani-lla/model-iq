def extract_unit_digit(n):
    return n % 10

def multiply_unit_digits(a, b):
    return extract_unit_digit(a) * extract_unit_digit(b)

def multiply(a, b):
    return multiply_unit_digits(a, b)