def circular_shift(x, shift):
    # Convert integer to string
    x_str = str(x)

    # Calculate the effective shift
    if shift > len(x_str):
        shift = shift % len(x_str)

    # Split the string into two parts
    last_shift_chars = x_str[-shift:]
    rest_of_string = x_str[:-shift]

    # Reverse the first part
    reversed_last_shift_chars = last_shift_chars[::-1]

    # Concatenate the parts
    result = reversed_last_shift_chars + rest_of_string

    return result