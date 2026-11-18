def closest_integer(value):
    # Convert the input string to a float.
    num = float(value)

    # Check if the decimal part of the float is 0.5 or greater.
    if num - int(num) >= 0.5 or (num - int(num) == 0.5 and num > 0):
        # If the number is equidistant, round it away from zero.
        return int(num) + 1 if num > 0 else int(num) - 1
    else:
        # If the number is not equidistant, return the integer part of the float directly.
        return int(num)