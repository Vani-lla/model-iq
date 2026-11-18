def closest_integer(value):
    import math
    value = float(value)
    rounded = round(value)
    if abs(value - rounded) == abs(value - (rounded + 1)):
        return rounded + 1 if rounded > 0 else rounded - 1
    return rounded