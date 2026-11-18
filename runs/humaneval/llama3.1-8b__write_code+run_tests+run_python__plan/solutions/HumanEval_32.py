import math

def poly(xs: list, x: float):
    return sum([coeff * math.pow(x, i) for i, coeff in enumerate(xs)])

def find_zero(xs: list):
    if len(xs) % 2 != 0:
        raise ValueError('xs must have an even number of coefficients')
    max_coeff = max([coeff for coeff in xs if coeff != 0])
    if max_coeff == 0:
        raise ValueError('xs must have a non-zero coefficient')
    x = -xs[1] / xs[0]
    return x