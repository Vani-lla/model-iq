def derivative(xs: list):
    return [i * (exponent + 1) for i, exponent in enumerate(xs) if i != 0]
