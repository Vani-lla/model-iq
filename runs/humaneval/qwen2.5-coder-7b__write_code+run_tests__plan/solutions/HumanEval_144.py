import math

def simplify(x, n):
    # Step 1: Parse the input strings to extract numerators and denominators
    x_num, x_den = map(int, x.split('/'))
    n_num, n_den = map(int, n.split('/'))

    # Step 2: Multiply the fractions by finding a common denominator and performing the multiplication
    result_num = x_num * n_num
    result_den = x_den * n_den

    # Step 3: Simplify the resulting fraction by finding the GCD of the numerator and the denominator
    gcd = math.gcd(result_num, result_den)
    result_num //= gcd
    result_den //= gcd

    # Step 4: Check if the simplified fraction has a denominator of 1
    return result_den == 1
