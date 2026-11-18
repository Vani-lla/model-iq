def circular_shift(x, shift):
    # Convert the integer to a string to easily manipulate digits
    x_str = str(x)
    num_digits = len(x_str)

    # If shift is greater than the number of digits, reverse the digits
    if shift > num_digits:
        return x_str[::-1]

    # Perform the circular shift to the right by shift positions
    shift = shift % num_digits  # Handle cases where shift is larger than num_digits
    shifted_str = x_str[-shift:] + x_str[:-shift]

    return shifted_str
