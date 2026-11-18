def closest_integer(value):
    if '.' in value:
        if float(value) > 0:
            return int(float(value)) + 1 if float(value) - int(float(value)) >= 0.5 else int(float(value))
        else:
            return int(float(value)) - 1 if float(value) - int(float(value)) >= 0.5 else int(float(value))
    else:
        return int(value)


# Test cases
print(closest_integer('10'))
print(closest_integer('15.3'))
print(closest_integer('14.5'))
print(closest_integer('-14.5'))