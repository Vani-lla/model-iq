import math

def closest_integer(value):
    # Convert the input string to a float
    float_value = float(value)

    # Round the float to the nearest integer
    rounded_value = round(float_value)

    # Check if the rounded number is equidistant from two integers
    if abs(float_value - rounded_value) == 0.5:
        # Round away from zero if equidistant
        rounded_value = rounded_value + 0.5 if rounded_value > 0 else rounded_value - 0.5

    return rounded_value