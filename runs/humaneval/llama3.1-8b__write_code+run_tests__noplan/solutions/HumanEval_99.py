def closest_integer(value):
    return int(value + 0.5 if float(value) - int(float(value)) > 0 else value)
