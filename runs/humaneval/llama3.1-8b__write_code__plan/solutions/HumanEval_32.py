import math

def poly(xs: list, x: float):
    return sum([coeff * math.pow(x, i) for i, coeff in enumerate(xs)])

def find_zero(xs: list):
    if len(xs) % 2 != 0:
        raise ValueError('Input list must have an even number of coefficients')
    if xs[-1] == 0:
        raise ValueError('Largest non-zero coefficient must be the last one in the list')
    x = -xs[1] / xs[0]
    return x