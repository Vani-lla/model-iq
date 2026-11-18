def count_distinct_characters(string: str) -> int:
    string = string.lower()
    distinct_chars = set()
    for char in string:
        distinct_chars.add(char)
    return len(distinct_chars)
