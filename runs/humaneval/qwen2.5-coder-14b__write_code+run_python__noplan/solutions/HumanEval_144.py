def simplify(x, n):
    num1, denom1 = map(int, x.split('/'))
    num2, denom2 = map(int, n.split('/'))
    product_numerator = num1 * num2
    product_denominator = denom1 * denom2
    return product_numerator % product_denominator == 0