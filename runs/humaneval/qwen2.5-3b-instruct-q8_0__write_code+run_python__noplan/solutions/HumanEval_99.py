def closest_integer(value):
    if value == int(value):  # If the value is already an integer
        return int(value)
    value = float(value)
    integer_part, decimal_part = divmod(value, 1)
    if decimal_part == 0.5:
        if value > 0:
            return int(value + 0.5)
        else:
            return int(value - 0.5)
    return int(value + (1 - decimal_part) * int(decimal_part > 0))