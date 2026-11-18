import math

def poly(xs: list, x: float):
    return sum([coeff * math.pow(x, i) for i, coeff in enumerate(xs)])

def find_zero(xs: list):
    if len(xs) % 2 != 0 or max(abs(coeff) for coeff in xs) == 0:
        raise ValueError('Invalid input')
    # Implement the logic to find the zero of the polynomial
    # Ensure the solution is the only zero point
    # Handle the constraints provided
    pass