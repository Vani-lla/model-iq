import math

def poly(xs: list, x: float):
    return sum([coeff * math.pow(x, i) for i, coeff in enumerate(xs)])

def find_zero(xs: list):
    largest_non_zero = max([coeff for coeff in xs if coeff != 0])
    x = -largest_non_zero
    return x