def decimal_to_binary(decimal):
    # Convert the decimal number to binary using Python's built-in bin function.
    binary = bin(decimal)[2:]
    # Remove the '0b' prefix added by the bin function.
    binary = binary.replace('0b', '')
    # Add 'db' to the beginning and end of the binary string.
    binary = 'db' + binary + 'db'
    return binary