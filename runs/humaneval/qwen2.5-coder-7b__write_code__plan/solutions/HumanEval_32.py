import math


def poly(xs: list, x: float):
    return sum([coeff * math.pow(x, i) for i, coeff in enumerate(xs)])


def find_zero(xs: list):
    if len(xs) % 2 != 0 or xs[-1] == 0:
        raise ValueError("Polynomial must have an even number of coefficients and a non-zero largest coefficient.")

    # Use the Newton-Raphson method to find a zero
    x = 0.0
    while True:
        fx = poly(xs, x)
        fpx = sum([i * coeff * math.pow(x, i - 1) for i, coeff in enumerate(xs) if i > 0])
        if abs(fx) < 1e-6:
            return x
        x -= fx / fpx

# Test cases
print(round(find_zero([1, 2]), 2))  # f(x) = 1 + 2x
print(round(find_zero([-6, 11, -6, 1]), 2))  # (x - 1) * (x - 2) * (x - 3) = -6 + 11x - 6x^2 + x^3
