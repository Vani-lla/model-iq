def decimal_to_binary(decimal):
    binary_representation = bin(decimal)[2:]  # Convert decimal to binary and remove the '0b' prefix
    formatted_binary = f'db{binary_representation}db'  # Add 'db' at the beginning and end
    return formatted_binary