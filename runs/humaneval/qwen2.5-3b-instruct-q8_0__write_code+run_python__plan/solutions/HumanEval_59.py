def run_python(snippet):
    import sys
    from math import sqrt
    from math import gcd
    from sympy import primefactors
    n = int(input('Enter a number: '))
    result = largest_prime_factor(n)
    print(result)
    return str(result)