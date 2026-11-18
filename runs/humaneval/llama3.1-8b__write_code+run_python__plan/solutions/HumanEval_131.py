import math
def digits(n):
    # Convert integer to list of digits
    digits_list = [int(d) for d in str(n)]

    # Filter out even digits
    odd_digits = [d for d in digits_list if d % 2 != 0]

    # Calculate product of odd digits
    product = math.prod(odd_digits) if odd_digits else 0

    return product