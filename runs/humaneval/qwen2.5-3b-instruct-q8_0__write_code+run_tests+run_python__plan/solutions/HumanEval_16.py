def count_distinct_characters(string: str) -> int:
    string = string.lower()
    unique_chars = set(string)
    return len(unique_chars)