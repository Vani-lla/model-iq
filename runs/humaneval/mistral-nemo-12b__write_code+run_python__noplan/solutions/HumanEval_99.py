def closest_integer(value):
    value = float(value)
    if value >= 0:
        return int(value // 1) if value % 1 < 0.5 else int(value // 1) + 1
    else:
        return int(value // 1) if value % 1 > -0.5 else int(value // 1) - 1