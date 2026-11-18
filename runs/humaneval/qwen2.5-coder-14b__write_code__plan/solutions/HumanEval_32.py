import math

def poly(xs: list, x: float):
    return sum([coeff * math.pow(x, i) for i, coeff in enumerate(xs)])

def poly_derivative(xs: list, x: float):
    return sum([i * coeff * math.pow(x, i - 1) for i, coeff in enumerate(xs) if i > 0])

def find_zero(xs: list):
    # Initial guess
    x = 0.0
    tolerance = 1e-7
    max_iterations = 1000
    
    for _ in range(max_iterations):
        fx = poly(xs, x)
        fpx = poly_derivative(xs, x)
        
        if abs(fpx) < tolerance:
            raise ValueError("Derivative too small; no solution found.")
        
        x_new = x - fx / fpx
        
        if abs(x_new - x) < tolerance:
            return x_new
        
        x = x_new
    
    raise ValueError("Maximum iterations reached; no solution found.")

# Test cases
print(round(find_zero([1, 2]), 2))  # f(x) = 1 + 2x
print(round(find_zero([-6, 11, -6, 1]), 2))  # (x - 1) * (x - 2) * (x - 3) = -6 + 11x - 6x^2 + x^3