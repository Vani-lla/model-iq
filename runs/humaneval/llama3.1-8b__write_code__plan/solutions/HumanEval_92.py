import math

def any_int(x, y, z):
    # Check if all inputs are integers
    if not (isinstance(x, int) and isinstance(y, int) and isinstance(z, int)):
        return False

    # Calculate the sum of the other two numbers
    sum_other_two = x + y

    # Compare the sum with the third number
    if sum_other_two == z or sum_other_two == x or sum_other_two == y:
        return True

    return False