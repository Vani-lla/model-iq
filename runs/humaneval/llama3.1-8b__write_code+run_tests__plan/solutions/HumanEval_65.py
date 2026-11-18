def circular_shift(x, shift):
    # Convert integer to string
    x_str = str(x)

    # Calculate shift
    effective_shift = shift % len(x_str)

    # Split string into list
    x_list = list(x_str)

    # Perform circular shift
    x_list = x_list[-effective_shift:] + x_list[:-effective_shift]

    # Join list back into string
    result = ''.join(x_list)

    return result