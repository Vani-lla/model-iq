import math

def poly(xs: list, x: float):
    return sum([coeff * math.pow(x, i) for i, coeff in enumerate(xs)])

def find_zero(xs: list):
    if len(xs) % 2 != 0 or max(abs(coeff) for coeff in xs) == 0:
        raise ValueError('Invalid input: xs must have even number of coefficients and largest non-zero coefficient')
    # Implement the logic to find a zero of the polynomial
    # ...
    return 0.0 # Placeholder return value
    