def closest_integer(value):
    return int(value + '0') if '.' in value else int(value)
