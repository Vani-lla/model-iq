import math

def closest_integer(value):
    # Convert input string to float
    num = float(value)

    # Find the closest integer using ceil and floor
    lower = math.floor(num)
    upper = math.ceil(num)

    # Compare the distances from the input number to the two integers
    if abs(num - lower) <= abs(num - upper):
        return upper
    else:
        return lower