def string_sequence(n: int) -> str:
    # Generate a sequence of numbers from 0 to n inclusive
    numbers = range(n + 1)
    # Convert each number to a string
    string_numbers = map(str, numbers)
    # Join the string numbers with a space delimiter
    result = ' '.join(string_numbers)
    # Return the resulting string
    return result