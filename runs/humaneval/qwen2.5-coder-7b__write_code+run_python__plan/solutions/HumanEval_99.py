def closest_integer(value):
    # Convert the input string to a floating-point number
    num = float(value)

    # Determine if the number is equidistant between two integers
    if num % 1 == 0.5 or num % 1 == -0.5:
        # Round away from zero
        if num > 0:
            return int(num) + 1
        else:
            return int(num) - 1
    else:
        # Round to the nearest integer
        return round(num)