def generate_integers(a, b):
    result = []
    for num in range(max(a, b), min(a, b) + 1):
        digits = [int(digit) for digit in str(num)]
        even_digits = [digit for digit in digits if digit % 2 == 0]
        result.extend(even_digits)
    return result