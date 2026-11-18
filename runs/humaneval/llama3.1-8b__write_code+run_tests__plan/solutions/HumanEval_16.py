def count_distinct_characters(string: str) -> int:
    # Convert the string to lowercase
    string = string.lower()

    # Remove whitespace and special characters
    string = ''.join(char for char in string if char.isalnum())

    # Use a set to count distinct characters
    return len(set(string))