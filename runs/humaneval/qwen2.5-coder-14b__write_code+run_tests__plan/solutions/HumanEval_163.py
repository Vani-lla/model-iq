def generate_integers(a, b):
    if a > b:
        a, b = b, a
    return [num for num in range(a, b + 1) if num % 2 == 0]