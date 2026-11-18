import string

def count_distinct_characters(string: str) -> int:
    # Convert the string to lowercase
    lower_string = string.lower()
    # Remove whitespace and special characters
    filtered_string = ''.join(char for char in lower_string if char.isalnum())
    # Use a set to count distinct characters
    distinct_chars = set(filtered_string)
    return len(distinct_chars)
