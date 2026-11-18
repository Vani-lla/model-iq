def closest_integer(value):
    num = float(value)
    integer_part = int(num)
    fractional_part = abs(num - integer_part)
    if fractional_part == 0.5:
        return integer_part + (1 if num > 0 else -1)
    else:
        return round(num)