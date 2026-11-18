def generate_integers(a, b):
    if not (isinstance(a, int) and isinstance(b, int) and a > 0 and b > 0):
        raise ValueError('Inputs must be positive integers')
    even_digits = [int(d) for i in range(a, b + 1) for d in str(i) if int(d) % 2 == 0]
    return sorted(even_digits)