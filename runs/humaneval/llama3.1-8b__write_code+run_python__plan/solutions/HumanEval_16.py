def count_distinct_characters(string: str) -> int:
    # Convert the string to lowercase
    lowercase_string = string.lower()

    # Remove whitespace and special characters
    filtered_string = ''.join(char for char in lowercase_string if char.isalnum())

    # Use a set to count distinct characters
    distinct_characters = set(filtered_string)

    # Return the size of the set
    return len(distinct_characters)