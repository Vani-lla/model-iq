def simplify(x, n):
    from fractions import Fraction
    return Fraction(x) * Fraction(n) == Fraction(1)
