def closest_integer(value):
    if value == int(value):
        return int(value)
    value_float = float(value)
    integer_part = int(value_float)
    fractional_part = value_float - integer_part
    if fractional_part >= 0.5:
        return integer_part + 1
    elif fractional_part <= -0.5:
        return integer_part - 1
    else:
        return integer_part