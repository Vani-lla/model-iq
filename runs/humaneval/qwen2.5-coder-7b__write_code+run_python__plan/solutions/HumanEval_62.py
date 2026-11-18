def derivative(xs: list):
    # Skip the constant term and multiply each coefficient by its power of x
    return [i * coeff for i, coeff in enumerate(xs) if i > 0]