def how_many_times(string: str, substring: str) -> int:
    return len(string) // len(substring) if substring else 0