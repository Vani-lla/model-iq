def closest_integer(value):
    if value == int(value):  # If the value is already an integer
        return int(value)
    value = float(value)
    if value > 0:
        if value - int(value) == 0.5:
            return int(value) + 1
        else:
            return int(value)
    else:
        if value - int(value) == 0.5:
            return int(value) - 1
        else:
            return int(value)