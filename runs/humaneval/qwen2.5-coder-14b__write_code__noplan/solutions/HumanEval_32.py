import math

def poly(xs: list, x: float):
    return sum([coeff * math.pow(x, i) for i, coeff in enumerate(xs)])

def find_zero(xs: list):
    if len(xs) % 2 != 0 or xs[-1] == 0:
        raise ValueError('The list must have an even number of coefficients and the largest non-zero coefficient must be non-zero.')
    
    def f(x):
        return poly(xs, x)
    
    a, b = -1000, 1000  # Initial bounds for the root search
    while f(a) * f(b) > 0:
        a *= 2
        b *= 2
    
    while b - a > 1e-10:
        mid = (a + b) / 2
        if f(mid) * f(a) > 0:
            a = mid
        else:
            b = mid
    
    return a