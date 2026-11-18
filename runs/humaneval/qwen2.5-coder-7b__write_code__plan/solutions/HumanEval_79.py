def decimal_to_binary(decimal):
    # Convert the decimal number to binary using bin() function
    binary = bin(decimal)[2:]  # Remove the '0b' prefix

    # Add 'db' prefix and suffix
    binary_with_format = 'db' + binary + 'db'

    return binary_with_format

# Test cases
print(decimal_to_binary(15))  # Expected output: 'db1111db'
print(decimal_to_binary(32))  # Expected output: 'db100000db'