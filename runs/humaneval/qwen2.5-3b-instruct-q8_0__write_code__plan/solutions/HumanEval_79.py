def decimal_to_binary(decimal):
    # Convert the decimal number to binary using Python's built-in bin function
    binary = bin(decimal)[2:]
    # Add 'db' to the beginning and end of the binary string
    result = 'db' + binary + 'db'
    return result