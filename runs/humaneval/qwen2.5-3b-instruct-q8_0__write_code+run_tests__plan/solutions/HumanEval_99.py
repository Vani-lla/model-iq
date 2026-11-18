def closest_integer(value):
    # Convert the string value to a float
    value_float = float(value)

    # Check if the decimal part of the float is 0.5 or greater
    if value_float - int(value_float) >= 0.5:
        # If true, round up by adding 1 to the integer part
        return int(value_float) + 1
    else:
        # If false, round towards zero
        return int(value_float)