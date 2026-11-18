def generate_integers(a, b):
    if a > b:
        a, b = b, a
    even_digits = []
    for num in range(a, b + 1):
        digits = [int(digit) for digit in str(num)]
        for digit in digits:
            if digit % 2 == 0:
                even_digits.append(digit)
    return sorted(even_digits)