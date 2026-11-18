def count_distinct_characters(string: str) -> int:
    result = set(string.upper())
    return len(result)