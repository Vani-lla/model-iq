def circular_shift(x, shift):
    # Convert integer to string
    x_str = str(x)

    # Calculate the effective shift
    effective_shift = shift % len(x_str)

    # Split the string into two parts
    part1 = x_str[:-effective_shift]
    part2 = x_str[-effective_shift:]

    # Shift the parts
    result = part2 + part1

    return result