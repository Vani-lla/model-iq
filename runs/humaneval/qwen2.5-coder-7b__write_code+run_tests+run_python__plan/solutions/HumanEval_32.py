import math


def poly(xs: list, x: float):
    return sum([coeff * math.pow(x, i) for i, coeff in enumerate(xs)])

def find_zero(xs: list):
    if len(xs) % 2 != 0 or xs[-1] == 0:
        raise ValueError("Invalid input: xs must have even number of coefficients and largest non-zero coefficient.")

    # Use a simple numerical method to find a zero
    x = 0.0
    while abs(poly(xs, x)) > 1e-6:
        x -= poly(xs, x) / poly(xs, x + 1e-6)

    return x

# Test cases
assert round(find_zero([1, 2]), 2) == -0.5
assert round(find_zero([-6, 11, -6, 1]), 2) == 1.0
