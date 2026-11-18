def generate_integers(a, b):
    return [x for x in range(min(a, b), max(a, b) + 1) if x % 2 == 0]