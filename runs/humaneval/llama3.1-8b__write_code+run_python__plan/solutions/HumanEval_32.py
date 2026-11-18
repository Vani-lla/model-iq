import math

def poly(xs: list, x: float):
    return sum([coeff * math.pow(x, i) for i, coeff in enumerate(xs)])

def find_zero(xs: list):
    largest_non_zero = max(coeff for coeff in xs if coeff != 0)
    if largest_non_zero == 0:
        raise ValueError('Polynomial has no constant term')
    return -largest_non_zero
