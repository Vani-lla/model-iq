import re

def simplify(x, n):
    # Split the input strings into numerator and denominator
    x_num, x_den = map(int, x.split('/'))
    n_num, n_den = map(int, n.split('/'))

    # Calculate the product of the numerators and denominators
    product_num = x_num * n_num
    product_den = x_den * n_den

    # Check if the product is a whole number
    return product_den % product_num == 0