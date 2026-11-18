def string_xor(a: str, b: str) -> str:

    # Convert strings to lists of integers
    a_list = [int(char) for char in a]
    b_list = [int(char) for char in b]

    # Perform XOR operation
    xor_result = [str(a ^ b) for a, b in zip(a_list, b_list)]

    # Convert the result back to a string
    result_str = ''.join(xor_result)

    return result_str