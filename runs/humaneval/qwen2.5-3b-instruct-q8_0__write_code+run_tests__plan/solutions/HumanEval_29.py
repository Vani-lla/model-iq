from typing import List

def filter_by_prefix(strings: List[str], prefix: str) -> List[str]:
    matched_strings = []
    for string in strings:
        if string.startswith(prefix):
            matched_strings.append(string)
    return matched_strings