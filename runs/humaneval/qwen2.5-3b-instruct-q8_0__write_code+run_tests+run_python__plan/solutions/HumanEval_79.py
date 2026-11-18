def decimal_to_binary(decimal):
    # Define the function `decimal_to_binary` that takes an integer `decimal` as input.
    # Convert the decimal number to binary using Python's built-in `bin` function.
    # Remove the '0b' prefix added by the `bin` function.
    # Add 'db' to the beginning and end of the binary string.
    # Return the modified binary string.
    binary = bin(decimal)[2:]
    return 'db' + binary + 'db'